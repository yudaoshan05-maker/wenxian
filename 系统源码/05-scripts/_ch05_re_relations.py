# -*- coding: utf-8 -*-
"""第 5 章重读：按原文明确的著述/创办/建都/委托/承袭/派生句补双向镜像关系。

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
    t = p.read_text(encoding="utf-8")
    line = f"- {label}（{pid}）：[{title_of(rel, target)}]({target})。{note}"
    if line in t:
        return False
    if "## 关系" not in t:
        return False
    if PLACEHOLDER in t:
        t = t.replace(PLACEHOLDER, line, 1)
    else:
        t = t.rstrip("\n") + "\n" + line + "\n"
    p.write_text(t, encoding="utf-8", newline="\n")
    return True


PAIRS = [
    ("persons/sei-shonagon.md", "著述", "author_of", "publications/pillow-book.md",
     "L118「清少纳言（Sei Shonagon）的宫廷生活回忆录《枕草子》（The Pillow Book）」；该句同类并列《源氏物语》与本书，本边只取本书。",
     "著者", "authored_by",
     "L118「清少纳言（Sei Shonagon）的宫廷生活回忆录《枕草子》」；正向镜像见清少纳言卡。"),
    ("persons/minamoto-yoritomo.md", "创建", "founder_of", "polities/kamakura-shogunate.md",
     "L106「当源赖朝（Minamoto Yoritomo）在长期的部落战争中胜利后，在镰仓建立了一个军事政府」。",
     "创建者", "founded_by",
     "L106「在镰仓建立了一个军事政府」；正向镜像见源赖朝卡。"),
    ("polities/five-dynasties-ten-kingdoms.md", "先于", "predecessor_of", "polities/song-dynasty.md",
     "L35「在公元907年唐朝灭亡至960年宋朝建立的短暂时期内」；L41「北方五代和南方十国的快速崛起和沉沦」。",
     "继起", "successor_of",
     "L35「至960年宋朝建立」；正向镜像见五代十国卡。"),
    ("places/kumbi-saleh.md", "为都城", "capital_of", "polities/ghana-empire-trade.md",
     "L169「帝国的首都是昆比撒勒城（Kumbi Saleh）」。",
     "都城在", "capital_at",
     "L169「帝国的首都是昆比撒勒城（Kumbi Saleh）」；正向镜像见昆比撒勒城卡。"),
    ("works/fatimid-gold-dinar.md", "受委托于", "commissioned_by", "polities/fatimid-caliphate.md",
     "L167「法蒂玛家族开始铸造由当地金匠设计的金币」。",
     "委托铸", "commissioner_of",
     "L167「法蒂玛家族开始铸造由当地金匠设计的金币」；正向镜像见法蒂玛金币卡。"),
    ("works/miniature-sutra-scrolls.md", "受委托于", "commissioned_by", "persons/shotoku-empress.md",
     "L102「孝谦（Shotuku）天皇于764年命令将这种卷轴放于木塔之中」。",
     "命造", "commissioner_of",
     "L102「于764年命令将这种卷轴放于木塔之中」；正向镜像见微型经卷卡。"),
    ("polities/ghana-empire-trade.md", "被征服于", "conquered_by", "polities/takrur.md",
     "L171「伊斯兰贸易帝国台克鲁尔（Takrur）在1230年占领其首都，加纳帝国随即灭亡」。",
     "征服者", "conqueror_of",
     "L171「在1230年占领其首都」；正向镜像见加纳帝国卡。"),
    ("terms/gupta-script.md", "源自", "derived_from", "terms/brahmi-script.md",
     "L142「它发源于婆罗米文并且影响了其他的印度文字」。",
     "派生出", "source_of",
     "L142「它发源于婆罗米文」；正向镜像见笈多文卡。"),
    ("works/ding-ware-lotus-dish.md", "体现", "instantiates", "concepts/song-porcelain-specialization.md",
     "L53「在不同的地方都建造有大型陶瓷窑炉，每个窑炉都生产具有不同彩绘特征的陶瓷制品」；L53「定窑的代表是……牙白釉瓷盘」。",
     "例证于", "exemplified_by",
     "L53「定窑的代表是」；正向镜像见定窑瓷盘卡。"),
    ("works/cizhou-pillow.md", "体现", "instantiates", "concepts/song-porcelain-specialization.md",
     "L57「装饰着浓郁彩色图像的磁州瓷器被认为是普通陶瓷，它和青白瓷一样是由老百姓使用的」；L57「瓷枕在这段时期也比较常见」。",
     "例证于", "exemplified_by",
     "L57「瓷枕在这段时期也比较常见（图5.03）」；正向镜像见磁州窑瓷枕卡。"),
]


def main():
    ok = 0
    for src, lab, pid, dst, note, lab2, pid2, note2 in PAIRS:
        a = add(src, lab, pid, "../" + dst, note)
        b = add(dst, lab2, pid2, "../" + src, note2)
        print(f"{'写' if a or b else '跳过'} {Path(src).stem} <-> {Path(dst).stem} 正={a} 反={b}")
        ok += int(a) + int(b)
    print(f"新增边 {ok} 条（{len(PAIRS)} 组镜像）")


if __name__ == "__main__":
    main()
