# -*- coding: utf-8 -*-
"""第 26 章 · 第 3 批：丹麦·家居用品及家具（L92—L126）。

已存在卡（georg-jensen、fritz-hansen）不重复建卡。
"""
import _chapter_util as U

U.CHAPTER = "ch26"
U.CHAPTER_ZH = "斯堪的纳维亚"
U.VERSION = "1.4.0"
from _chapter_util import card

DK = "丹麦"

ITEMS = [
    card("C7491", "dansk-kunsthaandvaerk", "institution", "丹麦工艺品与设计协会", "Landsforeningen Dansk Kunsthaandvaerk", "L96",
         "1907 年成立的丹麦工艺组织；与瑞典不同，它未能推动丹麦形成新的设计方向，实际工作由博物馆与行会承担。",
         "The Danish Society of Crafts and Design (1907), which did not redirect Danish design.",
         [("official_name", "L96", "工艺品与设计协会（Landsforeningen Dansk Kunsthaandvaerk）"),
          ("active_period", "L96", "于1907年成立"),
          ("description", "L96", "这个协会并没有促进丹麦发展新的设计方向")],
         section=DK, sub=""),

    card("C7492", "hans-tegner", "person", "汉斯·泰格纳", "Hans Tegner", "L96",
         "丹麦艺术家、插画师与邮票钞票设计者（1853—1952），装饰艺术博物馆所办工艺品学校首任校长，兼 Bing & Grøndahl 设计总监。",
         "Hans Tegner, artist and first head of the museum craft school in Copenhagen.",
         [("occupation", "L96", "第一任校长为艺术家、插画师、邮票和钞票的设计者汉斯·泰格纳（Hans Tegner, 1853—1952）先生"),
          ("contribution_scope", "L96", "他在1907—1932年间同时担任Bing & Grøndahl陶瓷公司的设计总监")],
         section=DK, sub=""),

    card("C7493", "snedkerlaug", "institution", "哥本哈根橱柜制造商协会", "Københavns Snedkerlaug", "L96",
         "哥本哈根细木工行会，1927 年起办年度家具展，推动新式家具设计，与开明制造商合作紧密。",
         "The Copenhagen Cabinetmakers' Guild, organiser of the annual furniture exhibitions from 1927.",
         [("official_name", "L96", "哥本哈根橱柜制造商协会（Københavns Snedkerlaug）"),
          ("description", "L98", "橱柜制造商协会发起了一年一度的展览盛会"),
          ("active_period", "L110", "而且这些制造商们同哥本哈根橱柜制造商协会合作密切")],
         section=DK, sub=""),

    card("C7494", "kaare-klint", "person", "卡雷·克林特", "Kaare Klint", "L98",
         "丹麦家具设计的关键人物（1888—1954），1924 年在皇家美术学院设家具与室内装饰系，以人体测量与工艺研究代替德国式的工业美学。",
         "Kaare Klint, founder of the furniture department at the Royal Danish Academy.",
         [("occupation", "L98", "卡雷·克林特（Kaare Klint, 1888—1954）"),
          ("contribution_scope", "L98", "他在 1924 年皇家美术学院建立家具和室内装饰部门以前是位训练有素的建筑师"),
          ("influence", "L100", "克林特和他的学生们一起在丹麦皇家美术学院收集和人体相关的数据来促进家具的发展以使其更符合人体特点"),
          ("representative_works", "L102", "克林特于1933年为家具制造商Rudolph Rasmussen设计的折叠躺椅具有木制框架和藤条表面")],
         section=DK, sub=""),

    card("C7495", "ergonomics", "term", "人体工程学", "ergonomics", "L100",
         "克林特与学生收集人体数据以改良家具尺度，这一做法的早期形态后来发展为人体工程学。",
         "Ergonomics, whose early form appeared in Klint's anthropometric furniture research.",
         [("term_zh", "L100", "人体工程学"),
          ("definition", "L100", "这是收集人体数据以用于设计的早期案例")],
         section=DK, sub=""),

    card("C7496", "klint-deck-chair", "work", "克林特折叠躺椅", "Klint deck chair", "L102",
         "克林特 1933 年为 Rudolph Rasmussen 设计的折叠躺椅，木框架配藤条面，被视为工艺技能与合理比例的结合。",
         "Klint's folding deck chair (1933) for Rudolph Rasmussen, wood frame with cane.",
         [("creator", "L102", "为家具制造商Rudolph Rasmussen设计的折叠躺椅"),
          ("medium", "L102", "具有木制框架和藤条表面"),
          ("visual_features", "L102", "这例证了他对工艺技能和合理比例的完美组合")],
         section=DK, sub=""),

    card("C7497", "mogens-koch", "person", "摩根斯·库奇", "Mogens Koch", "L104",
         "克林特的前助手（1898—1992），1932 年设计 MK 旅行椅，沿用合理风格而改用紧密针织物作椅背。",
         "Mogens Koch, Klint's former assistant and designer of the MK travel chair.",
         [("occupation", "L104", "摩根斯·库奇（Mogens Koch, 1898—1992）是克林特的一名前助手"),
          ("contribution_scope", "L104", "他于1932年设计的MK旅行椅保留了克林特对于合理风格的追求"),
          ("representative_works", "L104", "改用紧密针织物作为椅背材料")],
         section=DK, sub=""),

    card("C7498", "mk-travel-chair", "work", "MK 旅行椅", "MK travel chair", "L104",
         "库奇 1932 年的折叠旅行椅，延续克林特的合理风格却弃用其做法，因过于激进迟至 1960 年才投产。",
         "Koch's MK travel chair (1932), too radical for manufacturers until 1960.",
         [("creator", "L104", "他于1932年设计的MK旅行椅"),
          ("what_it_encodes", "L104", "保留了克林特对于合理风格的追求"),
          ("description", "L104", "这种旅行椅在瑞典创造了2年后仍由于太过激进而不能吸引家具制造商，直到1960年才投入生产")],
         section=DK, sub=""),

    card("C7499", "ole-wanscher", "person", "奥莱·万斯特", "Ole Wanscher", "L104",
         "克林特的学生（1903—1985），以历史类型为设计依据，1960 年的名作直接取自埃及早期折叠凳。",
         "Ole Wanscher, Klint's student who based designs on historical types.",
         [("occupation", "L104", "克林特的学生奥莱·万斯特（Ole Wanscher, 1903—1985）"),
          ("contribution_scope", "L104", "也将他的设计基于早期的历史成果，尤其是那些18世纪的作品"),
          ("representative_works", "L104", "他的一个生产于1960年的更知名作品直接来源于埃及早期的一把折叠凳子")],
         section=DK, sub=""),

    card("C7500", "modular-furniture", "concept", "模块化分区家具", "modular storage furniture", "L110",
         "由 Fritz Hansen 首次销售，指各家具模块可按不同方式组合，是丹麦家具面向大众市场的一种产品策略。",
         "Modular storage furniture, first sold by Fritz Hansen in Denmark.",
         [("thesis", "L110", "Fritz Hansen 是第一家销售模块化分区家具的公司"),
          ("constitutive_terms", "L110", "所谓模块分区即指可以将各个家具模块以不同的方式组合起来")],
         section=DK, sub=""),

    card("C7501", "poul-henningsen", "person", "波尔·亨明森", "Poul Henningsen", "L112",
         "丹麦建筑师与灯具设计师（1894—1967），1926 年参与发起激进的社会设计呼吁，以多层罩片过滤眩光的 PH 灯具闻名。",
         "Poul Henningsen, Danish designer of the PH lighting system and radical social design advocate.",
         [("occupation", "L112", "波尔·亨明森（Poul Henningsen, 1894—1967）"),
          ("contribution_scope", "L112", "和一群同行建筑师发起了一个激进的呼吁，要求一种新的社会设计方法"),
          ("influence", "L112", "亨明森认为设计师应该关注单一有用的对象，并发展其各种可能性"),
          ("representative_works", "L112", "为大家所熟悉的PH系列灯具在漫射光线时要通过数层的金属罩片")],
         section=DK, sub=""),

    card("C7502", "kritisk-revy", "publication", "《批评评论》", "Kritisk Revy", "L112",
         "亨明森一伙 1926 年创办的杂志，宣传社会设计主张，出版至 1928 年，对美学问题兴趣淡薄而聚焦社会需求。",
         "Kritisk Revy, the magazine founded in 1926 to press for a social approach to design.",
         [("title_original", "L112", "《批评评论》"),
          ("publication_year", "L112", "并出版到1928年"),
          ("contents", "L112", "这一群人对美学缺乏兴趣并把重点放在社会需求上面")],
         section=DK, sub=""),

    card("C7503", "ph-lamp", "work", "PH 系列灯具", "PH lamp", "L112",
         "亨明森为 Louis Poulsen 设计的吊灯与台灯，以数层金属罩片的曲率逐层过滤电灯泡眩光，并逐年增加罩层。",
         "The PH lamp system, whose layered shades filter out glare.",
         [("creator", "L112", "在1924年开始为照明制造商Louis Poulson设计吊灯和台灯"),
          ("visual_features", "L112", "在漫射光线时要通过数层的金属罩片，这些金属罩片的曲率需经过亨明森仔细严格的调试以保证最大限度地过滤掉电灯泡的眩光"),
          ("what_it_encodes", "L112", "亨明森年复一年地持续完善着他的设计，为灯具加入更多的罩层")],
         section=DK, sub=""),

    card("C7504", "kaj-bojesen", "person", "卡耶·博乔森", "Kaj Bojesen", "L114",
         "丹麦银匠（1886—1958），受训于乔治·詹森工坊，1931 年自建工坊，转向可大批量生产的平板式不锈钢餐具。",
         "Kaj Bojesen, silversmith who moved to mass-produced stainless steel flatware.",
         [("occupation", "L114", "银匠卡耶·博乔森（Kaj Bojesen, 1886—1958）"),
          ("education", "L114", "曾在乔治·詹森（Georg Jensen）工作坊接受培训"),
          ("contribution_scope", "L114", "到1931年时，他开办了自己的工作坊并开始设计适于大批量生产的平板式餐具")],
         section=DK, sub=""),

    card("C7505", "kay-fisker", "person", "凯·费舍尔", "Kay Fisker", "L114",
         "丹麦建筑师兼银器设计师（1893—1965），以论战推动现代设计，为 A. 米克尔森设计银茶具与瓶樽。",
         "Kay Fisker, architect and silversmith, a polemicist for modern design.",
         [("occupation", "L114", "另一个银器设计师同时也是建筑师的凯·费舍尔"),
          ("contribution_scope", "L120", "他作为1919到1927年出版的建筑类杂志《建筑》（Arkitekten）的作家，通过论战推动了现代设计的发展"),
          ("representative_works", "L120", "费舍尔还生产银质茶具、鸡尾酒瓶和带有微妙历史联系的纯雕刻式瓶樽")],
         section=DK, sub=""),

    card("C7506", "harald-nielsen", "person", "哈拉尔德·尼尔森", "Harald Nielsen", "L122",
         "乔治·詹森公司战时主要设计师（1892—1977），1927 年设计的金字塔餐具以基座台阶状处理著称，成为公司最畅销产品之一。",
         "Harald Nielsen, chief designer at Georg Jensen and author of the Pyramid flatware.",
         [("occupation", "L122", "哈拉尔德·尼尔森（Harald Nielsen, 1892—1977）是在那期间詹森公司一位主要设计师"),
          ("contribution_scope", "L122", "他设计了简单未加装饰的银茶壶、一些空心器皿和餐具样式"),
          ("representative_works", "L122", "他在1927年设计的金字塔餐具成为该公司最畅销的产品之一")],
         section=DK, sub=""),

    card("C7507", "jens-bang", "person", "詹森·邦", "Jens Bang", "L124",
         "丹麦玻璃设计师（1890—1965），1924 年入霍姆加德，1928 年任设计总监，以干净纯粹的器形对比奥列佛的精细装饰。",
         "Jens Bang, glass designer and art director at Holmegaard from 1928.",
         [("occupation", "L124", "詹森·邦（Jens Bang, 1890—1965）"),
          ("contribution_scope", "L124", "邦于1924年加入霍姆加德的设计室并在1928年成为设计总监"),
          ("representative_works", "L124", "邦于1928年设计的霍格拉啤酒杯（Hogla），以其带有厚重透明支撑和基座的绝美雕塑造型，标志着霍姆加德向大批量生产的转变")],
         section=DK, sub=""),

    card("C7508", "holmegaard", "institution", "霍姆加德玻璃厂", "Holmegaard", "L124",
         "丹麦玻璃厂，邦在此推行干净纯粹的器形并转向大批量生产；邦 1942 年离厂前的作品构成其标志性风格。",
         "Holmegaard, the Danish glassworks where Jens Bang turned to mass production.",
         [("official_name", "L124", "霍姆加德（Holmegaard）玻璃工厂"),
          ("active_period", "L124", "他1930年设计的Primula玻璃器皿更多用曲线形式和不同形状的杯干来表达，但仍保留了形式的原始感"),
          ("description", "L124", "这成为他在1942年离开霍姆加德前的工作标志")],
         section=DK, sub=""),

    card("C7509", "hogla-beer-glass", "work", "霍格拉啤酒杯", "Hogla beer glass", "L124",
         "邦 1928 年为霍姆加德设计，厚重透明的支撑与基座构成雕塑感造型，标志该厂转向大批量生产。",
         "The Hogla beer glass (1928), marking Holmegaard's shift to mass production.",
         [("creator", "L124", "邦于1928年设计的霍格拉啤酒杯（Hogla）"),
          ("visual_features", "L124", "以其带有厚重透明支撑和基座的绝美雕塑造型"),
          ("what_it_encodes", "L124", "标志着霍姆加德向大批量生产的转变")],
         section=DK, sub=""),
]
