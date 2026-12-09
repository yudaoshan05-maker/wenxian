# -*- coding: utf-8 -*-
"""第 27 章 · 第 16 批：苏联·出版、消费工业与交通（L534—L591）。"""
import _chapter_util as U

U.CHAPTER = "ch27"
U.CHAPTER_ZH = "意大利、德国、苏联和葡萄牙"
U.VERSION = "1.4.0"
from _chapter_util import card

IN = "苏联·出版与工业"

ITEMS = [
    card("C7876", "ussr-in-construction", "publication", "《建设中的苏联》", "USSR in Construction", "L538",
         "1930 年代最大胆的苏联插图月刊，以图像全景式展现建设进程；对内有励志图像，对外则是把苏联塑造成崛起工业强国与平等天堂的宣传工具。",
         "USSR in Construction, the boldest Soviet illustrated monthly of the 1930s.",
         [("title_original", "L538", "20世纪30年代最大胆的出版物是《建设中的苏联》（USSR in Construction）"),
          ("contents", "L538", "它的目的是“用图像展现苏联的全景和正在进行中的各种建设工作”"),
          ("bibliographic_boundary", "L540", "这本杂志最初以俄语、英语、德语和法语等四种语言发行，后来增加了西班牙版")],
         section=IN, sub=""),

    card("C7877", "nikolai-troshin", "person", "尼古拉·特洛申", "Nikolai Troshin", "L540",
         "前莫斯科高等艺术暨技术学院学生、儿童书籍创作者（1897—1990），与妻子戴尼卡为《建设中的苏联》设计多期，并建议邀请李茨斯基、罗德钦科、斯捷潘诺娃供稿。",
         "Nikolai Troshin, long-time designer of USSR in Construction.",
         [("birth_death", "L540", "尼古拉·特洛申（Nikolai Troshin, 1897—1990）"),
          ("contribution_scope", "L540", "在《建设中的苏联》出版发行的11年中设计了许多期"),
          ("representative_works", "L550", "特洛申建议邀请李茨斯基、罗德钦科和斯捷潘诺娃设计一些期刊")],
         section=IN, sub=""),

    card("C7878", "olga-deinika", "person", "奥尔加·戴尼卡", "Olga Deinika", "L540",
         "特洛申之妻（1897—1970），为《建设中的苏联》创作最初的标题字体，该字体在整个发行期保留于封面。",
         "Olga Deinika, designer of the magazine's masthead.",
         [("birth_death", "L540", "奥尔加·戴尼卡（Olga Deinika, 1897—1970）"),
          ("contribution_scope", "L540", "戴尼卡创作了最初的标题字体，并且在期刊发行中始终保留在封面上")],
         section=IN, sub=""),

    card("C7879", "isosta", "institution", "ISOSTA", "ISOSTA", "L560",
         "1930 年代初期在莫斯科设立、由纽拉特与格尔德·阿提兹主持的协会，培训苏联设计师使用伊索体系制图，直接向共产党中央委员会汇报。",
         "ISOSTA, the Moscow institute that taught ISOTYPE to Soviet designers.",
         [("official_name", "L560", "这个称为ISOSTA的协会"),
          ("institution_type", "L560", "直接向共产党中央委员会汇报"),
          ("collections", "L560", "培训苏联设计师使用伊索体系的方法")],
         section=IN, sub=""),

    card("C7880", "abram-damski", "person", "亚伯兰·达姆斯基", "Abram Damski", "L564",
         "苏联工业设计师（生卒不详），在莫斯科高等艺术暨技术学院随罗德钦科学习，后成灯具专家，为《真理报》大楼设计吊灯。",
         "Abram Damski, Vkhutemas-trained lighting designer.",
         [("occupation", "L564", "如亚伯兰·达姆斯基（Abram Damski，生卒不详）"),
          ("contribution_scope", "L564", "他在莫斯科高等艺术暨技术学院跟随罗德钦科学习，随后成为一名灯具设计专家"),
          ("representative_works", "L564", "他为《真理报》大楼设计了吊灯")],
         section=IN, sub=""),

    card("C7881", "moscow-metro", "building", "莫斯科地铁", "Moscow Metro", "L566",
         "1935 年首条线路开通，是五年计划的主要成就；汇集工程师、建筑师、艺术家与设计师，从奢侈站内装饰到车厢、售票柜台与职工制服，各站由不同建筑师团队设计。",
         "The Moscow Metro, the showcase project of the Five-Year Plans.",
         [("built_when", "L566", "1935 年，莫斯科第一条地铁线开通，几年后开通了另外两条"),
          ("structure", "L566", "每个展台由不同的建筑师团队设计，外观各不相同"),
          ("current_state", "L566", "地铁的设计和建设是五年计划的主要成就")],
         section=IN, sub=""),

    card("C7882", "vladimir-stenberg", "person", "弗拉基米尔·斯藤博格", "Vladimir Stenberg", "L566",
         "构成主义舞台设计师与海报艺术家，设计莫斯科地铁车厢内饰，以镀铬钢质扶手的现代风格与站台的纪念式古典装饰形成对比。",
         "Vladimir Stenberg, designer of the Metro carriage interiors.",
         [("occupation", "L566", "结构主义舞台设计师和海报艺术家弗拉基米尔·斯藤博格（Vladimir Stenberg）"),
          ("contribution_scope", "L566", "他的内饰设计采用了带镀铬钢质扶手的现代风格")],
         section=IN, sub=""),

    card("C7883", "zis-factory", "institution", "斯大林工厂", "ZIS", "L573",
         "莫斯科老牌汽车厂，革命前即生产汽车，五年计划期间由美国 A. J. 布兰特公司重建；产品以「斯大林工程」缩写 ZIS 命名，后更名 ZIL。",
         "The Stalin Works (ZIS), Moscow's flagship car plant.",
         [("official_name", "L573", "其中最著名的是斯大林工厂"),
          ("institution_type", "L573", "一家美国公司 A. J. 布兰特重建了这家工厂"),
          ("collections", "L575", "这家公司后来以一位工厂管理者伊娃·阿列克谢·利卡查瓦的名字更名为利卡查瓦工厂（ZIL）")],
         section=IN, sub=""),

    card("C7884", "zis-101", "work", "ZIS 101 轿车", "ZIS 101", "L575",
         "1936 年下线的苏联豪华轿车，灵感来自帕卡德，车身按空气动力学设计、追随美国流线型风格，生产至 1940 年。",
         "The ZIS 101, the Soviet Packard-inspired limousine.",
         [("title_original", "L575", "但是它最著名的设计是ZIS101，一款灵感来自当时帕卡德（Packard）设计的豪华轿车"),
          ("visual_features", "L575", "这款汽车车身按照空气动力学设计，追随了美国的流线型风格")],
         section=IN, sub=""),

    card("C7885", "valentin-rostkov", "person", "瓦伦丁·罗斯特考弗", "Valentin Rostkov", "L575",
         "苏联汽车设计师（生卒不详），1939 年设计两座运动轿车，是当时多款原型车中唯一投产者。",
         "Valentin Rostkov, designer of a 1939 two-seat sports car.",
         [("occupation", "L575", "瓦伦丁·罗斯特考弗（ValentinRostkov，生卒不详）"),
          ("contribution_scope", "L575", "创造了一款两座运动轿车，它是多款原型车中唯一生产出来的一款")],
         section=IN, sub=""),

    card("C7886", "gaz", "institution", "高尔基汽车厂", "GAZ", "L577",
         "1929 年据福特协议在下诺夫戈罗德兴建，生产福特 A 型苏联版（GAZ-A）与轻型卡车 GAZ-AA；1930 年代末年产 8—9 万辆。",
         "GAZ, the Ford-built Gorky automobile plant.",
         [("official_name", "L577", "这家以著名苏联作家高尔基命名的工厂"),
          ("institution_type", "L577", "被设计为制造福特A型客车的苏联版和一种轻型卡车"),
          ("collections", "L577", "20世纪30年代末，这家工厂一年能制造8万～9万辆汽车")],
         section=IN, sub=""),

    card("C7887", "kharkov-tractor", "institution", "哈尔科夫拖拉机工厂", "Kharkov Tractor Plant", "L579",
         "1930 年代初成为苏联优良拖拉机的主要制造厂，替代此前依赖进口的福格森拖拉机。",
         "The Kharkov Tractor Plant, main producer of Soviet tractors.",
         [("official_name", "L579", "哈尔科夫拖拉机工厂成为制造设计优良的苏联拖拉机的主要工厂"),
          ("collections", "L579", "1926年，25000多台福格森拖拉机投入使用")],
         section=IN, sub=""),

    card("C7888", "kolomna-works", "institution", "科洛姆纳火车厂", "Kolomna Works", "L581",
         "俄国自 1902 年能自造火车起的重要机车厂，为多数铁路供货，革命后仍为主要火车制造厂；FD、红箭等机车在此完成。",
         "The Kolomna locomotive works.",
         [("official_name", "L581", "科洛姆纳（Kolomna）火车厂是一家重要的火车制造厂"),
          ("institution_type", "L581", "革命后，科洛姆纳机车厂继续作为主要的火车制造厂"),
          ("collections", "L589", "这款火车的第一辆样车1937年在科洛姆纳火车厂完成")],
         section=IN, sub=""),

    card("C7889", "lebediansky", "person", "L. 力比将斯基", "L. Lebedyansky", "L589",
         "苏联火车设计师（生卒不详），1920—30 年代主持多款货运与客运机车设计；FD 与「红箭」以流线型成为苏联现代化标志。",
         "Lebedyansky, designer of the FD and Red Arrow locomotives.",
         [("occupation", "L581", "著名苏联火车设计师L.力比将斯基（L."),
          ("contribution_scope", "L589", "负责了一些重要的货运和客运火车的设计")],
         section=IN, sub=""),

    card("C7890", "fd-locomotive", "work", "FD 机车", "FD locomotive", "L589",
         "力比将斯基设计的圆润流线型机车，被视为 1930 年代苏联工业迅猛发展的标志。",
         "The FD, emblem of Soviet industrialisation.",
         [("title_original", "L589", "他设计的圆润的流线型FD机车是20世纪30年代工业迅猛发展的标志"),
          ("visual_features", "L589", "而他的IS机车显示了美国流线型的早期影响")],
         section=IN, sub=""),

    card("C7891", "red-arrow", "work", "红箭列车", "Red Arrow", "L589",
         "力比将斯基的流线型客运列车，1937 年首辆样车在科洛姆纳完成，行驶于莫斯科—斯大林格勒线；后倾外观与空气动力学外壳成为苏联现代化醒目标志。",
         "The Red Arrow, the streamlined Soviet express.",
         [("title_original", "L589", "力比将斯基进一步将这种流线型设计用在了他的“红箭”火车上"),
          ("visual_features", "L589", "向后倾斜的外观以及空气动力学外壳使这款机车成为苏联现代化的醒目标志")],
         section=IN, sub=""),

    card("C7892", "maxim-gorky-aircraft", "work", "马克西姆·高尔基号飞机", "Maxim Gorky", "L591",
         "图波列夫设计的八引擎宣传飞机，机身内含记者沙龙、70 人客舱、印刷间、广播中心、摄影与电影实验室等，1930 年代以巨型化宣示国力，后因表演事故坠毁。",
         "The Maxim Gorky, the giant propaganda aircraft.",
         [("title_original", "L591", "安德烈·图波列夫（Andrei Tupolev）设计了“马克西姆·高尔基”（Maxim Gorky）"),
          ("creator", "L591", "一款用于散布宣传单的8缸飞机"),
          ("visual_features", "L591", "这家飞机还有能容纳70人的客舱、印刷间、一个能对地面广播的广播中心")],
         section=IN, sub=""),

    card("C7893", "andrei-tupolev", "person", "安德烈·图波列夫", "Andrei Tupolev", "L591",
         "苏联飞机设计师，主持马克西姆·高尔基号；为装置机上印刷机，以轻质硬铝合金替代铸铁。",
         "Andrei Tupolev, designer of the Maxim Gorky.",
         [("occupation", "L591", "安德烈·图波列夫（Andrei Tupolev）设计了“马克西姆·高尔基”"),
          ("contribution_scope", "L591", "图波列夫为了实现这一构思，使用轻质金属硬铝合金代替铸铁制造了一台印刷机")],
         section=IN, sub=""),

    card("C7894", "mikhail-koltsov", "person", "米哈伊尔·科利佐夫", "Mikhail Koltsov", "L591",
         "杂志编辑，为庆祝高尔基写作生涯四十年提议以其名义造一架飞机，经费主要来自发行稿酬。",
         "Mikhail Koltsov, the editor behind the Maxim Gorky project.",
         [("occupation", "L591", "杂志编辑米哈伊尔·科利佐夫（Mikhail Koltsov）提出以他的名义制造一架飞机"),
          ("contribution_scope", "L591", "费用主要来自发行的稿酬")],
         section=IN, sub=""),

    card("C7895", "vkhutemas", "institution", "莫斯科高等艺术暨技术学院", "Vkhutemas", "L564",
         "苏联先锋派的工业设计学校，1930 年关闭后苏联再无同类培养工业设计师的院校，工厂转而依赖旧人、手工艺或抄袭西方样式。",
         "Vkhutemas, closed in 1930, leaving no school for industrial design.",
         [("official_name", "L564", "莫斯科高等艺术暨技术学院"),
          ("active_period", "L564", "苏联已经没有类似培养工业设计师的学院"),
          ("collections", "L564", "工厂或者依赖于过去设的设计师，或者将手工艺用于工业生产，或者抄袭来自西方的样式")],
         section=IN, sub=""),
]
