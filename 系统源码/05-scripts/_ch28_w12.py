# -*- coding: utf-8 -*-
"""第 28 章 · 第 12 批：现代纺织品与美国工业设计的起源（L237—L257）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·纺织品与工业设计起源"

ITEMS = [
    card("C8161", "manhattan-fabric", "work", "「曼哈顿」面料", "Manhattan fabric", "L237",
         "李维斯为 W & J.斯隆家具商店设计的印花棉布，以摩天大楼、桥梁、办公室、汽车、工人、自由女神像乃至电话接线员的拼贴图像传达大都会气息。",
         "Reeves's Manhattan print, a collage of metropolitan life.",
         [("title_original", "L237", "其中有一款“曼哈顿”面料"),
          ("visual_features", "L237", "上面有摩天大楼、桥梁、办公室、汽车、工人、自由女神像甚至电话接线员的拼贴图像"),
          ("what_it_encodes", "L237", "传达了大都会的生活气息")],
         section=US, sub="textile"),

    card("C8162", "american-breath-fabric", "work", "「美国气息」织物", "American Scene fabric", "L237",
         "李维斯为同一商店设计的另一款印花织物，与「曼哈顿」构图相似，图像改为小镇或田园生活；密集拼贴是她许多设计的特点。",
         "Reeves's small-town counterpart to Manhattan.",
         [("title_original", "L237", "设计的另一款印花织物叫作“美国气息”"),
          ("visual_features", "L239", "只是图像是小镇或田园生活")],
         section=US, sub="textile"),

    card("C8163", "w-and-j-sloane", "institution", "W & J.斯隆家具商店", "W & J. Sloane", "L237",
         "纽约家具商店，1930 年聘李维斯为顾问，据其设计制作多款印花棉质面料，是百货／家具零售介入现代纺织设计的渠道。",
         "W & J. Sloane, which commissioned Reeves's prints.",
         [("official_name", "L237", "她成为W & J.斯隆家具商店的顾问"),
          ("collections", "L237", "这家商店根据她的设计制作了几款印花棉质面料")],
         section=US, sub=""),

    card("C8164", "henrietta-reiss", "person", "亨丽埃塔·赖斯", "Henrietta Reiss", "L241",
         "英国纺织品设计师（1889—？），把抽象图案印在丝绸上，同时设计地毯，属 1930 年代在美活跃的女性现代纺织设计师群。",
         "Henrietta Reiss, who printed abstractions on silk.",
         [("birth_death", "L241", "亨丽埃塔·赖斯（Henrietta Reiss，1889—?）"),
          ("occupation", "L241", "她把抽象图案印在丝绸上，同时也设计地毯")],
         section=US, sub=""),

    card("C8165", "marguerite-zorach", "person", "玛格丽特·左拉奇", "Marguerite Zorach", "L241",
         "美国艺术家（1887—1968），曾在巴黎学画，后从事现代纺织品与地毯设计。",
         "Marguerite Zorach, painter turned textile designer.",
         [("birth_death", "L241", "玛格丽特·左拉奇（Marguerite Zorach，1887—1968）"),
          ("education", "L241", "曾在巴黎学习绘画的")],
         section=US, sub=""),

    card("C8166", "hazel-burnham-slaughter", "person", "黑泽尔·伯纳姆·斯劳特", "Hazel Burnham Slaughter", "L241",
         "美国现代纺织品与地毯设计师（1888—1979），与赖斯、左拉奇、德莱顿同属 1930 年代女性设计群体。",
         "Hazel Burnham Slaughter, textile and carpet designer.",
         [("birth_death", "L241", "黑泽尔·伯纳姆·斯劳特（Hazel Burnham Slaughter, 1888—1979）")],
         section=US, sub=""),

    card("C8167", "helen-dryden", "person", "海伦·德莱顿", "Helen Dryden", "L241",
         "美国设计师（1887—1981），涉猎家居用品与汽车内饰，是少数进入工业领域的女性设计师之一。",
         "Helen Dryden, who designed car interiors.",
         [("birth_death", "L241", "海伦·德莱顿（Helen Dryden, 1887—1981）"),
          ("contribution_scope", "L241", "设计过家居用品和汽车内饰")],
         section=US, sub=""),

    card("C8168", "dupont-rayon", "institution", "杜邦-人造丝公司", "DuPont Rayon", "L241",
         "制造人造丝——第一种人造纤维——的杜邦分支，聘卡拉兹、李维斯与戴斯凯等设计实验性人造丝织物，把新材料与设计师网络结合。",
         "DuPont Rayon, which hired designers to experiment with rayon.",
         [("official_name", "L241", "杜邦-人造丝公司"),
          ("institution_type", "L241", "制造各种人造丝——第一种人造纤维的"),
          ("collections", "L241", "雇佣了一些著名的纺织品设计师，如伊隆卡·卡拉兹、露丝·李维斯和唐纳德·戴斯凯，设计制作各种重量和图案的实验性的人造丝织物")],
         section=US, sub=""),

    card("C8169", "stehli-silk", "institution", "斯坦利丝绸公司", "Stehli Silk Corporation", "L243",
         "丝绸企业，1926—1927 年委托摄影家斯坦奇以摄影作品为基础设计丝绸衣料图案，是本章所称「最新颖的纺织品设计」。",
         "Stehli Silk, which commissioned Steichen.",
         [("official_name", "L243", "斯坦利丝绸公司（Stehli Silk Corporation）"),
          ("institution_type", "L243", "委托摄影家爱德华·斯坦奇（Edward Steichen, 1879—1973）在1926年到1927年间完成")],
         section=US, sub=""),

    card("C8170", "steichen-silk-design", "work", "斯坦奇丝绸图案", "Steichen's silk design", "L243",
         "以斯坦奇摄影为基础的丝绸衣料图案，主题为火柴与火柴盒、方糖、樟脑丸、地毯钉、眼镜等平常物品；正面拍摄使实物抽象化，浓重阴影本身成为图案的一部分。",
         "Steichen's photographic patterns for silk.",
         [("title_original", "L243", "这款为丝绸衣料所做的设计，根据斯坦奇的摄影作品完成"),
          ("visual_features", "L243", "主题是一些平常物品，如火柴和火柴盒、方糖、樟脑丸、地毯钉和眼镜"),
          ("what_it_encodes", "L243", "他从正前方拍摄这些物品，使它们以抽象图形的方式呈现出来")],
         section=US, sub="textile"),

    card("C8171", "edward-steichen", "person", "爱德华·斯坦奇", "Edward Steichen", "L243",
         "摄影家（1879—1973），1926—1927 年为斯坦利丝绸公司创作以日常物品为母题的丝绸图案，把摄影的抽象化手法带入纺织品设计。",
         "Edward Steichen, photographer turned pattern designer.",
         [("birth_death", "L243", "爱德华·斯坦奇（Edward Steichen, 1879—1973）"),
          ("occupation", "L243", "委托摄影家爱德华·斯坦奇")],
         section=US, sub=""),

    card("C8172", "calkins-and-holden", "institution", "卡尔金斯&霍尔登广告公司", "Calkins & Holden", "L249",
         "1902 年成立的纽约广告公司，卡尔金斯为联合创始人；1929 年成为第一家设立工业造型部门的广告公司，该部门由阿伦斯领导。",
         "Calkins & Holden, the first agency with an industrial styling department.",
         [("official_name", "L249", "1902年成立的卡尔金斯&霍尔登广告公司（Calkins & Holden）"),
          ("institution_type", "L251", "第一家设立工业造型部门的广告公司")],
         section=US, sub=""),

    card("C8173", "modern-advertising", "publication", "《现代广告》", "Modern Advertising", "L251",
         "卡尔金斯 1905 年的教科书，主张广告不只预告与描述产品，更应唤起消费者对它的需求；其逻辑随后延伸到包装与产品本身的设计。",
         "Calkins's 1905 textbook on advertising.",
         [("title_original", "L251", "在 1905 年出版的教科书《现代广告》中"),
          ("contents", "L251", "卡尔金斯提出，广告应该不仅仅预告和描述产品，它应该有助于唤起消费者对它的需求")],
         section=US, sub="monograph"),

    card("C8174", "beauty-new-business-tool", "publication", "《美丽，新商业工具》", "Beauty, the New Business Tool", "L253",
         "卡尔金斯 1927 年发表于《大西洋周刊》的文章，论述好品位如何从广告传到包装、再传到产品，并要求与公众审美趣味保持一致。",
         "Calkins's 1927 Atlantic article on beauty as a sales tool.",
         [("title_original", "L253", "一篇文章《美丽，新商业工具》"),
          ("publisher", "L253", "《大西洋周刊》"),
          ("contents", "L253", "卡尔金斯描述“好品位如何从广告到包装，从包装到产品上得到传达")],
         section=US, sub=""),

    card("C8175", "beauty-as-original", "term", "「美是原创」", "beauty as original", "L253",
         "卡尔金斯的命题：美应存在于物品本身，而非取自历史样式；他由此反对把图书馆建成希腊神庙、把火车站建成文艺复兴宫殿，并主张好设计应代表时代的美学精神。",
         "Beauty must reside in the object itself, not in borrowed styles.",
         [("term_original", "L253", "“美是原创，”他写道，“它应存在于物品本身。”"),
          ("definition", "L253", "他赞成现代产品造型，反对采用历史风格的普遍惯例"),
          ("scope_note", "L253", "他坚信一个好设计应该代表“时代的美学精神”")],
         section=US, sub=""),

    card("C8176", "joseph-sinel", "person", "约瑟夫·西奈尔", "Joseph Sinel", "L255",
         "新西兰移民插画家（1889—1975），1918 年赴美，可能是第一位把自己的服务定义为「工业设计」的人（当时指广告中的工业产品绘画），并实际为制造商设计产品，使美国工业设计植根于艺术与插画。",
         "Joseph Sinel, possibly the first to call his work industrial design.",
         [("birth_death", "L255", "约瑟夫·西奈尔（Joseph Sinel, 1889—1975）"),
          ("contribution_scope", "L255", "可能是第一位将自己的服务定义为“工业设计”的设计师"),
          ("occupation", "L255", "1918年从新西兰移民到美国的插画家")],
         section=US, sub=""),

    card("C8177", "norman-bel-geddes", "person", "诺曼·贝尔·盖迪斯", "Norman Bel Geddes", "L255",
         "美国舞台设计师出身的工业设计师（1893—1958），曾与雷恩哈德合作，以宏大布景见长；其戏剧天赋既成就了他构思远景的能力，也带来「不实际」的名声。1932 年著《地平线》倡导流线型。",
         "Norman Bel Geddes, stage designer and prophet of streamlining.",
         [("birth_death", "L255", "贝尔·盖迪斯（Bel Geddes, 1893—1958）"),
          ("occupation", "L255", "开始是一位舞台设计师"),
          ("critique", "L255", "同时也导致他得到“不实际”和不能为制造商的问题带来可靠解决方案的名声")],
         section=US, sub=""),

    card("C8178", "henry-dreyfuss", "person", "亨利·德雷夫斯", "Henry Dreyfuss", "L257",
         "美国工业设计师（1904—1972），曾在贝尔·盖迪斯手下任舞台设计师；与盖迪斯不同，他更重视制造商客户的需求，拒绝简单风格方案，强调产品功能。",
         "Henry Dreyfuss, the functionalist of the first generation.",
         [("birth_death", "L257", "亨利·德雷夫斯（Henry Dreyfuss, 1904—1972）"),
          ("contribution_scope", "L257", "他更愿意考虑制造商客户的需求，拒绝简单的风格方案，重视产品的功能")],
         section=US, sub=""),
]
