# -*- coding: utf-8 -*-
"""第 10 章：按原文明确的创办/设计/委托/著述/任职句补双向镜像关系。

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
    ("persons/frederick-denison-maurice.md", "创立", "founder_of", "institutions/working-mens-college.md",
     "L23「这个学院在那一年刚刚由……弗里德里克·丹尼森·莫里斯（F. D. Maurice, 1805—1872年）创立」。",
     "由…创立", "founded_by", "L23「由……莫里斯创立」；正向镜像见莫里斯卡。"),
    ("persons/john-ruskin.md", "著述", "author_of", "publications/seven-lamps-of-architecture.md",
     "L11「在他的《建筑的七盏灯》（The Seven Lamps of Architecture, 1849年）一书中」。",
     "由…著述", "authored_by", "L11「他的《建筑的七盏灯》」；正向镜像见拉斯金卡。"),
    ("persons/john-ruskin.md", "著述", "author_of", "publications/stones-of-venice.md",
     "L11「1853年，他出版了《威尼斯之石》（The Stones of Venice）」。",
     "由…著述", "authored_by", "L11「他出版了《威尼斯之石》」；正向镜像见拉斯金卡。"),
    ("persons/john-ruskin.md", "著述", "author_of", "publications/unto-this-last.md",
     "L27「这些文章以《给未来者言》（Unto This Last）为名出版」，撰者见同句前文拉斯金。",
     "由…著述", "authored_by", "L27 同句所指的拉斯金文章结集；正向镜像见拉斯金卡。"),
    ("persons/john-ruskin.md", "刊行", "publisher_of", "publications/fors-clavigera.md",
     "L114「他热切地追随着拉斯金的月刊《福斯·克拉维基亚》」。",
     "由…刊行", "published_by", "L114「拉斯金的月刊《福斯·克拉维基亚》」；正向镜像见拉斯金卡。"),
    ("persons/john-ruskin.md", "创立", "founder_of", "institutions/guild-of-st-george.md",
     "L116「拉斯金宣布了圣乔治公会（Guild of St. George）的成立」。",
     "由…创立", "founded_by", "L116「拉斯金宣布了……的成立」；正向镜像见拉斯金卡。"),
    ("persons/john-ruskin.md", "影响", "influenced", "persons/arthur-heygate-mackmurdo.md",
     "L114「拉斯金比莫里斯对马克穆多有着更大的影响」。",
     "受…影响", "influenced_by", "L114「拉斯金比莫里斯对马克穆多有着更大的影响」；正向镜像见拉斯金卡。"),
    ("persons/john-ruskin.md", "影响", "influenced", "persons/william-morris.md",
     "L41「两人都受拉斐尔前派画家以及卡莱尔（Carlyle）和拉斯金二人著作的影响」。",
     "受…影响", "influenced_by", "L41「受……拉斯金二人著作的影响」；正向镜像见拉斯金卡。"),
    ("persons/john-ruskin.md", "影响", "influenced", "persons/edward-burne-jones.md",
     "L41「两人都受拉斐尔前派画家以及卡莱尔（Carlyle）和拉斯金二人著作的影响」。",
     "受…影响", "influenced_by", "L41 同句「两人」之一为琼斯；正向镜像见拉斯金卡。"),
    ("persons/carlyle-mechanical-age.md", None, None, None, None, None, None, None),
    ("institutions/pre-raphaelite-brotherhood.md", "有成员", "has_member", "persons/dante-gabriel-rossetti.md",
     "L21「在这群人中，但丁·迦百利·罗塞蒂（Dante Gabriel Rosetti, 1828—1882年）」。",
     "成员属于", "member_of", "L21「在这群人中」；正向镜像见兄弟会卡。"),
    ("institutions/pre-raphaelite-brotherhood.md", "有成员", "has_member", "persons/ford-maddox-brown.md",
     "L21「福特·马多克斯·布朗（Ford Maddox Brown, 1821—1893年）」。",
     "成员属于", "member_of", "L21「在这群人中」；正向镜像见兄弟会卡。"),
    ("persons/philip-webb.md", "设计", "designer_of", "buildings/red-house.md",
     "L43「并于 1859 年在伦敦南部为莫里斯设计了第一处私人住所 “红屋”」。",
     "由…设计", "designed_by", "L43「为莫里斯设计了第一处私人住所」；正向镜像见韦伯卡。"),
    ("persons/william-morris.md", "委托", "commissioner_of", "buildings/red-house.md",
     "L45「红屋是为莫里斯和他的新婚妻子珍妮而准备的」。",
     "由…委托", "commissioned_by", "L45「红屋是为莫里斯和他的新婚妻子珍妮而准备的」；正向镜像见莫里斯卡。"),
    ("persons/william-morris.md", "创立", "founder_of", "institutions/morris-marshall-faulkner.md",
     "L45「这次经历促使两年后“莫里斯－马歇尔－福克纳公司”……的成立」。",
     "由…创立", "founded_by", "L45「促使两年后……公司的成立」；正向镜像见莫里斯卡。"),
    ("persons/william-morris.md", "创立", "founder_of", "institutions/morris-co.md",
     "L74「1875年，莫里斯成为商会的唯一所有人，于是商会被更名为“莫里斯公司”」。",
     "由…创立", "founded_by", "L74「莫里斯成为商会的唯一所有人」；正向镜像见莫里斯卡。"),
    ("persons/william-morris.md", "创作", "creator_of", "works/morris-trellis.md",
     "L76「他的第一件壁纸图案——格子（Trellis）」。",
     "由…创作", "created_by", "L76「他的第一件壁纸图案」；正向镜像见莫里斯卡。"),
    ("persons/william-morris.md", "创作", "creator_of", "works/morris-acanthus.md",
     "L76「莫里斯后期的设计，如“莨苕”（Acanthus,1875年）」。",
     "由…创作", "created_by", "L76「莫里斯后期的设计」；正向镜像见莫里斯卡。"),
    ("persons/william-morris.md", "创作", "creator_of", "works/morris-evenlode.md",
     "L82「他所设计出来的最丰富的图案之一是设计于1883年的埃文洛德（Evenlode）印花棉布」。",
     "由…创作", "created_by", "L82「他所设计出来的」；正向镜像见莫里斯卡。"),
    ("persons/william-morris.md", "设计", "designer_of", "works/holy-grail-tapestry.md",
     "L84「他设计过一套六件的挂毯」。",
     "由…设计", "designed_by", "L84「他设计过一套六件的挂毯」；正向镜像见莫里斯卡。"),
    ("persons/william-morris.md", "著述", "author_of", "publications/news-from-nowhere.md",
     "L108「在他出版于1893年的乌托邦小说《乌有乡消息》（News from Nowhere）中」。",
     "由…著述", "authored_by", "L108「他出版于1893年的乌托邦小说」；正向镜像见莫里斯卡。"),
    ("persons/philip-webb.md", "设计", "designer_of", "works/morris-chair.md",
     "L90「由菲利普·韦伯约1866年设计」。",
     "由…设计", "designed_by", "L90「由菲利普·韦伯约1866年设计」；正向镜像见韦伯卡。"),
    ("persons/william-morris.md", "创立", "founder_of", "institutions/kelmscott-press.md",
     "L260「使莫里斯决心成立自己的印刷企业凯尔姆斯哥特印刷厂」。",
     "由…创立", "founded_by", "L260「使莫里斯决心成立自己的印刷企业」；正向镜像见莫里斯卡。"),
    ("institutions/morris-marshall-faulkner.md", "有成员", "has_member", "persons/philip-webb.md",
     "L47「“莫里斯－马歇尔－福克纳公司”的其他成员……还包括爱德华·伯恩－琼斯和菲利普·韦伯」。",
     "成员属于", "member_of", "L47「其他成员……还包括……菲利普·韦伯」；正向镜像见商行卡。"),
    ("institutions/morris-marshall-faulkner.md", "有成员", "has_member", "persons/edward-burne-jones.md",
     "L47「还包括爱德华·伯恩－琼斯」。",
     "成员属于", "member_of", "L47「还包括爱德华·伯恩－琼斯」；正向镜像见商行卡。"),
    ("persons/william-de-morgan.md", "受雇于", "employed_by", "institutions/morris-marshall-faulkner.md",
     "L53「最初为商行从事彩绘玻璃工作的人中有一个叫作威廉·德·摩根」。",
     "雇有", "employer_of", "L53「最初为商行从事彩绘玻璃工作的人」；正向镜像见德·摩根卡。"),
    ("persons/may-morris.md", "受雇于", "employed_by", "institutions/morris-co.md",
     "L86「这项工作由莫里斯的女儿梅（May, 1862—1938年）负责」。",
     "雇有", "employer_of", "L86「这项工作由……梅负责」；正向镜像见梅·莫里斯卡。"),
    ("persons/john-henry-dearle.md", "受雇于", "employed_by", "institutions/morris-co.md",
     "L84「约翰·亨利·戴勒（John Henry Dearle, 1860—1932年）负责前景花卉和背景图案」。",
     "雇有", "employer_of", "L84 同段所述挂毯项目的分工；正向镜像见戴勒卡。"),
    ("persons/arthur-heygate-mackmurdo.md", "创立", "founder_of", "institutions/century-guild.md",
     "L114「马克穆多和希文·伊米奇……在 1882 年成立了“世纪行会”（Century Guild）」。",
     "由…创立", "founded_by", "L114「在1882年成立了“世纪行会”」；正向镜像见马克穆多卡。"),
    ("persons/selwyn-image.md", "成员属于", "member_of", "institutions/century-guild.md",
     "L114「马克穆多和希文·伊米奇……在 1882 年成立了“世纪行会”」。",
     "有成员", "has_member", "L114「马克穆多和希文·伊米奇……成立了“世纪行会”」；正向镜像见伊米奇卡。"),
    ("institutions/century-guild.md", "刊行", "publisher_of", "publications/hobby-horse.md",
     "L249「世纪行会于1884年开始发行文学与艺术季刊《木马》（Hobby Horse）」。",
     "由…刊行", "published_by", "L249「世纪行会于1884年开始发行」；正向镜像见行会卡。"),
    ("persons/e-w-godwin.md", "设计", "designer_of", "works/godwin-sideboard.md",
     "L142「戈德温1867年的自助餐桌最早是设计出来给他自己用的」。",
     "由…设计", "designed_by", "L142「戈德温1867年的自助餐桌」；正向镜像见戈德温卡。"),
    ("persons/william-watt.md", "制造", "manufacturer_of", "works/godwin-sideboard.md",
     "L142「后来由英国家具制造商威廉·瓦特（William Watt）投入批量化生产」。",
     "由…制造", "manufactured_by", "L142「由……威廉·瓦特……投入批量化生产」；正向镜像见瓦特卡。"),
    ("persons/e-w-godwin.md", "设计", "designer_of", "buildings/white-house.md",
     "L148「戈德温1878年给他设计了一处被称为“白屋”（White House）的住所」。",
     "由…设计", "designed_by", "L148「戈德温1878年给他设计了一处……住所」；正向镜像见戈德温卡。"),
    ("persons/james-mcneill-whistler.md", "设计", "designer_of", "buildings/peacock-room.md",
     "L150「惠斯勒将他对氛围的兴趣用于他为一位富有的利物浦商人弗里德里克·利兰……所设计的餐厅之中」。",
     "由…设计", "designed_by", "L150「他为……利兰……所设计的餐厅」；正向镜像见惠斯勒卡。"),
    ("persons/frederick-leyland.md", "委托", "commissioner_of", "buildings/peacock-room.md",
     "L150「他为一位富有的利物浦商人弗里德里克·利兰（Frederick Leyland）所设计的餐厅」。",
     "由…委托", "commissioned_by", "L150「为一位富有的利物浦商人……所设计的餐厅」；正向镜像见利兰卡。"),
    ("persons/kate-greenaway.md", "创作", "creator_of", "works/greenaway-birthday-book.md",
     "L164「《凯特·格林纳威的生日书》（Kate Greenaway Birthday Book）」前后所述为其所绘。",
     "由…创作", "created_by", "L164「从她组织人物形象的方式」；正向镜像见格林纳威卡。"),
    ("persons/edmund-evans.md", "刊行", "publisher_of", "works/fairy-ship.md",
     "L162「其中最好的例子是由彩色印刷商艾德蒙·伊文斯（Edmund Evans）生产」。",
     "由…刊行", "published_by", "L162「由彩色印刷商……伊文斯生产」；正向镜像见伊文斯卡。"),
    ("persons/oscar-wilde.md", "著述", "author_of", "publications/salome-wilde.md",
     "L170「奥斯卡·王尔德（Oscar Wilde）的剧作《莎乐美》（Salome）」。",
     "由…著述", "authored_by", "L170「王尔德的剧作《莎乐美》」；正向镜像见王尔德卡。"),
    ("persons/oscar-wilde.md", "著述", "author_of", "publications/ballad-of-reading-gaol.md",
     "L166「他写了一首很有影响力的诗《雷丁监狱之歌》（The Ballad of Reading Gaol）」。",
     "由…著述", "authored_by", "L166「他写了一首……诗」；正向镜像见王尔德卡。"),
    ("persons/charles-eastlake.md", None, None, None, None, None, None, None),
    ("persons/lewis-foreman-day.md", "著述", "author_of", "publications/day-pattern-manuals.md",
     "L154「这包括《图案解析》（The Anatomy of Pattern, 1887年）、……和《装饰中的自然》」。",
     "由…著述", "authored_by", "L154「这包括……」；正向镜像见戴依卡。"),
    ("persons/bruce-talbert.md", "著述", "author_of", "publications/talbert-gothic-forms.md",
     "L152「因为他1868年的一本书而得到提升，该书名为《应用于家具……的哥特形式》」。",
     "由…著述", "authored_by", "L152「他1868年的一本书」；正向镜像见塔伯特卡。"),
    ("persons/charles-robert-ashbee.md", "创立", "founder_of", "institutions/guild-and-school-of-handicraft.md",
     "L193「这些年轻人成为他1888年创办的“手工艺行会与学校”……的核心成员」。",
     "由…创立", "founded_by", "L193「他1888年创办的」；正向镜像见阿什比卡。"),
    ("persons/charles-robert-ashbee.md", "著述", "author_of", "publications/ashbee-craftsmanship-competitive-industry.md",
     "L222「出版了他的《竞争性行业中的工艺》（Craftsmanship in Competitive Industry）一书」。",
     "由…著述", "authored_by", "L222「出版了他的……一书」；正向镜像见阿什比卡。"),
    ("persons/charles-robert-ashbee.md", "著述", "author_of", "publications/ashbee-should-we-stop-teaching-art.md",
     "L224「在他写作《我们应该停止教艺术吗？》（Should We Stop Teaching Art?）时」。",
     "由…著述", "authored_by", "L224「他写作《我们应该停止教艺术吗？》」；正向镜像见阿什比卡。"),
    ("persons/ambrose-heal.md", "受雇于", "employed_by", "institutions/heal-and-sons.md",
     "L218「1896 年他进入了家族多年经营的“希尔及其后代”（Heal and Sons）家具商行」。",
     "雇有", "employer_of", "L218「他进入了……家具商行」；正向镜像见希尔卡。"),
    ("persons/ambrose-heal.md", "著述", "author_of", "publications/heal-workmanship-pamphlet.md",
     "L218「在一个标题为“工艺”（Workmanship）的小册子里，希尔揭示了……」。",
     "由…著述", "authored_by", "L218「在一个标题为“工艺”的小册子里」；正向镜像见希尔卡。"),
    ("persons/arthur-lasenby-liberty.md", "创立", "founder_of", "institutions/liberty-company.md",
     "L228「在他1875年开业的第一家店里，利伯提专注于销售亚洲进口商品」。",
     "由…创立", "founded_by", "L228「在他1875年开业的第一家店里」；正向镜像见利伯提卡。"),
    ("persons/arthur-silver.md", "创立", "founder_of", "institutions/silver-studio.md",
     "L236「由亚瑟·西沃（Arthur Silver, 1853—1896年）于1880年创办的西沃工作室」。",
     "由…创立", "founded_by", "L236「由……西沃于1880年创办」；正向镜像见西沃卡。"),
    ("institutions/liberty-company.md", "制造", "manufacturer_of", "works/cymric-tudric.md",
     "L240「他的“Cymric”和“Tudric”系列产品」为利伯提所出，上下文见 L238 起。",
     "由…制造", "manufactured_by", "L240「最初的金银Cymric系列产品是手工制造的」；正向镜像见利伯提公司卡。"),
    ("institutions/kelmscott-press.md", "创作", "creator_of", "works/chaucer-works-kelmscott.md",
     "L276「凯尔姆斯哥特印刷厂的至高无上荣耀是莫里斯版的《杰弗雷·乔叟作品集》」。",
     "由…创作", "created_by", "L276「凯尔姆斯哥特印刷厂的至高无上荣耀」；正向镜像见印刷厂卡。"),
    ("institutions/kelmscott-press.md", "创作", "creator_of", "works/story-of-glittering-plain.md",
     "L272「这是一部名为《闪亮平原的故事》……的神话小说」，印者为凯尔姆斯哥特，见同段。",
     "由…创作", "created_by", "L272 同段所述凯尔姆斯哥特印本；正向镜像见印刷厂卡。"),
    ("persons/hermann-muthesius.md", "著述", "author_of", "publications/das-englische-haus.md",
     "L333「其中的大部分收录在他1904至1905年间的庞大三卷本研究著作《英国的房子》中」。",
     "由…著述", "authored_by", "L333「他的……三卷本研究著作」；正向镜像见穆特修斯卡。"),
    ("persons/walter-crane.md", "领导", "leader_of", "institutions/arts-and-crafts-exhibition-society.md",
     "L183「该协会第一任主席是瓦尔特·克兰」。",
     "由…领导", "led_by", "L183「第一任主席是瓦尔特·克兰」；正向镜像见克兰卡。"),
    ("persons/walter-crane.md", "领导", "leader_of", "institutions/royal-college-of-art.md",
     "L321「五年后，他受邀担任新成立的伦敦皇家艺术学院院长」。",
     "由…领导", "led_by", "L321「他受邀担任……院长」；正向镜像见克兰卡。"),
    ("persons/william-richard-lethaby.md", "领导", "leader_of", "institutions/royal-college-of-art.md",
     "L323「此时，莱斯比领导着该学院，在克兰离开的同一年」。",
     "由…领导", "led_by", "L323「莱斯比领导着该学院」；正向镜像见莱斯比卡。"),
    ("persons/william-richard-lethaby.md", "领导", "leader_of", "institutions/central-school-of-arts-and-crafts.md",
     "L317「1896年，他被伦敦市议会选定为一个新学校——中央工艺美术学校的联合校长」。",
     "由…领导", "led_by", "L317「被……选定为……联合校长」；正向镜像见莱斯比卡。"),
    ("persons/edward-johnston.md", "受雇于", "employed_by", "institutions/central-school-of-arts-and-crafts.md",
     "L319「他后来负责莱斯比创办的字母班」。",
     "雇有", "employer_of", "L319「他后来负责……字母班」；正向镜像见约翰斯顿卡。"),
]


def main():
    ok, miss, skip = 0, [], 0
    for src, lab, pid, dst, note, lab2, pid2, note2 in PAIRS:
        if dst is None:
            skip += 1
            continue
        a = add(src, lab, pid, "../" + dst, note)
        b = add(dst, lab2, pid2, "../" + src, note2)
        if a is None or b is None:
            miss.append(Path(src).stem + " / " + Path(dst).stem)
            continue
        ok += int(bool(a)) + int(bool(b))
    print(f"新增边 {ok} 条（{len(PAIRS) - skip} 组镜像，跳过占位 {skip} 组）")
    if miss:
        print("缺文件：", miss)


if __name__ == "__main__":
    main()
