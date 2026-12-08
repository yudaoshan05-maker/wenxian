# -*- coding: utf-8 -*-
"""第 9 章关系补录：只在原文有明确创作/著述/设计句时立边，写双向镜像。

按 card(...) 块精确定位 slug，避免误插到同文件其他卡。脚本只排版。
"""
import glob
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

INVERSE = {
    "designed_by": "designer_of", "designer_of": "designed_by",
    "authored_by": "author_of", "author_of": "authored_by",
}

REL = {
    "crystal-palace": [
        ("designed_by", "persons/joseph-paxton", "L71「由曾经设计过温室的造园师约瑟夫·帕克斯顿…设计」。"),
    ],
    "contrasts-pugin": [
        ("authored_by", "persons/a-w-n-pugin", "L53「1836年，普金出版了一本蚀刻版画合集《对照》」。"),
    ],
    "true-principles-pointed-architecture": [
        ("authored_by", "persons/a-w-n-pugin", "L53「在普金1841年出版的《尖顶或基督教建筑的真正原理》中」。"),
    ],
    "houses-of-parliament": [
        ("designed_by", "persons/a-w-n-pugin", "L57「查尔斯·巴里爵士与普金合作设计了哥特复兴风格的议会大厦」。"),
    ],
    "grammar-of-ornament-book": [
        ("authored_by", "persons/owen-jones", "L99「欧文·琼斯…他在1856年《装饰法则》中的论述」。"),
    ],
    "alhambra-plans-book": [
        ("authored_by", "persons/owen-jones", "L99「他参与合著过一本重要书籍《阿尔汉布拉宫的平面、立面、截面与细节》」。"),
    ],
    "wissenschaft-industrie-kunst": [
        ("authored_by", "persons/gottfried-semper", "L91「1852年，森佩尔用德语出版了一本小书《科学、工业与艺术》」。"),
    ],
    "art-of-decoration": [
        ("authored_by", "persons/christopher-dresser", "L117「在1862年他出版的第一本装饰理论书籍《装饰艺术》中」。"),
    ],
    "modern-ornamentation": [
        ("authored_by", "persons/christopher-dresser", "L125「直到1886年，他才将此写于《现代装饰品》中」。"),
    ],
    "industrial-art-of-nineteenth-century": [
        ("authored_by", "persons/matthew-digby-wyatt", "L179「马修·迪格比·怀亚特的《十九世纪工业艺术》」。"),
    ],
    "rover-safety-bicycle": [
        ("designed_by", "persons/john-kemp-starley", "L131「由约翰·肯普·斯塔里…设计的『漫游者』…在 1885 年推出『安全漫游者』」。"),
    ],
    "cole-tea-service": [
        ("designed_by", "persons/henry-cole", "L35「科尔唯一的作品是他在1846年为参加艺术协会举办的竞赛而设计的日用茶具」。"),
    ],
}

MIRROR = {}
for src, rels in REL.items():
    for pred, target, note in rels:
        tslug = target.split("/")[-1]
        MIRROR.setdefault(tslug, []).append(
            (INVERSE[pred], src, note.replace("「", "〔镜像〕「")))
ALL = dict(REL)
for k, v in MIRROR.items():
    ALL.setdefault(k, []).extend(v)

FILES = [Path(p) for p in glob.glob(str(ROOT / "05-scripts/_ch09_w*.py"))
         if "review" not in p and "sheet" not in p and "relations" not in p]


def find_card(slug):
    """返回 (path, start, end) 精确覆盖 card(..., "<slug>", ...) 块。"""
    for p in FILES:
        s = p.read_text(encoding="utf-8")
        for m in re.finditer(r'\n    card\(', s):
            start = m.start() + 1
            nxt = s.find("\n    card(", start + 1)
            end = nxt if nxt > 0 else len(s)
            block = s[start:end]
            if re.search(r'card\(\s*"[^"]*",\s*"' + re.escape(slug) + r'"', block):
                return p, start, end
    return None


def main():
    # 先清除所有先前误插的 rel
    for p in FILES:
        s = p.read_text(encoding="utf-8")
        s2 = re.sub(r'\n\s*rel=\[[^\]]*\],', '', s)
        if s2 != s:
            p.write_text(s2, encoding="utf-8", newline="\n")
    n = 0
    for slug, rels in ALL.items():
        hit = find_card(slug)
        if not hit:
            print("找不到卡", slug)
            continue
        p, start, end = hit
        s = p.read_text(encoding="utf-8")
        block = s[start:end]
        m = re.search(r'(\n\s*section="[^"]*",)', block)
        if not m:
            print("无 section", slug)
            continue
        addition = "\n         rel=[" + ",".join(
            f'({pr!r}, {tg!r}, {nt!r})' for pr, tg, nt in rels) + "],"
        pos = start + m.end()
        s = s[:pos] + addition + s[pos:]
        p.write_text(s, encoding="utf-8", newline="\n")
        n += len(rels)
        print(slug, "->", len(rels), "边")
    print("共写入", n, "条边（含镜像）")


if __name__ == "__main__":
    main()
