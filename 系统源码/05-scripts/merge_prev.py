# -*- coding: utf-8 -*-
"""把早前章节为同一实体所立卡片的来源与证据，并回本章重渲染的同名卡。

    python 05-scripts/merge_prev.py --type persons --slug william-morris \
        --prev 04-processing/_backup_ch10/units/william-morris.md \
        --prev-evid 04-processing/_backup_ch10/evidence/william-morris.md

只做三件事，不做语义判断：
  1. 在 sources 列表末尾追加旧卡的 citation/location（同 doc_id 不重复追加）
  2. 旧证据表的行追加到新证据表末尾，并顺延 evd 序号
  3. 在「已核范围」段末追加一句说明旧章行号亦已核
"""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
U = ROOT / "03-knowledge" / "units"
E = ROOT / "03-knowledge" / "evidence"


def parse_sources(text):
    m = re.search(r"^sources:\n((?:- .*\n(?:  .*\n)*)+)", text, re.M)
    if not m:
        return []
    blocks, cur = [], None
    for line in m.group(1).splitlines():
        if line.startswith("- "):
            if cur:
                blocks.append(cur)
            cur = [line[2:]]
        elif cur is not None:
            cur.append(line.strip())
    if cur:
        blocks.append(cur)
    out = []
    for b in blocks:
        d = {}
        for line in b:
            if ": " in line:
                k, v = line.split(": ", 1)
                d[k.strip()] = v.strip()
        out.append(d)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--type", required=True)
    ap.add_argument("--slug", required=True)
    ap.add_argument("--prev", required=True)
    ap.add_argument("--prev-evid", required=True)
    a = ap.parse_args()

    card = U / a.type / f"{a.slug}.md"
    evid = E / a.type / f"{a.slug}.md"
    ctext = card.read_text(encoding="utf-8")
    etext = evid.read_text(encoding="utf-8")
    prev_text = Path(a.prev).read_text(encoding="utf-8")
    pe = Path(a.prev_evid).read_text(encoding="utf-8")

    # 1 来源
    old = parse_sources(prev_text)
    newsrc = parse_sources(ctext)
    add = [o for o in old if (o.get("citation"), o.get("location")) not in
           {(n.get("citation"), n.get("location")) for n in newsrc}]
    if add:
        block = "".join(
            f"- citation: {o['citation']}\n  location: {o['location']}\n"
            f"  doc_id: {o.get('doc_id','')}\n" for o in add)
        ctext = ctext.replace("created: '2026-12-07'", block + "created: '2026-12-07'", 1)

    # 2 证据行
    old_rows = [l for l in pe.splitlines() if l.startswith("| evd-")]
    base = max([int(x) for x in re.findall(r"evd-[a-z0-9-]+-(\d{3})", etext)] or [0])
    new_rows = []
    for i, r in enumerate(old_rows, 1):
        cols = [c.strip() for c in r.strip().strip("|").split("|")]
        cols[0] = f"evd-{a.slug}-{base+i:03d}"
        cols[4] = cols[4]  # 保留原 source_span（含旧章行号）
        new_rows.append("| " + " | ".join(cols) + " |")
    if new_rows:
        etext = etext.rstrip("\n") + "\n" + "\n".join(new_rows) + "\n"

    # 3 已核范围
    span = ", ".join(f"{o['location']}" for o in add) if add else ""
    chs = sorted({re.search(r"第 (\d+) 章", o["citation"]).group(1)
                  for o in add if re.search(r"第 (\d+) 章", o["citation"])})
    note = (f"另核第 {'、'.join(chs)} 章 {span} 的旧证据（见证据表末行），"
            f"字段值以本章为准。") if add else ""
    if note:
        ctext = re.sub(r"(\\*\\*已核范围\\*\\*：[^\n]*)\n", r"\1\n" + note + "\n", ctext, count=1)

    card.write_text(ctext, encoding="utf-8")
    evid.write_text(etext, encoding="utf-8")
    print(f"{a.slug}: 追加来源 {len(add)} 条，证据 {len(new_rows)} 行")


if __name__ == "__main__":
    main()
