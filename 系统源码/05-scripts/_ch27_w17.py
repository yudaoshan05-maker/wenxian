# -*- coding: utf-8 -*-
"""第 27 章 · 第 17 批：葡萄牙·第一共和国与商业平面设计（L593—L617）。"""
import _chapter_util as U

U.CHAPTER = "ch27"
U.CHAPTER_ZH = "意大利、德国、苏联和葡萄牙"
U.VERSION = "1.4.0"
from _chapter_util import card

PT = "葡萄牙·第一共和国"

ITEMS = [
    card("C7896", "first-republic-portugal", "concept", "葡萄牙第一共和国", "First Portuguese Republic", "L597",
         "1910 年帝制崩溃后建立、仅存 14 年的共和政体，1926 年 5 月被军事政变终结；其间政治经济双重危机不断。",
         "The First Portuguese Republic, ended by the 1926 coup.",
         [("thesis", "L597", "1926年5月一场军事政变结束了葡萄牙第一共和国"),
          ("context", "L597", "从1910年帝制崩溃起，第一共和国只持续了14年"),
          ("critique", "L597", "但年轻的共和国遭遇到破坏其稳定性的政治和经济双重问题")],
         section=PT, sub=""),

    card("C7897", "raul-de-caldevilla", "person", "劳尔·德·卡德维拉", "Raul de Caldevilla", "L599",
         "葡萄牙广告业开创者（1877—1951），曾就读巴黎高级商业研究学院，任西班牙领事与阿根廷商务代理，1914 年创办葡萄牙第一家广告公司，坚信海报是商业活动的中心。",
         "Raul de Caldevilla, founder of Portuguese advertising.",
         [("birth_death", "L599", "劳尔·德·卡德维拉（Raul de Caldevilla, 1877—1951）"),
          ("contribution_scope", "L599", "1914年创办了葡萄牙第一家广告公司"),
          ("representative_works", "L599", "相信海报是任何成功的商业活动的中心")],
         section=PT, sub=""),

    card("C7898", "etp-porto", "institution", "ETP 技术广告代理公司", "ETP", "L599",
         "卡德维拉设于波尔图的广告公司，1916 年更名 ETP-劳尔·德·卡德维拉有限公司，1919 年改组为 ETP-技术广告公司平面电影-卡德维拉公司；客户多为红酒与利口酒厂商。",
         "ETP, Caldevilla's Porto advertising agency.",
         [("official_name", "L599", "ETP（技术广告代理公司）位于波尔图"),
          ("location", "L599", "位于波尔图，这里是葡萄牙的红酒产业中心"),
          ("collections", "L599", "1916年广告公司更名为ETP-劳尔·德·卡德维拉有限公司")],
         section=PT, sub=""),

    card("C7899", "diogo-de-macedo", "person", "迪奥戈·德·马塞", "Diogo de Macedo", "L599",
         "雕塑家（1889—1959），侨居巴黎，为 ETP 绘制海报，深受法国时装画尤其埃尔特的影响；Bi-Cacao-Chauve 可可海报为其代表。",
         "Diogo de Macedo, sculptor and ETP poster designer.",
         [("birth_death", "L599", "雕塑家迪奥戈·德·马塞（Diogo de Macedo, 1889—195）"),
          ("contribution_scope", "L599", "他的一些海报作品受到法国时装画的深刻影响"),
          ("representative_works", "L599", "其中一张Bi-Cacao-Chauve可可饮料的海报上可以看到这种影响")],
         section=PT, sub=""),

    card("C7900", "sandeman-don", "work", "桑德曼·唐", "Sandeman Don", "L601",
         "1928 年马斯沃特-布朗为英国桑德曼之家创作的波尔图酒商标形象：黑色传统斗篷与宽檐西班牙帽的人物剪影，成为流传极广的商标。",
         "The Sandeman Don, the most memorable port-wine trademark.",
         [("title_original", "L601", "它描绘了一个叫作“桑德曼·唐”的人物轮廓"),
          ("visual_features", "L601", "穿着来自科英布拉（Coimbra）的黑色传统斗篷和宽檐西班牙帽子"),
          ("what_it_encodes", "L601", "这个形象成为了广为流传的商标")],
         section=PT, sub=""),

    card("C7901", "george-massiot-brown", "person", "乔治·马斯沃特-布朗", "George Massiot-Brown", "L601",
         "海报设计师（生卒不详），1928 年为桑德曼之家创作「桑德曼·唐」形象。",
         "George Massiot-Brown, designer of the Sandeman Don.",
         [("occupation", "L601", "它是1928年由乔治·马斯沃特-布朗（George Massiot-Brown，生卒不详）"),
          ("contribution_scope", "L601", "为一家1790年创立于英国")],
         section=PT, sub=""),

    card("C7902", "empreza-do-bolhao", "institution", "恩普瑞扎·多·波尔豪有限公司", "Empreza do Bolhão", "L603",
         "波尔图印刷与广告企业，能印平版海报与来自 ETP 的红酒标签；其海报多摹自巴黎样本，标签则多为原创、传统上溯十八世纪末。",
         "Empreza do Bolhão, the Porto poster printer.",
         [("official_name", "L603", "恩普瑞扎·多·波尔豪有限公司（Empreza do Bolhão Limitada）"),
          ("institution_type", "L603", "这家公司有能力印制平板海报和来自ETP公司的红酒标签"),
          ("collections", "L603", "但红酒标签则多是原创，传统可以追溯到18世纪末")],
         section=PT, sub=""),

    card("C7903", "emmerico-nunes", "person", "艾莫瑞考·努内斯", "Emmerico Hartwich Nunes", "L608",
         "葡萄牙画家、插画家与平面设计师（1888—1968），以漫画与幽默插图著称，亦参与全页漫画创作与 ABC 杂志封面。",
         "Emmerico Nunes, Portuguese illustrator and cartoonist.",
         [("birth_death", "L608", "艾莫瑞考·哈特维奇·努内斯（Emmerico Hartwich Nunes, 1888—1968）"),
          ("contribution_scope", "L610", "艾莫瑞考·努内斯也对这种媒介做出了贡献")],
         section=PT, sub=""),

    card("C7904", "stuart-carvalhais", "person", "斯图尔特·卡瓦海斯", "Stuart Carvalhais", "L610",
         "葡萄牙全页漫画的开创者（1887—1961），亦为杂志、书籍与唱片封面插画家。",
         "Stuart Carvalhais, pioneer of the Portuguese full-page comic.",
         [("birth_death", "L610", "斯图尔特·卡瓦海斯是全页漫画的葡萄牙创始人"),
          ("contribution_scope", "L610", "全页漫画也就是今天的漫画小说的前身"),
          ("representative_works", "L610", "斯图尔特·卡瓦海斯还是著名的杂志、书籍和音乐唱片封面插画家")],
         section=PT, sub=""),

    card("C7905", "almada-negreiros", "person", "阿尔马达·尼格瑞若斯", "Almada Negreiros", "L612",
         "葡萄牙现代主义画家与杂志美术总监（1893—1970），1915 年《Orpheu》杂志创办人之一，后为宣传秘书处设计。",
         "Almada Negreiros, modernist painter and art director of Orpheu.",
         [("birth_death", "L612", "阿尔马达·尼格瑞若斯（Almada Negreiros, 1893—1970）是一位杂志美术总监"),
          ("contribution_scope", "L612", "1915年创办的葡萄牙现代文学杂志《Orpheu》的创始人之一")],
         section=PT, sub=""),

    card("C7906", "orpheu", "publication", "《Orpheu》", "Orpheu", "L612",
         "1915 年创办的葡萄牙现代文学杂志，由阿尔马达·尼格瑞若斯等人发起，是葡萄牙现代主义的起点。",
         "Orpheu, the 1915 magazine that launched Portuguese modernism.",
         [("title_original", "L612", "葡萄牙现代文学杂志《Orpheu》"),
          ("publication_year", "L612", "1915年创办的葡萄牙现代文学杂志"),
          ("editor", "L614", "他曾经为Orpheu设计过第一期封面")],
         section=PT, sub=""),

    card("C7907", "antonio-soares", "person", "安东尼奥·苏亚雷斯", "António Soares", "L608",
         "葡萄牙插画家（1894—1978），1915 年与巴拉达斯合办里斯本最早的商业艺术工作室之一，后因缺少委托而关闭。",
         "António Soares, co-founder of an early Lisbon commercial art studio.",
         [("birth_death", "L608", "安东尼奥·苏亚雷斯（António Soares, 1894—1978）"),
          ("contribution_scope", "L612", "安东尼奥·苏亚雷斯和乔治·巴拉达斯在1915年创办了里斯本的第一批商业艺术工作室中的一家")],
         section=PT, sub=""),

    card("C7908", "jorge-barradas", "person", "乔治·巴拉达斯", "Jorge Barradas", "L608",
         "葡萄牙画家与插画家（1894—1971），1915 年与苏亚雷斯合办商业艺术工作室。",
         "Jorge Barradas, painter and co-founder of a Lisbon studio.",
         [("birth_death", "L608", "乔治·尼科尔森·摩斯·巴拉达斯（Jorge Nicholson Moore Barradas, 1894—1971）"),
          ("contribution_scope", "L612", "乔治·巴拉达斯在1915年创办了里斯本的第一批商业艺术工作室中的一家")],
         section=PT, sub=""),

    card("C7909", "sempre-fixe", "publication", "《始终安全》", "Sempre Fixe", "L614",
         "以特谢拉·科埃略的连环画为特色的葡萄牙讽刺周刊，是新国家时期前后插画与漫画的重要阵地。",
         "Sempre Fixe, the illustrated satirical weekly.",
         [("title_original", "L614", "以爱德华多·特谢拉·科埃略（Eduardo Teixera Coelho, 1919—2005）的连环画为特色的讽刺周刊《始终安全》（Sempre Fixe）"),
          ("contents", "L614", "这些艺术家也设计书籍封面，为商业公司设计海报")],
         section=PT, sub=""),

    card("C7910", "contemporanea", "publication", "《同期》", "Contemporânea", "L614",
         "由建筑师何塞·帕切科任文学与艺术总监的杂志，接替《Orpheu》；帕切科曾为《Orpheu》设计第一期封面。",
         "Contemporânea, the magazine José Pacheco directed.",
         [("title_original", "L614", "建筑师何塞·帕切科（José Pacheco, 1885—1934）担任文学和艺术总监的《同期》（Contemporaneous）杂志"),
          ("editor", "L614", "他曾经为Orpheu设计过第一期封面，后来创办了《同期》作为接替的杂志")],
         section=PT, sub=""),

    card("C7911", "abc-magazine", "publication", "ABC 杂志", "ABC", "L614",
         "共和初年创办的葡萄牙普通杂志，另有面向儿童的 ABC-Zinho，由建筑师太摩与拉莫斯管理。",
         "ABC, the Portuguese general magazine and its children's edition.",
         [("title_original", "L614", "这一时期出版的杂志有普通杂志ABC"),
          ("editor", "L614", "两名建筑师考提奈力·太摩（Cottinelli Telmo, 1897—1948）和曼努埃尔·奥利维拉·拉莫斯（Manuel Oliveira Ramos，生卒不详）管理的儿童杂志ABC-Zinho")],
         section=PT, sub=""),
]
