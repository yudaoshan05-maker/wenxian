#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""审阅覆盖检查（手册 6.5 / 十）。

    python 05-scripts/semantic_review.py

只查覆盖率与失效引用，不判支持。四个文件的分工：
  _review.yml              证据行级：evidence_id → claim_ids / stance / support_review
  _claim_reviews.jsonl     陈述句级：claim_id → outcome
  _support_bundles.yml     组合级：claim_id → 多证据合证
  _claim_history.jsonl     失效判读归档
"""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
EVID = ROOT / "03-knowledge" / "evidence"


def rows():
    out = {}
    for f in EVID.rglob("*.md"):
        if f.name.startswith("_"):
            continue
        for line in f.read_text(encoding="utf-8").split("\n"):
            if line.startswith("| evd-"):
                c = [x.strip() for x in line.strip("|").split("|")]
                if len(c) == 9:
                    out[c[0]] = {"ku": c[1], "field": c[2], "section": f.parent.name}
    return out


def main():
    ev = rows()
    rev = {}
    p = EVID / "_review.yml"
    if p.exists():
        d = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        d.pop("pending", None)
        rev = d
    unseen = [k for k in ev if k not in rev]
    orphan = [k for k in rev if k not in ev]
    confirmed = [k for k, v in rev.items() if (v or {}).get("reviewed")
                 and (v or {}).get("support_review") == "confirmed"]

    claims = []
    cp = EVID / "_claim_reviews.jsonl"
    if cp.exists():
        for line in cp.read_text(encoding="utf-8").split("\n"):
            if line.strip():
                try:
                    claims.append(json.loads(line))
                except Exception:
                    pass
    outs = {}
    for c in claims:
        outs[c.get("outcome")] = outs.get(c.get("outcome"), 0) + 1

    bundles = {}
    bp = EVID / "_support_bundles.yml"
    if bp.exists():
        bundles = yaml.safe_load(bp.read_text(encoding="utf-8")) or {}

    pct = (len(confirmed) / len(ev)) if ev else 0
    print(f"证据行 {len(ev)} 条；已判读 {len(rev)} 条（confirmed {len(confirmed)}，覆盖 {pct:.0%}）")
    print(f"陈述判读 {len(claims)} 条" + ("：" + str(outs) if outs else "（空）"))
    print(f"组合支持 {len(bundles)} 组")
    if unseen:
        print(f"\n未判读 {len(unseen)} 条（前 10）：" + "、".join(unseen[:10]))
    if orphan:
        print(f"判读引用不存在的证据 {len(orphan)} 条：" + "、".join(orphan[:10]))
    print("\n审阅完成 ≠ 支持成立：partial / unsupported / unverifiable 仍须修订或补证。")
    return 1 if orphan else 0


if __name__ == "__main__":
    sys.exit(main())
