# -*- coding: utf-8 -*-
"""第 26 章 · 第 5 批：挪威（L150—L165）。"""
import _chapter_util as U

U.CHAPTER = "ch26"
U.CHAPTER_ZH = "斯堪的纳维亚"
U.VERSION = "1.4.0"
from _chapter_util import card

NO = "挪威"

ITEMS = [
    card("C7526", "norsk-brukskunst", "institution", "挪威工艺和设计协会", "Landsforbundet Norsk Brukskunst", "L152",
         "1918 年成立的挪威设计组织，以展览、出版物与产业合作成为两次大战之间设计辩论的主要论坛，初期路线接近瑞典波尔森的社会纲领。",
         "The Norwegian Society of Crafts and Design (1918), the main forum for interwar design debate.",
         [("official_name", "L152", "挪威工艺和设计协会（Landsforbundet Norsk Brukskunst）"),
          ("description", "L154", "通过展览、出版物和与工业并行等手段，挪威工艺和设计协会成为战争期间设计辩论的重要论坛"),
          ("active_period", "L154", "最初，挪威应用艺术协会支持类似于瑞典雷格尔·波尔森的项目")],
         section=NO, sub=""),

    card("C7527", "jacob-tostrup-prytz", "person", "雅各布·托斯特普·普莱茨", "Jacob Tostrup Prytz", "L154",
         "挪威协会副主席（1886—1962），创办雅各布·托斯特普公司销售家居用品与金银首饰，为协会工作约三十年。",
         "Jacob Tostrup Prytz, vice-chairman of the Norwegian society and head of Jacob Tostrup.",
         [("occupation", "L154", "副主席是雅各布·托斯特普·普莱茨（Jacob Tostrup Prytz, 1886—1962）先生"),
          ("contribution_scope", "L154", "此外普莱茨为挪威应用艺术协会（Landsforbundet Norsk Brukskunst）工作了约30年")],
         section=NO, sub=""),

    card("C7528", "new-home-exhibition-1920", "event", "「新家」展览", "New Home exhibition, 1920", "L154",
         "挪威协会 1920 年组织的展览，呈现低花费的家庭环境，效法瑞典数年前的同类展览。",
         "The 1920 'New Home' exhibition of the Norwegian society.",
         [("date", "L154", "1920年，协会组织名为“新家”展览以呈现低花费的家庭环境"),
          ("cause", "L154", "不禁使人想起瑞典在几年前也曾办过类似的展览")],
         section=NO, sub=""),

    card("C7529", "prydkunstnerlaget", "institution", "装饰艺术家联合协会", "Prydkunstnerlaget", "L154",
         "1929 年一批以工艺为取向的艺术家脱离挪威协会另立的团体，以本土传统对抗新古典主义，批判批量产品的匿名质量。",
         "Prydkunstnerlaget, the 1929 breakaway of craft-oriented Norwegian artists.",
         [("official_name", "L154", "1929年，一群以工艺为向导的艺术家脱离挪威应用艺术协会并创办新的团体——装饰艺术家联合协会（Prydkunstnerlaget）"),
          ("description", "L154", "该团体批判大批量产品的匿名质量，并试图将设计重置回工艺品中")],
         section=NO, sub=""),

    card("C7530", "brukskunstnerlaget", "institution", "应用艺术家协会", "Brukskunstnerlaget", "L154",
         "1931 年起改称的团体名，同年成为挪威工艺和设计协会的下属单位，标志工艺派对现代主义的收编。",
         "Brukskunstnerlaget, the renamed group that became a subunit of the Norwegian society in 1931.",
         [("official_name", "L154", "从1931年起，这一团体被称为应用艺术家协会（Brukskunstnerlaget）"),
          ("parent_institution", "L154", "并于同年成为挪威应用艺术协会（Landsforbundet Nandsk Brukskunst）的下属单位")],
         section=NO, sub=""),

    card("C7531", "herman-munthe-kaas", "person", "赫曼·蒙西-卡斯", "Herman Munthe-Kaas", "L156",
         "挪威家具设计师（1890—1977），挪威罕见的现代主义家具实践者，其 F-17 椅沿用布鲁尔切斯卡椅框架并加软垫。",
         "Herman Munthe-Kaas, the exceptional Norwegian modernist furniture designer.",
         [("occupation", "L156", "赫曼·蒙西-卡斯（Herman Munthe-Kaas, 1890—1977）是家具设计师中的一个例外"),
          ("contribution_scope", "L156", "蒙西·卡斯为其添加了一个更柔软的座椅和由织物包裹的背部支撑，并保留了布鲁尔的木扶手部分")],
         section=NO, sub=""),

    card("C7532", "f-17-chair", "work", "F-17 悬臂椅", "F-17 chair", "L156",
         "蒙西-卡斯 1929 年的悬臂式管状钢扶手椅，沿用布鲁尔切斯卡椅的基本框架，另加软垫与织物背托并保留木扶手。",
         "The F-17 cantilever chair (1929), derived from Breuer's Cesca.",
         [("creator", "L156", "由他设计的被称为“F-17”的悬臂式管状钢扶手椅（1929）"),
          ("structure", "L156", "沿用马塞尔·布鲁尔（Marcel Breuer）设计的切斯卡椅（Cesca, 1928）的基本框架")],
         section=NO, sub=""),

    card("C7533", "nora-gulbrandsen", "person", "诺拉·古尔布兰森", "Nora Gulbrandsen", "L158",
         "挪威陶瓷设计师（1894—1978），1928—1945 年任波斯格伦德艺术总监，深入俄国构成主义与包豪斯语言，以浓红条纹咖啡壶著称。",
         "Nora Gulbrandsen, art director at Porsgrund and student of Constructivist and Bauhaus language.",
         [("occupation", "L158", "诺拉·古尔布兰森（Nora Gulbrandsen, 1894—1978）被挪威应用艺术协会推荐给波斯格伦德瓷器厂（Porsgrund）"),
          ("contribution_scope", "L158", "在1928年至1945年间担任艺术总监"),
          ("influence", "L158", "古尔布兰森深入研究俄国构成主义和包豪斯的前卫设计语言"),
          ("representative_works", "L158", "她在1929年至1931年间设计了一系列使用不同种色彩绘制的咖啡壶")],
         section=NO, sub=""),

    card("C7534", "sverre-petterson", "person", "司福尔·比特森", "Sverre Petterson", "L158",
         "哈德兰玻璃厂首任艺术总监，把现代风格引入挪威玻璃，但取向装饰艺术而非前卫。",
         "Sverre Petterson, first art director at Hadeland glassworks.",
         [("occupation", "L158", "哈德兰玻璃厂（Hadeland）的第一位艺术总监司福尔·比特森（Sverre Petterson, 1994—1958）"),
          ("contribution_scope", "L158", "将现代风格引入玻璃制品中"),
          ("influence", "L158", "但比特森寻求装饰艺术而非前卫风格")],
         section=NO, sub=""),

    card("C7535", "jacob-jacobsen", "person", "雅各布·雅各布森", "Jacob Jacobsen", "L165",
         "挪威工程师兼照明设计师（1901—1996），据卡沃丁 Anglepoise 改良出 Luxo L-1，取得美国生产权并垄断可调工作灯市场。",
         "Jacob Jacobsen, Norwegian lighting designer who turned the Anglepoise into the Luxo L-1.",
         [("occupation", "L165", "由工程师兼照明设计师雅各布·雅各布森（Jacob Jacobsen, 1901—1996）根据1934年乔治·卡沃丁（George Carwardine）设计的Anglepoise灯改造而成"),
          ("contribution_scope", "L165", "雅各布森设计的灯具使用了更加精致的灯罩和基座，并更加吸引人"),
          ("influence", "L165", "雅各布森最终获得了其作品的美国生产权，并在20世纪40年代垄断了可调节工作灯在美国和欧洲的销售")],
         section=NO, sub=""),

    card("C7536", "luxo-l1", "work", "Luxo L-1 台灯", "Luxo L-1", "L165",
         "雅各布森改造 Anglepoise 而成的可调工作灯，沿用弹簧平衡原理但罩与底座更精致，1937 年上市并成为挪威工业出口品。",
         "The Luxo L-1 (1937), a refined Anglepoise derivative that became a Norwegian export.",
         [("creator", "L165", "被他称为Luxo L-1"),
          ("structure", "L165", "虽然采用相似的平衡系统"),
          ("description", "L165", "该款灯于1937年进入市场")],
         section=NO, sub=""),

    card("C7537", "george-carwardine", "person", "乔治·卡沃丁", "George Carwardine", "L165",
         "Anglepoise 灯的设计者，其弹性张力原理为雅各布森改造 Luxo 系列的技术基础。",
         "George Carwardine, designer of the Anglepoise lamp whose spring principle underlies the Luxo.",
         [("representative_works", "L165", "根据1934年乔治·卡沃丁（George Carwardine）设计的Anglepoise灯改造而成"),
          ("contribution_scope", "L165", "由于使用了卡沃迪恩（Carwardine）的弹性张力原理")],
         section=NO, sub=""),
]
