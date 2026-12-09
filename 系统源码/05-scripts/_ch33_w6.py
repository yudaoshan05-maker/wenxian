# -*- coding: utf-8 -*-
"""ch33 第 6 批：本土企业与棕榈油机械化（L118—L138）。"""
import _chapter_util as U
U.CHAPTER = "ch33"
U.CHAPTER_ZH = "非洲（1900—1945）"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "非洲·本土企业与机械化"

ITEMS = [
    card("C10019", "allidina-visram", "person", "阿里迪纳·卫斯兰", "Allidina Visram", "L118",
         "东非印度商人，1901为乌干达铁路建商店，扩展到制革锯木轧棉肥皂家具厂。",
         "An Indian merchant who built shops and factories along the Uganda railway.",
         [("birth_death", "L118", "阿里迪纳·卫斯兰（Allidina Visram, 1863—1916）"),
          ("contribution_scope", "L118", "1901年，卫斯兰创办了多家为乌干达铁路建设者提供食物和其他必需品的商店，而这条铁路将肯尼亚和乌干达联系了在一起。"),
          ("contribution_scope", "L118", "从肯尼亚开始，卫斯兰把自己的创业范围扩展到了乌干达的众多城镇，创办了许多商店和其他企业，如制革厂、锯木厂、轧棉厂、肥皂厂、家具厂。")],
         section=PS),

    card("C10020", "local-enterprise-significance", "concept", "本土企业意义", "Significance of local enterprise", "L118",
         "本土企业使工人获机械化与维修经验，手工艺人可为本地消费者供货。",
         "Local firms gave workers mechanical experience and served local consumers.",
         [("thesis", "L118", "在阿奇莫塔学院（Achimbota College）创办本地手工艺企业的尝试是探索的更大一部分，虽然这不具有普遍性，却拉开了不依赖殖民者支持的本土企业的发展序幕。"),
          ("result", "L118", "这些企业生产的产品各不相同，它们为工人提供机会以获得机械化生产和机械维修的经验，也使得手工艺人可以为当地消费者提供产品。")],
         section=PS),

    card("C10021", "nigeria-sawmills-factory", "institution", "尼日利亚锯木厂与家具厂", "Nigerian sawmills and furniture factory", "L120",
         "一战后英办厂产难进口商品，拉各斯家具厂用进口机械与本地木材造木桶门窗家具。",
         "Wartime scarcity led British-run sawmills and a Lagos furniture factory.",
         [("active_period", "L120", "在尼日利亚，由于第一次世界大战造成的经济困难，促使英国创办了一些工厂来生产某些难以进口的商品。"),
          ("collections", "L120", "其中的一个例子是锯木厂，这些锯木厂可以将原木变成用于家具生产的廉价木材。"),
          ("collections", "L120", "在拉各斯建立了一个为所有政府办公楼以及其他一些木工车间制造家具的工厂，该工厂的车间装配有进口的动力传动的机械化设备，利用当地木材生产木桶、门、窗框和家具。")],
         section=PS),

    card("C10022", "kano-cloth", "concept", "卡诺布", "Kano cloth", "L122",
         "尼日利亚手工棉布，白色或彩色纺线织成，质优受欧洲侨民青睐，出口英超本土产品。",
         "A Nigerian handwoven cotton cloth whose exports outsold local British products.",
         [("thesis", "L122", "尼日利亚纺织业也获得了蓬勃发展，它们生产耐用的手工棉卡诺布（Kano cloth），这是用白色或彩色纺线纺织的布料。"),
          ("context", "L122", "由于产品质量精良，许多欧洲侨民喜欢用来制作热带服、马裤和女装。"),
          ("result", "L122", "作为出口产品，尼日利亚布料在英国的受欢迎程度超过了英国本土产品，这也是殖民地政府不支持其发展的原因之一")],
         section=PS),

    card("C10023", "essuman-gwira-machine", "person", "W.安苏明·维拉", "W. Essuman Gwira", "L124",
         "1912年发明廉价易产易操作的小型棕榈油加工机，黄金海岸农业部门雇员。",
         "Inventor of a cheap, simple palm-oil processing machine in 1912.",
         [("contribution_scope", "L124", "1912年，W.安苏明·维拉（W.EssumanGwira,生卒不详）发明了一种小型棕榈油加工机，这种机械具有价格低廉、易于生产和操作简单的特点，这使得更多非洲人能够参与到企业生产中来。"),
          ("occupation", "L124", "W.安苏明·维拉（W.EssumanGwira）原本是黄金海岸的政府农业管理部门的一名雇员。")],
         section=PS),

    card("C10024", "native-rights-protection-society", "institution", "土著人权益保护协会", "Native Rights Protection Society", "L124",
         "1897年成立，为黄金海岸人利益向英政府施压要求投资非洲人炼油机械。",
         "A society pressing Britain to invest in African-owned oil machinery.",
         [("active_period", "L124", "成立于1897年的土著人权益保护协会，为黄金海岸当地人的利益向英国政府施压，希望对非洲人使用的炼油机械进行投资。"),
          ("result", "L124", "英国政府拒绝了这一要求，反而支持利弗兄弟公司（Lever Brothers）的加工特许权，这一决定的理由是他们认为当地人还没有独立进行油料加工的能力。")],
         section=PS),

    card("C10025", "duchscher-press", "concept", "duchscher 压力机", "Duchscher press", "L126",
         "1922后英国试机械化，选卢森堡duchscher压力机，成本低容量大但仅数百台作用有限。",
         "A Luxembourgish press chosen by Britain with limited uptake.",
         [("thesis", "L126", "在比利时刚果和东南亚的更高效棕榈油的冲击下，英国政府开始尝试机械化作业。"),
          ("context", "L126", "1922年以后，各类手动压油机被发明出来，政府最终选定了卢森堡的公司生产的duchscher压力机。"),
          ("result", "L126", "由于其成本低、容量大，被认为优于参与竞争的英国品牌。然而，就棕榈油的从业人员而言，实际投入使用的压油机的数量最多也就几百台，起到的作用并不明显。因此，duchscher压油机对棕榈油行业的产量提高上影响有限。")],
         section=PS),

    card("C10026", "gwira-vs-duchscher", "concept", "维拉发明的评价", "Assessing Gwira's invention", "L130",
         "维拉发明与duchscher孰优难判，但体现非洲人发明新 machine 的能力。",
         "Gwira's machine evidenced African inventive capacity despite uncertain superiority.",
         [("thesis", "L130", "Essuman Gwira）的发明，他的产品与 duchscher 压油机在性能以及销量上孰优孰劣，现在很难做出判定。"),
          ("result", "L130", "作为本地设计和生产的设备，它体现了非洲人发明新机器的能力，也可能激励了能有助于生产更便宜的产品和为非洲人提供了新的创业机会的其他相关发明。")],
         section=PS),

    card("C10027", "miller-hand-press-1939", "work", "米勒手动压油机", "Miller Hand Press", "L132",
         "1939联合公司工程部据旧气缸原理造，因担心战断供应被政府采用。",
         "A 1939 hand press adopted over fears of wartime supply cuts.",
         [("creator", "L132", "1929年后，非洲联合公司（the United Africa Company）在尼日利亚控制着超过 $40\\%$ 的殖民地进出口贸易，该公司要求其工程部设计更经济的手动压油机。"),
          ("date", "L132", "1939年，根据旧气缸压油机的原理，该部门生产出米勒手动压油机（Miller Hand Press）。"),
          ("result", "L132", "由于担心即将爆发的战争可能会切断duchscher压油机的供应，政府采用了米勒手动压油机。")],
         section=PS),

    card("C10028", "pioneer-oil-mill", "work", "先锋油磨", "Pioneer Oil Mill", "L132",
         "联合公司工程部发明，介于手动与机械化之间的折中方案。",
         "A mill between manual processing and full mechanization.",
         [("creator", "L132", "通过非洲联合公司的工程部的进一步研究，更大型的先锋油磨（Pioneer Oil Mill）被发明出来，它是介于手动加工与机械化作业之间的折中方案，上述提及的利弗兄弟公司等多采用后者。")],
         section=PS),

    card("C10029", "oil-mill-problems", "concept", "油磨的问题", "Problems of the oil mills", "L134",
         "从业者多为女性失工作，需近棕榈林与小生产者，运输缺乏、技术要求高。",
         "Mechanization displaced women workers and demanded scarce skills.",
         [("thesis", "L134", "虽然这类马达驱动的油磨被大量投入使用，其最初的试验却引出一系列问题。"),
          ("context", "L134", "首先，至少在尼日利亚的棕榈油加工技术领域，包括手工作业在内，其从业者主要是女性。因此，这使得她们失去了工作的机会。"),
          ("context", "L134", "榨油坊需要临近棕榈树林设置，也要与许多小生产者保持较近的距离。汽车运输在这里并不普及，而大多数生产者也买不起自行车，因此，徒步和头部搬运仍然是他们的唯一选择。"),
          ("context", "L134", "榨油坊运营还需要较高的技术技能，而许多从业者并不具有这些能力。")],
         section=PS),

    card("C10030", "oil-mill-impact-susan-martin", "concept", "榨油坊影响", "Impact of oil mills", "L136",
         "苏珊·马汀指榨油坊创造就业但减少贸易参与者，效率低备件贵缺熟手小农减少。",
         "Susan Martin noted new jobs but fewer smallholder participants.",
         [("context", "L136", "直到第二次世界大战结束，少数的榨油坊才得以开办。最初有强烈的反对声音，但到了1960年，已经有相当多的榨油坊被投入使用。"),
          ("thesis", "L136", "正如苏珊·马汀（Susan Martin）所言，不管怎样，榨油坊创造了新的就业岗位，也明显降低了尼日利亚棕榈油贸易参与人员的数量，如农民和技术人员。"),
          ("critique", "L136", "此外，与之前的境况一样，榨油坊也被同样的问题所困扰：操作效率低下、备件成本高、缺乏熟练的人员运行和维护它们，最后，它们导致棕榈油行业小农参与者的减少。")],
         section=PS),

    card("C10031", "mechanization-artisan-opportunities", "concept", "机械化对手艺人机会", "Mechanization and artisan opportunities", "L138",
         "榨油机与加工设备引手艺人迁居，技工修车修机，工业废弃物催生拼装新形式。",
         "Machinery drew artisans near mills and created repair and salvage work.",
         [("thesis", "L138", "榨油机和其他机械化加工设备的引进，为那些迁移到榨油坊和种植园附近居住的手工艺人创造了机会。"),
          ("context", "L138", "这和一些技工的工作情况相类似，他们为不断增加的进口轿车与进口巴士提供维护，还维修大量的进口自行车、旧轿车、故障机器。"),
          ("result", "L138", "其他工业废弃物也为手工艺匠人创造机会去发明新的拼装形式，以使得废弃材料变成有用的物品。")],
         section=PS),
]
