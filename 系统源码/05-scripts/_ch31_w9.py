# -*- coding: utf-8 -*-
"""ch31 第 9 批：庞巴迪雪地车与加拿大飞机先驱（L141—L152）。"""
import _chapter_util as U
U.CHAPTER = "ch31"
U.CHAPTER_ZH = "英联邦国家：加拿大、澳大利亚和新西兰"
U.VERSION = "1.4.0"
from _chapter_util import card

CAI = "英联邦·加拿大交通"
CAA = "英联邦·加拿大航空"

ITEMS = [
    card("C9247", "bombardier-b7-snowmobile", "work", "庞巴迪 B-7 雪地车", "Bombardier B-7 snowmobile", "L141",
         "1937 年庞巴迪造机械化雪地车 B-7，封闭车身、前滑雪板、后链轮履带，1941 年推出可载 12 人的 B12。",
         "Bombardier's B-7 was an early snowmobile.",
         [("creator", "L141", "1937年，庞巴迪制造了一辆机械化雪地车，并称之为“B-7”"),
          ("visual_features", "L141", "它有一个封闭的车身，前方带有可操作的滑雪板，后方为链轮履带式的轨道"),
          ("context", "L141", "1941年，庞巴迪出售了少量该产品，并于同年推出了更大的车型“B12”，它可以轻松容纳12名乘客"),
          ("context", "L141", "由于战争需要，庞巴迪无法生产大量民用B12。因此，他为军队改装了该车，并生产了大量能在像挪威那样多雪的气候下运送军队的车辆"),
          ("context", "L141", "同时，他还设计了一辆军用的装甲半轨车")],
         section=CAI),

    card("C9248", "bombardier-snowmobile-company", "institution", "庞巴迪雪地车公司", "l'Auto-Neige Bombardier Limitée", "L141",
         "1942 年庞巴迪创办以制造更多雪地车；其自学成才的魁北克机械工程师背景与多年雪地机动车尝试。",
         "Bombardier founded a company to build snowmobiles.",
         [("active_period", "L141", "1942年，庞巴迪创办了庞巴迪雪地车公司（l'Auto-Neige Bombardier Limitée），以制造更多的车辆"),
          ("contribution_scope", "L141", "1937年，一位自学成才的魁北克机械工程师约瑟夫-阿曼德·庞巴迪（Joseph-Armand Bombardier, 1907—1964）成功研发出了这种车"),
          ("context", "L141", "庞巴迪最初从事汽车修理厂的运营，并由此获得了维修汽车的经验"),
          ("context", "L141", "多年来，他一直尝试着完成一辆能在雪地上行驶的机动车")],
         section=CAI),

    card("C9249", "canadian-aviation-pioneers", "concept", "加拿大航空先驱", "Canadian aviation pioneers", "L146",
         "两位先驱为特恩布尔（美就读机械工程的加拿大人）与贝尔（美电话发明家，在布雷顿角设实验室研究载人战斗机）。",
         "Turnbull and Bell were Canada's aviation pioneers.",
         [("constitutive_terms", "L146", "加拿大飞机行业的两位先驱是华莱士·鲁珀特·特恩布尔（Wallace Rupert Turnbull, 1870—1954），一名于美国就读机械工程的加拿大人"),
          ("constitutive_terms", "L146", "亚历山大·格雷厄姆·贝尔（Alexander Graham Bell, 1847—1922），美国电话发明家，他曾在布雷顿角岛（Cape Breton Island）设立了一个研究实验室，来研究载人战斗机"),
          ("context", "L146", "特恩布尔是一名孤独的发明家，而贝尔则聚集了一组可以进行航空知识互补的专家，并称之为空中实验协会（Aerial Experiment Association，简称 AEA）")],
         section=CAA),

    card("C9250", "wallace-turnbull-variable-pitch-propeller", "person", "特恩布尔与变距螺旋桨", "Turnbull and the variable-pitch propeller", "L148",
         "被认为是变距螺旋桨发明者，可调桨距适应推力与空速使飞机承更大载荷，1927 年测试成功授权美柯蒂斯-莱特。",
         "Turnbull invented the variable-pitch propeller.",
         [("contribution_scope", "L148", "特恩布尔被认为是变距螺旋桨的发明者，这种螺旋桨可以通过调整桨距使叶片适应不同的推力水平和空气速度"),
          ("result", "L148", "这使得飞机能够承受更大的有效载荷"),
          ("contribution_scope", "L148", "1927年，特恩布尔测试成功，随后授权给美国公司柯蒂斯-莱特（Curtiss-Wright），这种螺旋桨最终由这家公司运用到为美国海军和陆军空军生产的飞机上")],
         section=CAA),

    card("C9251", "silver-dart", "work", "“银箭”飞机", "Silver Dart", "L150",
         "第一架在加拿大或许也是英帝国飞行的飞机，名源银色日本丝绸，钢管框架结合竹金属丝木材，柯蒂斯提供电机。",
         "The Silver Dart was the first aircraft to fly in Canada.",
         [("thesis", "L150", "“银箭”是第一架在加拿大，或许也是第一架在英帝国飞行的此类飞机"),
          ("context", "L150", "在 AEA 依靠 “银箭”（the Silver Dart）取得巨大成功之前，曾进行过一些飞机实验"),
          ("visual_features", "L150", "飞机的名字源于覆盖在其羽翼的银色日本丝绸"),
          ("material", "L150", "飞机的框架和结构均由钢管制成，同时结合了竹、金属丝和木材"),
          ("context", "L150", "美国人格伦·柯蒂斯（Glenn Curtiss）则为之提供电机。柯蒂斯在回美国之前，曾是 AEA 的一名成员"),
          ("context", "L150", "他在美国创办了柯蒂斯飞机和汽车公司（Curtiss Airplane and Motor Company），随后该公司成为柯蒂斯·赖特公司（见第 28 章）的一部分")],
         section=CAA),

    card("C9252", "canadian-aerodrome-company", "institution", "加拿大机场公司", "Canadian Aerodrome Company", "L152",
         "AEA 成员在贝尔支持下创办以建本土飞机工业，制巴德克 1 号（银箭改进版）并计划 2 号，均未批量生产。",
         "The Canadian Aerodrome Company built early Canadian aircraft.",
         [("active_period", "L152", "追随“银箭”开创性飞行的脚步，为了创建本土的加拿大飞机工业，几位AEA的成员在亚历山大·格雷厄姆·贝尔的支持下，创办了加拿大机场公司（Canadian Aerodrome Company）"),
          ("representative_works", "L152", "他们制造的第一架飞机是巴德克1号（Baddeck 1），这是一架改进版的“银箭”"),
          ("context", "L152", "他们还制定了生产第二架飞机巴德克2号（Baddeck 2）的计划"),
          ("result", "L152", "虽然，在“银箭”的基础上，该公司进行了大量改进，但两版巴德克飞机都没有投入批量化生产")],
         section=CAA),
]
