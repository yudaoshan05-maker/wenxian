# -*- coding: utf-8 -*-
"""一次性修正：第 8 章 person 卡的 critique → contribution_scope。"""
import re
from pathlib import Path

root = Path(__file__).resolve().parent
for p in sorted(root.glob("_ch08_w*.py")):
    text = p.read_text(encoding="utf-8")
    parts = re.split(r"(?=^    card\()", text, flags=re.M)
    changed = 0
    for i, part in enumerate(parts):
        if re.match(r"\s*card\([^\n]*,\s*\"person\",", part):
            new, n = re.subn(r'\("critique",\s*"L', '("contribution_scope", "L', part)
            changed += n
            parts[i] = new
    if changed:
        p.write_text("".join(parts), encoding="utf-8", newline="\n")
        print(p.name, changed)
