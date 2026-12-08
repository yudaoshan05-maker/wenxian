#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""结构索引（手册 3.1 / 九）。

    python 05-scripts/structure_build.py

扫 03-knowledge/structure/{topics,themes,dimensions,domains,axes}/ 里的节点文件，
汇总成 structure/_index.json。**不发现结构**——发现是 Agent 的语义任务。
"""
import json
import re
from datetime import datetime
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
STRUCT = ROOT / "03-knowledge" / "structure"
LAYERS = ("topics", "themes", "dimensions", "domains", "axes")


def load_nodes(layer):
    d = STRUCT / layer
    out = []
    if not d.exists():
        return out
    for f in sorted(d.glob("*.md")):
        if f.name.lower() == "readme.md":
            continue
        m = re.match(r"\A---\s*\n(.*?)\n---", f.read_text(encoding="utf-8"), re.S)
        fm = {}
        if m:
            try:
                fm = yaml.safe_load(m.group(1)) or {}
            except Exception:
                fm = {}
        out.append({"file": f"{layer}/{f.stem}.md",
                    "code": fm.get("code") or fm.get("slug") or f.stem,
                    "kind": fm.get("kind"),
                    "status": fm.get("status") or "active",
                    "members": len(fm.get("members") or []),
                    "title": fm.get("title") or fm.get("question") or fm.get("code") or f.stem})
    return out


def main():
    idx = {"generated": datetime.now().isoformat(timespec="seconds")}
    for layer in LAYERS:
        nodes = load_nodes(layer)
        idx[layer] = {"count": len(nodes), "nodes": nodes,
                      "status_breakdown": dict(
                          __import__("collections").Counter(n["status"] for n in nodes))}
    # 空层也要在索引里出现：否则「没有节点」与「没生成索引」看起来一样
    (STRUCT / "_index.json").write_text(json.dumps(idx, ensure_ascii=False, indent=2),
                                        encoding="utf-8")
    line = " · ".join(f"{k} {idx[k]['count']}" for k in LAYERS)
    print(f"结构索引：{line}")
    if idx["topics"]["count"] == 0:
        # 门槛看"本书主库"，不看全库：另一本书的卡不该帮本书凑数。
        units = ROOT / "03-knowledge" / "units"
        quar = ROOT / "04-processing" / "catalog" / "_quarantine.yml"
        q = set()
        if quar.exists():
            q = {c["slug"] for c in (yaml.safe_load(quar.read_text(encoding="utf-8")) or {}).get("cards", [])}
        book = 0
        for p in units.rglob("*.md"):
            if p.name.startswith("_") or p.stem in q:
                continue
            raw = p.read_text(encoding="utf-8")
            head = raw.split("---")[1] if raw.startswith("---") else ""
            if "margolin-world-design-history" in head:
                book += 1
        print(f"  topics 0：手册要求 ≥20 个新 KU 才触发发现。本书主库现 {book} 张，未达门槛。"
              "（见 01-rules/06-discovery.md）")
    if idx["axes"]["count"]:
        print(f"  axes {idx['axes']['count']}：分类轴，不是涌现的 Theme，不计入结构成立数。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
