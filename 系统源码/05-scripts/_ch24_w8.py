# -*- coding: utf-8 -*-
"""第 24 章 · 第 8 批：希腊（政治、工业化、广告与旅游）（L689—L753）。"""
import _chapter_util as U
U.CHAPTER = "ch24"; U.CHAPTER_ZH = "西欧与南欧（1900—1939）"; U.VERSION = "1.3.19"
from _chapter_util import card

GRC = "希腊"; SPA = "西班牙"

ITEMS = [
    card("C4278", "eleutherios-venizelos", "person", "埃莱夫塞里奥斯·韦尼泽洛斯", "Eleuthérios Venizélos", "L689",
         "克里特岛政治家，1909 年政变后上台，推动宪法改革与经济发展，一战中使希腊加入同盟国、扩大疆土，被视为创造现代希腊的人。",
         "Eleuthérios Venizélos, the Cretan statesman credited with creating modern Greece.",
         [("contribution_scope", "L689", "一些人认为他是创造现代希腊的人"),
          ("context", "L689", "他引入了更为广泛的宪法改革和经济发展计划"),
          ("note", "L689", "在他的带领之下，希腊在第一次世界大战中加入了同盟国阵营")],
         section=GRC, sub=""),

    card("C4279", "ioannis-metaxas", "person", "伊万尼斯·梅塔克萨斯", "Ioannis Metaxas", "L695",
         "希腊右翼将军，1936 年成为总理建立独裁统治至 1941 年；效仿墨索里尼希特勒采用军事化手段，提出「第三希腊文明」民族主义愿景。",
         "Ioannis Metaxas, the Greek general who established a dictatorship in 1936 and promoted the 'Third Hellenic Civilization'.",
         [("contribution_scope", "L695", "1936年，右翼将军伊万尼斯·梅塔克萨斯（Ioannis Metaxas）成为总理"),
          ("context", "L695", "并将其融入他称之为“第三希腊文明”（Third Hellenic Civilization）的新的民族主义视野中去")],
         section=GRC, sub=""),

    card("C4280", "third-hellenic-civilization", "concept", "第三希腊文明", "Third Hellenic Civilization", "L695",
         "梅塔克萨斯提出的民族主义愿景，赞美古希腊尤其斯巴达成就，试图与中世纪拜占庭价值结合。",
         "Third Hellenic Civilization, Metaxas's nationalist vision combining ancient Spartan and Byzantine values.",
         [("thesis", "L695", "他重拾过去的价值观，赞美古希腊，特别是斯巴达人的成就"),
          ("context", "L695", "试图把这些价值观与中世纪拜占庭帝国的价值观结合")],
         section=GRC, sub=""),

    card("C4281", "eon-youth", "institution", "国家青年组织 EON", "EON", "L697",
         "梅塔克萨斯仿法西斯青年运动建立的希腊青年组织（Ethniki Organosis Neolaeas），有制服旗帜、双头斧标志与摄影杂志，1941 年随其去世解散。",
         "EON, the Greek fascist-style youth organization founded by Metaxas in 1936.",
         [("official_name", "L697", "建立了一个“国家青年组织”（Ethniki Organosis Neolaeas），简称“EON”"),
          ("context", "L697", "像意大利和德国的法西斯青年运动一样，EON的成员有自己的制服和旗帜"),
          ("note", "L697", "但是这个组织只持续了4年，在他去世那年解散")],
         section=GRC, sub=""),

    card("C4282", "artemis-yagou", "person", "阿耳特弥斯·亚戈", "Artemis Yagou", "L701",
         "希腊设计史学者，著有《脆弱的创新：希腊设计史》；认为士麦那灾难带来的 150 万难民推动希腊工业化与资本主义扩张。",
         "Artemis Yagou, Greek design historian who argued the Smyrna refugee influx drove Greek industrialization.",
         [("contribution_scope", "L701", "按照阿耳特弥斯·亚戈（Artemis Yagou）的说法，士麦那灾害把150万难民带到了希腊"),
          ("context", "L701", "她认为这推动了工业化并加快了资本主义扩张的步伐")],
         section=GRC, sub=""),

    card("C4283", "refugee-craft-labor", "concept", "难民工艺劳动力", "Refugee craft labour", "L701",
         "士麦那难民带来的纺织、陶瓷、木雕、金属制品等多元专业技能劳动力，为希腊引入地毯制造等新工业部门。",
         "The multilingual craft skills brought by Smyrna refugees, which introduced new industries such as carpet-making to Greece.",
         [("thesis", "L701", "难民的涌入创造了纺织、挂毯制造、陶瓷、木雕、金属制品和装饰画等领域具有各种专业知识的多元文化劳动力结构"),
          ("context", "L701", "因而给希腊引入了新的工业部门，如地毯制造")],
         section=GRC, sub=""),

    card("C4284", "permanent-exhibition-greece", "event", "希腊产品常设展", "Permanent Exhibition of Greek Products", "L707",
         "1922—1938 年在雅典举办的展览，政府推动国家工业发展之举；除目录外公司还用产品目录等促销技术建立市场。",
         "The Permanent Exhibition of Greek Products held in Athens 1922–38 to promote national industry.",
         [("contribution_scope", "L707", "其中就有1922年至1938年间在雅典举办的希腊产品常设展"),
          ("context", "L707", "许多公司还采取了促销技术，如产品目录，从而建立起一个市场")],
         section=GRC, sub=""),

    card("C4285", "kioutacheia", "concept", "屈塔希亚陶器", "Kioutacheia", "L713",
         "希腊陶器，通过强调「希腊特色」制造民族主义购买冲动，声称保持传统希腊艺术形式。",
         "Kioutacheia pottery, marketed through Greekness and claims to preserve traditional Greek art forms.",
         [("thesis", "L713", "那些在本土产品通过强调它们的“希腊特色”（Greekness），来制造出于民族主义的购买冲动"),
          ("context", "L713", "这便是“屈塔希亚”（Kioutacheia）陶器的情况，他们声称他们的陶瓷制品保持着传统的希腊艺术形式")],
         section=GRC, sub=""),

    card("C4286", "elvira-company", "institution", "埃尔维拉公司", "Elvira", "L715",
         "希腊无线电设备制造公司，需要工程师技术人员等专家，反映难民工艺技能与工业制造人才需求之间的落差。",
         "Elvira, a Greek radio equipment maker that struggled to find qualified engineers and technicians.",
         [("official_name", "L715", "“埃尔维拉”（Elvira）就是一个例子"),
          ("contribution_scope", "L715", "埃尔维拉是一家制造无线电设备的公司，他们需要的是工程师、技术人员和其他专家")],
         section=GRC, sub="firm"),

    card("C4287", "erga-magazine", "publication", "《工作》杂志", "Erga", "L719",
         "希腊杂志，反驳反工业化观点，认同技术教育与手工工作价值，鼓励在年轻人中培养对此的热情。",
         "Erga, a Greek magazine defending industrialization and technical education.",
         [("title_original", "L719", "《工作》（Erga）"),
          ("contribution_scope", "L721", "杂志反驳了反工业化的观点，秉持对技术教育和手工工作价值的强烈认同")],
         section=GRC, sub="periodical"),

    card("C4288", "maria-nicholas", "person", "玛丽亚·尼古拉斯", "Maria Nicholas", "L727",
         "希腊广告史研究者，著硕士论文《二十世纪希腊广告史》；指出 1924 年共和国建立开放大众传媒预示广告公司蓬勃发展。",
         "Maria Nicholas, whose thesis on twentieth-century Greek advertising charted the rise of Greek ad agencies.",
         [("contribution_scope", "L727", "1924年希腊共和国的建立开放了大众传媒，从而预示了广告公司的蓬勃发展")],
         section=GRC, sub=""),

    card("C4289", "kastanakis-spachis", "institution", "卡赞扎基斯-斯波拉凯斯工作室", "Kastanakis-Spachis", "L737",
         "希腊最早的广告商业艺术工作室之一，由尼可斯·卡赞扎基斯和 A.斯波拉凯斯创立；为帕帕斯查特斯烟草设计现代风格海报。",
         "Kastanakis-Spachis, one of Greece's earliest advertising studios, designing modern posters for Papastratos tobacco.",
         [("official_name", "L737", "卡赞扎基斯-斯波拉凯斯（Kastanakis-Spachis）是希腊最早的广告和商业艺术工作室之一"),
          ("contribution_scope", "L737", "该工作室的客户包括“帕帕斯查特斯”（Papastratos）烟草公司，并为这家公司以不同的现代风格设计了第一批海报")],
         section=GRC, sub=""),

    card("C4290", "minos-agency", "institution", "米诺斯广告公司", "Minos", "L743",
         "米诺斯·西米尼迪斯创立的希腊广告公司，成为希腊最大广告公司之一，在产品营销、市场调研等领域扮演先驱角色。",
         "Minos, one of Greece's largest ad agencies, a pioneer in marketing and market research.",
         [("official_name", "L743", "由米诺斯·西米尼迪斯（Minos Symeonidis）创立的“米诺斯”（Minos）"),
          ("contribution_scope", "L743", "这家公司成为希腊最大的广告公司之一，在产品营销、市场调研和其他相关领域扮演了先驱者角色")],
         section=GRC, sub=""),

    card("C4291", "greek-tourism-posters", "concept", "希腊旅游海报", "Greek tourism posters", "L747",
         "1927 年希腊国家旅游局成立后委托制作的旅行海报，突出历史宝藏与景点；女设计师波丽克罗尼埃迪等参与，兼作二战抵抗宣传。",
         "Greek tourism posters commissioned from 1927 by the National Tourism Organization to attract foreign visitors.",
         [("contribution_scope", "L747", "政府于1927年在新闻和旅游部下设希腊国家旅游局，并开始委托有关人士制作旅行海报来吸引外国旅行者"),
          ("context", "L747", "这些海报中的一部分重点突出希腊的历史宝藏和其他受欢迎的景点")],
         section=GRC, sub=""),

    card("C4292", "victory-freedom-poster", "work", "《胜利，自由》海报", "Victory, Freedom", "L753",
         "画家乔治斯·古纳罗伯勒斯 1940 年设计的希腊抵抗海报，描绘圣母玛利亚拥抱奔赴战场的希腊士兵。",
         "Georgios Gounaropoulos's 1940 Greek resistance poster of the Virgin embracing a departing soldier.",
         [("title_original", "L753", "《胜利，自由：圣母与他同在》（Victory, Freedom. May the Virgin Be With Him），海报，1940 年"),
          ("description", "L747", "他描绘了一个圣母玛利亚拥抱着的希腊士兵奔赴战场的场景")],
         section=GRC, sub=""),

    card("C4293", "barcelona-universal-exhibition-1888", "event", "1888 巴塞罗那世界博览会", "Barcelona Universal Exhibition 1888", "L575",
         "1888 年巴塞罗那世博会，加泰罗尼亚工业发展受称道并持续发展；也是 1929 年国际展览设想重现的盛况参照。",
         "The 1888 Barcelona Universal Exhibition, which showcased Catalonia's industrial development.",
         [("context", "L575", "在1888年的巴塞罗那世界博览会（Barcelona's Universal Exhibition）上，加泰罗尼亚（Catalonia）的工业发展被广为称道"),
          ("note", "L585", "被设定为一场全国性的足以重现巴塞罗那1888年国际展览会盛况的大型展览")],
         section=SPA, sub=""),
]
