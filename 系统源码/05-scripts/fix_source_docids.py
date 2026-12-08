#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""来源归位：把 6 张非本书卡片上被误写成 margolin 的 doc_id 改回真实来源，并补登 registry。

背景（2026-12-07 第一章端到端复核发现）：
  1.3.0 迁移曾把全库 `sources[].doc_id` 统一写成 `margolin-world-design-history`，
  但 6 张信息图表史旧卡的 citation 是 Wikipedia / Nightingale 1858 / Rendgen 2019 /
  Ministère 1884 / Cheysson / Gilks 1866——不是马格林的书。
  `validate.py` 的 E020 只查"doc_id 是否已登记"，查不出"citation 与 doc_id 不是一回事"。
  结果：16 条来源声称出自一本它们没引过的书。手册 5.1「来源可追」被破坏。

本脚本只做两件事：按 citation 前缀改 doc_id；把改出来的新来源登记进 registry。
不改卡片的其余字段，不改证据，不改状态——状态由 status.py 派生。

用法：
  python 05-scripts/fix_source_docids.py --dry-run
  python 05-scripts/fix_source_docids.py --apply
"""
import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
UNITS = ROOT / "03-knowledge" / "units"
REG = ROOT / "02-sources" / "registry.yml"

BOOK = "margolin-world-design-history"

# citation 前缀 → 真实来源；None 表示这本来源已在 registry 里
RULES = [
    ('Wikipedia contributors. "Florence Nightingale."', "wikipedia-florence-nightingale"),
    ('Wikipedia contributors. "Wood engraving."', "wikipedia-wood-engraving"),
    ('Wikipedia contributors. "Statistical atlas."', "wikipedia-statistical-atlas"),
    ("Nightingale, Florence. Notes on Matters", "nightingale-notes-british-army"),
    ("Rendgen, Sandra", "rendgen-information-graphics"),
    ("Ministère des Travaux Publics", "ministere-album-statistique-1884"),
    ("Cheysson, Émile", "cheysson-les-graphiques-statistiques"),
    ("Gilks, Thomas", "gilks-art-of-wood-engraving"),
]

NEW_SOURCES = {
    "wikipedia-florence-nightingale": dict(
        kind="web", title="Florence Nightingale", creator="Wikipedia contributors",
        note="网页条目，未存档到本机。属第三方转述，不得充当一手证据，也不得充当独立第二来源。",
    ),
    "wikipedia-wood-engraving": dict(
        kind="web", title="Wood engraving", creator="Wikipedia contributors",
        note="网页条目，未存档到本机。第三方转述，不得充当一手证据。",
    ),
    "wikipedia-statistical-atlas": dict(
        kind="web", title="Statistical atlas", creator="Wikipedia contributors",
        note="网页条目，未存档到本机。第三方转述，不得充当一手证据。",
    ),
    "cheysson-les-graphiques-statistiques": dict(
        kind="text", title="Les graphiques statistiques（收入 Album de Statistique Graphique）",
        creator="Cheysson, Émile", note="书目信息来自既有示范卡，正文未入机。",
    ),
    "gilks-art-of-wood-engraving": dict(
        kind="text", title="The Art of Wood Engraving: A Practical Handbook",
        creator="Gilks, Thomas", note="1866 年伦敦版；书目来自既有示范卡，正文未入机。",
    ),
}


def registry_text(existing):
    add = []
    for sid, m in NEW_SOURCES.items():
        if sid in existing:
            continue
        add.append(f"""  {sid}:
    kind: {m['kind']}
    title: {m['title']}
    creator: {m['creator']}
    year: unknown
    language: en
    path: null
    work_id: {sid}
    independence_group: {'web_wikipedia' if m['kind'] == 'web' else 'book_' + sid}
    status: bibliographic_only
    note: {m['note']}
""")
    return "\n".join(add)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    if not (a.dry_run or a.apply):
        sys.exit("要么 --dry-run，要么 --apply")

    reg = yaml.safe_load(REG.read_text(encoding="utf-8"))
    existing = set(reg.get("sources") or {})
    total = 0
    for p in sorted(UNITS.rglob("*.md")):
        txt = p.read_text(encoding="utf-8")
        m = re.search(r"^---\n(.*?)\n---\n", txt, re.S)
        if not m:
            continue
        body = m.group(1)
        lines = body.split("\n")
        cur_cit = None
        for i, line in enumerate(lines):
            st = line.strip()
            if st.startswith("- citation:") or st.startswith("citation:"):
                cur_cit = st.split("citation:", 1)[1].strip().strip("'\"")
            elif st == f"doc_id: {BOOK}" and cur_cit:
                if "马格林" in cur_cit or "世界设计史" in cur_cit:
                    continue
                target = None
                for prefix, doc_id in RULES:
                    if cur_cit.startswith(prefix) or prefix in cur_cit:
                        target = doc_id
                        break
                if not target:
                    print(f"  ! 无法归位：{p.stem} :: {cur_cit[:50]}")
                    continue
                lines[i] = line.replace(BOOK, target)
                total += 1
        body = "\n".join(lines)
        if body != m.group(1):
            print(f"  {p.stem}: doc_id 已归位")
            if a.apply:
                p.write_text("---\n" + body + "\n---\n" + txt[m.end():], encoding="utf-8")

    print(f"共改 {total} 条 doc_id")
    add = registry_text(existing)
    if add:
        print("registry 将新增：", ", ".join(k for k in NEW_SOURCES if k not in existing))
        if a.apply:
            REG.write_text(REG.read_text(encoding="utf-8").rstrip("\n") + "\n" + add, encoding="utf-8")
    if a.apply:
        print("已写入。下一步：validate.py（E020 应无新错）")


if __name__ == "__main__":
    main()
