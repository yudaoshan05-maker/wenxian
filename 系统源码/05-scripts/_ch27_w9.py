# -*- coding: utf-8 -*-
"""第 27 章 · 第 9 批：意大利·航空与船舶（L279—L295）。"""
import _chapter_util as U

U.CHAPTER = "ch27"
U.CHAPTER_ZH = "意大利、德国、苏联和葡萄牙"
U.VERSION = "1.4.0"
from _chapter_util import card

AV = "意大利·航空与船舶"

ITEMS = [
    card("C7752", "caproni", "institution", "卡普罗尼公司", "Caproni", "L283",
         "意大利飞机制造企业，1908 年由詹尼·卡普罗尼创建，至 1950 年代停业共造约 180 种飞机；一战期间大批量生产重型轰炸机。",
         "Caproni, the Italian aircraft firm founded in 1908.",
         [("official_name", "L283", "意大利卡普罗尼公司由工程师詹尼·卡普罗尼（Gianni Caproni, 1886—1957）创建于1908年"),
          ("institution_type", "L283", "到20世纪50年代停止运营时，这家公司一共制造了大约180种飞机"),
          ("collections", "L283", "卡普罗尼公司大批量制造的重型轰炸机在意大利和国外均有使用")],
         section=AV, sub=""),

    card("C7753", "gianni-caproni", "person", "詹尼·卡普罗尼", "Gianni Caproni", "L283",
         "工程师（1886—1957），1908 年创建卡普罗尼公司；一战后转向客货机原型，同时继续生产轰炸机。",
         "Gianni Caproni, engineer and founder of the Caproni works.",
         [("birth_death", "L283", "工程师詹尼·卡普罗尼（Gianni Caproni, 1886—1957）"),
          ("contribution_scope", "L283", "一战后，公司将注意力转向乘用和货用飞机的原型机设计")],
         section=AV, sub=""),

    card("C7754", "ca60", "work", "CA60 运输机", "Caproni CA60", "L285",
         "卡普罗尼早期跨大西洋客机方案：三套三翼、八台引擎、两侧浮筒的飞艇式巨型机，设计载客 100 人；仅造一架，1921 年 3 月首航即在马久里湖破裂沉没。",
         "The CA60, Caproni's giant transatlantic airship-aircraft that crashed on its maiden flight.",
         [("title_original", "L285", "卡普罗尼公司早期尝试制造跨大西洋客机，设计了CA60运输机"),
          ("visual_features", "L285", "这是一种带有三套三翼，八个引擎，每侧安装浮筒确保稳定性的飞艇"),
          ("what_it_encodes", "L285", "只生产了一台，1921年3月首航就在马久里湖坠毁")],
         section=AV, sub=""),

    card("C7755", "ca73", "work", "CA73 飞机", "Caproni CA73", "L285",
         "1922—1924 年设计的轻型轰炸机，亦可作十座民用机，是意大利第一架完全以金属制造的飞机。",
         "The CA73, the first all-metal Italian aircraft.",
         [("title_original", "L285", "这家公司的CA73型飞机更为成功"),
          ("visual_features", "L285", "它被设计为可搭载10名乘客的民用飞机"),
          ("what_it_encodes", "L285", "也是第一架完全用金属制成的意大利飞机")],
         section=AV, sub=""),

    card("C7756", "ca90", "work", "CA90 轰炸机", "Caproni CA90", "L285",
         "1930 年创造飞行高度与耐久性世界记录的卡普罗尼轰炸机，尺度之大被一些人视为当时世界最大飞机，直到 1934 年被图波列夫 ANT-20 超越。",
         "The CA90, holder of 1930 altitude and endurance records.",
         [("title_original", "L285", "1930年，CA90创造了飞行高度和耐久性的世界记录"),
          ("visual_features", "L285", "作为一架轰炸机，它尺度可观，被一些人认为是世界上最大的飞机")],
         section=AV, sub=""),

    card("C7757", "savoia-marchetti", "institution", "萨沃亚-马尔凯蒂公司", "Savoia-Marchetti", "L290",
         "1915 年创建的水上飞机企业，1922 年马尔凯蒂加入后改用战后名；以飞艇与水上飞机闻名，创下多项速度与耐久记录。",
         "Savoia-Marchetti, the Italian seaplane maker.",
         [("official_name", "L290", "意大利艾多沃兰蒂-奥塔萨沃亚（“水上飞机”）飞机公司创建于1915年"),
          ("active_period", "L290", "1922年工程师亚历山大·马尔凯蒂（Alessandro Marchetti, 1884—1966）加入这家公司后才使用了战后的名字——萨沃亚-马尔凯蒂公司"),
          ("collections", "L290", "这家公司以飞艇和水上飞机闻名，创下了许多速度和耐久性的记录")],
         section=AV, sub=""),

    card("C7758", "alessandro-marchetti", "person", "亚历山大·马尔凯蒂", "Alessandro Marchetti", "L290",
         "航空工程师（1884—1966），1922 年加入萨沃亚-马尔凯蒂，S-55 水上飞机的设计者。",
         "Alessandro Marchetti, designer of the S-55.",
         [("birth_death", "L290", "工程师亚历山大·马尔凯蒂（Alessandro Marchetti, 1884—1966）"),
          ("contribution_scope", "L290", "它由马尔凯蒂设计，响应了新成立的航空航天部的需求")],
         section=AV, sub=""),

    card("C7759", "s-55", "work", "S-55 水上飞机", "Savoia-Marchetti S-55", "L290",
         "1924 年起制造的双浮筒船身水上飞机，可载客与行李、驾驶室置于机翼中部；1933 年巴尔博率 24 架编队飞越大西洋，成为法西斯政权的标志性形象。",
         "The S-55 flying boat, the regime's emblematic aircraft.",
         [("title_original", "L290", "1924年，萨沃亚-马尔凯蒂开始制造S-55"),
          ("visual_features", "L290", "能在两个浮桥的船体内装载乘客和行李，同时驾驶员和副驾驶员在高高的机翼中间的驾驶室内工作"),
          ("what_it_encodes", "L290", "S-55成为了法西斯政权的标志性形象，在海报、明信片、绘画和其他宣传品上被大量复制")],
         section=AV, sub=""),

    card("C7760", "ala-littoria", "institution", "艾拉·李托瑞亚", "Ala Littoria", "L290",
         "1934 年由 7 家小航空公司合并而成的意大利国家航空公司；虽以 S-55 为国家形象，实际主要使用德国与丹麦飞机。",
         "Ala Littoria, the Italian national airline formed in 1934.",
         [("official_name", "L290", "1934年联合7家小型航空公司成立的艾拉·李托瑞亚（Ala Littoria）公司"),
          ("collections", "L290", "主要还是使用德国和丹麦的飞机")],
         section=AV, sub=""),

    card("C7761", "rex", "work", "雷克斯号", "Rex", "L292",
         "1932 年由安萨尔多公司热那亚船厂建造的跨大西洋邮轮，标志意大利商业造船业赶超欧洲先进水平。",
         "The Rex, the 1932 transatlantic liner built by Ansaldo.",
         [("title_original", "L292", "这两艘游轮分别是1932年热那亚的意大利公司（Compagnia Italia）制造的“雷克斯”号（Rex）"),
          ("creator", "L292", "“雷克斯”号由实力雄厚的安萨尔多和C.公司（Ansaldo & C.）制造"),
          ("what_it_encodes", "L292", "两者都是意大利海军工程和造船实力的胜利")],
         section=AV, sub=""),

    card("C7762", "conte-de-savoia", "work", "萨沃亚伯爵号", "Conte de Savoia", "L292",
         "的里雅斯特劳埃德·亚得里亚公司建造的跨大西洋邮轮，下水当年即获四日跨大西洋比赛奖项；其室内由普利策·法纳利设计。",
         "The Conte de Savoia, whose interiors Pulitzer Finali designed.",
         [("title_original", "L292", "“萨沃亚伯爵”号（Conte de Savoia）"),
          ("what_it_encodes", "L292", "“萨沃亚伯爵”号下水的那一年，就获得了四日跨大西洋比赛的奖项")],
         section=AV, sub=""),

    card("C7763", "pulitzer-finali", "person", "古斯塔沃·普利策·法纳利", "Gustavo Pulitzer Finali", "L294",
         "工程师（1887—1967），受劳埃德·亚得里亚聘请设计萨沃亚伯爵号室内，风格介于 20 世纪艺术运动与维也纳分离派之间，获庞蒂在《多姆斯》撰文赞扬。",
         "Gustavo Pulitzer Finali, designer of the Conte de Savoia interiors.",
         [("birth_death", "L294", "工程师古斯塔沃·普利策·法纳利（Gustavo Pulitzer Finali, 1887—1967）"),
          ("contribution_scope", "L294", "设计“萨沃亚伯爵”号的室内"),
          ("representative_works", "L294", "吉奥·庞蒂在《多姆斯》中撰文对普利策·法纳利的设计大加赞扬")],
         section=AV, sub=""),

    card("C7764", "salone-colonna", "work", "科隆纳沙龙", "Salone Colonna", "L294",
         "萨沃亚伯爵号上的豪华主厅，普利策·法纳利的设计介于 20 世纪艺术运动风格与维也纳分离派之间，是意大利客船室内转向现代风格的标志。",
         "The Salone Colonna aboard the Conte de Savoia.",
         [("title_original", "L294", "他选择的风格在他豪华的科隆纳沙龙（Salone Colonna）中可以看到"),
          ("visual_features", "L294", "介于“20世纪艺术运动”风格和“维也纳分离派”之间")],
         section=AV, sub=""),

    card("C7765", "italian-aviation-industry", "concept", "意大利航空工业", "Italian aviation industry", "L281",
         "1930 年代意大利已拥有近 18 家飞机制造厂及若干发动机企业，菲亚特、卡普罗尼与萨沃亚-马尔凯蒂领先；飞机是法西斯主义的重要标志。",
         "Italy's aviation industry of the 1930s, an emblem of Fascist modernity.",
         [("thesis", "L281", "到了20世纪30年代，意大利已经拥有非常发达的航空工业，拥有近18家飞机制造厂以及其他一些发动机制造企业"),
          ("context", "L281", "领先的公司包括菲亚特、意大利卡普罗尼公司和萨沃亚-马尔凯蒂公司"),
          ("influence", "L281", "卡普罗尼公司和萨沃亚-马尔凯蒂公司对发展民用航空抱有浓厚的兴趣")],
         section=AV, sub=""),

    card("C7766", "fascist-punctuality", "term", "「法西斯时代，火车准点出发」", "Fascist punctuality", "L279",
         "1920 年代末广为流传的宣传口号，以铁路准点作为政权效率的证明；晚点时工程师须缴罚款。",
         "The regime's punctuality slogan used to prove Fascist efficiency.",
         [("term_original", "L279", "“法西斯时代，火车准点出发”这句口号流传甚广"),
          ("definition", "L279", "如果他们的火车晚点，工程师不得不缴纳罚款"),
          ("scope_note", "L279", "墨索里尼在意大利公路系统上投入了大量资源")],
         section=AV, sub=""),
]
