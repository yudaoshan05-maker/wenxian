# -*- coding: utf-8 -*-
"""ch31 第 10 批：加拿大飞机工业（L154—L162）。"""
import _chapter_util as U
U.CHAPTER = "ch31"
U.CHAPTER_ZH = "英联邦国家：加拿大、澳大利亚和新西兰"
U.VERSION = "1.4.0"
from _chapter_util import card

CAA = "英联邦·加拿大航空"

ITEMS = [
    card("C9253", "curtiss-canada", "institution", "加拿大柯蒂斯", "Curtiss-Canada", "L154",
         "柯蒂斯加拿大子公司改名，产首架美建美飞双引擎机柯蒂斯 H-4，并将 H 型飞船改良为陆用机 C-1。",
         "Curtiss-Canada built early twin-engine aircraft.",
         [("official_name", "L154", "柯蒂斯加拿大子公司，后来该公司改名为加拿大柯蒂斯（Curtiss-Canada）"),
          ("context", "L154", "一战之前，加拿大几乎没有其他的飞机设计活动"),
          ("representative_works", "L154", "该公司生产了柯蒂斯H-4（Curtiss H-4），首架在美国建造和飞行的双引擎飞机"),
          ("contribution_scope", "L154", "柯蒂斯加拿大子公司还将柯蒂斯H型飞船（Curtiss Model H flying boat）改良为陆用飞机C-1，并于1915年试飞成功")],
         section=CAA),

    card("C9254", "canadian-aeroplanes-canuck", "institution", "加拿大飞机有限公司与克纳克", "Canadian Aeroplanes Ltd and Canuck", "L156",
         "1917 年政府接管小飞机工程成立，受美柯蒂斯 JN-3 启发自研军用训练机克纳克，首个带控制杆飞机，产 1260 架。",
         "Canadian Aeroplanes produced the Canuck trainer.",
         [("official_name", "L156", "加拿大飞机有限公司（Canadian Aeroplanes Ltd）"),
          ("active_period", "L156", "飞机产业的一个重大突破发生在1917年。当时，加拿大政府接管了几家小型飞机工程，成立了加拿大飞机有限公司"),
          ("contribution_scope", "L156", "该公司受到美国训练机柯蒂斯JN-3的启发，在一战结束前为加拿大空军自主研发了一架军用训练机克纳克（Canuck）"),
          ("visual_features", "L156", "它带有金属舵和再设计的尾鳍，同时，它成为美国或加拿大第一个带有控制杆的飞机"),
          ("result", "L156", "先后至少完成了1260架克纳克飞机的生产，这也使之成为加拿大第一架批量生产的飞机")],
         section=CAA),

    card("C9255", "canadian-vickers", "institution", "加拿大维克斯", "Canadian Vickers", "L158",
         "20 年代英国维克斯成立，战前生产大量飞机，1923 年获合约供维京飞船，1926 年投产自行设计的 Vickers Vedette。",
         "Canadian Vickers built aircraft before WWII.",
         [("active_period", "L158", "20世纪20年代，英国航空公司维克斯（Vickers）成立了加拿大维克斯公司（Canadian Vickers），负责在第二次世界大战前生产大量的飞机"),
          ("contribution_scope", "L158", "1923年，这家加拿大公司赢得了一份合约，向加拿大空军提供维克斯维京飞船（Vickers Viking flying boat）"),
          ("context", "L158", "该公司生产了部分自主设计的飞机，还合法制造了其他非自主研发的飞机"),
          ("contribution_scope", "L158", "加拿大维克斯公司也对小型越野飞机感兴趣，并生产了一架“维克斯之星”（Vickers Vedette），于1926年投入生产")],
         section=CAA),

    card("C9256", "elsie-mcgill", "person", "埃尔西·麦吉尔", "Elsie McGill", "L160",
         "1938 年加拿大汽车铸造厂聘为首位女性首席航空工程师，主项目枫叶 II 高海拔训练机，未被加空军采用却在墨西哥量产。",
         "Elsie McGill was Canada's first female chief aeronautical engineer.",
         [("contribution_scope", "L160", "1938年，加拿大汽车铸造厂（Canada Car and Foundry）聘请了埃尔西·麦吉尔（Elsie McGill, 1905—1980）为其首席航空工程师，她是首位拥有该职位的女性"),
          ("representative_works", "L160", "她的主要项目是枫叶II（Maple Leaf II），一种在高海拔地区性能优异的新型的训练飞机"),
          ("contribution_scope", "L160", "麦吉尔仅仅改造了公司早期生产的训练飞机上的几个部件，却创造出了一个全新的设计"),
          ("context", "L160", "虽然，由于该飞机对更高素质的训练师提出了要求，因此并没有被加拿大空军采用，却在墨西哥得到了大量生产"),
          ("context", "L160", "它的特殊性能特别适用于许多情况各异的小型机场")],
         section=CAA),

    card("C9257", "trans-canada-airlines", "institution", "环加拿大航空", "Trans-Canada Airlines", "L162",
         "1937 年议会成立首家客运航空公司，CNR 子公司初仅两架客机；C.D.豪为支持者并任铁路运河部长。",
         "Trans-Canada Airlines was founded in 1937.",
         [("official_name", "L162", "环加拿大航空（Trans-Canada Airlines）"),
          ("active_period", "L162", "1937年，加拿大议会成立了第一家客运航空公司"),
          ("context", "L162", "它是加拿大国家铁路的一个子公司，成立之初，仅有两架客机"),
          ("contribution_scope", "L162", "1935年，总理威廉·麦肯齐·金（Prime Minister William Mackenzie King）任命谷物升降机巨头C.D.豪为铁路和运河部部长，豪也是这家航空公司坚定的支持者"),
          ("context", "L162", "在担任部长期间，豪一直支持着该航空公司的业务，并持续到战后年代里该公司的扩张")],
         section=CAA),
]
