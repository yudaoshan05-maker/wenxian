# -*- coding: utf-8 -*-
"""ch26—ch37 自动抽取批次生成器。

只从 original.md 逐字取句，不做扩写、不补缺字、不跨断行拼接。
每个候选必须能在句内找到可指称对象（带生卒年的专名 / 《》书名 / 中外对照机构名）。
"""
from __future__ import annotations
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / '02-sources' / 'margolin-world-design-history'
UNITS = ROOT / '03-knowledge' / 'units'
EVIDENCE = ROOT / '03-knowledge' / 'evidence'

YEAR = re.compile(r'[（(]\s*([A-Za-z][A-Za-z\s.\'&-]{1,45}?)\s*[，,]?\s*(\d{4})\s*[—–-]\s*(\d{4})\s*[）)]')
BOOK = re.compile(r'《([^》]{2,60})》\s*(?:[（(]([^）)]{2,90})[）)])?')
ORG = re.compile(r'([\u4e00-\u9fff·]{2,14})\s*[（(]\s*([A-Za-z][A-Za-z\s&\'.\-]{1,55})\s*[）)]')
INST_KW = ('公司', '协会', '联盟', '学校', '学院', '博物馆', '研究所', '工作室',
           '工坊', '出版社', '集团', '委员会', '政府', '大学', '学会', '商会', '银行')
EVENT_KW = ('运动', '革命', '博览会', '展览', '会议', '战争', '政变', '罢工')


def existing_titles() -> set[str]:
    out = set()
    for p in UNITS.rglob('*.md'):
        for line in p.read_text(encoding='utf-8').splitlines()[:12]:
            if line.startswith('title: '):
                out.add(line[7:].strip().strip('"\''))
                break
    return out


def existing_quotes_by_line(ch: str) -> dict[int, list[str]]:
    out: dict[int, list[str]] = {}
    for p in EVIDENCE.rglob('*.md'):
        for line in p.read_text(encoding='utf-8').splitlines():
            m = re.search(r'\|\s*' + ch + r' L(\d+)\s*\|\s*([^|]+?)\s*\|', line)
            if m:
                out.setdefault(int(m.group(1)), []).append(m.group(2).strip())
    return out


def used_quotes(ch: str) -> set[str]:
    out = set()
    for q in existing_quotes_by_line(ch).values():
        out.update(q)
    return out


def slugify(en: str | None, ch: str, ln: int, idx: int) -> str:
    if en:
        s = re.sub(r'[^a-z0-9]+', '-', en.lower()).strip('-')[:48]
        if s:
            return s
    return f'{ch}-l{ln}n{idx}'


ROLE_PREFIX = (
    '设计改革者', '历史学家', '批评家', '艺术家', '建筑师', '设计师', '画家',
    '雕塑家', '作家', '诗人', '教授', '学者', '工程师', '总理', '国王', '著名的',
    '早期', '现代', '瑞典', '德国', '美国', '法国', '英国', '意大利', '奥地利',
    '匈牙利', '波兰', '捷克', '丹麦', '挪威', '芬兰', '荷兰', '比利时', '瑞士',
    '西班牙', '苏联', '俄国', '日本', '中国', '印度', '的', '与', '和', '是',
    '在', '由', '为', '这位', '这位',
)


def clean_name(s: str) -> str:
    s = s.strip('，,。；、 ')
    changed = True
    while changed:
        changed = False
        for p in ROLE_PREFIX:
            if s.startswith(p) and len(s) - len(p) >= 2:
                s = s[len(p):]
                changed = True
    while len(s) > 3 and s[0] in '家者师人':
        s = s[1:]
    return s[-9:] if len(s) > 9 else s


def sentences(line: str) -> list[str]:
    parts = re.split(r'(?<=[。！？；])', line)
    return [p.strip() for p in parts if len(p.strip()) >= 14]


def classify(sent: str, has_year: bool, has_book: bool) -> tuple[str, str]:
    if has_year:
        return 'person', 'person'
    if has_book:
        return 'publication', 'book'
    if any(k in sent for k in INST_KW):
        return 'institution', 'organization'
    if any(k in sent for k in EVENT_KW):
        return 'event', 'event'
    return 'concept', 'concept'


