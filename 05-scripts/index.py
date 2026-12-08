#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""知识元索引（手册 3.1 / 14）。只出 units/_index.json。

    python 05-scripts/index.py            # 写盘
    python 05-scripts/index.py --check    # 只打印，不写

关系与图谱由 graph.py 生成，结构索引由 structure_build.py 生成——
一个脚本一件事，35 个文件的旧版把三件事混在一起，改一处要看三处。
"""
import argparse
import json
import re
from collections import Counter
from datetime import datetime
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
UNITS = ROOT / "03-knowledge" / "units"
QUAR = ROOT / "04-processing" / "catalog" / "_quarantine.yml"


def split(t):
    m = re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", t, re.S)
    return (yaml.safe_load(m.group(1)) or {}), (m.group(2) if m else "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    quar = set()
    if QUAR.exists():
        for c in (yaml.safe_load(QUAR.read_text(encoding="utf-8")) or {}).get("cards", []):
            quar.add(c["slug"])

    cards = []
    for f in sorted(UNITS.rglob("*.md")):
        if f.name.startswith("_"):
            continue
        fm, body = split(f.read_text(encoding="utf-8"))
        doc_ids = sorted({s.get("doc_id") for s in (fm.get("sources") or []) if s.get("doc_id")})
        cards.append({
            "slug": f.stem,
            "path": f"03-knowledge/units/{f.parent.name}/{f.stem}.md",
            "title": fm.get("title"),
            "name_en": fm.get("name_en"),
            "type": fm.get("type"),
            "sub_type": fm.get("sub_type"),
            "status": fm.get("status"),
            "evidence_status": fm.get("evidence_status"),
            "confidence": fm.get("confidence"),
            "quarantined": f.stem in quar,
            "doc_ids": doc_ids,
            "chars": len(re.sub(r"\s", "", body)),
        })

    main = [c for c in cards if not c["quarantined"]]
    q = [c for c in cards if c["quarantined"]]
    # 按作品分组。手册允许多来源共存，但"主库 16 张"若把另一本书的卡算进来，
    # 知识发现的 20 张门槛就会被虚增。这里分开报，不改任何卡的归属。
    BOOK = "margolin-world-design-history"
    by_work = Counter()
    for c in cards:
        by_work[BOOK if BOOK in c["doc_ids"] else "其他来源（非本书）"] += 1
    idx = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "total": len(cards),
        "main": len(main),
        "quarantined": len(q),
        "by_type": dict(Counter(c["type"] for c in cards)),
        "by_type_main": dict(Counter(c["type"] for c in main)),
        "by_evidence_status": dict(Counter(c["evidence_status"] or "未派生" for c in cards)),
        "by_status": dict(Counter(c["status"] or "未标" for c in cards)),
        "by_work": dict(by_work.most_common()),
        "quarantine_slugs": sorted(c["slug"] for c in q),
        "cards": cards,
    }
    print(f"卡片 {len(cards)}（主库 {len(main)} · 隔离 {len(q)}）"
          f" · 类型 {len(idx['by_type'])} 种 · 状态 {idx['by_evidence_status']}")
    print("按作品：" + " / ".join(f"{k} {v}" for k, v in idx["by_work"].items()))
    if a.check:
        return 0
    (UNITS / "_index.json").write_text(json.dumps(idx, ensure_ascii=False, indent=2),
                                       encoding="utf-8")
    print("已写 03-knowledge/units/_index.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
