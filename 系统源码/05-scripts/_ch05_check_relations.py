# -*- coding: utf-8 -*-
"""检查第 5 章重读 10 组镜像边的正反两行是否都在卡里。"""
import re
from pathlib import Path

U = Path("03-knowledge/units")
PAIRS = [
    ("persons/sei-shonagon.md", "publications/pillow-book.md"),
    ("persons/minamoto-yoritomo.md", "polities/kamakura-shogunate.md"),
    ("polities/five-dynasties-ten-kingdoms.md", "polities/song-dynasty.md"),
    ("places/kumbi-saleh.md", "polities/ghana-empire-trade.md"),
    ("works/fatimid-gold-dinar.md", "polities/fatimid-caliphate.md"),
    ("works/miniature-sutra-scrolls.md", "persons/shotoku-empress.md"),
    ("polities/ghana-empire-trade.md", "polities/takrur.md"),
    ("terms/gupta-script.md", "terms/brahmi-script.md"),
    ("works/ding-ware-lotus-dish.md", "concepts/song-porcelain-specialization.md"),
    ("works/cizhou-pillow.md", "concepts/song-porcelain-specialization.md"),
]


def rel_lines(p):
    t = p.read_text(encoding="utf-8")
    m = re.search(r"## 关系\n(.*?)(?=\n## |\Z)", t, re.S)
    return m.group(1) if m else ""


ok = 0
for a, b in PAIRS:
    pa, pb = U / a, U / b
    ta, tb = rel_lines(pa), rel_lines(pb)
    na, nb = Path(a).stem, Path(b).stem
    fa = f"](../{'../' if False else ''}"
    ha = any(f"{na}" in x or nb in x for x in ta.split("\n") if x.startswith("- "))
    hb = any(na in x for x in tb.split("\n") if x.startswith("- "))
    print(f"{'OK ' if ha and hb else 'BAD'} {na} <-> {nb}  正={ha} 反={hb}")
    ok += int(ha and hb)
print(f"{ok}/{len(PAIRS)} 组镜像齐全")
