# -*- coding: utf-8 -*-
"""第 28 章 · 第 23 批：通用的车身外壳系统、造型师群像与概念车（L451—L463）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·职业化与汽车"

ITEMS = [
    card("C8328", "abcd-body-shells", "term", "A/B/C/D 车身外壳", "A-B-C-D body shells", "L453",
         "厄尔从员工处采纳、推荐给管理层的方案：所有通用车型共用四种基本车身外壳，再以格栅、挡泥板线条、引擎盖、车灯、轮毂、仪表盘与内饰的差异区分，是提高年度改型制造效率的关键。",
         "Four shared body shells, differentiated by trim.",
         [("term_original", "L453", "所有通用汽车共用四种基本的车身外壳，他称为A、B、C、D"),
          ("definition", "L453", "按照这些排名，添加不同的格栅、挡泥板线条、引擎盖、车灯、轮子、轮毂、仪表盘、内饰和其他元素，使标准的车身具有不同特征")],
         section=US, sub="technique_term"),

    card("C8329", "flexible-manufacturing", "term", "「灵活制造」", "flexible manufacturing", "L455",
         "菲尔·巴顿对通用车身外壳系统的命名：让设计师专职设计单一元素而非整车，成果汇成可复用的设计元素储备；这是造型部对通用财务成功的主要贡献，也成为其产品策略的基础。",
         "Flexible manufacturing, Phil Patton's name for the shell system.",
         [("term_original", "L455", "菲尔·巴顿称之为“灵活制造”"),
          ("definition", "L455", "厄尔让一些设计师专门设计单一元素而不是整车")],
         section=US, sub="technique_term"),

    card("C8330", "corporate-look", "concept", "跨价位的统一外观", "a corporate look across price classes", "L455",
         "车身外壳系统的副产品：厄尔得以在价位不同的车型间创造统一外观，甚至让低价车看起来像缩小版高端车，1932 年的雪佛兰即具备当年凯迪拉克的全部特征。",
         "One corporate face from Chevrolet to Cadillac.",
         [("thesis", "L455", "厄尔能为整个通用汽车创造统一的外观，虽然它们在市场上价位不同"),
          ("context", "L455", "例如1932年的雪佛兰就具有那一年的凯迪拉克的全部特征")],
         section=US, sub=""),

    card("C8331", "frank-hershey", "person", "弗兰克·赫尔希", "Frank Hershey", "L457",
         "美国汽车造型师（1907—1997），曾在加州定制车身，1933 年为庞蒂亚克加上一条保留多年的银色镀铬条纹；二战后设计福特「雷鸟」，并领导爱克斯内尔创立的庞蒂亚克工作室。",
         "Frank Hershey, of the Pontiac stripe and the Thunderbird.",
         [("birth_death", "L457", "弗兰克·赫尔希（Frank Hershey, 1907—1997）"),
          ("contribution_scope", "L457", "1933年为“庞蒂亚克”车增加了一条银色的镀铬条纹，成为这款汽车保留多年的特征"),
          ("representative_works", "L457", "二战后，赫尔希继续设计了福特“雷鸟”")],
         section=US, sub=""),

    card("C8332", "virgil-exner", "person", "维尔基尔·爱克斯内尔", "Virgil Exner", "L457",
         "美国汽车造型师（1909—1973），创立庞蒂亚克工作室，后为斯图特贝克与克莱斯勒工作。",
         "Virgil Exner, later of Studebaker and Chrysler.",
         [("birth_death", "L457", "维尔基尔·爱克斯内尔（Virgil Exner, 1909—1973）"),
          ("contribution_scope", "L457", "创立的“庞蒂亚克”工作室非常成功")],
         section=US, sub=""),

    card("C8333", "bill-mitchell", "person", "比尔·米切尔", "Bill Mitchell", "L459",
         "美国汽车造型师（1912—1988），原广告插画家，1935 年末入职通用，一年后任凯迪拉克工作室领导；其「凯迪拉克 60 特别款」影响整个行业，1959 年厄尔退休后接任设计总监。",
         "Bill Mitchell, Earl's successor at GM design.",
         [("birth_death", "L459", "比尔·米切尔（Bill Mitchell, 1912—1988）"),
          ("occupation", "L461", "在1935年年末通用公司雇用他之前是一位广告插画家"),
          ("contribution_scope", "L461", "厄尔任命他担任“凯迪拉克”工作室的领导"),
          ("representative_works", "L461", "在那里最初他负责“凯迪拉克60特别款”轿车")],
         section=US, sub=""),

    card("C8334", "cadillac-60-special", "work", "凯迪拉克 60 特别款", "Cadillac 60 Special", "L461",
         "米切尔在凯迪拉克工作室负责的首款车型，以优雅造型、曲线格栅、平顶、无踏板与车窗细镀铬外框著称，影响了整个汽车工业。",
         "The 60 Special, which set the industry's tone.",
         [("title_original", "L461", "他负责“凯迪拉克60特别款”轿车"),
          ("visual_features", "L461", "这款车优雅的造型、迷人的曲线格栅、平顶、无踏板以及车窗周边的细镀铬外框，影响了整个汽车工业")],
         section=US, sub=""),

    card("C8335", "concept-car", "term", "概念车", "concept car", "L463",
         "厄尔的主要革新之一：以概念车在年度车展上向公众呈现新设计观念，制造惊喜并收集公众诉求，据以判断哪些要素可进入量产车型。",
         "The concept car as a research instrument.",
         [("term_original", "L463", "厄尔主要的革新之一是设计概念车向公众呈现新的设计观念"),
          ("definition", "L463", "这些概念车在年度车展上推出，创造惊喜并产生有关公众诉求的信息")],
         section=US, sub="technique_term"),

    card("C8336", "buick-y-job", "work", "别克 Y-Job", "Buick Y-Job", "L463",
         "厄尔 1938 年设计、被认为世界第一款概念车；建于别克底盘，双座、子弹头式细长引擎盖、鱼雷形挡泥板内藏头灯、长方形格栅与多道镀铬条，另有藏于座椅后金属板的电动顶。未量产，却为通用赢得最具远见之名。",
         "The Buick Y-Job, the first concept car.",
         [("title_original", "L463", "1938年，厄尔设计了“别克Y-Job”车，被认为是世界第一款概念车"),
          ("visual_features", "L463", "细长的引擎盖具有修改后的子弹头造型，配有鱼雷形挡泥板，上面安装着隐藏的头灯"),
          ("what_it_encodes", "L463", "虽然别克Y-Job没有量产，但无疑有助于为通用公司赢得主要汽车制造商中最具远见的名声")],
         section=US, sub=""),

    card("C8337", "studio-competition", "term", "分组竞争的设计组织", "competitive design teams", "L451",
         "厄尔把设计师与模型师分成若干小组、为新款车展开内部竞争，由他与其他经理评选最优方案进入开发；配合其对戏剧性造型的偏好（长引擎盖、球形挡泥板、水平圆格栅、雕塑感保险杠与镀铬条）。",
         "Designers pitted against each other, model by model.",
         [("term_original", "L451", "厄尔将设计师和模型师分成若干小组，为设计新款汽车开展竞争"),
          ("definition", "L451", "他和其他经理评价方案，选出最好的进行下一步开发")],
         section=US, sub="technique_term"),
]
