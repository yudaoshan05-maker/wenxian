# -*- coding: utf-8 -*-
"""第 28 章 · 第 10 批：赖特餐具、菲斯塔与俄亥俄陶瓷（L206—L216）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·家居用品"

ITEMS = [
    card("C8136", "russel-wright-dinnerware", "work", "「拉塞尔·赖特」晚宴餐具", "Russel Wright dinnerware", "L206",
         "1939 年推出的「美国现代风格」晚宴餐具，第一套以设计师名字命名的美国产品；以柔化弧线边缘带来有机品质，釉色由黄绿到珊瑚、灰、蓝、棕逐步添增，部分餐盘中央设隔断。",
         "The 1939 dinnerware that carried its designer's name.",
         [("title_original", "L206", "被称为“拉塞尔·赖特”晚宴餐具"),
          ("year", "L206", "这套餐具于1939年推出"),
          ("visual_features", "L206", "赖特设计了柔化的弧线边缘造型，赋予了这些餐具以有机的品质"),
          ("what_it_encodes", "L206", "成为了第一套以设计师名字命名的美国产品")],
         section=US, sub=""),

    card("C8137", "steubenville-pottery", "institution", "斯托本维尔陶器公司", "Steubenville Pottery", "L208",
         "俄亥俄陶瓷企业，制造赖特晚宴餐具，由此摆脱濒临破产的命运；该套餐具在 1959 年退出市场前被认为是美国历史上最畅销的产品。",
         "Steubenville Pottery, saved by Wright's dinnerware.",
         [("official_name", "L208", "斯托本维尔陶器公司（Steubenville Pottery）"),
          ("institution_type", "L208", "彻底拯救了这家濒临破产的公司的命运")],
         section=US, sub=""),

    card("C8138", "american-way-project", "event", "「美国方式」项目", "the American Way project", "L212",
         "1940 年前后由拉塞尔与玛丽·赖特推出，联合 70 多名设计师、工艺师与制造商，试图把美国最好的工艺与设计传统转为当代家居用品；因 140 多个合同与协议管理过重而失败。",
         "The American Way project, undone by its own contracts.",
         [("date", "L212", "1940 年前后，拉塞尔和玛丽·赖特推出了一个被称为“美国方式”的大项目"),
          ("participants", "L212", "将 70 多名设计师、工艺师和制造商的家居用品推向市场"),
          ("cause", "L212", "它试图推动美国过去最好的工艺和设计传统转向制造当代家居用品"),
          ("result", "L212", "因而这个项目最终以失败告终")],
         section=US, sub=""),

    card("C8139", "fiesta-dinnerware", "work", "菲斯塔餐具", "Fiesta ware", "L214",
         "1936 年赫曼·拉夫林公司推出的平民化彩色餐具，初为 5 色 34 件、可混搭互换；器形极简，外缘一套同心环，水壶略呈流线型、细长壶嘴延为弧形把手，一直生产到 1960 年。",
         "Fiesta, the boldly democratic coloured dinnerware of 1936.",
         [("title_original", "L214", "1936年赫曼·拉夫林瓷器公司（Homer Laughlin China Company）推出菲斯塔餐具"),
          ("creator", "L214", "这套餐具由拉夫林的员工、英国陶瓷家弗雷德里克·亨特·瑞德（Frederick Hurten Rhead, 1880—1942）设计"),
          ("visual_features", "L214", "每件器皿都造型简单，在外边缘附近有一套同心环"),
          ("what_it_encodes", "L214", "菲斯塔餐具是一套大胆的平民化的餐具")],
         section=US, sub=""),

    card("C8140", "homer-laughlin", "institution", "赫曼·拉夫林瓷器公司", "Homer Laughlin China Company", "L214",
         "美国陶瓷企业，1936 年推出菲斯塔餐具，以少量颜色、大量单件、可自由搭配的方式适应大众市场。",
         "Homer Laughlin, maker of Fiesta.",
         [("official_name", "L214", "赫曼·拉夫林瓷器公司（Homer Laughlin China Company）"),
          ("collections", "L214", "最初包括5个颜色的34件不同餐具，能混合和搭配使用")],
         section=US, sub=""),

    card("C8141", "frederick-hurten-rhead", "person", "弗雷德里克·亨特·瑞德", "Frederick Hurten Rhead", "L214",
         "英国陶瓷家（1880—1942），拉夫林公司员工，菲斯塔餐具的设计者。",
         "Frederick Hurten Rhead, designer of Fiesta.",
         [("birth_death", "L214", "弗雷德里克·亨特·瑞德（Frederick Hurten Rhead, 1880—1942）"),
          ("occupation", "L214", "拉夫林的员工、英国陶瓷家")],
         section=US, sub=""),

    card("C8142", "interchangeable-pieces", "term", "可互换单件餐具", "interchangeable open-stock pieces", "L214",
         "从家具的标准组合与餐具的固定套式转向大量单件产品，让用户按兴趣互换颜色与件数；菲斯塔与赖特餐具的灵活性同属这一趋向。",
         "Open stock: many single pieces instead of fixed sets.",
         [("term_original", "L214", "从家具的标准组合和晚宴餐具的固定样式转变为提供大量的单件产品"),
          ("definition", "L214", "可以根据用户的兴趣互换不同颜色")],
         section=US, sub=""),

    card("C8143", "julius-mihalik", "person", "尤利乌斯·米哈立克", "Julius Mihalik", "L216",
         "威尼斯出身的美国陶瓷设计师（1874—？），曾任克利夫兰艺术学院设计系主任，鼓励学生赴维也纳研究保沃尔尼、维丝赛尔等维也纳分离派艺术家，把欧洲陶瓷传统引入美国。",
         "Julius Mihalik, who sent his students to Vienna.",
         [("birth_death", "L216", "尤利乌斯·米哈立克（Julius Mihalik，1874—？）"),
          ("occupation", "L216", "他是一位威尼斯设计师，曾担任克利夫兰艺术学院设计系系主任"),
          ("contribution_scope", "L216", "他鼓励学生前往维也纳研究迈克尔·保沃尔尼（Michael Powolny）、韦利·魏斯瑟尔（Vally Wiselthier）和其他一些维也纳分离派艺术家的作品")],
         section=US, sub=""),

    card("C8144", "viktor-schreckengost", "person", "维克多·斯奇瑞肯古思特", "Viktor Schreckengost", "L216",
         "美国陶瓷与工业设计师（1906—2008），克利夫兰艺术学院出身，为科恩陶瓷公司创作大量花瓶与碗，部分带爵士时代图像；其造型与庞蒂为理查德·基诺里所作相近，同受维也纳风格影响。",
         "Viktor Schreckengost, Cleveland's jazz-age ceramicist.",
         [("birth_death", "L216", "维克多·斯奇瑞肯古思特（Viktor Schrekengost, 1906—2008）"),
          ("representative_works", "L216", "他为俄亥俄州的科恩陶瓷公司创作了大量独特的花瓶和碗，一些带有爵士时代的图像")],
         section=US, sub=""),

    card("C8145", "cowan-pottery", "institution", "科恩陶瓷公司", "Cowan Pottery", "L216",
         "俄亥俄陶瓷企业，1920 年起聘用年轻设计师并给予较大自由，在陶瓷设计上保持领先，直至 1930 年进入破产管理。",
         "Cowan Pottery, which gave young designers their head.",
         [("official_name", "L216", "俄亥俄州的科恩陶瓷公司"),
          ("active_period", "L216", "科恩公司在1930年进入破产管理前在陶瓷设计方面一直保持领先地位")],
         section=US, sub=""),

    card("C8146", "reginald-guy-cowan", "person", "雷金纳德·盖·科恩", "Reginald Guy Cowan", "L216",
         "陶匠出身的美国陶瓷家（1884—1957），科恩陶瓷公司创办人，属美国第一批尝试现代风格者；1920 年聘用年轻设计师，以较低成本制造花瓶、碗碟、水壶、人俑与书挡。",
         "R. Guy Cowan, among the first Americans to work in a modern idiom.",
         [("birth_death", "L216", "雷金纳德·盖·科恩（Reginald Guy Cowan, 1884—1957）"),
          ("occupation", "L216", "曾是一名陶匠，也是美国第一批尝试现代风格的陶瓷家"),
          ("contribution_scope", "L216", "1920年科恩聘用了几位年轻设计师，给了他们相当大的自由")],
         section=US, sub=""),
]
