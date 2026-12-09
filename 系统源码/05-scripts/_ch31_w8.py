# -*- coding: utf-8 -*-
"""ch31 第 8 批：加拿大早期汽车与厂商（L133—L139）。"""
import _chapter_util as U
U.CHAPTER = "ch31"
U.CHAPTER_ZH = "英联邦国家：加拿大、澳大利亚和新西兰"
U.VERSION = "1.4.0"
from _chapter_util import card

CAI = "英联邦·加拿大交通"

ITEMS = [
    card("C9242", "canada-early-automobiles", "concept", "加拿大早期汽车", "Canada's earliest automobiles", "L133",
         "独立发明家打造首批汽车：蒙哥马利 1895 三轮车靠弹簧驱动，福斯 1897 造首辆汽油车。",
         "Independent inventors built Canada's first cars.",
         [("thesis", "L133", "与美国和欧洲一样，独立发明家们在加拿大打造了第一款汽车设计"),
          ("constitutive_terms", "L133", "1895年，汤姆·蒙哥马利（Tom Montgomery，生卒不详）设计了一辆三轮车，由一个必须手动上发条的巨大弹簧推动，行驶距离不超过一个城市街区"),
          ("constitutive_terms", "L133", "乔治·福德·福斯（George Foote Foss, 1876—1968），一名机械师、铁匠和自行车修理工，据说就是他于"),
          ("context", "L135", "1897年发明了第一辆加拿大汽油车，即后来的福斯汽车（Fossmobile）")],
         section=CAI),

    card("C9243", "george-foote-foss", "person", "乔治·福德·福斯", "George Foote Foss", "L135",
         "机械师铁匠自行车修理工，发明福斯汽车，将引擎置于车前方易维护、变速器直接装转向柱，但未上装配线。",
         "George Foote Foss designed the Fossmobile.",
         [("birth_death", "L133", "乔治·福德·福斯（George Foote Foss, 1876—1968）"),
          ("contribution_scope", "L135", "与其他设计师不同，福斯将引擎装在了车的前方而非座位下方，从而使汽车更易维护"),
          ("contribution_scope", "L135", "他还将变速器直接安装在转向柱上，这是一个超前的设计"),
          ("context", "L135", "尽管福斯有机会在装配线上生产汽车，但是他并没有这样做")],
         section=CAI),

    card("C9244", "canada-early-car-makers", "concept", "加拿大早期汽车厂商", "Early Canadian car makers", "L135",
         "福斯汽车外有莱罗伊、罗素、灰色多特、雷奥、布鲁克斯蒸汽机等早期车，失败率高，美国车渐主导。",
         "Many early Canadian car makers failed as US cars dominated.",
         [("constitutive_terms", "L135", "除福斯汽车外，还有其他一些早期的加拿大车，例如由米尔顿（Milton，生卒不详）和尼尔森·古德（Nelson Good，生卒不详）设计于1899年的莱罗伊（LeRoy）汽车"),
          ("constitutive_terms", "L135", "莱罗伊汽车的确也曾一度投产，但没有持续下去"),
          ("constitutive_terms", "L135", "许多其他制造商也尝试进行汽车制造，如1906年至1915年间在多伦多制造的罗素（Russel）汽车、1916年至1923年间查塔姆生产的灰色多特（Gray-Dort）、在圣凯瑟琳生产的雷奥（Reo）、1924年于斯特拉特福（Stratford）生产的布鲁克斯蒸汽机（Brooks Steamer）等"),
          ("result", "L135", "虽然加拿大汽车公司十分积极，但它们的失败率非常高，与此同时，美国汽车逐渐开始主导加拿大汽车产业")],
         section=CAI),

    card("C9245", "ford-canada", "institution", "加拿大福特公司", "Ford Canada", "L137",
         "1904 年加拿大首家美国汽车公司，当年产 117 辆 C 型车，1908 年 T 型车取代并部分用加拿大原件。",
         "Ford Canada was the first US car company in Canada.",
         [("official_name", "L137", "在加拿大成立的第一家美国汽车公司是1904年的加拿大福特公司"),
          ("result", "L137", "当年，新公司生产了117辆C型车"),
          ("constitutive_terms", "L137", "1907年，福特制造了四款不同的汽车：B型、C型、R型和S型"),
          ("constitutive_terms", "L137", "而到1908年，T型车取而代之，并因使用了部分加拿大原件而与美国设计有一些差异"),
          ("context", "L137", "在二战前几十年里，福特生产了许多复制美国福特的加拿大车型，不过比美国的产量要低很多"),
          ("context", "L137", "两者之间也存在不少差异，例如，加拿大福特的无蓬座椅的样式要更加多样化，而且加拿大福特还于1936年生产了至尊豪华（Special Deluxe）轿车")],
         section=CAI),

    card("C9246", "mclaughlin-buick", "institution", "麦克劳克林-别克公司", "McLaughlin-Buick", "L139",
         "1908 年麦克劳克林家族与美别克协议产车，别克并入通用后产雪佛兰，1938 年加拿大通用成立产 300 多万辆。",
         "McLaughlin-Buick began Canadian Buick production.",
         [("official_name", "L139", "麦克劳克林-别克公司（McLaughlin-Buick）于1908年在加拿大起步"),
          ("active_period", "L139", "当时，曾经营麦克劳克林运输公司（McLaughlin Carriage Company）的麦克劳克林家族的成员与美国别克公司（American Buick Company）签订了协议：生产一辆运用别克公司技术的麦克劳克林汽车"),
          ("evolution", "L139", "在别克成为新通用汽车公司的一部分之后，加拿大公司开始生产雪佛兰，不过，它是为麦克劳克林兄弟设计的一款量身定制的产品"),
          ("result", "L139", "到1938年，加拿大通用汽车公司（General Motors of Canada）从麦克劳林出售给美国通用汽车管理公司（American GM management）的公司中成立，并生产了300多万辆汽车"),
          ("context", "L139", "加拿大史蒂倍克公司（Studebaker）建立于1910年"),
          ("context", "L139", "1925年，加拿大克莱斯勒（Chrysler Canada）成为加拿大麦克斯韦-查尔默斯汽车公司（Maxwell-Chalmers Motor Company）的继承者"),
          ("context", "L139", "由于产量很高，在20世纪20年代，加拿大汽车购买量仅次于美国")],
         section=CAI),
]
