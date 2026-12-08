# -*- coding: utf-8 -*-
"""按引文反查行号：唯一命中直接改用；多处命中取离原猜测最近的一行。

用法：PYTHONPATH=05-scripts python 05-scripts/_relocate.py 05-scripts/_ch13_w3.py
只改 evidence 三元组里的行号，不改引文与字段。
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
                if not hits:
                    bad.append((p.name, it["slug"], field, "0 命中", quote[:40]))
                    continue
                m = re.search(r"L(\d+)", str(span))
                guess = int(m.group(1)) if m else 0
                n = min(hits, key=lambda h: abs(h - guess))
                old = f'("{field}", "{span}", "{quote}")'
                new = f'("{field}", "L{n}", "{quote}")'
                if old in text and old != new:
                    text = text.replace(old, new, 1)
                    fixed += 1
        p.write_text(text, encoding="utf-8", newline="\n")
        print(f"{p.name}: 校正 {fixed} 处行号")
    if bad:
        print("\n零命中（引文非逐字，需人工处理）：")
        for b in bad:
            print("  ", b)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
