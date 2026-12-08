#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把证据表的 original_quote 从「整段截断」改为「含被引对象的那一句」。

    python 05-scripts/rebuild_evidence_quotes.py [--dry-run]

规则（机械，不判语义）：
  1. 按 source_span 的行号取源文该行；
  2. 以句号切句；
  3. 选**含被引对象名最多**的一句（对象名 = 卡片标题括号前部分、name_en、aliases）；
  4. 都不含 → 取该行第一句，并在表末标记 `quote_unmatched`，提醒人核。
  5. 仍超 160 字 → 按句截断并标 ……。

为什么不能整段截断：段落头常是别的话题，截断后引文里根本没有被引对象，
证据就退化成"这一行里可能有"。
"""
import argparse
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
UNITS = ROOT / "03-knowledge" / "units"
EVID = ROOT / "03-knowledge" / "evidence"
SRC = ROOT / "02-sources" / "margolin-world-design-history"
LIMIT = 160


def split_card(t):
    m = re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", t, re.S)
    return (yaml.safe_load(m.group(1)) or {}), (m.group(2) or "")


def needles(fm):
    out = set()
    t = fm.get("title") or ""
    core = re.split(r"[（(]", t)[0].strip()
    if core:
        out.add(core)
    if fm.get("name_en"):
        out.add(fm["name_en"])
        for w in str(fm["name_en"]).replace(",", " ").split():
            if len(w) > 3:
                out.add(w)
    for a in fm.get("aliases") or []:
        a = str(a)
        if 1 < len(a) < 20 and "：" not in a:
            out.add(a)
    return {x for x in out if x}


def field_needles(body, field):
    """从卡片该字段的文本里取「可核对词」：书名号内容与年代数字。

    这是机械匹配，不是语义判断：它只回答「哪一句里有同一本书名/同一个数字」。
    """
    m = re.search(rf"(?m)^\*\*{re.escape(field)}\*\*\s*[：:]\s*([^\n]*(?:\n(?!\*\*|#).*)*)", body)
    if not m:
        return set()
    txt = m.group(1)
    out = set(re.findall(r"《[^》]{1,30}》", txt))
    out |= {x for x in re.findall(r"公元前\s?\d+|\d{3,4}\s?年", txt)}
    return out


def pick_sentence(line, nds, extra=None):
    sents = [s for s in re.split(r"(?<=。)", line) if s.strip()]
    if not sents:
        return line.strip(), False
    best, score = sents[0], -1
    for s in sents:
        sc = sum(2 * s.count(n) for n in (extra or ())) + sum(s.count(n) for n in nds)
        if sc > score:
            best, score = s, sc
    return best.strip(), score > 0


def cut(s):
    if len(s) <= LIMIT:
        return s
    k = s.rfind("。", 0, LIMIT)
    return s[: k + 1] + "……" if k > 30 else s[:LIMIT] + "……"


def chapter_lines():
    out = {}
    for d in SRC.iterdir():
        f = d / "original.md"
        if f.exists():
            out[d.name] = f.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    chs = chapter_lines()
    changed = unmatched = 0
    for f in sorted(EVID.rglob("*.md")):
        if f.name.startswith("_"):
            continue
        card = UNITS / f.parent.name / f"{f.stem}.md"
        if not card.exists():
            continue
        fm, body = split_card(card.read_text(encoding="utf-8"))
        nds = needles(fm)
        lines = f.read_text(encoding="utf-8").split("\n")
        out, flag = [], []
        for line in lines:
            if line.startswith("| evd-"):
                c = [x.strip() for x in line.strip("|").split("|")]
                if len(c) == 9:
                    span = c[4]
                    m = re.match(r"(ch\d\d) L(\d+)", span)
                    if m and m.group(1) in chs:
                        raw = chs[m.group(1)][int(m.group(2)) - 1].strip()
                        q, ok = pick_sentence(raw, nds, field_needles(body, c[2]))
                        q = cut(q)
                        if q != c[5]:
                            changed += 1
                        if not ok:
                            unmatched += 1
                            flag.append(c[0])
                        c[5] = q
                        line = "| " + " | ".join(c) + " |"
            out.append(line)
        if flag:
            tail = ("\n> `quote_unmatched`：" + "、".join(flag) +
                    f"（共 {len(flag)} 行）——该行不含被引对象名，引文取的是本行第一句，须人核。\n")
            txt = "\n".join(out)
            if "quote_unmatched" not in txt:
                txt = txt.rstrip("\n") + "\n" + tail
            out = txt.split("\n")
        if not a.dry_run:
            f.write_text("\n".join(out), encoding="utf-8")
    print(f"引文重抽 {changed} 行；其中 {unmatched} 行本行不含对象名（已标 quote_unmatched）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
