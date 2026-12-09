# -*- coding: utf-8 -*-
"""机械修复：重复 slug / evidence_id / 越界 sub_type。"""
from __future__ import annotations
import re
import shutil
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
UNITS = ROOT / '03-knowledge' / 'units'
EVID = ROOT / '03-knowledge' / 'evidence'
CATALOG = ROOT / '04-processing' / 'catalog'

RULES = yaml.safe_load((ROOT / '01-rules' / 'type-rules.yml').read_text(encoding='utf-8'))
ALLOWED = {t['id']: {s['id'] for s in t.get('sub_types', [])} for t in RULES['types']}


def chapter_of(p: Path) -> str:
    t = p.read_text(encoding='utf-8')
    m = re.search(r'第\s*(\d+)\s*章', t[:1200])
    if m:
        return f'ch{int(m.group(1)):02d}'
    m = re.search(r'\| ch(\d+) L', t)
    return f'ch{int(m.group(1)):02d}' if m else 'ch00'


def rename_duplicates() -> int:
    groups: dict[str, list[Path]] = defaultdict(list)
    for p in UNITS.rglob('*.md'):
        groups[p.stem].append(p)
    renamed = 0
    taken = set(groups)
    for slug, paths in list(groups.items()):
        if len(paths) <= 1:
            continue
        paths.sort(key=lambda p: str(p))
        for i, p in enumerate(paths[1:], 2):
            ch = chapter_of(p)
            new = f'{slug}-{ch}'
            n = 2
            while new in taken or (UNITS / p.parent.name / f'{new}.md').exists():
                new = f'{slug}-{ch}-{n}'
                n += 1
            taken.add(new)
            ep = EVID / p.parent.name / f'{slug}.md'
            np = p.with_name(f'{new}.md')
            p.rename(np)
            if ep.exists():
                txt = ep.read_text(encoding='utf-8').replace(slug, new)
                ep.rename(EVID / p.parent.name / f'{new}.md')
                (EVID / p.parent.name / f'{new}.md').write_text(txt, encoding='utf-8')
            for q in UNITS.rglob('*.md'):
                t = q.read_text(encoding='utf-8')
                if f'../{p.parent.name}/{slug}.md' in t:
                    q.write_text(t.replace(f'../{p.parent.name}/{slug}.md',
                                           f'../{p.parent.name}/{new}.md'), encoding='utf-8')
            for tf in CATALOG.glob('*/triage.yml'):
                t = tf.read_text(encoding='utf-8')
                needle = f'card: {slug}'
                hits = list(re.finditer(re.escape(needle), t))
                if len(hits) >= i:
                    h = hits[i - 1]
                    t = t[:h.start()] + f'card: {new}' + t[h.end():]
                    tf.write_text(t, encoding='utf-8')
            renamed += 1
    return renamed


def fix_subtypes() -> int:
    fixed = 0
    for p in list(UNITS.rglob('*.md')) + list(CATALOG.glob('*/triage.yml')):
        lines = p.read_text(encoding='utf-8').splitlines()
        out = []
        typ = ''
        changed = False
        for line in lines:
            m = re.match(r'^type:\s*([A-Za-z_]+)\s*$', line)
            if m:
                typ = m.group(1)
            m = re.match(r'^(\s*)sub_type:\s*(\S+)\s*$', line)
            if m and m.group(2).strip('"\'') not in ALLOWED.get(typ, set()):
                line = f'{m.group(1)}sub_type:'
                changed = True
                fixed += 1
            out.append(line)
        if changed:
            p.write_text('\n'.join(out) + '\n', encoding='utf-8')
    return fixed


if __name__ == '__main__':
    print('renamed slugs:', rename_duplicates())
    print('cleared sub_types:', fix_subtypes())
