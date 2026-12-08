# -*- coding: utf-8 -*-
"""第 3 章重读：补双向镜像关系（5 组）+ 修正同指合并行的引文重叠。

关系只取本章明写的创作/著述句；渲染器不写关系，故本脚本在落盘之后追加到
两张卡的「## 关系」段，再做路径归一。重复执行安全（已存在则不重复追加）。
"""
import os
import re
from pathlib import Path

U = Path("03-knowledge/units")

PAIRS = [
    ("works/doryphoros.md", "由…创作", "created_by", "persons/polykleitos.md",
     "L4「波留克列特斯（Polykleitos）所设计的比例匀称的执矛人（Spear Bearer）」。",
     "persons/polykleitos.md", "创作者", "creator_of", "works/doryphoros.md",
     "L4「波留克列特斯（Polykleitos）所设计的比例匀称的执矛人（Spear Bearer）」；正向镜像见执矛人卡。"),
    ("works/aeolipile.md", "由…创作", "created_by", "persons/hero-of-alexandria.md",
     "L48「他设想的其他装置还包括能够带动机械部件运转的风轮（风力驱动设备的雏形）及汽转球」。",
     "persons/hero-of-alexandria.md", "创作者", "creator_of", "works/aeolipile.md",
     "L48「及汽转球」；正向镜像见汽转球卡。"),
    ("works/wind-wheel.md", "由…创作", "created_by", "persons/hero-of-alexandria.md",
     "L48「他设想的其他装置还包括能够带动机械部件运转的风轮（风力驱动设备的雏形）」。",
     "persons/hero-of-alexandria.md", "创作者", "creator_of", "works/wind-wheel.md",
     "L48「能够带动机械部件运转的风轮」；正向镜像见风轮卡。"),
    ("works/screw-press.md", "由…创作", "created_by", "persons/hero-of-alexandria.md",
     "L48「希罗描述了螺旋压榨机如何把橄榄油从橄榄中压榨出来」。",
     "persons/hero-of-alexandria.md", "创作者", "creator_of", "works/screw-press.md",
     "L48「希罗描述了螺旋压榨机」；正向镜像见螺旋压榨机卡。"),
    ("publications/pneumatics.md", "由…著述", "authored_by", "persons/hero-of-alexandria.md",
     "L48「他的论著包括《气体力学》（Pneumatics）」。",
     "persons/hero-of-alexandria.md", "著者", "author_of", "publications/pneumatics.md",
     "L48「他的论著包括《气体力学》（Pneumatics）」；正向镜像见《气体力学》卡。"),
]

PLACEHOLDER = "- （本章无可立边的关系：证据不足者见下，未进边表。）"


def title_of(path):
    t = (U / path).read_text(encoding="utf-8")
    m = re.search(r'^title: "?(.+?)"?$', t, re.M)
    return m.group(1) if m else Path(path).stem


def add(path, label, pred, target, note):
    p = U / path
    t = p.read_text(encoding="utf-8")
    rel = os.path.relpath(U / target, p.parent).replace(os.sep, "/")
    line = f"- {label}（{pred}）：[{title_of(target)}]({rel})。{note}"
    if line in t:
        return False
    if PLACEHOLDER in t:
        t = t.replace(PLACEHOLDER, line, 1)
    elif "## 关系" in t:
        t = t.rstrip("\n") + "\n" + line + "\n"
    else:
        return False
    p.write_text(t, encoding="utf-8", newline="\n")
    return True


n = 0
for a, al, ai, at, an, b, bl, bi, bt, bn in PAIRS:
    n += add(a, al, ai, at, an)
    n += add(b, bl, bi, bt, bn)
print(f"关系补录 {len(PAIRS)} 组 / 新增 {n} 条边")

# 同指合并行：换成长度更短、与第 2 章既有卡不重复的片段
ep = Path("03-knowledge/evidence/terms/phoenician-alphabet.md")
s = ep.read_text(encoding="utf-8")
old = "| ch03 L64 | 大约在公元前1000年，早期希腊人采用了腓尼基字母并将它传播至周围的城邦 |"
new = "| ch03 L64 | 并将它传播至周围的城邦 |"
if old in s:
    ep.write_text(s.replace(old, new), encoding="utf-8", newline="\n")
    print("同指合并行引文已改为不重叠片段")
