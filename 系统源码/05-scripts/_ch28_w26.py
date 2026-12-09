# -*- coding: utf-8 -*-
"""第 28 章 · 第 26 批：实验车型、加油站与拖车（L495—L504）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·汽车与公路文化"

ITEMS = [
    card("C8366", "scarab", "work", "「史陶特」", "Stout Scarab", "L495",
         "斯托特 1932 年完成原型、1935 年改进的实验车，按加尔达原型开发，流线造型；发动机后置、取消长引擎盖、车架仿飞机机身、短鼻与锥形尾部，被视为第一台迷你厢式货车。全手工仅造 9 辆，售价为克莱斯勒「帝王」四倍。",
         "The Scarab, an aeroplane among cars.",
         [("title_original", "L495", "其中之一是史陶特（Scarab）"),
          ("visual_features", "L495", "它具有一个短鼻子和锥形的后车身，使这款汽车的设计比当时任何其他汽车都接近飞机造型"),
          ("what_it_encodes", "L495", "它被一些人认为是第一台迷你厢式货车")],
         section=US, sub=""),

    card("C8367", "william-bushnell-stout", "person", "威廉姆·巴斯海尔·斯托特", "William Bushnell Stout", "L495",
         "美国航空先驱与汽车设计师（1880—1956），后转入汽车业，以飞机构造观念设计「史陶特」车。",
         "William Stout, aviation pioneer turned car maker.",
         [("birth_death", "L495", "威廉姆·巴斯海尔·斯托特（William Busnhell Stout, 1880—1956）"),
          ("occupation", "L495", "他最初是航空业的先驱，后来进入汽车设计行业")],
         section=US, sub=""),

    card("C8368", "zepp", "term", "「齐柏」", "Zepp", "L495",
         "记者对激进实验车型的称呼，意指太过前卫而难以认真对待；语源或与德国 1932 年以封闭车身闻名的「迈巴赫·齐柏林」车有关。",
         "Zepp, the press's name for cars too radical to take seriously.",
         [("term_original", "L495", "某些记者称之为“齐柏”（Zepps）"),
          ("definition", "L495", "记者称之为“齐柏”的意思是车型太过激进，难以严肃对待"),
          ("scope_note", "L495", "这名字也许来自德国1932年以封闭车身闻名的“迈巴赫·齐柏林”车")],
         section=US, sub=""),

    card("C8369", "gas-station-design", "concept", "加油站品牌形象设计", "gas-station branding", "L497",
         "1930 年代石油公司意识到加油站应提供汽油之外的整套服务（石油、轮胎、电池），遂请工业设计师设计站体，使品牌既有识别性又现代，把乡村建筑式的加油站变为企业形象的标识。",
         "The filling station becomes a corporate image.",
         [("thesis", "L497", "几家大型石油公司找到工业设计师设计加油站，使其具有品牌形象"),
          ("context", "L497", "石油公司意识到加油站除汽油之外，还应该提供整套服务，如石油、轮胎和电池等")],
         section=US, sub=""),

    card("C8370", "socony-station", "work", "Socony-Vacuum 加油站原型", "Socony-Vacuum station prototype", "L497",
         "贝尔·盖迪斯为 Socony-Vacuum（美孚石油前身）设计的加油站原型，是石油业引入工业设计师的早期案例。",
         "Bel Geddes's prototype station for Socony-Vacuum.",
         [("title_original", "L497", "诺曼·贝尔·盖迪斯为“Socony-Vacuum”（美孚石油公司的前身）设计了加油站原型")],
         section=US, sub=""),

    card("C8371", "texaco-station", "work", "德古士加油站", "Texaco station", "L497",
         "提革事务所 1934—1937 年为德古士所作的加油站体系，基于一套基本设计衍生多款方案而遍布全国；最流行的 C 款为盒式结构、平屋顶覆盖油泵与两个清洗润滑停车区，屋顶两侧以巨大立体字母拼出 Texaco。",
         "The Texaco stations, especially the boxy model C.",
         [("title_original", "L497", "沃尔特·道文·提革事务所1934年到1937年为德古士公司（Texaco）工作"),
          ("visual_features", "L497", "最流行的方案是C款，是一种盒子式样的结构，一个平屋顶覆盖着油泵与两个用于清洗和润滑汽车的停车区"),
          ("what_it_encodes", "L497", "这个设计既有效，视觉上也很吸引人，从而将加油站的形象从乡村建筑转变为一家石油公司形象的标识")],
         section=US, sub=""),

    card("C8372", "airstream", "institution", "蒸汽拖车公司", "Airstream Trailer", "L499",
         "两战之间 300—400 家拖车制造商中唯一熬过大萧条的一家，由拜厄姆创办；以飞机式铝制车身与空气动力学造型立名。",
         "Airstream, the only trailer maker to survive the Depression.",
         [("official_name", "L499", "只有一家“蒸汽拖车”公司（Airstream Trailer）在大萧条中存活下来"),
          ("institution_type", "L499", "两次世界大战之间的时期，有300到400家公司制造拖车")],
         section=US, sub=""),

    card("C8373", "wally-byam", "person", "沃利·拜厄姆", "Wally Byam", "L499",
         "美国律师与出版人（1896—1962），蒸汽拖车公司创办者；1920 年代在自家后院造出带下沉地板与升高天花板的拖车，也出售可自行组装的廉价款。",
         "Wally Byam, who built the first Airstream in his backyard.",
         [("birth_death", "L499", "沃利·拜厄姆（Wally Byam, 1896—1962）"),
          ("occupation", "L499", "由律师和出版商"),
          ("contribution_scope", "L499", "20世纪20年代他设计了一款拖车，具有下沉的地板和上升的天花板，能让人站在里面")],
         section=US, sub=""),

    card("C8374", "airstream-clipper", "work", "「蒸汽帆船」拖车", "Airstream Clipper", "L504",
         "拜厄姆 1936 年初推出的拖车，名字取自泛美航空客机；以铆接铝板制成、车身按空气动力学减阻，内可睡四人、自供水、设分隔厨房并装电灯，昂贵却成功。",
         "The Clipper, named after a Pan Am airliner.",
         [("title_original", "L504", "1936年年初，推出了“蒸汽帆船”（Airstream Clipper）拖车"),
          ("medium", "L504", "这款拖车使用了铆接的铝板制成"),
          ("what_it_encodes", "L504", "它能睡四个人，能自行供应水，有分隔的厨房，并且装有电灯")],
         section=US, sub=""),

    card("C8375", "william-hawley-bowlus", "person", "威廉姆·霍利·鲍鲁斯", "William Hawley Bowlus", "L504",
         "美国航空工程师与滑翔机设计师（1896—1967），曾指导林德伯格「圣路易斯精神」号的建造；以冷轧铝板造拖车，1936 年破产后设备与工人被拜厄姆接收。",
         "Bowlus, who taught Airstream how to build like an aircraft.",
         [("birth_death", "L504", "威廉姆·霍利·鲍鲁斯（William Hawley Bowlus, 1896—1967）"),
          ("contribution_scope", "L504", "他是查尔斯·林德伯格（Charles Lindbergh）的“圣路易斯精神”飞机的建造指导，也是一位受认可的滑翔机设计师")],
         section=US, sub=""),

    card("C8376", "aircraft-construction-for-trailers", "term", "飞机构造法造拖车", "aircraft construction for trailers", "L504",
         "拜厄姆从鲍鲁斯处采纳的方法：铆接铝板车身、按空气动力学设计以减小风阻，使拖车在外观与舒适性上同时革新。",
         "Borrowing aircraft methods for the caravan.",
         [("term_original", "L504", "拜厄姆采纳了鲍鲁斯的飞机构造方法"),
          ("definition", "L504", "这款拖车使用了铆接的铝板制成，车身按照空气动力学原理设计以减少风阻")],
         section=US, sub="technique_term"),
]