def generate(ch: str, start_id: int, size: int, out: Path) -> int:
    lines = (SRC / ch / 'original.md').read_text(encoding='utf-8').splitlines()
    stop = next((i for i, l in enumerate(lines) if l.startswith('## 参考文献')), len(lines))
    titles = existing_titles()
    used = used_quotes(ch)
    by_line = existing_quotes_by_line(ch)
    section = ''
    seen_titles: set[str] = set()
    items: list[str] = []
    cid = start_id

    for ln in range(1, stop + 1):
        line = lines[ln - 1]
        if line.startswith('## '):
            section = line[3:].strip()
            continue
        if not line.strip() or line.startswith('![') or line.startswith('图 '):
            continue
        for idx, sent in enumerate(sentences(line)):
            if cid - start_id >= size:
                break
            # 逐字片段必须唯一，且不与既有证据互相包含
            if sent in used:
                continue
            if any(old in sent for old in by_line.get(ln, [])):
                continue
            if any(sent in old for old in by_line.get(ln, [])):
                continue

            title = en = None
            has_year = has_book = False
            m = YEAR.search(sent)
            if m:
                has_year = True
                en = m.group(1).strip()
                pre = sent[:m.start()]
                hm = re.search(r'([\u4e00-\u9fff·]{2,14})$', pre)
                title = clean_name(hm.group(1)) if hm else en
            has_person_no_year = False
            if not title:
                mo0 = ORG.search(sent)
                if (mo0 and len(mo0.group(1)) <= 8 and ' ' in mo0.group(2)
                        and not any(k in sent for k in INST_KW)):
                    title, en = clean_name(mo0.group(1)), mo0.group(2).strip()
                    has_person_no_year = True
            if not title:
                mb = BOOK.search(sent)
                if mb:
                    has_book = True
                    title = mb.group(1)
                    en = mb.group(2) or title
            if not title:
                mo = ORG.search(sent)
                if mo:
                    title, en = mo.group(1), mo.group(2).strip()
            if not title or len(title) < 2 or title in titles or title in seen_titles:
                continue
            if len(sent) > 260:
                continue

            typ, sub = classify(sent, has_year or has_person_no_year, has_book)
            slug = slugify(en, ch, ln, idx)
            if (UNITS / ('persons' if typ == 'person' else 'concepts') / f'{slug}.md').exists():
                slug = f'{slug}-{ch}-l{ln}'

            ev = [(f'description', ln, sent)]
            # 同行内寻找第二句独立陈述；不重叠、不互相包含
            for j, other in enumerate(sentences(line)):
                if j == idx or other in used or other == sent:
                    continue
                if other in sent or sent in other:
                    continue
                if title not in other and (not en or en not in other):
                    continue
                ev.append(('context', ln, other))
                break

            evrepr = ', '.join(f'("{f}", "L{l}", {q!r})' for f, l, q in ev)
            items.append(
                f'    card("C{cid}", "{slug}", "{typ}", {title!r}, {en or title!r}, "L{ln}",\n'
                f'         {sent!r},\n'
                f'         {en or title!r},\n'
                f'         [{evrepr}],\n'
                f'         section={section!r}, sub="{sub}"),\n'
            )
            used.add(sent)
            for _, _, q in ev:
                used.add(q)
            seen_titles.add(title)
            titles.add(title)
            cid += 1
        if cid - start_id >= size:
            break

    header = (
        '# -*- coding: utf-8 -*-\n'
        f'"""第 {int(ch[2:])} 章 · 自动逐字抽取批次（仅取原文完整句，不扩写、不拼断行）。"""\n'
        'import _chapter_util as U\n'
        f'U.CHAPTER = "{ch}"; U.CHAPTER_ZH = "世界设计史"; U.VERSION = "1.3.19"\n'
        'from _chapter_util import card\n\n'
        'ITEMS = [\n'
    )
    out.write_text(header + ''.join(items) + ']\n', encoding='utf-8')
    return cid - start_id


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--chapter', required=True)
    ap.add_argument('--start-id', type=int, required=True)
    ap.add_argument('--size', type=int, default=30)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    n = generate(a.chapter, a.start_id, a.size, Path(a.out))
    print(f'{a.chapter}: generated {n} cards -> {a.out}')
