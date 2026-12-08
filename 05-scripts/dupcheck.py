# -*- coding: utf-8 -*-
"""跨卡引文查重（通用版，1.3.18）：新批内部 + 与本章既有证据表比对。

    PYTHONPATH=05-scripts python 05-scripts/dupcheck.py --chapter ch11 05-scripts/_ch11_re_w2.py
"""
import argparse
import glob
import importlib.util
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    spec = importlib.util.spec_from_file_location("d", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.ITEMS


def old_quotes(spans_prefix):
    out = []
    for p in glob.glob(str(ROOT / "03-knowledge/evidence/**/*.md"), recursive=True):
        t = Path(p).read_text(encoding="utf-8")
        if spans_prefix not in t:
            continue
        for line in t.split("\n"):
            if spans_prefix in line and line.startswith("| evd-"):
                cells = [c.strip() for c in line.strip("|").split("|")]
                if len(cells) >= 6:
                    out.append(cells[5])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapter", required=True)
    ap.add_argument("files", nargs="+")
    a = ap.parse_args()
    prefix = f"{a.chapter} L"
    old = old_quotes(prefix)
    new = []
    for p in a.files:
        for it in load(p):
            for row in it["evidence"]:
                new.append((it["slug"], row[1], row[2]))
    print(f"新批引文 {len(new)} 条 / 既有本章引文 {len(old)} 条")
    exact_old = [(s, q) for s, ln, q in new if q in old]
    print(f"[A] 与既有证据完全相同：{len(exact_old)}")
    for s, q in exact_old:
        print("   ", s, q[:60])
    sub_old = [(s, q) for s, ln, q in new
               if q not in old and len(q) > 6 and any(q in o for o in old)]
    print(f"[B] 被既有证据包含（子串）：{len(sub_old)}")
    for s, q in sub_old:
        print("   ", s, q[:60])
    c = Counter(q for _, _, q in new)
    print(f"[C] 新批内部完全相同：{sum(1 for k, v in c.items() if v > 1)}")
    for k, v in c.items():
        if v > 1:
            print("   ", v, k[:60])
    bad = 0
    for slug in sorted({s for s, _, _ in new}):
        rows = [(ln, q) for s, ln, q in new if s == slug]
        for i in range(len(rows)):
            for j in range(i + 1, len(rows)):
                l1, q1 = rows[i]
                l2, q2 = rows[j]
                if l1 == l2 and (q1 in q2 or q2 in q1):
                    print("   [同行重叠]", slug, l1, q1[:25], "||", q2[:25])
                    bad += 1
    print(f"[D] 同卡同行重叠：{bad}")
    ok = not (exact_old or sub_old or bad or any(v > 1 for v in c.values()))
    print("结论：", "通过" if ok else "需处理")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
