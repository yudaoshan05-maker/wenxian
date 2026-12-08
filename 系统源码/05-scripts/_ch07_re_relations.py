# -*- coding: utf-8 -*-
"""第 7 章重读：按原文明确的创办/建都/出版/变体/实例化句补双向镜像关系。

只写原文能逐字支撑的边；每对正反各一条，避免 validate E010 缺镜像。
"""
import re
from pathlib import Path

U = Path("03-knowledge/units")
PLACEHOLDER = "- （本章无可立边的关系：证据不足者见下，未进边表。）"


def title_of(src_rel, target):
    p = (U / src_rel).parent / target
    t = p.read_text(encoding="utf-8")
    m = re.search(r'^title: "?(.+?)"?$', t, re.M)
    return m.group(1) if m else Path(target).stem


def add(rel, label, pid, target, note):
    p = U / rel
    if not p.exists():
        return None
    t = p.read_text(encoding="utf-8")
    line = f"- {label}（{pid}）：[{title_of(rel, target)}]({target})。{note}"
    if line in t:
        return False
    if "## 关系" not in t:
        return None
    if PLACEHOLDER in t:
        t = t.replace(PLACEHOLDER, line, 1)
    else:
        t = t.rstrip("\n") + "\n" + line + "\n"
    p.write_text(t, encoding="utf-8", newline="\n")
    return True


PAIRS = [
    ("persons/ashikaga-takauji.md", "开创", "founder_of", "polities/muromachi-bakufu.md",
     "L412「将军在1338年开启了新的幕府时代——室町（Muromachi）时代」；名讳见 L410 行末。",
     "由…开创", "founded_by",
     "L412「将军在1338年开启了新的幕府时代——室町时代」；正向镜像见足利尊氏卡。"),
    ("places/kumasi.md", "为都城", "capital_of", "polities/asante-kingdom.md",
     "L29「首都库马西（Kumasi）被分成若干城区」；所属王国见同句前文「17 世纪的阿桑特王国」。",
     "都城", "capital_at",
     "L29「首都库马西（Kumasi）」；正向镜像见库马西卡。"),
    ("places/cuzco.md", "为都城", "capital_of", "polities/inca-empire.md",
     "L45「12世纪，印加在现今隶属秘鲁的库斯科（Cuzco）建都」。",
     "都城", "capital_at",
     "L45「印加在现今隶属秘鲁的库斯科（Cuzco）建都」；正向镜像见库斯科卡。"),
    ("works/guanmao-chair-roundback.md", "为…变体", "variant_of", "works/guanmao-chair.md",
     "L398「还有一种类似的椅子，靠背换成了圆形的曲面」；所变之器见同段「官帽椅」。",
     "有变体", "has_variant",
     "L398「还有一种类似的椅子，靠背换成了圆形的曲面」；正向镜像见圆背式卡。"),
    ("works/inca-paccha-vessel.md", "实例化", "instantiates", "concepts/paccha-planting-cycle.md",
     "L53「Paccba是另一种印加的陶制品，它是种植祭祀仪式中不可或缺的灌洒装置」。",
     "由…体现", "exemplified_by",
     "L53 同一句所指的 Paccha 器物；正向镜像见 Paccha 卡。"),
    ("publications/tamil-new-testament.md", "由…出版", "published_by", "institutions/goa-printing-press.md",
     "L378 全段述果阿印厂印务，末句及「值得一提的是一位德国学者翻译的泰米尔语《新约全书》」。",
     "出版", "publisher_of",
     "L378「一位德国学者翻译的泰米尔语《新约全书》」；正向镜像见泰米尔语新约卡。"),
    ("persons/carlos-habre.md", "印刷", "creator_of", "publications/tarifa-general-medicinas.md",
     "L149「《药物的海关费率》（Tarifa General de Precios de Medicinas, 1723年）是他第一份见载的出版物」。",
     "印刷者", "created_by",
     "L149「是他第一份见载的出版物」；正向镜像见哈布雷卡。"),
    ("persons/antonio-izidoro-da-fonseca.md", "创办", "founder_of", "institutions/rio-press-first-documented.md",
     "L149「1747年，葡萄牙印刷商安东尼奥·伊西多尔·达·丰塞卡……在里约热内卢成立了一家印刷社」。",
     "由…创办", "founded_by",
     "L149「在里约热内卢成立了一家印刷社」；正向镜像见丰塞卡卡。"),
]


def main():
    ok = 0
    miss = []
    for src, lab, pid, dst, note, lab2, pid2, note2 in PAIRS:
        a = add(src, lab, pid, "../" + dst, note)
        b = add(dst, lab2, pid2, "../" + src, note2)
        if a is None or b is None:
            miss.append(Path(src).stem + " / " + Path(dst).stem)
        print(f"{'写' if a or b else '跳过'} {Path(src).stem} <-> {Path(dst).stem} 正={a} 反={b}")
        ok += int(bool(a)) + int(bool(b))
    print(f"新增边 {ok} 条（{len(PAIRS)} 组镜像）")
    if miss:
        print("缺文件：", miss)


if __name__ == "__main__":
    main()
