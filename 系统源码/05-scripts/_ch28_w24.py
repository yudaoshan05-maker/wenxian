# -*- coding: utf-8 -*-
"""第 28 章 · 第 24 批：通用的多元化与克莱斯勒（L465—L489）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·职业化与汽车"

ITEMS = [
    card("C8338", "frigidaire", "institution", "弗瑞吉戴尔", "Frigidaire", "L465",
         "通用 1919 年收购的冰箱企业，斯隆斥重金改进其冷冻系统，使通用在厨房家电市场另有一席之地。",
         "Frigidaire, GM's refrigerator maker.",
         [("official_name", "L465", "通用收购了生产冰箱的弗瑞吉戴尔（Frigidaire）公司"),
          ("collections", "L465", "阿尔弗雷德·斯隆斥重金改进冰箱的冷冻系统")],
         section=US, sub=""),

    card("C8339", "yellow-coach", "institution", "黄色车身制造公司", "Yellow Coach", "L467",
         "通用 1925 年取得所有权的客车车身企业，为制造公交车的黄色汽车公司之分支。",
         "Yellow Coach, GM's bus-body subsidiary.",
         [("official_name", "L467", "通用汽车取得了“黄色车身制造公司”的所有权"),
          ("parent_institution", "L467", "这是制造公交车的“黄色汽车公司”的分支机构")],
         section=US, sub=""),

    card("C8340", "national-city-lines", "institution", "国家城市道路公司", "National City Lines", "L467",
         "1936 年由通用、费尔斯通、加利福尼亚标准石油与菲利普石油合组的持股公司，在 45 个城市买下 100 多项有轨电车系统，随后拆除并换上通用公交车。",
         "NCL, the holding company that replaced streetcars with buses.",
         [("official_name", "L467", "组建了一家持股公司——“国家城市道路”公司（简称“NCL”）"),
          ("collections", "L467", "NCL在45个城市购买了100多项有轨电车系统")],
         section=US, sub=""),

    card("C8341", "streetcar-conspiracy", "concept", "有轨电车阴谋", "the streetcar conspiracy", "L467",
         "联邦政府 1949 年指控 NCL 密谋以汽-柴油公交车取代电力交通工具；反对者则质疑，部分有轨电车公司在没有 NCL 干预的情况下也转向了公共汽车。",
         "The charge that GM conspired to kill the streetcar.",
         [("thesis", "L467", "虽然联邦政府1949年指控NCL密谋用汽-柴油公交车取代电力交通工具"),
          ("critique", "L467", "但这项决定的反对者还质疑是否有些有轨电车公司在没有NCL的干预下也转向了公交汽车")],
         section=US, sub=""),

    card("C8342", "electro-motive", "institution", "通用汽车电-动势分公司", "Electro-Motive", "L469",
         "通用 1930 年购入轨道车制造商电动势公司与温顿发动机公司后合并而成；1937 年起其造型部为铁路设计喷涂主题，深刻影响流线型火车时代的彩色装饰艺术外观。",
         "Electro-Motive, whose styling department coloured the streamliners.",
         [("official_name", "L469", "两家公司被重新命名为通用汽车电-动势分公司"),
          ("collections", "L469", "1937年起，通用的这个分公司的造型部为火车设计了喷涂主题")],
         section=US, sub=""),

    card("C8343", "walter-chrysler", "person", "沃尔特·克莱斯勒", "Walter Chrysler", "L471",
         "美国汽车企业家（1875—1950），铁路机械工程师出身，1911 年入别克并使日产量从 40 辆升至 500 辆；1925 年创办克莱斯勒公司，1928 年设艺术与色彩部。",
         "Walter Chrysler, from railway shops to his own motor company.",
         [("birth_death", "L471", "沃尔特·克莱斯勒（Walter Chrysler, 1875—1950）"),
          ("occupation", "L471", "克莱斯勒最初是一位铁路行业的机械工程师"),
          ("contribution_scope", "L471", "最终使别克汽车的产量从一天40辆上升到500辆")],
         section=US, sub=""),

    card("C8344", "chrysler-corporation", "institution", "克莱斯勒公司", "Chrysler Corporation", "L471",
         "美国第三大汽车公司，1925 年由克莱斯勒创办；先以「克莱斯勒6」立足，继而推出帝王、普利茅斯、迪索托并收购道奇，形成与通用各价格段对位的产品线。",
         "Chrysler, the third of the big three.",
         [("official_name", "L471", "1925年创办的克莱斯勒公司"),
          ("institution_type", "L477", "克莱斯勒具有了和通用汽车的各个价格段车型竞争的产品线")],
         section=US, sub=""),

    card("C8345", "three-musketeers", "term", "「三个火枪手」", "the Three Musketeers", "L473",
         "泽伯、斯克尔顿与布里尔的合称，1920 年离开斯图特贝克自组 ZSB 工程公司；其原型车即克莱斯勒6 的技术来源。",
         "Zeder, Skelton and Breer, the engineering trio behind Chrysler.",
         [("term_original", "L473", "这三人被合称为“三个火枪手”"),
          ("definition", "L473", "他们1920年离开斯图特贝克，组建了泽伯-斯克尔顿-布里尔工程公司（缩写为ZSB）")],
         section=US, sub=""),

    card("C8346", "zsb-engineering", "institution", "ZSB 工程公司", "ZSB Engineering", "L473",
         "泽伯-斯克尔顿-布里尔三人 1920 年创办的工程公司，其汽车所有权后来被克莱斯勒买下，成为克莱斯勒公司产品的技术起点。",
         "ZSB, the engineering firm Chrysler bought outright.",
         [("official_name", "L473", "泽伯-斯克尔顿-布里尔工程公司（缩写为ZSB）"),
          ("collections", "L473", "当沃尔特·克莱斯勒转去马克斯韦尔，他买下了ZSB以及他们开发的汽车的所有权")],
         section=US, sub=""),

    card("C8347", "carl-breer", "person", "卡尔·布里尔", "Carl Breer", "L473",
         "美国汽车工程师（1883—1970），「三个火枪手」之一，最早提出克莱斯勒「气流」车的概念，并率团队完成其空气动力学车身与钢质车架等技术革新。",
         "Carl Breer, father of the Airflow.",
         [("birth_death", "L473", "卡尔·布里尔（Carl Breer, 1883—1970）"),
          ("contribution_scope", "L487", "沃尔特·克莱斯勒购买的ZSB工程公司的“三个火枪手”之一的卡尔·布里尔，最初提出了它的概念")],
         section=US, sub=""),

    card("C8348", "fred-zeder", "person", "弗莱德·M.泽伯", "Fred M. Zeder", "L473",
         "美国汽车工程师（1886—1951），「三个火枪手」之一，随克莱斯勒转入马克斯韦尔与克莱斯勒公司。",
         "Fred Zeder, one of Chrysler's three engineers.",
         [("birth_death", "L473", "弗莱德·M.泽伯（Fred M. Zeder, 1886—1951）")],
         section=US, sub=""),

    card("C8349", "chrysler-six", "work", "「克莱斯勒6」", "Chrysler Six", "L473",
         "ZSB 的首款原型车，1924 年由马克斯韦尔投放市场，售出 32000 辆；以高压缩比发动机与四轮液压刹车等技术领先，时速 70 迈，效率可与价格五倍的达森伯格相比。",
         "The Chrysler Six, technically ahead of its rivals.",
         [("title_original", "L473", "他们的第一款原型车，以“克莱斯勒”的名字命名，叫作“克莱斯勒6”"),
          ("visual_features", "L473", "它有许多技术上的创新，例如高压缩比发动机和四轮液压刹车"),
          ("what_it_encodes", "L475", "它能达到70迈/小时的高速，仅仅低于价格是它两倍的帕卡德汽车")],
         section=US, sub=""),

    card("C8350", "chrysler-building", "building", "克莱斯勒大楼", "Chrysler Building", "L479",
         "克莱斯勒在纽约兴建的公司大楼，曾短暂为世界最高建筑，直至被帝国大厦超过；以装饰艺术语言融入汽车特征——角上的镀铬鹰取自 1929 年车型引擎盖装饰，高层角饰取自同车轮毂罩，最醒目的是钢覆层七层同心圆加三角造型的阶梯状皇冠。",
         "The Chrysler Building, a car company's art-deco tower.",
         [("building_type", "L479", "在较短的一段时期内，它是世界最高建筑"),
          ("structure", "L479", "这种装饰艺术风格加入了克莱斯勒汽车上的一些特征"),
          ("material", "L479", "它包括由钢覆层做成的七层同心圆，上面覆盖着三角造型")],
         section=US, sub=""),

    card("C8351", "william-van-alen", "person", "威廉姆·凡·艾伦", "William Van Alen", "L479",
         "美国建筑师（1883—1954），学传统美术出身，在克莱斯勒大厦改用现代主义语言。",
         "William Van Alen, who turned modernist for Chrysler.",
         [("birth_death", "L479", "威廉姆·凡·艾伦（William Van Alen, 1883—1954）"),
          ("contribution_scope", "L479", "但在克莱斯勒大厦他采用了现代主义的语言")],
         section=US, sub=""),

    card("C8352", "chrysler-art-and-colour", "institution", "克莱斯勒艺术与色彩部", "Chrysler Art and Colour Section", "L481",
         "克莱斯勒 1928 年设立的造型办公室，名仿通用；但设计师牢牢受工程师支配，最初只负责装饰细节、内饰与整理装饰，外车身主要由克拉克领导的车身工程师设计。",
         "Chrysler's styling office, subordinate to engineering.",
         [("official_name", "L481", "1928年成立了自己的造型办公室，并且起了相似的名字——克莱斯勒艺术与色彩部"),
          ("institution_type", "L481", "克莱斯勒的设计师牢牢地在工程师的控制下，最初主要负责装饰细节、内饰和整理装饰")],
         section=US, sub=""),

    card("C8353", "raymond-dietrich", "person", "雷蒙德·迪特里希", "Raymond Dietrich", "L481",
         "美国车身设计师（1894—1980），勒巴伦-克罗斯尔公司合伙人、「勒奥·皇家8号」设计者；1932 年入克莱斯勒，1935 年接管艺术与色彩部，因无法克服车身工程师的影响于 1940 年离职。",
         "Raymond Dietrich, who could not outrank Chrysler's engineers.",
         [("birth_death", "L481", "雷蒙德·迪特里希（Raymond Dietrich, 1894—1980）"),
          ("occupation", "L481", "1932年，沃尔特·克莱斯勒聘请了"),
          ("contribution_scope", "L485", "1935年亨德森离职后，他接管了“艺术与色彩部”")],
         section=US, sub=""),

    card("C8354", "wind-tunnel-design", "concept", "风洞试验驱动的车身", "wind-tunnel body design", "L487",
         "「气流」车的设计依据：测试证明传统盒子形车身空气动力学效率不高，工程师遂改为带曲线前端、圆形格栅与凹陷车大灯的流线型车身，并以钢质车架取代木结构、以新悬架把后座移到后桥之前。",
         "The Airflow was shaped in a wind tunnel, not a studio.",
         [("thesis", "L487", "“气流”车被宣传为一款流线型汽车，并且它的设计实际上是基于一系列风洞试验"),
          ("context", "L487", "测试很快证明传统的盒子形车身在空气动力学方面效率不高")],
         section=US, sub=""),

    card("C8355", "airflow-failure", "concept", "「气流」的商业失败", "the Airflow's commercial failure", "L489",
         "整合大量技术革新的「气流」车商业失败：流线造型超前于公众趣味，早期制造缺陷又降低接受度；其后果是克莱斯勒 1930 年代后期造型转趋保守，艺术与色彩部维持小规模并受工程部否决权约束。",
         "Why the most advanced car of 1934 failed.",
         [("thesis", "L489", "它整合了大量的技术革新，但在商业上却是失败的"),
          ("cause", "L489", "它的流线型设计太超前于公众趣味，销售并不理想"),
          ("result", "L489", "部分上由于“气流”车不太成功，克莱斯勒汽车的造型在20世纪30年代后期趋于保守")],
         section=US, sub=""),
]
