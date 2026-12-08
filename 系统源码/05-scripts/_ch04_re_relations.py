# -*- coding: utf-8 -*-
"""第 4 章重读：按原文明确的创作/著述/创办句补双向镜像关系。

只写原文能逐字支撑的边；每对正反各一条，避免 validate E010 缺镜像。
"""
import re
from pathlib import Path

U = Path("03-knowledge/units")
PLACEHOLDER = "- （本章无可立边的关系：证据不足者见下，未进边表。）"


def title_of(rel):
    t = (U / rel).read_text(encoding="utf-8")
    m = re.search(r'^title: "?(.+?)"?$', t, re.M)
    return m.group(1) if m else Path(rel).stem


def add(rel, label, pid, target, note):
    p = U / rel
    t = p.read_text(encoding="utf-8")
    line = f"- {label}（{pid}）：[{title_of(target)}]({target})。{note}"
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
    # (源卡, 正标签, 正谓词, 目标卡, 正向说明, 反向标签, 反谓词, 反向说明)
    ("persons/lewis-mumford.md", "著述", "author_of", "publications/technology-and-civilization.md",
     "L21「他在《技术与文明》一书中提到13世纪晚期就有了机械钟表的记录」。", "著者", "authored_by",
     "L21「他在《技术与文明》一书中提到」；正向镜像见芒福德卡。"),
    ("persons/roger-bacon.md", "著述", "author_of", "publications/epistola-de-secretis.md",
     "L82「1250年培根发表了他的论著《论艺术和自然界的秘密以及论魔法荒诞的信》」。", "著者", "authored_by",
     "L82「1250年培根发表了他的论著」；正向镜像见培根卡。"),
    ("persons/villard-de-honnecourt.md", "著述", "author_of", "publications/villard-sketchbook.md",
     "L98「一个例子是13世纪艺术家维拉尔·德·奥内库尔（Villard de Honnecourt）的绘画集」。", "著者", "authored_by",
     "L98「13世纪艺术家维拉尔·德·奥内库尔（Villard de Honnecourt）的绘画集」；正向镜像见维拉尔卡。"),
    ("families/limbourg-brothers.md", "创作", "creator_of", "publications/tres-riches-heures.md",
     "L123「1412 至 1416 年间他们创作了《贝里公爵的豪华时祷书》」。", "由…创作", "created_by",
     "L123「1412 至 1416 年间他们创作了」；正向镜像见林堡兄弟卡。"),
    ("persons/shazi.md", "创作", "creator_of", "works/islamic-metal-pen-box.md",
     "L166「艺术家沙兹（Shazi，生卒年不详）也在盒子上签名并注有日期」。", "由…创作", "created_by",
     "L166「也在盒子上签名并注有日期」；正向镜像见沙兹卡。"),
    ("families/banu-musa.md", "著述", "author_of", "publications/book-of-ingenious-devices.md",
     "L182「850年，巴格达哈里发委任他们编著了包含大量插图的《精巧装置之书》」。", "著者", "authored_by",
     "L182「850年，巴格达哈里发委任他们编著」；正向镜像见巴努·穆萨兄弟卡。"),
    ("persons/al-jazari.md", "著述", "author_of", "publications/book-of-knowledge-mechanical-devices.md",
     "L198「相较同类型的另一本较晚出的书《精巧机械装置知识》…作者艾尔·加扎利」。", "著者", "authored_by",
     "L198「作者艾尔·加扎利（al-Jazari, 1136—1206年）」；正向镜像见加扎利卡。"),
    ("persons/al-jazari.md", "创作", "creator_of", "works/castle-clock.md",
     "L202「水钟是最实用的装置之一，尤其是城堡时钟」并见 L198 作者署名。", "由…创作", "created_by",
     "L202「水钟是最实用的装置之一，尤其是城堡时钟」；正向镜像见加扎利卡。"),
    ("families/banu-musa.md", "创作", "creator_of", "works/automatic-fountain.md",
     "L186「兄弟几人还预想了首个风力驱动的喷泉」。", "由…创作", "created_by",
     "L186「兄弟几人还预想了首个风力驱动的喷泉」；正向镜像见巴努·穆萨兄弟卡。"),
    ("families/banu-musa.md", "创作", "creator_of", "works/hydraulic-organ.md",
     "L188「巴努·穆萨兄弟还构思了一些乐器：一种是水力驱动的风琴」。", "由…创作", "created_by",
     "L188「巴努·穆萨兄弟还构思了一些乐器」；正向镜像见巴努·穆萨兄弟卡。"),
    ("families/banu-musa.md", "创作", "creator_of", "works/automatic-flute.md",
     "L188「另一种是通过蒸汽产生声音的自动长笛」。", "由…创作", "created_by",
     "L188「一些乐器」；正向镜像见巴努·穆萨兄弟卡。"),
    ("persons/henri-pirenne.md", "著述", "author_of", "publications/pirenne-medieval-cities.md",
     "L208「《中世纪城市》（Medieval Cities）」。", "著者", "authored_by",
     "L208「两本书《中世纪城市》（Medieval Cities）」；正向镜像见皮雷纳卡。"),
    ("persons/lynn-white.md", "著述", "author_of", "publications/white-medieval-technology.md",
     "L208「《中世纪科技和社会变革》（Medieval Technology and Social Change）是一篇标准文本」。", "著者", "authored_by",
     "L208「小林恩·怀特（Lynn White Jr.）的《中世纪科技和社会变革》」；正向镜像见怀特卡。"),
    ("persons/jean-gimpel.md", "著述", "author_of", "publications/gimpel-medieval-machine.md",
     "L208「以获取欧洲这一时期的环境状况，并从其《大教堂建设者》」。", "著者", "authored_by",
     "L208「珍·吉姆佩尔（Jean Gimpel）的《中世纪机器：中世纪工业革命》」；正向镜像见佩尔卡。"),
    ("persons/adam-lucas.md", "著述", "author_of", "publications/lucas-industrial-milling.md",
     "L208「亚当·罗伯特·卢卡斯（Adam Robert Lucas）在他的文章《古代和中世纪世界的工业轧机》。", "著者", "authored_by",
     "L208「在他的文章《古代和中世纪世界的工业轧机》」；正向镜像见卢卡斯卡。"),
    ("persons/william-morris.md", "创办", "founded_by", "institutions/kelmscott-press.md",
     "L123「他主管的凯姆斯科特（Kelmscott）出版社」。", "由…创办", "founded_by",
     "L123「他主管的凯姆斯科特（Kelmscott）出版社」；正向镜像见莫里斯卡。"),
]

n = 0
for src, l1, p1, tgt, n1, l2, p2, n2 in PAIRS:
    if add(src, l1, p1, tgt, n1):
        n += 1
    if add(tgt, l2, p2, src, n2):
        n += 1
print(f"写入关系 {n} 条（{len(PAIRS)} 组双向镜像）")
