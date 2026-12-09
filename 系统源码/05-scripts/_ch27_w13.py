# -*- coding: utf-8 -*-
"""第 27 章 · 第 13 批：德国·赫伯特·拜耶与纳粹展览（L441—L450）。"""
import _chapter_util as U

U.CHAPTER = "ch27"
U.CHAPTER_ZH = "意大利、德国、苏联和葡萄牙"
U.VERSION = "1.4.0"
from _chapter_util import card

EX = "德国·展览与宣传"

ITEMS = [
    card("C7830", "herbert-bayer", "person", "赫伯特·拜耶", "Herbert Bayer", "L441",
         "包豪斯出身的平面设计师，1928 年离校后任《时尚》德国版艺术总监，后入多兰德工作室柏林分部直至 1938 年赴美；在广告中脱离「新版式」的严格表现，转向照片蒙太奇与超现实图像。",
         "Herbert Bayer, Bauhaus graphic designer turned exhibition and advertising designer.",
         [("contribution_scope", "L441", "1928年拜耶离开包豪斯后，短暂担任过《时尚》杂志德国版的艺术总监"),
          ("representative_works", "L441", "将照片蒙太奇和超现实主义图像用于一些广告和封面设计中"),
          ("education", "L441", "特·拜耶，他一直创作现代广告和出版物")],
         section=EX, sub=""),

    card("C7831", "die-neue-linie", "publication", "《新线条》", "Die Neue Linie", "L443",
         "时尚杂志，为多兰德工作室最重要客户之一；拜耶以艺术总监身份设计其封面与页面布局。",
         "Die Neue Linie, the fashion magazine Bayer art-directed.",
         [("title_original", "L443", "多兰德工作室最重要的客户之一是一本时尚杂志《新线条》（The New Line）"),
          ("editor", "L443", "作为艺术总监，拜耶设计了封面和页面布局")],
         section=EX, sub=""),

    card("C7832", "germany-people-work", "event", "德国人民—德国工作", "Deutschland: Mensch und Werk", "L445",
         "1934 年由拜耶设计的展览，为「三部曲」之首；在展示德国现代工业产品的背景上用照片拼贴作文化叙事，并有格罗皮乌斯、施密特、瑞克、米斯等包豪斯旧人协助。",
         "The 1934 exhibition Deutschland: Mensch und Werk, first of Bayer's trilogy.",
         [("date", "L445", "包括1934年的“德国人民—德国工作”，1935年的“生命的奇迹”和1936年的“德国展览”"),
          ("participants", "L445", "拜耶得到了包豪斯前教师沃尔特·格罗皮乌斯、朱斯特·施密特、莉莉·瑞克和米斯·凡·德·罗等设计师的帮助"),
          ("result", "L445", "这次展览在展示德国现代工业产品的背景上，使用照片拼贴进行文化叙事")],
         section=EX, sub=""),

    card("C7833", "miracles-of-life", "event", "生命的奇迹", "Wunder des Lebens", "L445",
         "1935 年由拜耶设计的展览，「三部曲」之二。",
         "Wunder des Lebens, the second of Bayer's exhibition trilogy.",
         [("date", "L445", "1935年的“生命的奇迹”"),
          ("participants", "L443", "1933年到1938年期间，他还设计了许多展览")],
         section=EX, sub=""),

    card("C7834", "deutschland-ausstellung", "event", "德国展览", "Deutschland Ausstellung", "L445",
         "1936 年由拜耶设计的「三部曲」之三；目录封面以德国地图置于地球顶端、时区线聚敛于边界一点，暗示帝国意志。",
         "The 1936 Deutschland exhibition, last of Bayer's trilogy.",
         [("date", "L445", "1936年的“德国展览”"),
          ("result", "L445", "第三次“德国展”的目录通过展现一张在地球顶部的德国地图，地球上标志时区划分的线聚敛到边界上的一点，暗示了德国的帝国意志"),
          ("source_basis", "L445", "目录文字，配着描绘纳粹领导下的德国日常生活各个方面的蓝色和棕色着色照片")],
         section=EX, sub=""),

    card("C7835", "nazi-exhibition-strategy", "concept", "纳粹展览的现代—传统策略", "Nazi exhibition strategy", "L445",
         "纳粹按项目目的在现代与传统设计之间策略性游移：拜耶所设计的展览外观可以很现代，内容却承载传统民族主义价值；宣传机构介入规划，确保信息统一。",
         "The Nazis' tactical oscillation between modern form and traditionalist content.",
         [("thesis", "L445", "许多展览采用的现代主义装饰手法表明，纳粹根据项目目的，战略性地在现代和传统设计之间游移"),
          ("context", "L443", "虽然，这些展览声称的目的是促进德国贸易和工业"),
          ("influence", "L443", "这些组织参与展览规划，清楚表明了所有展览的目的都是传递宣传信息")],
         section=EX, sub=""),

    card("C7836", "kitchen-exhibition", "event", "厨房——妇女的领域", "Die Küche", "L450",
         "纳粹举办的以厨房为主题的展览，把家务技术与妇女角色纳入宣传框架。",
         "The Nazi 'Kitchen' exhibition framing women's sphere.",
         [("date", "L450", "纳粹举办的其他展览还包括“厨房——妇女的领域”展和“工作中的国家”展"),
          ("cause", "L450", "这些展览作为宣传媒介被证明非常有效")],
         section=EX, sub=""),

    card("C7837", "eternal-jew", "event", "永恒的犹太人", "Der ewige Jude", "L450",
         "1937 年纳粹举办的妖魔化展览，海报描绘典型的犹太放债人形象，是宣传机器制造敌人的典型。",
         "The 1937 antisemitic exhibition Der ewige Jude.",
         [("date", "L450", "如1937年举办的“永恒的犹太人”展和“布尔什维克主义”展"),
          ("result", "L450", "“永恒的犹太人”展的海报描绘了典型的犹太放债人")],
         section=EX, sub=""),

    card("C7838", "bolshevism-exhibition", "event", "布尔什维克主义展", "Bolshevism exhibition", "L450",
         "1937 年纳粹举办的妖魔化展览，海报把布尔什维克画成用毛腿缠住地球的嗜血蜘蛛。",
         "The 1937 anti-Bolshevik exhibition.",
         [("date", "L450", "另外几个展览则是妖魔化德国的敌人"),
          ("result", "L450", "而“布尔什维克主义”展的海报中的布尔什维克被描绘为嗜血的蜘蛛，试图用毛茸茸的腿包住整个地球")],
         section=EX, sub=""),

    card("C7839", "nazi-exhibition-technique", "concept", "纳粹展览的沉浸式展陈", "immersive exhibition technique", "L450",
         "以魔幻灯光、巨幅照片与实物把观众包围，制造整体侵入式氛围，使主办方价值观在感官层面被接受；史家认定这套展陈作为宣传媒介极为有效。",
         "The immersive display technique that made Nazi exhibitions effective propaganda.",
         [("thesis", "L450", "设计师创造了一种整体的侵入式的氛围"),
          ("context", "L450", "公众被魔幻的灯光、巨大的照片和实物所包围"),
          ("influence", "L450", "它们有力的展示方式突出了主办方的价值观")],
         section=EX, sub=""),

    card("C7840", "arbeitende-nation", "event", "工作中的国家", "Arbeitende Nation", "L450",
         "纳粹大型展览，宣传四年经济计划与经济自给，呼吁公众购买德国商品。",
         "The 'Working Nation' exhibition promoting autarky and German goods.",
         [("date", "L450", "“工作中的国家”展，后者是一次大型展览"),
          ("cause", "L450", "宣传了纳粹的经济自给自足的四年经济计划，呼吁公众购买德国商品")],
         section=EX, sub=""),
]
