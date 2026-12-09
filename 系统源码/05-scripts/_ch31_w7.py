# -*- coding: utf-8 -*-
"""ch31 第 7 批：加拿大铁路与粮食运输设备（L121—L131）。"""
import _chapter_util as U
U.CHAPTER = "ch31"
U.CHAPTER_ZH = "英联邦国家：加拿大、澳大利亚和新西兰"
U.VERSION = "1.4.0"
from _chapter_util import card

CAI = "英联邦·加拿大交通"

ITEMS = [
    card("C9236", "canada-transport-manufacturing-shift", "concept", "加拿大交通制造转型", "Shift in Canadian transport manufacturing", "L121",
         "19 世纪加拿大已是船舶火车发动机轨道车辆与农具制造国，20 世纪造船衰退而汽车繁荣，一战后涉飞机制造。",
         "Canada shifted from shipbuilding to autos and aircraft.",
         [("thesis", "L121", "19世纪，加拿大已经成为船舶、火车发动机、轨道机车车辆和农业设备的制造商"),
          ("context", "L121", "20世纪，造船业衰退，而汽车产业则变得繁荣起来"),
          ("context", "L121", "一战以后，加拿大也涉足军用飞机制造，随后也进入了其他类型飞机的制造领域")],
         section=CAI),

    card("C9237", "canada-railway-network", "concept", "加拿大铁路网", "Canada's railway network", "L123",
         "19 世纪轨道车辆业发展良好，密集铁路形成连接东西海岸的铁路网，以私营加拿大太平洋与国家铁路联合线路为主。",
         "Canada built a transcontinental railway network.",
         [("thesis", "L123", "火车发动机和轨道机车车辆制造产业在19世纪发展良好"),
          ("context", "L123", "加拿大公司和发明家引进了众多火车机车和车厢的创新设计"),
          ("constitutive_terms", "L123", "密集的铁路建设逐渐延伸形成了联系东西海岸的的铁路网。该铁路网以加拿大太平洋（Canadian Pacific）——一条私人出资建设的铁路线起头，并得到了加拿大国家铁路公司（Canadian National Railroad，简称CNR）联合线路的补充"),
          ("result", "L123", "该铁路网使各类原材料和商品得以在全国各地运输，并且可以运抵至与欧洲或美国相连的港口和铁路")],
         section=CAI),

    card("C9238", "cnr-diesel-locomotives", "event", "CNR 柴油机车", "CNR diesel locomotives", "L125",
         "1927 年 CNR 设计 6100 系列最后一批烧煤机车，1928 年造首台内燃机车 9000 系随后 9001 系。",
         "CNR introduced its first diesel locomotives in 1928.",
         [("date", "L125", "加拿大国家铁路公司于1927年创造设计了6100系列的机车"),
          ("constitutive_terms", "L125", "这是最后一批烧煤的发动机"),
          ("result", "L125", "1928年，CNR制造了第一台内燃机车9000系，随后又生产了9001系")],
         section=CAI),

    card("C9239", "cnr-9000-locomotive-design", "concept", "9000 系机车设计与影响", "Design and legacy of the 9000 locomotive", "L127",
         "由加机车公司、英联邦钢铁、加拿大西屋与美鲍德温联合设计，为当时世界最大内燃电力机车与北美首台柴油客运车头。",
         "The 9000 was North America's first diesel passenger locomotive.",
         [("constitutive_terms", "L127", "这些柴油机车车头是由安大略省金斯顿的加拿大机车公司（Canadian Locomotive Company）（负责机身制作）、英联邦钢铁公司（Commonwealth Steel Company）、加拿大西屋（Canadian Westinghouse）和美国鲍德温机车厂（American Baldwin Locomotive Works）联合设计的"),
          ("context", "L127", "当时，9000系是世界上最大的内燃机电力机车，它也是北美第一台柴油客运火车车头"),
          ("context", "L127", "加拿大太平洋铁路（Canadian Pacific Railroad）也于1937年引进了柴油机车"),
          ("critique", "L127", "受大萧条影响，CNR仅制造了几台柴油机车，这导致其失去了在20世纪30年代发展成一种富于创新的出口产品的机会")],
         section=CAI),

    card("C9240", "grain-handling-equipment", "concept", "加拿大粮食装卸设备", "Canadian grain handling equipment", "L131",
         "加拿大对铁道设计的主要贡献是为搬运粮食发明多种货车卸货设备，多为 20 世纪应对西部粮食生产。",
         "Canada invented specialized grain handling equipment.",
         [("thesis", "L131", "或许加拿大对铁道机车车辆设计的主要贡献在于加拿大人为搬运粮食发明了众多类型的货车和卸货设备"),
          ("context", "L131", "这些农用设备大多是在20世纪设计的，以应对加拿大西部巨大的粮食生产"),
          ("constitutive_terms", "L131", "其中最突出的是多米宁-豪（Dominion-Howe）的粮食卸货机")],
         section=CAI),

    card("C9241", "cd-howe-grain-unloader", "person", "C.D.豪与粮食卸货机", "C.D. Howe and the grain unloader", "L131",
         "移民美国工程师豪与纽维尔发明卸货机专利，8 分钟清空粮车仅需 2 人，其公司升降机主导西部且设计更优。",
         "C.D. Howe's grain unloader cut unloading time dramatically.",
         [("contribution_scope", "L131", "该机型的基本想法源自一位青年时期移民加拿大的美国工程师C.D.豪（C.D. Howe, 1886—1960）"),
          ("contribution_scope", "L131", "他与另一位年轻的加拿大工程师弗雷德·纽维尔（Fred Newell，生卒不详）共同合作发明了这项专利"),
          ("contribution_scope", "L131", "豪是C.D.豪公司的合伙人，该公司专门从事谷物升降机（grain elevator）建造并在加拿大西部占据了行业主导地位"),
          ("context", "L131", "比起其他公司的产品，该公司升降机的设计更好、效率更高且成本更低"),
          ("result", "L131", "相对于其他用一个小时卸粮的机器，它的粮食卸货机只需8分钟就能清空粮车，不仅如此，该机器仅需两名操作人员，而非之前的20名"),
          ("context", "L131", "一切都源于豪对谷物有效运输和储存系统的兴趣")],
         section=CAI),
]
