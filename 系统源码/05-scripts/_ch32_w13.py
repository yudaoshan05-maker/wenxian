# -*- coding: utf-8 -*-
"""ch32 第 13 批：伊拉克与外约旦（L266—L294）。"""
import _chapter_util as U
U.CHAPTER = "ch32"
U.CHAPTER_ZH = "近东及中东地区"
U.VERSION = "1.4.0"
from _chapter_util import card

IQ = "近东中东·伊拉克与外约旦"

ITEMS = [
    card("C9708", "iraq-ottoman-selective-modernization", "concept", "伊拉克的奥斯曼选择性现代化", "Selective modernization in Ottoman Iraq", "L266",
         "汽船、港口、电报和公路改善先行，铁路建设落后于周边地区。",
         "Steamships, ports and telegraph preceded railways.",
         [("thesis", "L266", "19世纪的伊拉克仍是奥斯曼帝国的一部分，经历了有选择性的现代化过程"),
          ("context", "L266", "早在1835年时，底格里斯河和幼发拉底河上已经使用汽船，之后随着贸易的增加在19世纪60年代建设了巴士拉的港口设施，与此同时也建设了连接巴格达和首都伊斯坦布尔的电报线路"),
          ("context", "L266", "公路系统得以改进，但铁路建设则晚于该地区的其他地方")],
         section=IQ),

    card("C9709", "midhat-pasha", "person", "米德哈特·帕沙", "Midhat Pasha", "L268",
         "1822—1883 年，1869 年就任巴格达首领，推动伊拉克现代化。",
         "Midhat Pasha governed Baghdad and promoted modernization.",
         [("birth_death", "L268", "米德哈特·帕沙（Midhat Pasha, 1822—1883）")],
         section=IQ),

    card("C9710", "midhat-baghdad-modernization", "event", "米德哈特在巴格达的现代化", "Midhat's modernization of Baghdad", "L268",
         "1869 年起引入城市规划、给水、铺路、路灯、电车、纺织厂、医院和桥梁。",
         "Midhat introduced urban infrastructure in Baghdad.",
         [("date", "L268", "1869年，随着米德哈特·帕沙（Midhat Pasha, 1822—1883）就任巴格达首领，现代化进程得到了一次重要推进"),
          ("result", "L268", "他引进了合理的城市规划技术，包括建设城市给水系统、铺砌路面、架设路灯"),
          ("result", "L268", "同时建设有轨电车、纺织厂和医院，以及跨越底格里斯河的桥梁"),
          ("result", "L268", "1872年任期结束之前，米德哈特·帕沙采取了许多推动区域经济的措施，发展了底格里斯河和幼发拉底河的蒸汽船只，以及波斯湾的海运服务"),
          ("result", "L268", "他还建立了一家印刷厂，印刷了现代化的教科书")],
         section=IQ),

    card("C9711", "iraq-agriculture-and-workshops", "concept", "伊拉克农业与手工作坊", "Iraqi agriculture and workshops", "L272",
         "农业为经济支柱，小作坊以传统技艺生产服装、皮革、金银器、铜器和陶瓷。",
         "Workshops produced clothing, leather, metalwork and ceramics.",
         [("thesis", "L272", "农业是伊拉克经济的支柱，辅以大量的小手工作坊，这些作坊以传统技艺生产并满足国内需求"),
          ("context", "L280", "里的作坊数量最多。这些作坊生产的产品包括服装，如阿拉伯头巾，一种用金银线刺绣的大方巾；awtar，一种棉织的长袍；供国内及欧洲的皮革制品；金银手工艺品；质量上乘的铜器以及陶瓷器具"),
          ("context", "L282", "1914年以前，伊拉克几乎没有使用电动机器的工厂，之后也几乎没有建成几座"),
          ("context", "L282", "更为普遍的是依靠人力或者畜力的小型设施"),
          ("context", "L282", "伊拉克手工艺人的生产范围较广，从为几家航运公司生产蒸汽船只的船体，到依据外国模型生产后膛式步枪都有涉猎；曾有几位作者在作品中描述过伊拉克手工艺人的敏锐的直觉力")],
         section=IQ),

    card("C9712", "iraq-boatbuilding", "concept", "伊拉克造船业", "Iraqi boatbuilding", "L284",
         "库筏、帆船和卡拉克木筏服务河流、海洋与沼泽运输。",
         "Guffas, sailing vessels and kalaks served Iraq's waterways.",
         [("thesis", "L284", "造船业是伊拉克的特长，手工作坊沿河散布"),
          ("visual_features", "L284", "库筏（Guffa）是一种使用柳条编织的古老圆形船只（图32.18）"),
          ("context", "L284", "兰佐尼（Adriano Lanzoni）记录了在巴士拉对帆船制造的重视，这种帆船用于海洋或者河流航行"),
          ("context", "L284", "造船者也设计和制造了用于该地区沼泽航行的特殊船舶"),
          ("context", "L284", "在提克里特（Tikrit）专门制造卡拉克（kalaks），一种由充气羊皮支撑的木筏"),
          ("evolution", "L284", "20世纪30年代，卡拉克（kalak）产业衰落，被现代船只取而代之")],
         section=IQ),

    card("C9713", "turkish-petroleum-company", "institution", "土耳其石油公司", "Turkish Petroleum Company", "L286",
         "1912 年由英国、荷兰、德国代表组成，获得在摩苏尔和巴格达周围找油的特许。",
         "TPC held the concession to explore oil around Mosul and Baghdad.",
         [("active_period", "L286", "1912年，英国、荷兰、德国各方的代表机构组成了土耳其石油公司（the Turkish Petroleum Company, TPC），并获得了政府特许在摩苏尔和巴格达周围寻找石油")],
         section=IQ),

    card("C9714", "iraq-oil-discovery-1927", "event", "1927 年伊拉克石油发现", "Oil discovery in Iraq, 1927", "L286",
         "基尔库克附近发现石油后，石油成为主要输出物并缓解制造业需求。",
         "Oil became Iraq's main export after the Kirkuk discovery.",
         [("date", "L286", "1927年，在基尔库克附近发现石油"),
          ("result", "L286", "从此，石油便成为伊拉克的主要输出物，并缓解了对发展制造业经济的需求"),
          ("context", "L286", "石油的发现与开采，可能是伊拉克在两次世界大战期间无法进一步发展工业的主要原因")],
         section=IQ),

    card("C9715", "transjordan-separation-1921", "event", "外约旦分离与准独立", "Transjordan's separation and quasi-independence", "L290",
         "英国将托管地分离，1921 年交阿卜杜拉管理，1923 年准独立，1946 年完全独立。",
         "Britain separated Transjordan and moved it toward independence.",
         [("cause", "L290", "出于政治原因，英国将所托管地区分离，并于1921年将其中的一部分交给了埃米尔·阿卜杜拉（Emir Abdullah），阿卜杜拉的兄弟费沙尔（Faisal）在同一年就任为伊拉克国王"),
          ("result", "L290", "外约旦于1923年开始了准独立状态，期间英国继续参与金融、军事以及外交事务，直至1946年完全独立")],
         section=IQ),

    card("C9716", "transjordan-crafts", "concept", "外约旦农业与手工艺", "Transjordanian agriculture and crafts", "L292",
         "农业为主、工业稀少，橄榄榨机、阿巴亚长袍、织毯和贝都因头饰构成主要手工生产。",
         "Agriculture and Bedouin crafts dominated Transjordan.",
         [("thesis", "L292", "外约旦基本上处于农业状态，几乎没有工业"),
          ("context", "L292", "诸如压榨橄榄油的木制榨机那样的古老的设施，依然是农业部门的主要生产工具，小型作坊出现了编制工艺"),
          ("context", "L292", "称为阿巴亚（abayas）（阿拉伯长袍）的贝都因人服装与织毯和地毯一同被织造，贝都因织工同时制作iqals 或头饰（head dresses）并编织皮带（plaited belts）")],
         section=IQ),

    card("C9717", "amman-arts-and-crafts-school", "institution", "安曼工艺美术学校", "Amman Arts and Crafts School", "L294",
         "政府设立，提供 3—4 年理论实践课程，分木工、皮革、编织和装饰专业。",
         "The Amman school trained craftsmen in four specialisms.",
         [("location", "L294", "在安曼（Amman）建立工艺美术学校"),
          ("active_period", "L294", "学校提供3至4年的理论和实践课程"),
          ("collections", "L294", "不同年级设有木工、皮革、编织和装饰专业")],
         section=IQ),
]
