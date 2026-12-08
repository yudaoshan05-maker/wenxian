#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""逐字核对精读数据文件的引文是否在对应原文行出现（1.3.11 新增）。

    python 05-scripts/verify_quotes.py 05-scripts/_ch04_w1.py

只做一件事：把每个 ITEM 的每条 evidence 引文，按 source_span 里的行号，
在 original.md 的该行原文里做子串匹配。匹配不上就退出码 1 并打印。
脚本不改任何文件——引文错配必须人回原文修数据文件。
"""
import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CH_DIR = ROOT / "02-sources" / "margolin-world-design-history"
CHAPTER = {"_ch03": "ch03", "_ch04": "ch04", "_ch05": "ch05", "_ch06": "ch06",
           "_ch07": "ch07", "_ch08": "ch08", "_ch09": "ch09", "_ch10": "ch10",
           "_ch11": "ch11", "_ch12": "ch12", "_ch13": "ch13", "_ch14": "ch14",
           "_ch15": "ch15", "_ch16": "ch16", "_ch17": "ch17", "_ch18": "ch18",
           "_ch19": "ch19", "_ch20": "ch20", "_ch21": "ch21", "_ch22": "ch22",
           "_ch23": "ch23", "_ch24": "ch24", "_ch25": "ch25", "_ch26": "ch26",
           "_ch27": "ch27", "_ch28": "ch28", "_ch29": "ch29", "_ch30": "ch30",
           "_ch31": "ch31", "_ch32": "ch32", "_ch33": "ch33", "_ch34": "ch34",
           "_ch35": "ch35", "_ch36": "ch36", "_ch37": "ch37"}


def load(path):
    spec = importlib.util.spec_from_file_location("d", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.ITEMS


def main():
    data = Path(sys.argv[1])
    prefix = next((c for p, c in CHAPTER.items() if data.stem.startswith(p)), None)
    if not prefix:
        raise SystemExit(f"无法从文件名判断章节：{data.name}")
    orig = (CH_DIR / prefix / "original.md").read_text(encoding="utf-8").split("\n")
    items = load(data)
    bad = 0
    total = 0
    for it in items:
        for i, row in enumerate(it.get("evidence") or [], 1):
            field, span, quote = row[0], row[1], row[2]
            m = re.search(r"L(\d+)", str(span))
            if not m:
                print(f"✗ {it['slug']} #{i} 无行号：{span}")
                bad += 1
                continue
            n = int(m.group(1))
            if n < 1 or n > len(orig):
                print(f"✗ {it['slug']} #{i} 行号越界：{span}")
                bad += 1
                continue
            total += 1
            line = orig[n - 1]
            if quote not in line:
                print(f"✗ {it['slug']} #{i} [{span}] 不匹配")
                print(f"    引文：{quote}")
                print(f"    原文：{line[:200]}")
                bad += 1
    print(f"\n{data.name}：{total} 条引文逐字比对，{total - bad} 匹配 / {bad} 不匹配")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
