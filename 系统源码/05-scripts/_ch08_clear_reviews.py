# -*- coding: utf-8 -*-
"""一次性回退：删除本轮追加到 _review.yml 末尾的 ch08 判读条目。"""
from pathlib import Path

p = Path(__file__).resolve().parents[1] / "03-knowledge/evidence/_review.yml"
text = p.read_text(encoding="utf-8")
marker = "evd-industrial-revolution-001:"
i = text.find("\n" + marker)
if i < 0:
    raise SystemExit("未找到 ch08 判读起点，未改动")
p.write_text(text[:i + 1].rstrip() + "\n", encoding="utf-8")
print("已删除 ch08 判读条目，保留此前的判读")
