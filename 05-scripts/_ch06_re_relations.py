# -*- coding: utf-8 -*-
"""第 6 章重读：按原文明确的制造/著述/创办/委托/任职句补双向镜像关系。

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
    ("persons/andrea-del-verrocchio.md", "制作", "creator_of", "works/colleoni-monument.md",
     "L57「威尼斯政府委托的巴托罗梅奥·克里昂（Bartolomeo Colleoni）雕塑」；委托方见同句前半。",
     "制作者", "created_by",
     "L57「威尼斯政府委托的巴托罗梅奥·克里昂（Bartolomeo Colleoni）雕塑」；正向镜像见韦罗基奥卡。"),
    ("persons/andrea-del-verrocchio.md", "制作", "creator_of", "works/forteguerri-relief.md",
     "L57「皮斯托亚（Pistoia）大教堂用以纪念……尼科洛·佛特格里红衣主教……的浮雕」。",
     "制作者", "created_by",
     "L57「皮斯托亚（Pistoia）大教堂用以纪念……尼科洛·佛特格里的浮雕」；正向镜像见韦罗基奥卡。"),
    ("institutions/medici-family.md", "委托造", "commissioner_of", "works/verrocchio-candlestick.md",
     "L53「梅蒂奇家族是佛罗伦萨的主要艺术赞助人，他们还有一件更为重要的委托任务，即1468年为领主宫的一个小教堂制造铜质灯台」。",
     "受委托于", "commissioned_by",
     "L53「梅蒂奇家族是佛罗伦萨的主要艺术赞助人……1468年……制造铜质灯台」；正向镜像见梅蒂奇家族卡。"),
    ("persons/johann-fust.md", "出版", "publisher_of", "publications/gutenberg-bible.md",
     "L188「之后，福斯特与皮特达成共同印刷《圣经》的协议，并使其于1455年问世」。",
     "出版者", "published_by",
     "L188「福斯特与皮特达成共同印刷《圣经》的协议」；正向镜像见福斯特卡。"),
    ("persons/peter-schoffer.md", "参与制作", "creator_of", "publications/gutenberg-bible.md",
     "L190「舍弗也设计了大号字体《圣经》中相当多的内容（彩图14）」。",
     "由…参与制作", "created_by",
     "L190「舍弗也设计了大号字体《圣经》中相当多的内容」；正向镜像见舍弗卡。"),
    ("persons/lucas-cranach.md", "创作", "creator_of", "works/luther-portrait-prints.md",
     "L208「克拉纳赫创作的包含路德肖像的印刷品被作为其信仰的物证」。",
     "创作者", "created_by",
     "L208「克拉纳赫创作的包含路德肖像的印刷品」；正向镜像见克拉纳赫卡。"),
    ("persons/hans-holbein.md", "创作", "creator_of", "works/dance-of-death.md",
     "L308「霍尔拜因……其《死亡之舞》（Dance of Death）系列」。",
     "创作者", "created_by",
     "L308「特别是其《死亡之舞》（Dance of Death）系列」；正向镜像见霍尔拜因卡。"),
    ("institutions/cranach-workshop.md", "创始", "founder_of", "persons/lucas-cranach.md",
     "L210「克拉纳赫在维滕堡成立了一家工坊，两个儿子和十多个助手一起帮助他完成各式各样的委托任务」。",
     "创建者", "founded_by",
     "L210「克拉纳赫在维滕堡成立了一家工坊」；正向镜像见工坊卡。"),
    ("persons/johann-froben.md", "雇用", "employer_of", "persons/hans-holbein.md",
     "L306「约翰·弗罗本……是一位……印刷匠和出版人，他雇用了霍尔拜因」。",
     "受雇于", "employed_by",
     "L306「他雇用了霍尔拜因」；正向镜像见弗罗本卡。"),
    ("persons/aldus-manutius.md", "创办", "founder_of", "institutions/aldine-press.md",
     "L362「他在1494年成立了阿尔丁（Aldine）出版社」。",
     "由…创办", "founded_by",
     "L362「他在1494年成立了阿尔丁（Aldine）出版社」；正向镜像见阿尔都斯卡。"),
    ("persons/aldus-manutius.md", "引入", "introducer_of", "terms/aldine-device.md",
     "L413「阿尔都斯著名的“海豚与锚缠绕”图形被印在了书籍的末页上，作为出版社的徽章符号」。",
     "由…引入", "introduced_by",
     "L413「阿尔都斯著名的“海豚与锚缠绕”图形」；正向镜像见阿尔都斯卡。"),
    ("persons/francesco-griffo.md", "引入", "introducer_of", "terms/italic-type-griffo.md",
     "L369「格里夫是斜体字字体设计与制作的第一人」。",
     "由…引入", "introduced_by",
     "L369「格里夫是斜体字字体设计与制作的第一人」；正向镜像见格里夫卡。"),
    ("persons/nicolas-jenson.md", "引入", "introducer_of", "terms/jenson-roman-type.md",
     "L318「用自己的凸模制作出了一种影响深远的罗马字模」。",
     "由…引入", "introduced_by",
     "L318「制作出了一种影响深远的罗马字模」；正向镜像见简森卡。"),
    ("persons/erhard-ratdolt.md", "制作", "creator_of", "works/ratdolt-title-page.md",
     "L417「据说他在1476年……《天文法》（Calendrium）的设计中第一次加入了标题页」。",
     "制作者", "created_by",
     "L417「在1476年……的设计中第一次加入了标题页」；正向镜像见拉特多特卡。"),
    ("persons/erhard-ratdolt.md", "制作", "creator_of", "works/first-type-specimen.md",
     "L417「他还创作了第一份已知的字体样表」。",
     "制作者", "created_by",
     "L417「他还创作了第一份已知的字体样表」；正向镜像见拉特多特卡。"),
    ("persons/william-caxton.md", "制作", "creator_of", "publications/caxton-recueil.md",
     "L558「印刷了第一本英文书籍……的英译本，并设计了标题」。",
     "制作者", "created_by",
     "L558「印刷了第一本英文书籍……并设计了标题」；正向镜像见卡克斯顿卡。"),
    ("persons/colard-mansion.md", "合作制作", "creator_of", "publications/caxton-recueil.md",
     "L571「为了这本书，他与一位书法家兼插画师克拉德·曼森……合作」。",
     "由…合作制作", "created_by",
     "L571「为了这本书，他与……克拉德·曼森合作」；正向镜像见曼森卡。"),
    ("persons/christophe-plantin.md", "创办", "founder_of", "institutions/plantin-officina.md",
     "L577「……克里斯托弗·普拉丁……于1555年开设了一家印刷社」。",
     "由…创办", "founded_by",
     "L577「于1555年开设了一家印刷社」；正向镜像见普拉丁卡。"),
    ("persons/christophe-plantin.md", "出版", "publisher_of", "publications/plantin-polyglot-bible.md",
     "L577「其印刷的《圣经》分为希伯来语、拉丁语和荷兰语版本」。",
     "出版者", "published_by",
     "L577「其印刷的《圣经》」；正向镜像见普拉丁卡。"),
    ("persons/robert-granjon.md", "受雇于", "employed_by", "institutions/plantin-officina.md",
     "L579「普拉丁……雇用了……以及罗伯特·格兰荣（Robert Grandjon, 1513—1590年）」。",
     "雇用", "employer_of",
     "L579「雇用了……罗伯特·格兰荣」；正向镜像见格兰荣卡。"),
    ("persons/ibrahim-muteferrika.md", "创办", "founder_of", "institutions/muteferrika-press.md",
     "L683「第一份印刷品于1729年由易卜拉欣·穆特菲卡……设立于伊斯坦布尔的出版社出版」。",
     "由…创办", "founded_by",
     "L683「由易卜拉欣·穆特菲卡……设立于伊斯坦布尔的出版社」；正向镜像见穆特菲卡卡。"),
    ("persons/ibrahim-muteferrika.md", "著述", "author_of", "publications/nizam-al-umam.md",
     "L687「还包括了穆特菲卡自己的一本书《国家的秩序》（Nizam al-Umam）」。",
     "著者", "authored_by",
     "L687「穆特菲卡自己的一本书《国家的秩序》」；正向镜像见穆特菲卡卡。"),
    ("persons/charles-le-brun.md", "主持", "leader_of", "institutions/gobelins-manufactory.md",
     "L128「查尔斯·勒·布朗（Charles Le Brun, 1619—1690年）在1663年任主事」。",
     "由…主持", "led_by",
     "L128「查尔斯·勒·布朗……在1663年任主事」；正向镜像见勒·布朗卡。"),
    ("persons/suleiman.md", "资助", "patron_of", "institutions/ehl-i-hiref.md",
     "L621「在他的资助下，“才艺人协会”的许多皇家艺人和工匠团体（Ehl-i-Hiref）在宫廷中繁盛起来」。",
     "受资助于", "patronized_by",
     "L621「在他的资助下……在宫廷中繁盛起来」；正向镜像见苏莱曼卡。"),
    ("persons/suleiman.md", "命撰", "commissioner_of", "publications/suleiman-name.md",
     "L681「苏莱曼指派了一名特别的宫廷传记作家，命其完成五卷奥斯曼王朝史书」。",
     "受命于", "commissioned_by",
     "L681「苏莱曼指派了一名特别的宫廷传记作家」；正向镜像见苏莱曼卡。"),
    ("persons/orban.md", "铸造", "creator_of", "works/great-turkish-bombard.md",
     "L653「铸造了这门大炮，他效忠于穆罕默德二世」；L651 记该炮即「大土耳其射石炮」。",
     "铸造者", "created_by",
     "L653「铸造了这门大炮」；正向镜像见奥班卡。"),
    ("persons/mehmed-ii.md", "创建", "founder_of", "institutions/tophane-foundry.md",
     "L653「穆罕默德建造了很多加农炮铸造厂，其中最著名的是伊斯坦布尔的托普哈内（Tophane）铸造厂」。",
     "由…创建", "founded_by",
     "L653「穆罕默德建造了很多加农炮铸造厂」；正向镜像见穆罕默德二世卡。"),
    ("persons/sah-kulu.md", "引入", "introducer_of", "terms/saz-style.md",
     "L625「这种风格由巴格达一位名叫沙阿·库鲁（Sah Kulu，生卒年不详）的画家创造」。",
     "由…引入", "introduced_by",
     "L625「这种风格由巴格达一位名叫沙阿·库鲁的画家创造」；正向镜像见沙阿·库鲁卡。"),
    ("persons/husam-rumi.md", "引入", "introducer_of", "terms/diwani.md",
     "L667「这是15世纪晚期到17世纪早期发展起来的一种草体字，由胡萨姆·卢米……发明」。",
     "由…引入", "introduced_by",
     "L667「由胡萨姆·卢米……发明」；正向镜像见胡萨姆·卢米卡。"),
    ("persons/nakkas-osman.md", "受雇于", "employed_by", "institutions/royal-atelier.md",
     "L679「在任首席微型画画师期间发展出了一种经典风格的绘画形式」。",
     "雇用", "employer_of",
     "L679「在任首席微型画画师期间」；正向镜像见那卡斯·奥斯曼卡。"),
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
