# -*- coding: utf-8 -*-
"""第 27 章 · 第 18 批：葡萄牙·新国家体制与宣传设计（L619—L650）。"""
import _chapter_util as U

U.CHAPTER = "ch27"
U.CHAPTER_ZH = "意大利、德国、苏联和葡萄牙"
U.VERSION = "1.4.0"
from _chapter_util import card

NE = "葡萄牙·新国家体制"

ITEMS = [
    card("C7912", "salazar", "person", "安东尼奥·德·奥利维拉·萨拉查", "António de Oliveira Salazar", "L621",
         "葡萄牙经济学家与独裁者，1928 年任财政部长、1932 年任首相，铁腕统治至 1968 年；1933 年新宪法后建立「新国家体制」并把殖民地纳入帝国版图。",
         "Salazar, Portugal's economist-dictator from 1932 to 1968.",
         [("birth_death", "L621", "1932年，安东尼奥·德·奥利维拉·萨拉查（Antônio de Oliveira Salazar）担任葡萄牙首相，铁腕统治这个国家直至1968年"),
          ("occupation", "L621", "萨拉查是一名经济学家"),
          ("contribution_scope", "L621", "1928年当他被军政府指定为财政部长后，给葡萄牙混乱的经济带来了秩序")],
         section=NE, sub=""),

    card("C7913", "estado-novo", "term", "新国家体制", "Estado Novo", "L621",
         "萨拉查 1933 年新宪法批准后建立的政治体制，把殖民地纳入更大的葡萄牙帝国版图；以审查、镇压、青年团体、教育改革与庆典塑造稳定富饶帝国的形象。",
         "Estado Novo, Salazar's corporatist regime after 1933.",
         [("term_original", "L621", "建立了“新国家体制”"),
          ("definition", "L621", "1933年在新宪法获得批准后，继续将这些殖民地纳入一个更大的葡萄牙帝国版图中"),
          ("scope_note", "L623", "因而制定了审查和镇压的计划，确保不再有反对之声")],
         section=NE, sub=""),

    card("C7914", "spn", "institution", "国家宣传秘书处", "SPN", "L625",
         "1933 年萨拉查建立的宣传机构，由费罗主管；1944 年改组为 SNI（信息、流行文化和旅游秘书处），统辖展览、海报与出版物。",
         "The National Secretariat of Propaganda, later SNI.",
         [("official_name", "L625", "1933年他建立了“国家宣传秘书处”，任命文化批评家安东尼奥·费罗（Antonio Ferro, 1895—1956）担任主管"),
          ("institution_type", "L625", "1944年他担任了“国家宣传秘书处”的领导，这个组织被重新命名为SNI（信息、流行文化和旅游秘书处）")],
         section=NE, sub=""),

    card("C7915", "antonio-ferro", "person", "安东尼奥·费罗", "António Ferro", "L625",
         "文化批评家（1895—1956），1933 年起主管国家宣传秘书处；文化现代主义者兼坚定国家主义者，崇拜墨索里尼，把大型展览与海报当作宣传国家意志的工具。",
         "António Ferro, the modernist critic who ran Salazar's propaganda.",
         [("birth_death", "L627", "虽然费罗开始是一位文化现代主义者，但是他也是一名坚定的国家主义者"),
          ("contribution_scope", "L629", "费罗成为了葡萄牙现代设计的主要提倡者"),
          ("representative_works", "L627", "费罗崇拜墨索里尼，向意大利法西斯学习，将大型展览作为向公众宣传国家意志的一种工具")],
         section=NE, sub=""),

    card("C7916", "sni", "institution", "信息、流行文化和旅游秘书处", "SNI", "L625",
         "1944 年由「国家宣传秘书处」改组而成的机构，继续统合宣传、民俗展示与旅游推广。",
         "SNI, the renamed propaganda secretariat of 1944.",
         [("official_name", "L625", "SNI（信息、流行文化和旅游秘书处）"),
          ("institution_type", "L625", "这个组织被重新命名为SNI")],
         section=NE, sub=""),

    card("C7917", "fred-kradolfer", "person", "弗雷德·克罗多尔夫", "Fred Kradolfer", "L629",
         "瑞士海报艺术家（1903—1968），1924 年移居里斯本，把欧洲海报设计方法带入以插画与纯艺术为传统的葡萄牙；为 1937 年巴黎葡萄牙馆作海报，取非洲妇女头像构图。",
         "Fred Kradolfer, the Swiss poster artist who modernised Portuguese design.",
         [("birth_death", "L629", "刚移民到葡萄牙的瑞士海报艺术家弗雷德·克罗多尔夫（Fred Kradolfer, 1903—1968）"),
          ("contribution_scope", "L629", "他将一种复杂的欧洲海报设计方法带到缺乏设计方法的葡萄牙"),
          ("representative_works", "L629", "这些技巧在他为1937年巴黎国际展览上的葡萄牙展厅创作的海报设计上表现了出来")],
         section=NE, sub=""),

    card("C7918", "paris-1937-portugal", "event", "1937 年巴黎展葡萄牙馆", "Portuguese pavilion, Paris 1937", "L629",
         "1937 年巴黎国际展览的葡萄牙展厅，克罗多尔夫为其设计海报：以非洲妇女头像配方形字体显示帝国形象，方框兼作妇女颈项。",
         "The Portuguese pavilion at the 1937 Paris exhibition.",
         [("date", "L629", "为1937年巴黎国际展览上的葡萄牙展厅创作的海报设计"),
          ("participants", "L641", "1937年在巴黎、1939年在纽约和旧金山等海外展览中的葡萄牙展位"),
          ("result", "L629", "为了显示葡萄牙的帝国形象，克罗多尔夫选择了一名非洲妇女的头像")],
         section=NE, sub=""),

    card("C7919", "arta-studio", "institution", "ARTA 工作室", "ARTA", "L634",
         "克罗多尔夫加入的里斯本设计工作室，其后他又与罗恰的 ETP 合作。",
         "ARTA, the Lisbon studio Kradolfer joined.",
         [("official_name", "L634", "克罗多尔夫加入了“ARTA工作室”"),
          ("institution_type", "L634", "随后与1936年建立了里斯本第一家广告公司的海报艺术家和展示设计师何塞·罗恰（José Rocha, 1907—1982）合作")],
         section=NE, sub=""),

    card("C7920", "jose-rocha", "person", "何塞·罗恰", "José Rocha", "L634",
         "海报艺术家与展示设计师（1907—1982），1936 年建立里斯本第一家广告公司并命名为 ETP（技术广告工作室）。",
         "José Rocha, founder of Lisbon's first advertising agency.",
         [("birth_death", "L634", "海报艺术家和展示设计师何塞·罗恰（José Rocha, 1907—1982）"),
          ("contribution_scope", "L636", "除了克罗多尔夫，费罗的宣传团队还有何塞·罗恰和艺术家贝尔纳多·马克斯")],
         section=NE, sub=""),

    card("C7921", "etp-lisbon", "institution", "ETP 技术广告工作室", "ETP Lisbon", "L634",
         "罗恰 1936 年创办的里斯本广告公司，与卡德维拉在波尔图的 ETP 同缩写；克罗多尔夫在此创作从海报到包装的大量广告。",
         "ETP Lisbon, Rocha's advertising studio.",
         [("official_name", "L634", "罗恰将这家广告公司起名为ETP（“技术广告工作室”）"),
          ("collections", "L634", "克罗多尔夫为ETP广告公司工作期间，创作了从海报到包装的大量广告")],
         section=NE, sub=""),

    card("C7922", "maria-keil", "person", "玛丽亚·凯尔", "Maria Keil", "L636",
         "葡萄牙艺术家（1914—2012），与罗恰工作室协作，参与宣传秘书处的展览与平面设计。",
         "Maria Keil, artist associated with Rocha's studio.",
         [("birth_death", "L636", "以及与何塞·罗恰的工作室也有联系的玛丽亚·凯尔（Maria Keil, 1914—2012）"),
          ("contribution_scope", "L636", "费罗的团队设计了许多项目，包括展厅、出版物和海报宣传")],
         section=NE, sub=""),

    card("C7923", "paulo-ferreira", "person", "保罗·费雷拉", "Paulo Ferreira", "L636",
         "葡萄牙艺术家（1911—1999），为《葡萄牙流行艺术图像》绘制插图并设计版式。",
         "Paulo Ferreira, illustrator of the popular-art volume.",
         [("birth_death", "L636", "保罗·费雷拉（Paulo Ferreira, 1911—1999）"),
          ("contribution_scope", "L636", "这本书中的插图由保罗·费雷拉绘制，他还设计了版式")],
         section=NE, sub=""),

    card("C7924", "imagens-da-arte-popular", "publication", "《葡萄牙流行艺术图像》", "Imagens da Arte Popular Portuguesa", "L636",
         "1937 年由宣传秘书处在法国出版的民俗图册，费罗在导言中提出「葡萄牙民俗的大型生活博物馆」，费雷拉绘插图并设计版式。",
         "The 1937 popular-art volume issued by the propaganda secretariat.",
         [("title_original", "L636", "1937年，“宣传秘书处”出版《葡萄牙流行艺术图像》并在法国发行"),
          ("contents", "L636", "在介绍中，费罗提到了“葡萄牙民俗的大型生活博物馆”")],
         section=NE, sub=""),

    card("C7925", "bernardo-marques", "person", "贝尔纳多·马克斯", "Bernardo Marques", "L636",
         "葡萄牙艺术家，费罗宣传团队成员，为《葡萄牙》一书设计封面。",
         "Bernardo Marques, cover designer of the Portugal volume.",
         [("occupation", "L636", "艺术家贝尔纳多·马克斯"),
          ("representative_works", "L636", "民间艺术的主题还被用于另一本书《葡萄牙》，它的封面由贝尔纳多·马克斯设计")],
         section=NE, sub=""),

    card("C7926", "portuguese-colonial-exhibition", "event", "葡萄牙殖民展", "Portuguese Colonial Exhibition", "L641",
         "1934 年在波尔图举办，是费罗推动的一系列大型展览之首，其后为 1936 年「庆祝国家革命展」与 1937 年「葡萄牙世界扩张大会」展。",
         "The 1934 Porto colonial exhibition, first of Ferro's shows.",
         [("date", "L641", "最先开始的展会是1934年在波尔图举办的“葡萄牙殖民展”"),
          ("cause", "L641", "这一系列展会的最高潮是1940年举办的盛大的“葡萄牙世界博览会”"),
          ("result", "L641", "接着是1936年的“庆祝国家革命展”，以及1937年的“葡萄牙世界扩张大会”展")],
         section=NE, sub=""),

    card("C7927", "portuguese-world-exposition", "event", "葡萄牙世界博览会", "Portuguese World Exhibition", "L643",
         "1940 年里斯本世博会，纪念建国至复国五百年；以历史而非未来为主，把殖民帝国的建立叙述为史诗过去的必然结果，灵感部分来自 1932 年罗马法西斯革命展。",
         "The 1940 Lisbon World Exhibition.",
         [("date", "L643", "宣传秘书处最耗费心力的项目是1940年的“葡萄牙世界博览会”"),
          ("result", "L643", "它的目的是在国家的历史成就和它的现在之间创造一种无间隙的连续性"),
          ("cause", "L643", "虽然，1932年罗马的“法西斯革命展”也试图为法西斯政党构建一种历史性的叙事")],
         section=NE, sub=""),

    card("C7928", "cotinelli-telmo", "person", "考提尼力·特尔莫", "Cottinelli Telmo", "L645",
         "葡萄牙建筑师（1897—1948），执导葡萄牙第一部有声电影《里斯本之歌》，协助设计 1940 年世博会诸馆。",
         "Cottinelli Telmo, architect and director of Portugal's first sound film.",
         [("birth_death", "L645", "建筑师考提尼力·特尔莫（Cotinelli Telmo）"),
          ("contribution_scope", "L645", "的协助下，展厅囊括了所有葡萄牙的展位")],
         section=NE, sub=""),
]
