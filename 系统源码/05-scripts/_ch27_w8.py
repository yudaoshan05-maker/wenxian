# -*- coding: utf-8 -*-
"""第 27 章 · 第 8 批：意大利·交通工具（L255—L279）。"""
import _chapter_util as U

U.CHAPTER = "ch27"
U.CHAPTER_ZH = "意大利、德国、苏联和葡萄牙"
U.VERSION = "1.4.0"
from _chapter_util import card

TR = "意大利·交通工具"

ITEMS = [
    card("C7732", "lingotto", "building", "灵格托工厂", "Lingotto", "L255",
         "菲亚特 1920 年代初开办的汽车厂，巨大的钢筋混凝土建筑，屋顶设测试轨道，象征菲亚特要做福特式大批量生产的现代工业公司。",
         "Lingotto, Fiat's reinforced-concrete factory with a rooftop test track.",
         [("built_when", "L255", "20世纪20年代初，菲亚特公司开办灵格托（Lingotto）汽车厂，这是一座巨大的钢筋混凝土建筑，屋顶有一条测试轨道"),
          ("structure", "L255", "工厂展现了菲亚特的意愿，它要成为一座现代工业公司")],
         section=TR, sub=""),

    card("C7733", "matte-trucco", "person", "吉亚卡莫·迈特-图科", "Giacomo Matte-Trucco", "L255",
         "建筑师兼造船工程师（1869—1934），灵格托汽车厂的设计者。",
         "Giacomo Matte-Trucco, architect-engineer of Lingotto.",
         [("occupation", "L255", "吉亚卡莫·迈特-图科（Giacomo Matte-Trucco, 1869—1934）"),
          ("representative_works", "L255", "这座工厂是由建筑师和造船工程师")],
         section=TR, sub=""),

    card("C7734", "fiat-zero", "work", "菲亚特零号", "Fiat Zero", "L255",
         "菲亚特自 1912 年起学习福特 T 型车而开发的车型，是意大利汽车转向美国式大批量生产的起点。",
         "The Fiat Zero, Fiat's early answer to the Ford Model T.",
         [("title_original", "L255", "开始开发“菲亚特零号”车（Fiat Zero）"),
          ("what_it_encodes", "L255", "早在1912年时，菲亚特公司就开始学习亨利·福特的T型车")],
         section=TR, sub=""),

    card("C7735", "giovanni-agnelli", "person", "乔瓦尼·阿涅利", "Giovanni Agnelli", "L260",
         "菲亚特创始人，墨索里尼的支持者；在法西斯时期公司从政府获得大量帮助，并把发动机与车身的设计制造分设部门。",
         "Giovanni Agnelli, Fiat's founder and a supporter of Mussolini.",
         [("occupation", "L260", "菲亚特的创始人乔瓦尼·阿涅利（Giovanni Agnelli），是墨索里尼的支持者"),
          ("contribution_scope", "L262", "阿涅利为发动机和车身的设计制造建立了不同部门"),
          ("representative_works", "L260", "在法西斯时期，公司从意大利政府获得了大量帮助")],
         section=TR, sub=""),

    card("C7736", "fiat-508-balilla", "work", "菲亚特 508「巴利拉」", "Fiat 508 Balilla", "L262",
         "1932 年推出的低价车，以爱国色彩命名，是意大利第一款低价车，到 1937 年售出 113000 辆。",
         "The Fiat 508 Balilla, Italy's first low-priced car.",
         [("title_original", "L262", "1932年，菲亚特推出了508型汽车，并使用了一个非常爱国的名字“巴利拉”"),
          ("what_it_encodes", "L262", "这也是意大利第一款低价车，到1937年已销售113000辆")],
         section=TR, sub=""),

    card("C7737", "marcello-dudovich", "person", "马塞洛·杜多维奇", "Marcello Dudovich", "L262",
         "意大利海报艺术家，1932 年为菲亚特 508 设计的海报把汽车与时髦女郎并置，称其造型具有「女性的优雅」。",
         "Marcello Dudovich, poster artist of the Fiat 508 campaign.",
         [("occupation", "L262", "马塞洛·杜多维奇（Marcello Dudovich）1932年设计的海报突出了这款汽车的优雅"),
          ("contribution_scope", "L262", "他将这款车与衣着时髦的女郎摆在一起"),
          ("representative_works", "L262", "将它的造型描绘为具有“女性的优雅”")],
         section=TR, sub=""),

    card("C7738", "fiat-1500", "work", "菲亚特 1500", "Fiat 1500", "L264",
         "1934 年推出的流线型轿车，受「克莱斯勒气流」影响，是菲亚特也是欧洲率先挑战传统车身造型的车型。",
         "The Fiat 1500 of 1934, Italy's first streamlined car.",
         [("title_original", "L264", "1934年当它推出菲亚特1500时，受到了“克莱斯勒气流”流线型设计的影响"),
          ("creator", "L264", "负责了这项设计"),
          ("what_it_encodes", "L264", "菲亚特在欧洲推出了流线型汽车")],
         section=TR, sub=""),

    card("C7739", "mario-revelli", "person", "马里奥·瑞维利·德·博蒙特", "Mario Revelli de Beaumont", "L264",
         "意大利汽车设计师（1907—1985），与多家车企合作，负责菲亚特 1500 的流线型设计。",
         "Mario Revelli de Beaumont, designer of the Fiat 1500.",
         [("birth_death", "L264", "马里奥·瑞维利·德·博蒙特（Mario Revelli de Beaumont, 1907—1985）"),
          ("contribution_scope", "L264", "这位与许多意大利车企合作过的设计师")],
         section=TR, sub=""),

    card("C7740", "fiat-500-topolino", "work", "菲亚特 500「米老鼠」", "Fiat 500 Topolino", "L264",
         "1936 年投产的廉价双座大批量车型，昵称 Topolino（米老鼠）；车身与发动机由吉奥科萨设计，弧线格栅与后倾前窗仍带美国流线型痕迹。",
         "The Fiat 500 Topolino of 1936, then among the world's smallest cars.",
         [("title_original", "L264", "推出了一款便宜的大批量生产的两座车——菲亚特500型"),
          ("visual_features", "L264", "它被亲切地称为“Topolino”，这是“米老鼠”的意大利昵称"),
          ("what_it_encodes", "L264", "1936年，菲亚特500开始生产的时候，是世界上最小的汽车之一")],
         section=TR, sub=""),

    card("C7741", "dante-giacosa", "person", "丹特·吉奥科萨", "Dante Giacosa", "L264",
         "机械工程师（1905—1996），1927 年加入菲亚特并终身任职，设计菲亚特 500 的造型与发动机。",
         "Dante Giacosa, the engineer who designed the Fiat 500.",
         [("contribution_scope", "L264", "它的造型和发动机都由1927年加入菲亚特的机械工程师丹特·吉奥科萨（Dante Giacosa, 1905—1996）设计"),
          ("representative_works", "L264", "他的整个职业生涯都在为这家公司服务")],
         section=TR, sub=""),

    card("C7742", "lancia", "institution", "兰吉雅", "Lancia", "L269",
         "1907 年由曾为菲亚特工作的文森佐·兰吉雅创立，1937 年推出阿普里利亚轿跑车。",
         "Lancia, the Turin car maker founded in 1907.",
         [("official_name", "L269", "兰吉雅（Lancia）"),
          ("institution_type", "L269", "这家1907年由曾为菲亚特工作的文森佐·兰吉雅(Vincenzo"),
          ("collections", "L271", "推出了阿普里利亚（Aprilia）轿跑车")],
         section=TR, sub=""),

    card("C7743", "aprilia", "work", "阿普里利亚", "Aprilia", "L271",
         "兰吉雅 1937 年推出的轿跑车，车身由平尼·法拉利 1930 年创建的公司设计；圆润的空气动力学造型近乎雕塑。",
         "The Lancia Aprilia, bodied by Pinin Farina.",
         [("title_original", "L271", "阿普里利亚（Aprilia）"),
          ("creator", "L271", "它的造型是由巴蒂斯塔·平尼·法拉利（Battista Pinin Farina, 1893—1966）1930年创建的车身制造公司设计的"),
          ("visual_features", "L271", "“阿普里利亚”轿跑车圆润的造型体现了这一点")],
         section=TR, sub=""),

    card("C7744", "pinin-farina", "person", "巴蒂斯塔·平尼·法拉利", "Battista Pinin Farina", "L271",
         "车身制造商（1893—1966），1930 年创建自己的公司，为传统车身厂也为菲亚特工作，以极具诱惑力的车身设计闻名。",
         "Battista Pinin Farina, the celebrated carrozzeria designer.",
         [("birth_death", "L271", "巴蒂斯塔·平尼·法拉利（Battista Pinin Farina, 1893—1966）"),
          ("contribution_scope", "L271", "后来以“平尼法拉利”作为他的姓的法拉利，曾经为传统车身制造商工作"),
          ("representative_works", "L271", "法拉利以其极富诱惑力的车身设计举世闻名")],
         section=TR, sub=""),

    card("C7745", "alfa-romeo", "institution", "阿尔法·罗密欧", "Alfa Romeo", "L273",
         "意大利运动汽车制造商，主要设计师为亚诺；P2 赛车屡获大奖赛冠军，6C 1750 奠定其运动车市场地位。",
         "Alfa Romeo, the racing and sports car maker.",
         [("official_name", "L273", "另一家著名汽车制造商阿尔法·罗密欧(Alfa Romeo)"),
          ("collections", "L273", "奠定了阿尔法·罗密欧公司在运动汽车市场中的地位")],
         section=TR, sub=""),

    card("C7746", "vittorio-jano", "person", "维托里奥·亚诺", "Vittorio Jano", "L273",
         "意大利汽车工程师（1891—1965），1911 年起于菲亚特、1923 年转阿尔法·罗密欧，设计 P2 赛车与 6C 1750、6C 2300。",
         "Vittorio Jano, Alfa Romeo's chief designer.",
         [("birth_death", "L273", "维托里奥·亚诺(Vittorio Jano, 1891—1965)"),
          ("contribution_scope", "L273", "1911年他从菲亚特公司开始了自己的职业生涯，1923年换到阿尔法·罗密欧公司"),
          ("representative_works", "L273", "在那里设计了阿尔法·罗密欧P2型车")],
         section=TR, sub=""),

    card("C7747", "isotta-fraschini", "institution", "伊索塔-弗拉西尼", "Isotta-Fraschini", "L275",
         "1905 年创建，起初经营进口、修理与销售汽车，后专为美国上流社会生产豪华轿车，战后停产。",
         "Isotta-Fraschini, maker of luxury cars for the American elite.",
         [("official_name", "L275", "伊索塔-弗拉西尼公司（Isotta-Fraschini）创建于1905年"),
          ("institution_type", "L275", "开始主营进口、修理和销售汽车"),
          ("collections", "L275", "它后来擅长为美国上流社会生产豪华轿车")],
         section=TR, sub=""),

    card("C7748", "moto-guzzi", "institution", "古奇摩托公司", "Moto Guzzi", "L277",
         "1921 年成立于热那亚附近，规模不大却是意大利顶级摩托车制造商；车型由前飞机工程师卡罗·古奇设计。",
         "Moto Guzzi, Italy's leading motorcycle maker from 1921.",
         [("official_name", "L277", "古奇摩托公司（Moto Guzzi）"),
          ("institution_type", "L277", "意大利的顶级摩托车制造商"),
          ("location", "L277", "1921年成立于热那亚附近")],
         section=TR, sub=""),

    card("C7749", "carlo-guzzi", "person", "卡罗·古奇", "Carlo Guzzi", "L277",
         "前飞机工程师（1889—1964），古奇摩托最初车型的设计者；据格里高蒂，他不作激进创新，而追求现有技术集成与造型上最合理的设计。",
         "Carlo Guzzi, ex-aircraft engineer and designer of Moto Guzzi's first machines.",
         [("contribution_scope", "L277", "最初的摩托车由前飞机工程师卡罗·古奇（Carlo Guzzi, 1889—1964）设计"),
          ("representative_works", "L277", "古奇并不创造有任何激进式创新的摩托车")],
         section=TR, sub=""),

    card("C7750", "breda", "institution", "米兰布雷达公司", "Breda", "L279",
         "米兰机车制造企业，1930 年代推出流线型设计；其 ETR200 为意大利第一款电动机车，内饰由帕加诺与庞蒂以理性主义风格设计。",
         "Breda, the Milan locomotive works behind the ETR200.",
         [("official_name", "L279", "米兰布雷达公司（Breda）也在20世纪30年代推出了一些流线型设计"),
          ("collections", "L279", "它的ETR200是意大利第一款电动机车，1936年投入使用")],
         section=TR, sub=""),

    card("C7751", "etr200", "work", "ETR200 电动机车", "ETR200", "L279",
         "意大利第一款电动机车，1936 年投用；空气动力学造型经都灵理工大学风道测试，可达每小时 125 英里，后被法西斯党用作政权标志。",
         "The ETR200, Italy's first electric locomotive.",
         [("title_original", "L279", "ETR200"),
          ("visual_features", "L279", "它的空气动力学造型在都灵理工大学进行了风道测试，能达到每小时125英里的速度"),
          ("creator", "L279", "布雷达公司委托建筑师朱赛佩·帕加诺和吉奥·庞蒂设计机车内饰")],
         section=TR, sub=""),
]
