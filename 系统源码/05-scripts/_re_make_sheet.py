# -*- coding: utf-8 -*-
"""生成某章重读的「字段—引文对照表」；只排版，不判语义。

    python 05-scripts/_re_make_sheet.py --chapter ch10 --waves 7
"""
import argparse
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapter", required=True)
    ap.add_argument("--waves", type=int, required=True)
    a = ap.parse_args()
    out = ROOT / f"04-processing/reports/{a.chapter}-re-review-sheet.txt"
    lines, total_ev, cards = [], 0, 0
    for i in range(1, a.waves + 1):
        p = ROOT / f"05-scripts/_{a.chapter}_re_w{i}.py"
        s = importlib.util.spec_from_file_location(f"d{i}", p)
        m = importlib.util.module_from_spec(s)
        s.loader.exec_module(m)
        for it in m.ITEMS:
            cards += 1
            lines.append("")
            lines.append(f"########## {it['slug']} ({it['title']}) [{it['type']}] ##########")
            for f, v in it["fields"]:
                lines.append(f"  [字段 {f}] {v}")
            lines.append(f"  [limit] {it['limits']}")
            for n, row in enumerate(it["evidence"], 1):
                total_ev += 1
                lines.append(f"  --- evd-{it['slug']}-{n:03d} [{row[0]} @ {row[1]}] 引文: {row[2]}")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"写出 {out.relative_to(ROOT)}：{len(lines)} 行 / {cards} 卡 / {total_ev} 条证据")


if __name__ == "__main__":
    main()
