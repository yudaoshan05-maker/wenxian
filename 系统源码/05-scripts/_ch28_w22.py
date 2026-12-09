# -*- coding: utf-8 -*-
"""第 28 章 · 第 22 批：林肯和风、通用汽车与亨利·厄尔的造型部（L430—L449）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·职业化与汽车"

ITEMS = [
    card("C8315", "lincoln-zephyr", "work", "林肯「和风」", "Lincoln Zephyr", "L430",
         "格里高利设计的福特版流线型轿车，1936 年上市（晚于克莱斯勒「气流」两年）；把发动机从前部改置、升高引擎罩并以后掠金属格栅支撑，销售成功直至 1942 年转产军备。",
         "The Zephyr, Ford's successful streamlined car.",
         [("title_original", "L430", "格里高利设计了福特版的流线型轿车林肯“和风”汽车（Lincoln Zephyr）"),
          ("year", "L430", "这款车在备受吹捧而销售并不理想的克莱斯勒“气流”轿车上市2年后的1936年上市销售"),
          ("visual_features", "L437", "格里高利最重要的设计革新是升高了引擎罩，用一个后掠的金属格栅支撑起来"),
          ("what_it_encodes", "L437", "“和风”车的机械结构上的变化其中之一是发动机从后面挪到前面，从而能速度更快并且能耗更低")],
         section=US, sub=""),

    card("C8316", "chrysler-airflow", "work", "克莱斯勒「气流」", "Chrysler Airflow", "L430",
         "克莱斯勒的流线型轿车，备受吹捧而销售并不理想，早于林肯「和风」两年上市，是流线型进入汽车业的前车之鉴。",
         "The Airflow, praised but unsold.",
         [("title_original", "L430", "备受吹捧而销售并不理想的克莱斯勒“气流”轿车")],
         section=US, sub=""),

    card("C8317", "john-tjaarda", "person", "约翰·加尔达", "John Tjaarda", "L430",
         "丹麦设计师（1897—1962），受航空工程师教育，先在加州设计定制车身、渐精于豪华车优雅造型；为布里格斯公司设计「梦之车」，成为林肯「和风」的造型来源。",
         "John Tjaarda, aviation-trained designer of the Dream Car.",
         [("birth_death", "L430", "丹麦设计师约翰·加尔达（John Tjaarda, 1897—1962）"),
          ("contribution_scope", "L430", "加尔达曾受过航空工程师的教育，最初在加利福尼亚设计定制车身，逐渐精通豪华车优雅的造型设计")],
         section=US, sub=""),

    card("C8318", "dream-car", "work", "「梦之车」", "the Dream Car", "L430",
         "加尔达为布里格斯公司设计的原型车，发动机后置、车身略带弧线、车窗低矮、圆形挡泥板遮住后轮；与保时捷的「克莱恩奥拓」或「32 型」有相似之处，但并非《地平线》式的严格空气动力学。",
         "Tjaarda's Dream Car, precursor of the Zephyr.",
         [("title_original", "L430", "为布里格斯制造公司（Briggs）设计的“梦之车”"),
          ("visual_features", "L435", "它的发动机在后面，有着略带弧线的车身以及低矮的车窗，圆形挡泥板遮盖了后轮"),
          ("what_it_encodes", "L435", "与大众的原型车，费迪南·保时捷设计的“克莱恩奥拓”（Kleinauto）或“32型”车有些相似之处")],
         section=US, sub=""),

    card("C8319", "briggs-manufacturing", "institution", "布里格斯制造公司", "Briggs Manufacturing", "L430",
         "底特律车身制造商，为福特与林肯供货，聘加尔达主持新建的设计中心，其「梦之车」成为林肯「和风」的原型。",
         "Briggs, the Detroit body builder behind the Dream Car.",
         [("official_name", "L430", "布里格斯制造公司（Briggs）"),
          ("location", "L430", "底特律的一家为福特和林肯提供车身的公司")],
         section=US, sub=""),

    card("C8320", "lincoln-continental", "work", "林肯「大陆」", "Lincoln Continental", "L439",
         "由「和风」衍生的限量版定制车，1939 年投产；因埃德塞尔赞赏欧洲豪华车而得名，比同级车长而矮，伸出式引擎罩、雕塑感曲线车身与后轮基座别具一格，成为竞相模仿的时尚标志。",
         "The Continental, a hand-built limited edition.",
         [("title_original", "L439", "“和风”汽车在林肯“大陆”车的开发中起到了同样的参考作用"),
          ("visual_features", "L439", "“大陆”车比它的竞争车型长而矮，并且它伸出的引擎罩、曲线形富有雕塑感的车身以及后面的轮胎基座，也别具一格"),
          ("what_it_encodes", "L439", "这款车成为了其他制造商竞相模仿的时尚标志")],
         section=US, sub=""),

    card("C8321", "william-durant", "person", "威廉·杜兰特", "William Durant", "L441",
         "通用汽车创办者（1861—1947），1908 年起以别克为起点连续收购奥兹莫比尔、凯迪拉克、雪佛兰等厂；1920 年因债务与市场反应不佳失去控制权。",
         "William Durant, who built GM by acquisition and lost it.",
         [("birth_death", "L441", "威廉·杜兰特（William Durant, 1861—1947）"),
          ("contribution_scope", "L441", "从1908年拥有别克汽车所有权开始，并建立了通用汽车公司"),
          ("critique", "L441", "1920年，由于累积债务的叠加和新车市场反应不佳，杜兰特失去了通用汽车的控制权")],
         section=US, sub=""),

    card("C8322", "general-motors", "institution", "通用汽车公司", "General Motors", "L441",
         "美国最大汽车企业，斯隆任内成为跨国公司，业务从汽车、公交车延伸到火车头与冰箱；以价格阶梯组织车型、以艺术与色彩部主导造型，是 1930 年代最成功的汽车公司。",
         "General Motors, the corporation that institutionalised styling.",
         [("official_name", "L441", "建立了通用汽车公司"),
          ("institution_type", "L441", "成为了跨国公司，经营范围从汽车、公交车到火车头和冰箱")],
         section=US, sub=""),

    card("C8323", "price-ladder", "concept", "价格阶梯策略", "the price ladder", "L441",
         "斯隆为通用制定的产品结构：从低端雪佛兰到高端凯迪拉克按价格分级，使顾客随收入增长逐级换购更贵车型；年度换型并非其首创（豪华车厂 1921 年已有），但他把它推广到大众市场。",
         "Sloan's ladder of prices, from Chevrolet to Cadillac.",
         [("thesis", "L441", "将通用汽车的各种车型根据价格结构组织生产，从低端的雪佛兰到高端的凯迪拉克不等"),
          ("context", "L441", "他为顾客提供了不同价位的通用汽车，让他们随着收入增加升级更贵的车型")],
         section=US, sub=""),

    card("C8324", "harley-earl", "person", "亨利·厄尔", "Harley Earl", "L443",
         "美国汽车造型之父（1893—1969），加州车身制造商出身；1927 年受斯隆之聘领导通用「艺术与色彩部」，把定制车身的做法引入大众市场车型，并以油泥全比例模型与分组竞争的方式组织设计。",
         "Harley Earl, who brought custom-body practice to mass-market cars.",
         [("birth_death", "L443", "亨利·厄尔（Harley Earl, 1893—1969）"),
          ("occupation", "L443", "厄尔曾是一位加利福尼亚的车身制造商"),
          ("contribution_scope", "L443", "领导通用公司新成立的“艺术与色彩部”")],
         section=US, sub=""),

    card("C8325", "art-and-colour-section", "institution", "艺术与色彩部", "Art and Colour Section", "L443",
         "通用汽车 1927 年设立的造型部门，厄尔领导，1937 年改名「通用汽车造型部」；在被称为「美容院」的讥讽中维护设计师团队，后来成为整个汽车工业造型人才的培训基地。",
         "GM's Art and Colour Section, the first styling studio.",
         [("official_name", "L443", "“艺术与色彩部”"),
          ("institution_type", "L445", "能在称呼艺术和色彩部为“美容院”的工程师面前，维护自己的设计师团队")],
         section=US, sub=""),

    card("C8326", "clay-modelling", "term", "油泥模型", "clay modelling", "L447",
         "厄尔在加州开发、并在通用发扬的造型呈现工艺：在木质骨架上附油泥制成全比例模型；虽非首创，但通用的全比例模型带有更强的戏剧性表演效果。",
         "Full-size clay models as a persuasive device.",
         [("term_original", "L447", "他在加利福尼亚开发出一种雕塑油泥模型的工艺向客户呈现他的造型理念"),
          ("definition", "L447", "在木质骨架上附油泥的全比例模型")],
         section=US, sub=""),

    card("C8327", "styling-studio-as-school", "concept", "造型部作为培训基地", "the studio as a training ground", "L449",
         "厄尔从商业与广告艺术家、室内装饰家、建筑师、游艇设计师乃至珠宝设计师中招人，先令其设计格栅、车灯、挡泥板等细节；胜任者带着技术散向整个汽车工业，加尔达、格里高利、布厄瑞格皆出其门。",
         "Earl's studio trained a generation of car stylists.",
         [("thesis", "L449", "事实上，“艺术和色彩部”成为了设计师的培训基地"),
          ("context", "L449", "他们带着从亨利·厄尔那里学到的技术，散布整个汽车工业界")],
         section=US, sub=""),
]
