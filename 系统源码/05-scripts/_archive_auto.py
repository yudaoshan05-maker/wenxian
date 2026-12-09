# -*- coding: utf-8 -*-
"""把 ch26—ch37 的自动抽取卡（含证据、台账）整体归档到 07-drafts/，主库只留人工精读层。

判据：卡片 sources.citation 中出现「第 N 章」，N ∈ 26..37。
同一 slug 在 units/evidence 下同名，按类型目录成对移动。
"""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UNITS = ROOT / "03-knowledge" / "units"
EVID = ROOT / "03-knowledge" / "evidence"
CAT = ROOT / "04-processing" / "catalog"
DRAFT = ROOT / "07-drafts" / "auto-extract-ch26-ch37"

CH_RE = re.compile(r"第\s*(\d+)\s*章")
SKIP = {"README.md", "claim-registry.yml", "_review.yml", "_support_bundles.yml"}


def chapter_of(p: Path) -> int | None:
    head = p.read_text(encoding="utf-8")[:1600]
    m = CH_RE.search(head)
    return int(m.group(1)) if m else None


def main() -> None:
    DRAFT.mkdir(parents=True, exist_ok=True)
    moved: list[dict] = []

    for p in sorted(UNITS.rglob("*.md")):
        ch = chapter_of(p)
        if ch is None or not (26 <= ch <= 37):
            continue
        rel = p.relative_to(UNITS)
        dst = DRAFT / "units" / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(p), str(dst))
        # 配套证据
        ev = EVID / rel
        ev_dst = None
        if ev.exists():
            ev_dst = DRAFT / "evidence" / rel
            ev_dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(ev), str(ev_dst))
        moved.append({"slug": p.stem, "type": p.parent.name, "chapter": ch,
                      "unit": str(dst.relative_to(ROOT)),
                      "evidence": str(ev_dst.relative_to(ROOT)) if ev_dst else None})

    # 台账归档
    catalogs = []
    for d in sorted(CAT.glob("*")):
        if not d.is_dir():
            continue
        m = re.search(r"-ch(\d{2})-", d.name)
        if m and 26 <= int(m.group(1)) <= 37:
            dst = DRAFT / "catalog" / d.name
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(d), str(dst))
            catalogs.append(d.name)

    manifest = {
        "purpose": "ch26—ch37 自动抽取（一句一卡）废稿存档，未达人工精读标准，不计入主库",
        "cards": len(moved),
        "catalogs": catalogs,
        "items": moved,
    }
    (DRAFT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    print("archived cards:", len(moved))
    print("archived catalogs:", len(catalogs))
    still = [p for p in UNITS.rglob("*.md") if (c := chapter_of(p)) and 26 <= c <= 37]
    print("residual ch26-37 cards:", len(still))


if __name__ == "__main__":
    main()
