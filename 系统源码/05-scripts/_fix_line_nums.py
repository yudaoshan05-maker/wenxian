# -*- coding: utf-8 -*-
"""按引文反查真实行号，只改行号，不改引文与字段。

用法：PYTHONPATH=05-scripts python 05-scripts/_fix_line_nums.py 05-scripts/_ch03_re_w1.py [...]
规则：
  - 引文在原文中唯一命中 → 直接改用该行号；
  - 命中多处或零处 → 不改，打印出来人工处理。
"""
import re
import sys
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "02-sources" / "margolin-world-design-history"


def chapter_of(name):
    m = re.search(r"_ch(\d+)", name)
    return "ch%02d" % int(m.group(1))


def main(paths):
    bad = []
    for p in paths:
        p = Path(p)
        ch = chapter_of(p.stem)
        lines = (SRC / ch / "original.md").read_text(encoding="utf-8").split("\n")
        spec = importlib.util.spec_from_file_location("d", p)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        text = p.read_text(encoding="utf-8")
        fixed = 0
        for it in mod.ITEMS:
            for row in it["evidence"]:
                field, span, quote = row[0], row[1], row[2]
                hits = [i for i, l in enumerate(lines, 1) if quote in l]
                if len(hits) != 1:
                    bad.append((p.name, it["slug"], field, len(hits), quote[:40]))
                    continue
                n = hits[0]
                old = f'("{field}", "{span}", "{quote}")'
                new = f'("{field}", "L{n}", "{quote}")'
                if old in text:
                    text = text.replace(old, new, 1)
                    fixed += 1
        p.write_text(text, encoding="utf-8", newline="\n")
        print(f"{p.name}: 校正 {fixed} 处行号")
    if bad:
        print("\n需人工处理：")
        for b in bad:
            print("  ", b)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
