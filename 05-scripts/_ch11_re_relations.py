# -*- coding: utf-8 -*-
"""第 11 章：按原文明确的创办/设计/制造/刊行/任职句补双向镜像关系。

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
    ("institutions/gebruder-thonet.md", "创立", "founded_by", "persons/michael-thonet.md",
     "L147「下一年里，他创建了一家公司，以他儿子的名字命名为“格布鲁德·索耐特”（Gebrüder Thonet）」。",
     "由…创立", "founder_of", "L147「他创建了一家公司，以他儿子的名字命名为“格布鲁德·索耐特”」；正向镜像见公司卡。"),
    ("institutions/lobmeyr.md", "创立", "founded_by", "persons/josef-lobmeyr.md",
     "L174「一家由天才玻璃设计师约瑟夫·罗伯麦（Josef Lobmeyr, 1792—1855年）于1823年成立的玻璃制造厂」。",
     "由…创立", "founder_of", "L174「于1823年成立的玻璃制造厂」；正向镜像见公司卡。"),
    ("institutions/siemens-halske.md", "创立", "founded_by", "persons/werner-siemens.md",
     "L115「1866年，工程师及创办人之一，维纳·西门子（Werner Siemens, 1816—1892年）发明了发电机」。",
     "由…创立", "founder_of", "L115「工程师及创办人之一」；正向镜像见公司卡。"),
    ("institutions/skoda-works.md", "创立", "founded_by", "persons/emil-skoda.md",
     "L197「到1899年，他已经积累起一系列机器厂、锻造厂和模具店，并将它们合并为斯柯达厂（Škoda Works）」。",
     "由…创立", "founder_of", "L197「他将一个自己工作了三年的小机器厂转变为一个主要的军备生产企业」；正向镜像见厂卡。"),
    ("institutions/schneider-et-cie.md", "创立", "founded_by", "persons/schneider-brothers.md",
     "L42「该公司由阿道夫（Adolphe）和欧仁·施耐德（Eugène Schneider）兄弟于1836年成立」。",
     "由…创立", "founder_of", "L42「由阿道夫和欧仁·施耐德兄弟于1836年成立」；正向镜像见公司卡。"),
    ("institutions/ericsson.md", "创立", "founded_by", "persons/lars-magnus-ericsson.md",
     "L283「瑞典人拉斯·马格纳斯·爱立信（Lars Magnus Ericsson, 1846—1926年）还是创造了一种有着更多“技术-逻辑”模式的通讯产品生产方式」。",
     "由…创立", "founder_of", "L283 同句所指的爱立信即公司冠名者；正向镜像见公司卡。"),
    ("institutions/nesseldorfer-wagenbau.md", "与…同一", "same_as", "institutions/sustala-and-company.md",
     "L205「这促使公司将名字改为尼斯多夫马车制造厂（Nesseldorfer Wagenbau-Fabrikgesellschaft）」。",
     "与…同一", "same_as", "L205「第一辆“总裁”被制造时公司正是用的这个名字」；正向镜像见新名卡。"),
    ("publications/magasin-pittoresque.md", "刊行", "published_by", "persons/edouard-charton.md",
     "L60「由艾多德·查顿（Édouard Charton, 1807—1890年）创办」。",
     "由…刊行", "publisher_of", "L60「由艾多德·查顿……创办」；正向镜像见刊物卡。"),
    ("publications/tour-du-monde.md", "刊行", "published_by", "persons/edouard-charton.md",
     "L62「1860年，艾多德·查顿（Édouard Charton）开始出版《世界旅行》（Tour du Monde）」。",
     "由…刊行", "publisher_of", "L62「开始出版《世界旅行》」；正向镜像见刊物卡。"),
    ("publications/l-illustrazione-italiana.md", "刊行", "published_by", "persons/emilio-treves.md",
     "L239「由艾米利·特乌斯（Emilio Treves, 1834—1916年）1873年在米兰创办」。",
     "由…刊行", "publisher_of", "L241「成为《意大利图画》的首席编辑」；正向镜像见刊物卡。"),
    ("publications/muveszi-ipar.md", "刊行", "published_by", "institutions/hungarian-applied-arts-society.md",
     "L187「在协会成立当年创办协会杂志《工业中的艺术》（Müvészi Ipar）」。",
     "由…刊行", "publisher_of", "L187「报刊由协会成立当年创办」；正向镜像见协会卡。"),
    ("publications/laborde-union-arts-industrie.md", "著述", "authored_by", "persons/leon-de-laborde.md",
     "L15「在一部不朽著作《关于艺术与产业的联合》（De l'Union des Arts et de l'Industrie）中探讨了应用艺术对于产业发展的贡献」。",
     "由…著述", "author_of", "L15「在书中，他抱怨法国装饰艺术与工业生产的隔离」；正向镜像见拉贝德卡。"),
    ("works/gil-blas.md", "创作", "created_by", "persons/jean-gigoux.md",
     "L64「该书有让·吉吉斯（Jean Gigoux, 1806—1894年）所画的600幅插图」。",
     "由…创作", "creator_of", "L64「吉吉斯为《吉尔·布拉斯》刻的木版」；正向镜像见插图本卡。"),
    ("works/don-quichotte-1836.md", "创作", "created_by", "persons/tony-johannot.md",
     "L64「该书有托尼·约翰诺（Tony Johannot, 1803—1852年）绘制的接近800幅插图」。",
     "由…创作", "creator_of", "L64「约翰诺是法国最受欢迎的插图师」；正向镜像见插图本卡。"),
    ("works/moulin-rouge-poster-1891.md", "创作", "created_by", "persons/toulouse-lautrec.md",
     "L86「劳特累克的第一张海报是1891年为《红磨坊》所画的」。",
     "由…创作", "creator_of", "L86「劳特累克的第一张海报」；正向镜像见海报卡。"),
    ("works/steinlen-milk-poster.md", "创作", "created_by", "persons/theophile-steinlen.md",
     "L92「斯泰因勒经常让他的小女儿柯莱特做模特，把她画在1894年为吉略特兄弟公司消毒牛奶的海报上」。",
     "由…创作", "creator_of", "L92「把她画在1894年……的海报上」；正向镜像见海报卡。"),
    ("works/thonet-chair-no14.md", "设计", "designed_by", "persons/michael-thonet.md",
     "L162「最能代表索耐特设计战略和哲学的是第14号椅（图11.08）」。",
     "由…设计", "designer_of", "L162「其在索耐特的作品中被称为“第一把消费者的椅子”」；正向镜像见第 14 号椅卡。"),
    ("works/skrivekugle.md", "发明", "invented_by", "persons/malling-hansen.md",
     "L259「由一位名为马林·汉森的牧师（H. J. R. Malling-Hansen, 1835—1890年）开发」。",
     "由…发明", "inventor_of", "L259「最初它是为了给失聪和失明的人用的」；正向镜像见写作球卡。"),
    ("works/president-car.md", "制造", "manufactured_by", "institutions/sustala-and-company.md",
     "L203「制造出“总裁”的苏斯塔拉公司（Šustala and Company）」。",
     "由…制造", "manufacturer_of", "L203「制造四轮马车和车厢」；正向镜像见汽车卡。"),
    ("works/krupp-cannon.md", "创作", "created_by", "persons/alfred-krupp.md",
     "L127「在1867年的巴黎世界博览会上，克虏伯展示了一种能发射1,000磅重炮弹的50吨级加农炮」。",
     "由…创作", "creator_of", "L127「这是世界上有史以来最大的大炮」；正向镜像见加农炮卡。"),
    ("works/krupp-seamless-wheel.md", "创作", "created_by", "persons/alfred-krupp.md",
     "L125「他最成功的产品是无缝钢火车车轮」。",
     "由…创作", "creator_of", "L125「该产品使他进入了欧洲工业家前列」；正向镜像见车轮卡。"),
    ("works/siemens-electric-tram.md", "制造", "manufactured_by", "institutions/siemens-halske.md",
     "L121「1881 年，公司建造了第一辆有轨电车」。",
     "由…制造", "manufacturer_of", "L121「随后在城市电力交通设计方面起到了巨大作用」；正向镜像见电车卡。"),
    ("buildings/eiffel-tower.md", "设计", "designed_by", "persons/gustave-eiffel.md",
     "L36「由工程师亚历山大-古斯塔夫·埃菲尔（Alexandre-Gustave Eifel）构想的高耸铁塔」。",
     "由…设计", "designer_of", "L36「由工程师亚历山大-古斯塔夫·埃菲尔……构想」；正向镜像见铁塔卡。"),
    ("buildings/galerie-des-machines-1878.md", "设计", "designed_by", "persons/ferdinand-dutert.md",
     "L48「由建筑师费尔南德·杜特（Ferdinand Dutert, 1845—1906年）」。",
     "由…设计", "designer_of", "L48「由建筑师费尔南德·杜特」；正向镜像见机器画廊卡。"),
    ("buildings/galerie-des-machines-1878.md", "设计", "designed_by", "persons/victor-contamin.md",
     "L48「和工程师维克多·康泰明（Victor Contamin, 1840—1895年）合作设计的巨大的机械馆」。",
     "由…设计", "designer_of", "L48「合作设计的巨大的机械馆」；正向镜像见机器画廊卡。"),
    ("works/corliss-steam-engine.md", "制造", "manufactured_by", "institutions/schneider-et-cie.md",
     "L54「施耐德公司在1889年的博览会上因为它的两个巨大的科里斯蒸汽机获得了一枚金牌」。",
     "由…制造", "manufacturer_of", "L54「这些由施耐德工程师们建造的蒸汽机」；正向镜像见蒸汽机卡。"),
    ("works/spindle-back-chair.md", "制造", "manufactured_by", "institutions/nassjo-chair-factory.md",
     "L269「但它实际上是由后来成为斯堪的纳维亚最大的纺锤背椅生产商奈舍制椅厂（Nässjö Chair Factory）生产的」。",
     "由…制造", "manufacturer_of", "L269「奈舍的产品以爱贝克斯椅（Ibex Chair）为名出口到了英国」；正向镜像见椅子卡。"),
    ("works/didot-greek-type.md", "创作", "created_by", "persons/firmin-didot.md",
     "L342「但迪多特完成于1805年的字体在至少一个世纪里成为希腊使用最为广泛的字体」。",
     "由…创作", "creator_of", "L342「迪多特的希腊字体传达出一种结实、开阔的感觉」；正向镜像见字体卡。"),
    ("works/electric-floor-polisher.md", "发明", "invented_by", "persons/karoly-zipernowsky.md",
     "L191「齐博洛夫斯基更感兴趣的是电动地板打蜡机不同寻常的设计与制作」。",
     "由…发明", "inventor_of", "L191「打蜡机上的刷子被设计适用于家具下面、拐角处」；正向镜像见打蜡机卡。"),
    ("buildings/rome-cerchi-power-plant.md", "建造", "built_by", "institutions/ganz-and-company.md",
     "L191「1886年，他们建立了罗马-瑟其（Rome-Cerchi）发电厂」。",
     "由…建造", "builder_of", "L191「这是第一个供应大城市电力的发电厂」；正向镜像见电厂卡。"),
    ("persons/karoly-zipernowsky.md", "受雇于", "employed_by", "institutions/ganz-and-company.md",
     "L189「一位约1878年加入到公司并开创电力部门的电气工程师」。",
     "雇主", "employer_of", "L189「一位约1878年加入到公司并开创电力部门」；正向镜像见齐博洛夫斯基卡。"),
    ("persons/rudolf-eitelberger.md", "受雇于", "employed_by", "institutions/osterreichisches-museum-fuer-kunst-und-industrie.md",
     "L170「他成为博物馆的最初负责人」。",
     "雇主", "employer_of", "L170「他成为博物馆的最初负责人」；正向镜像见埃特尔伯格卡。"),
    ("persons/johann-poppe.md", "受雇于", "employed_by", "institutions/north-german-lloyd.md",
     "L133「波佩是北部德国劳埃德远洋公司1881年至1907年间远洋客轮的首席室内设计师」。",
     "雇主", "employer_of", "L133「首席室内设计师」；正向镜像见波佩卡。"),
    ("persons/hans-ledwinka.md", "受雇于", "employed_by", "institutions/nesseldorfer-wagenbau.md",
     "L205「曾为“总裁”工作的几位设计师包括奥地利人汉斯·路德维卡（Austrian Hans Ledwinka, 1878—1967年）」。",
     "雇主", "employer_of", "L205「曾为“总裁”工作的几位设计师」；正向镜像见路德维卡卡。"),
    ("persons/ludwig-lobmeyr.md", "受雇于", "employed_by", "institutions/lobmeyr.md",
     "L174「在他死后，路德维格成为负责人，继续为公司设计玻璃器」。",
     "雇主", "employer_of", "L174「继续为公司设计玻璃器」；正向镜像见路德维格卡。"),
    ("persons/friedrich-von-schmidt.md", "受雇于", "employed_by", "institutions/lobmeyr.md",
     "L176「罗伯麦公司的其他设计师有建筑师弗里德里克·凡·施密特（Friedrich von Schmidt, 1825—1891 年）」。",
     "雇主", "employer_of", "L176「罗伯麦公司的其他设计师」；正向镜像见施密特卡。"),
    ("persons/josef-von-storck.md", "受雇于", "employed_by", "institutions/lobmeyr.md",
     "L176「约瑟夫·凡·施多尔克（Josef von Storck, 1830—1902 年），一位遵循埃特尔伯格形式思想（Kunstgewerbereform）的建筑师」。",
     "雇主", "employer_of", "L176「罗伯麦公司的其他设计师」；正向镜像见施多尔克卡。"),
    ("persons/theophilus-hansen.md", "受雇于", "employed_by", "institutions/lobmeyr.md",
     "L176「在为公司工作的设计师中，有丹麦建筑师西奥菲勒斯·汉森（Teophilus Hansen, 1813—1891 年）」。",
     "雇主", "employer_of", "L176「在为公司工作的设计师中」；正向镜像见汉森卡。"),
    ("persons/agathangelos.md", "受雇于", "employed_by", "institutions/athens-school-of-arts.md",
     "L330「艺术学院教授莱沃伦德·阿加森格罗斯（Reverend Agathangelos，生卒年不详）」。",
     "雇主", "employer_of", "L330「艺术学院教授」；正向镜像见阿加森格罗斯卡。"),
    ("institutions/krupp.md", "由…领导", "led_by", "persons/alfred-krupp.md",
     "L123「他的儿子阿尔弗雷德继续着公司的钢铁生意」。",
     "领导", "leader_of", "L123「1843年在维也纳附近开设了一家工厂以生产桌上使用的钢制餐具」；正向镜像见克虏伯公司卡。"),
    ("persons/toulouse-lautrec.md", "受…影响", "influenced_by", "persons/jules-cheret.md",
     "L86「劳特累克使用了一些谢雷特探索出来的技术效果，如点画法」。",
     "影响", "influenced", "L86「谢雷特在其职业生涯中大约画出了接近1,000幅海报」；正向镜像见劳特累克卡。"),
    ("persons/claude-garamond.md", "受…影响", "influenced_by", "persons/aldus-manutius.md",
     "L340「追随着这种阿尔丁（Aldine）字体的精神」。",
     "影响", "influenced", "L340「奥尔都斯是以一位希腊抄书吏伊曼纽尔·罗斯塔特斯（Immanuel Rheostats）的手迹为基础进行设计的」；正向镜像见加拉蒙卡。"),
    ("concepts/poster-as-art-form.md", "受…影响", "influenced_by", "persons/jules-cheret.md",
     "L78「谢雷特随后的声誉鹊起一方面是由于从美术革命者到使美术民主化的双重尝试」。",
     "影响", "influenced", "L78「他发现这些海报要比他在沙龙上看到的学院派绘画好」；正向镜像见概念卡。"),
    ("concepts/steamship-interior-design.md", "受…影响", "influenced_by", "persons/johann-poppe.md",
     "L135「波佩的一个创新是将一等餐厅放置在客船的中心」。",
     "影响", "influenced", "L135「借助巨大的天窗采光」；正向镜像见概念卡。"),
    ("concepts/applied-art-museum-network.md", "受…影响", "influenced_by", "institutions/south-kensington-museum.md",
     "L109「遵循着伦敦南肯辛顿博物馆的先例，应用艺术博物馆的建立也在逐步进行」。",
     "影响", "influenced", "L109「应用艺术博物馆的建立也在逐步进行」；正向镜像见概念卡。"),
    ("concepts/british-design-study-1886.md", "受…影响", "influenced_by", "institutions/south-kensington-museum.md",
     "L103「南肯辛顿博物馆的成立，边远地区的艺术学校和博物馆所具有的创造力」。",
     "影响", "influenced", "L103「1886年的一份关于英国发展的研究注意到了国家艺术学校——设计学院的建立」；正向镜像见概念卡。"),
    ("institutions/gebruder-thonet.md", "采用工艺", "uses_procedure", "procedures/thonet-bentwood-process.md",
     "L151「训练当地工人组装一系列不同但有关联的部件，工人顺利完成工作取决于计时和团队合作」。",
     "工艺使用者", "procedure_used_by", "L145「由此能够将木条塑造成富有表现力的形式」；正向镜像见公司卡。"),
    ("institutions/imprimerie-chaix.md", "采用工艺", "uses_procedure", "procedures/poster-lettering-added-later.md",
     "L76「对于柴思和其他生产海报的石板印刷企业来说，海报的字体经常是后来添加的」。",
     "工艺使用者", "procedure_used_by", "L76「艺术家最可能的做法是将空间留出来让其他人补充字体」；正向镜像见公司卡。"),
    ("events/vienna-weltausstellung-1873.md", "发生于", "occurred_in", "polities/austro-hungarian-empire.md",
     "L168「政府决定1873年在维也纳举办一次世界博览会」。",
     "举办", "hosts_event", "L168「除了工业主场馆之外，还有为机械、美术和农业设立的独立场馆」；正向镜像见博览会卡。"),
]

ok = fail = skip = 0
for src, label, pid, tgt, note, rlabel, rpid, rnote in PAIRS:
    a = add(src, label, pid, "../" + tgt, note)
    b = add(tgt, rlabel, rpid, "../" + src, rnote)
    if a is None or b is None:
        print(f"[缺卡] {src} <-> {tgt}")
        fail += 1
    elif a is False or b is False:
        skip += 1
    else:
        ok += 1
        print(f"  {src} -{pid}-> {tgt}")
print(f"\n完成 {ok} 对（{ok*2} 条边），跳过 {skip}，缺卡 {fail}")
