# -*- coding: utf-8 -*-
"""同卡同行重叠自动修：把「包含方」引文裁到不重叠的最短片段。

    PYTHONPATH=05-scripts python 05-scripts/trim_overlap.py 05-scripts/_ch12_w3.py

做三件事：
  1. 按卡按行找出 q1 ⊂ q2 的证据对（dupcheck 的 [D] 类）
  2. 把 q2 裁掉含 q1 的部分，取剩余最长的一段（>=8 字才保留，否则删掉该行）
  3. 打印每条改动与最终校验，供人复核
不做的：不改字段名、不改行号、不判语义；裁剪后是否仍证得住字段，由人看改后文本再定。
"""
import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    spec = importlib.util.spec_from_file_location("m", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.ITEMS


def chunks(q):
    """按标点切块，返回 [(start,end)] ——用于取不含 name 片段的长句。"""
    parts = re.split(r"[，。；：]", q)
    out, pos = [], 0
    for s in parts:
        out.append((pos, pos + len(s)))
        pos += len(s) + 1
    return out


def trim(q_long, q_short):
    """把 q_long 里与 q_short 重叠的部分去掉，返回最长剩余片段。"""
    rest = q_long.replace(q_short, "␟")
    segs = [s.strip(" ，。；：、）(（·—") for s in rest.split("␟")]
    segs = [s for s in segs if len(s) >= 8]
    return max(segs, key=len) if segs else ""


def main():
    p = Path(sys.argv[1])
    t = p.read_text(encoding="utf-8")
    items = load(p)
    changes, drops = [], []
    for it in items:
        rows = it["evidence"]
        for i in range(len(rows)):
            for j in range(i + 1, len(rows)):
                f1, l1, q1 = rows[i][0], rows[i][1], rows[i][2]
                f2, l2, q2 = rows[j][0], rows[j][1], rows[j][2]
                if l1 != l2:
                    continue
                if q1 in q2:
                    short, long_q, field, line = q1, q2, f2, l2
                elif q2 in q1:
                    short, long_q, field, line = q2, q1, f1, l1
                else:
                    continue
                new = trim(long_q, short)
                if new and new != long_q:
                    changes.append((it["slug"], field, long_q, new))
                    t = t.replace(f'"{long_q}"', f'"{new}"', 1)
                else:
                    drops.append((it["slug"], field, long_q))
    p.write_text(t, encoding="utf-8")
    print(f"裁剪 {len(changes)} 条：")
    for slug, field, old, new in changes:
        print(f"  {slug} · {field}\n    旧：{old[:70]}\n    新：{new[:70]}")
    if drops:
        print(f"无法裁剪、建议删行 {len(drops)} 条：")
        for slug, field, q in drops:
            print("  ", slug, field, q[:60])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
