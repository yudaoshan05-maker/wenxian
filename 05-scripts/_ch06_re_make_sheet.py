# -*- coding: utf-8 -*-
"""生成第 6 章重读字段—引文对照表；只排版，不判语义。"""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "04-processing/reports/ch06-re-review-sheet.txt"
lines, total_ev = [], 0
for i in range(1, 12):
    p = ROOT / f"05-scripts/_ch06_re_w{i}.py"
    s = importlib.util.spec_from_file_location(f"d{i}", p)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    for it in m.ITEMS:
        lines.append("")
        lines.append(f"########## {it['slug']} ({it['title']}) [{it['type']}] ##########")
        for f, v in it["fields"]:
            lines.append(f"  [字段 {f}] {v}")
        lines.append(f"  [limit] {it['limits']}")
        for n, (f, ln, q, _) in enumerate(it["evidence"], 1):
            total_ev += 1
            lines.append(f"  --- evd-{it['slug']}-{n:03d} [{f} @ {ln}] 引文: {q}")
OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"写出 {OUT.relative_to(ROOT)}：{len(lines)} 行 / {total_ev} 条证据")
