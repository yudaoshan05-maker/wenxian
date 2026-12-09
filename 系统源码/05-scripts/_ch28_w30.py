# -*- coding: utf-8 -*-
"""第 28 章 · 第 30 批：国内航线、DC-3 与航空基础设施（L580—L597）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·航空"

ITEMS = [
    card("C8421", "tat", "institution", "洲际空运公司", "Transcontinental Air Transport", "L580",
         "含宾夕法尼亚铁路在内的大财团所组航空公司，开办第一条美国东西海岸航线；1929 年推出空铁联运路线（乘客数次在火车与飞机间转换），未成功，财团不到一年解散。",
         "TAT, which tried a rail-and-air coast-to-coast route.",
         [("official_name", "L580", "包含宾夕法尼亚铁路在内的大财团洲际空运公司（TAT）"),
          ("collections", "L580", "组织了第一条美国东西海岸航线")],
         section=US, sub=""),

    card("C8422", "twa", "institution", "洲际和西部航空", "Transcontinental & Western Air", "L582",
         "TAT 合并西部航空快运后组成的航空公司（TWA）；因波音已与联合航空签约无法供货，转向道格拉斯，促成 DC-1 与 DC-3 系列。",
         "TWA, whose order set Douglas on its course.",
         [("official_name", "L582", "组建了“洲际和西部航空”（T&WA），简称TWA"),
          ("active_period", "L582", "TAT合并了“西部航空快运”")],
         section=US, sub=""),

    card("C8423", "boeing-247", "work", "波音 247", "Boeing 247", "L587",
         "1933 年推出的飞机，被视为第一架现代乘用飞机：空气动力学子弹头机鼻与低驾驶舱领先 DC-3 数年，并有全悬臂机翼、可收放起落架、自动驾驶仪与机翼机尾除冰铲；横越美国不到 8 小时。",
         "The 247, the first modern airliner.",
         [("title_original", "L587", "同一年，波音公司推出了一种更先进的飞机“波音247”，它被认为是第一架现代乘用飞机"),
          ("visual_features", "L587", "它的空气动力学的子弹头鼻子和低驾驶舱领先了DC-3好几年"),
          ("what_it_encodes", "L587", "它穿越美国不到8小时")],
         section=US, sub=""),

    card("C8424", "dc-1", "work", "DC-1", "Douglas DC-1", "L582",
         "道格拉斯 1933 年末为 TWA 开发的首架商用飞机，DC 即「道格拉斯商用」的缩写。",
         "The DC-1, Douglas's first commercial aircraft.",
         [("title_original", "L582", "1933年年末，道格拉斯公司为TWA开发了DC-1，这是它的第一架商用飞机")],
         section=US, sub=""),

    card("C8425", "dc-2", "work", "DC-2", "Douglas DC-2", "L589",
         "1934 年交付 TWA 并获其他航空公司订购的机型；美国航空尝试将其改为睡舱未果，因机身过窄，遂要求道格拉斯另造更大的飞机。",
         "The DC-2, too narrow to sleep in.",
         [("title_original", "L589", "1934年，TWA收到了DC-2")],
         section=US, sub=""),

    card("C8426", "dc-3", "work", "DC-3", "Douglas DC-3", "L589",
         "由 400 多名工程师与绘图师在雷蒙德领导下设计的机型，被视为第一架仅靠载客即可令航空公司盈利的飞机；硬铝外壳与整体空气动力学造型比波音 247 更圆润，并有 21 座日间型、14 座「空中卧车」与「空中客车」等型号。",
         "The DC-3, the first airliner profitable on passengers alone.",
         [("title_original", "L589", "这家公司请求道格拉斯公司设计一架更大的飞机，最终得到了DC-3"),
          ("visual_features", "L591", "它的硬铝外壳和整体的空气动力学造型使它与众不同，它比波音247棱角分明的机身更圆润"),
          ("what_it_encodes", "L589", "这是第一架仅靠载客能使航空公司盈利的飞机")],
         section=US, sub=""),

    card("C8427", "arthur-raymond", "person", "亚瑟·雷蒙德", "Arthur Raymond", "L589",
         "美国航空工程师（1899—1999），主持 DC-3 设计，组织 400 多名工程师与绘图师完成这一彻底改变航空业的机型。",
         "Arthur Raymond, who led the DC-3 team.",
         [("birth_death", "L589", "由航空工程师亚瑟·雷蒙德（Arthur Raymond, 1899—1999）领导")],
         section=US, sub=""),

    card("C8428", "douglas-aircraft", "institution", "道格拉斯飞机公司", "Douglas Aircraft", "L582",
         "美国飞机制造商，原只为军队设计飞机，1933 年起为 TWA 开发 DC-1、DC-2、DC-3，凭 400 余人的工程团队改变民航业格局。",
         "Douglas, the firm that made air travel pay.",
         [("official_name", "L582", "包括以前只为军队设计飞机的道格拉斯飞机公司"),
          ("collections", "L589", "道格拉斯公司组织了400多名工程师和绘图师")],
         section=US, sub=""),

    card("C8429", "american-airlines", "institution", "美国航空公司", "American Airlines", "L589",
         "美国航空公司，因 DC-2 机身过窄而促成 DC-3；在航空系统层面亦领先：1939 年在拉瓜迪亚机场开设面向一般乘客的海军上将俱乐部休息室，推出集中订票程序与美国第一套飞行交通管制系统。",
         "American Airlines, which pushed Douglas toward the DC-3.",
         [("official_name", "L589", "美国航空公司没能成功地将DC-2改为睡舱"),
          ("collections", "L595", "将它的海军上将俱乐部休息室开放给一般乘客")],
         section=US, sub=""),

    card("C8430", "aviation-infrastructure", "concept", "航空系统的基础设施", "aviation infrastructure", "L595",
         "与机体设计无关却决定航空成败的环节：交通管制、售票与机场。美国航空以 DC-3 机队建立雄心勃勃的服务体系，并制定美国第一套飞行交通管制系统与集中订票程序。",
         "Air traffic control, ticketing and airports as design problems.",
         [("thesis", "L595", "美国航空公司还在其他一些与飞机设计不直接相关，但在航空系统发展中非常重要的领域上领先"),
          ("context", "L595", "包括交通控制、售票和机场"),
          ("influence", "L595", "它还推出了一套集中程序用来订票，并制定了美国第一套飞行交通控制系统")],
         section=US, sub=""),

    card("C8431", "air-commerce-act-1926", "event", "《美国航空商务法案》", "Air Commerce Act", "L597",
         "1926 年通过，为建立国家航空交通网络而规定：机场由地方政府建设，联邦政府保留导航援助与航线设计权，其权责划分如同对国家水运的控制。",
         "The 1926 act that divided airports from airways.",
         [("date", "L597", "1926年，《美国航空商务法案》通过"),
          ("cause", "L597", "为了创建一个国家航空交通网络，提出由地方政府建设机场，而联邦政府保留导航援助和航线的设计权")],
         section=US, sub=""),

    card("C8432", "airport-terminal", "term", "航站楼的两种原型", "two terminal prototypes", "L597",
         "美国第一批航站楼的两类模式：把候机室、办公室与机库合为一体的「航站机库」，以及模仿火车站的「简单航站楼」；1930 年代空运扩张使其规模与设计剧变。",
         "The hangar-terminal and the simple terminal.",
         [("term_original", "L597", "第一批航站楼的设计采纳了两种模式"),
          ("definition", "L597", "一种是将候机室和办公室与飞机库结合起来的航站飞机库；另一种是模仿火车站的“简单航站楼”")],
         section=US, sub=""),
]
