# -*- coding: utf-8 -*-
"""第 28 章 · 第 31 批：其他交通模式（灰狗、摩托车、自行车、卡车、轮船）（L599—L609）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·交通"

ITEMS = [
    card("C8433", "greyhound", "institution", "灰狗公司", "Greyhound Corporation", "L601",
         "1933 年左右新成立的公交运营公司，首任设计顾问为雷蒙德·罗维，委托其为车队设计现代外观；1936 年从「伯灵顿和风」火车汲取灵感推出「超级长途客车」。",
         "Greyhound, the newly formed bus operator that hired Loewy.",
         [("official_name", "L601", "新成立的“灰狗公司”"),
          ("collections", "L601", "雇佣了雷蒙德·罗维为他们的公交车设计现代的外观")],
         section=US, sub=""),

    card("C8434", "super-coach", "work", "超级长途客车", "Super Coach", "L601",
         "灰狗公司 1936 年推出的流线型长途客车：引擎格栅被降低、前端做成平的，罗维以二维的流线型挡泥板图案制造速度感。",
         "The Super Coach, Greyhound's streamlined bus of 1936.",
         [("title_original", "L601", "推出了“超级长途客车”"),
          ("year", "L601", "1936年，灰狗公司从“伯灵顿和风”火车上吸取了灵感"),
          ("visual_features", "L601", "传统公交车的引擎格栅被降低，前端设计为平的"),
          ("what_it_encodes", "L601", "用流线型挡泥板的二维手法营造了一种速度感")],
         section=US, sub=""),

    card("C8435", "lovi-greyhound-scheme", "concept", "罗维的灰狗视觉方案", "Loewy's Greyhound livery", "L601",
         "罗维为灰狗提供的一整套视觉方案：更新标志，确立蓝白双色组合，以平面化的流线型挡泥板制造速度感；后期版本把「假」挡泥板换成金属侧勒条。",
         "Loewy's total visual scheme for Greyhound.",
         [("thesis", "L601", "他使“灰狗”的标志变得现代，并设计了一套蓝和白的色彩组合"),
          ("evolution", "L601", "“超级长途客车”的最新版本将罗维的“假”挡泥板换成了“伯灵顿和风”火车那样的金属侧勒条")],
         section=US, sub=""),

    card("C8436", "indian-motorcycle", "institution", "印第安摩托车制造公司", "Indian Motorcycle Manufacturing Company", "L603",
         "20 世纪二三十年代为「印第安首席」款摩托车设计流线型造型的美国摩托车制造商。",
         "Indian, maker of the streamlined Chief.",
         [("official_name", "L603", "印第安摩托车制造公司"),
          ("institution_type", "L603", "为“印第安首席”款（Indian Chief）摩托车设计了流线型的造型")],
         section=US, sub=""),

    card("C8437", "indian-chief", "work", "印第安首席摩托车", "Indian Chief", "L603",
         "印第安公司二三十年代的主力车型，采用流线型造型；其流线程度被认为不及 1934 年的「飞行自行车」。",
         "The Indian Chief motorcycle.",
         [("title_original", "L603", "“印第安首席”款（Indian Chief）摩托车")],
         section=US, sub="", rel=[("manufactured_by", "indian-motorcycle", "L603 载印第安公司为「印第安首席」设计流线型造型。", "印第安摩托车制造公司")]),

    card("C8438", "schwinn", "institution", "施温公司", "Schwinn", "L603",
         "1934 年推出流线型自行车「飞行自行车」的美国自行车制造商。",
         "Schwinn, maker of the Aerocycle.",
         [("official_name", "L603", "施温（Schwinn）"),
          ("collections", "L603", "推出了一款流线型自行车“飞行自行车”（Aerocycle）")],
         section=US, sub=""),

    card("C8439", "aerocycle", "work", "飞行自行车", "Aerocycle", "L603",
         "施温 1934 年推出的流线型自行车：外倾挡泥板、泪滴形箱体、仿「克莱斯勒气流」的嵌入式大灯；也是第一辆使用低压宽充气轮胎的自行车。",
         "The Aerocycle, a streamlined bicycle of 1934.",
         [("title_original", "L603", "“飞行自行车”（Aerocycle）"),
          ("visual_features", "L603", "“飞行自行车”具有外倾的挡泥板和一个泪滴形的箱体，里面安装着像“克莱斯勒气流”汽车那样的嵌入式的大灯"),
          ("what_it_encodes", "L603", "这也是第一辆有充气轮胎的自行车，这种宽的充气轮胎能在相对较低的压力下充气")],
         section=US, sub="", rel=[("manufactured_by", "schwinn", "L603 载 1934 年施温推出「飞行自行车」。", "施温公司")]),

    card("C8440", "streamlined-bicycle-failure", "concept", "流线型自行车的失败", "failure of the streamlined bicycle", "L603",
         "流线型在自行车上的移植未能持久：飞行自行车起初只作展示与促销之用，流线型元素使车身更重、更难蹬动，产品很快退出。",
         "Why streamlining failed on bicycles.",
         [("context", "L603", "开始它只是用来展示和主要用来促销自行车"),
          ("thesis", "L603", "“飞行自行车”比“印第安首席”摩托车更具流线型风格"),
          ("critique", "L603", "但是它没有持续太久，因为流线型元素使自行车更重，并且更难蹬动")],
         section=US, sub=""),

    card("C8441", "white-motor", "institution", "怀特汽车公司", "White Motor Company", "L605",
         "20 世纪 20 年代起生产大型半卡车与拖车的美国商用车厂，30 年代在几种车型上采用流线型。",
         "White, maker of heavy trucks and trailers.",
         [("official_name", "L605", "20世纪20年代起生产大型半卡车和拖车的怀特（White）汽车公司"),
          ("active_period", "L605", "在几种车型上采用了流线型")],
         section=US, sub=""),

    card("C8442", "sakhnoffsky", "person", "康特·亚历克西斯·德·斯堪诺夫斯基", "Count Alexis de Sakhnoffsky", "L605",
         "经验丰富的定制车设计师（1901—1964），1937 年左右受雇于怀特汽车公司，为流线型卡车绘制概念效果图，部分车型投入生产。",
         "Sakhnoffsky, the custom-car designer hired by White.",
         [("occupation", "L605", "公司雇佣了一位经验丰富的定制车设计师"),
          ("contribution_scope", "L605", "为流线型卡车设计概念效果图"),
          ("birth_death", "L605", "（Count Alexisde Sakhnoffsky, 1901—1964）")],
         section=US, sub="", rel=[("employed_by", "white-motor", "L605 载怀特汽车公司 1937 年左右雇其绘制流线型卡车效果图。", "怀特汽车公司")]),

    card("C8443", "streamlined-truck", "concept", "流线型卡车", "streamlined truck", "L605",
         "30 年代卡车业把流线型从乘用车移植到商用车：车厢前端做成弧形、格栅仿照先进汽车，驾驶室与车厢侧面加金属装饰条暗示速度；部分概念车型被真正投产。",
         "Streamlining applied to trucks.",
         [("thesis", "L605", "30年代期间，在几种车型上采用了流线型"),
          ("influence", "L605", "其中一些德·斯堪诺夫斯基设计的车型被生产出来"),
          ("evolution", "L605", "其中一款卡车的车厢具有弧形的前端，上面造型过的格栅模仿了一些更先进的汽车")],
         section=US, sub=""),

    card("C8444", "labatt-trailer", "work", "拉巴特啤酒拖车", "Labatt trailer", "L605",
         "斯堪诺夫斯基为加拿大啤酒品牌拉巴特设计的牵引式拖车：驾驶室用弧形格栅，车厢前面板圆润并紧密贴合驾驶室前倾的后面板，两侧加金属装饰条。",
         "The Labatt tractor-trailer designed by Sakhnoffsky.",
         [("title_original", "L605", "另一款是为加拿大啤酒拉巴特（Labatt）设计的牵引式拖车"),
          ("visual_features", "L605", "它的驾驶室采用了弧形的格栅，拖着带有圆润的前面板的车厢，前面板能紧密地贴合驾驶室前倾的后面板"),
          ("what_it_encodes", "L605", "驾驶室和车厢的两侧就像许多火车和汽车那样，有暗示速度的金属装饰条")],
         section=US, sub="", rel=[("designed_by", "sakhnoffsky", "L605 载该拖车出自德·斯堪诺夫斯基之手。", "康特·亚历克西斯·德·斯堪诺夫斯基")]),

    card("C8445", "american-liner-gap", "concept", "美国远洋客运的缺位", "absence of American ocean liners", "L607",
         "二三十年代的美国与多数欧洲国家不同，远洋客运不是主要产业，因此没有诺曼底号、不来梅号、伊丽莎白女王号那样的巨型邮轮。",
         "Why the United States had no great ocean liners.",
         [("thesis", "L607", "20世纪二三十年代期间，美国和许多欧洲国家不同，远洋客运不是它的主要产业"),
          ("context", "L607", "因此，这一时期美国并没有类似欧洲那样巨大的远洋轮船，如法国的“诺曼底”号、德国的“不来梅”号或英国的“伊丽莎白女王”号")],
         section=US, sub=""),

    card("C8446", "ocean-liner-train-interior", "concept", "轮船内饰趣味向火车车厢转移", "interior taste shifts to rail", "L607",
         "英国邮轮室内设计上发生的同一场趣味变革，在美国落到火车车厢内饰上——交通工具内部成为现代装饰的试验场。",
         "The ocean-liner interior revolution landing in American rail cars.",
         [("thesis", "L607", "值得讨论的一点是英国轮船室内设计上的同样的趣味变革出现在美国的火车车厢内饰设计上")],
         section=US, sub=""),

    card("C8447", "panama-line", "institution", "巴拿马航线", "Panama Line", "L607",
         "巴拿马铁路公司旗下经营纽约—太子港—海地—运河区航线的轮船公司；为纪念运河开放 25 周年推出三艘新船，由罗维事务所设计内饰。",
         "The Panama Line, whose ships Loewy outfitted.",
         [("official_name", "L607", "巴拿马航线在巴拿马运河所在的纽约、太子港、海地和运河区之间航行"),
          ("parent_institution", "L607", "为了庆祝运河开放25周年，属于巴拿马铁路公司的巴拿马航线推出了由造船工程师乔治·夏普（George Sharp，生卒不详）设计的三艘新船")],
         section=US, sub=""),

    card("C8448", "panama-railroad", "institution", "巴拿马铁路公司", "Panama Railroad Company", "L607",
         "同时经营纽约与运河之间轮船业务的公司；1904 年随运河主权由法国转交美国而取得运河所有权。",
         "The Panama Railroad Company, which held the canal concession.",
         [("official_name", "L607", "1904年，同时运营纽约和运河之间的轮船业务的巴拿马铁路公司，掌握了从法国政府转到美国政府的运河所有权")],
         section=US, sub=""),

    card("C8449", "george-sharp", "person", "乔治·夏普", "George Sharp", "L607",
         "造船工程师，生卒不详，为巴拿马航线设计了三艘新船，罗维事务所与之配合完成内饰。",
         "George Sharp, naval architect of the three Panama Line ships.",
         [("occupation", "L607", "由造船工程师乔治·夏普（George Sharp，生卒不详）设计")],
         section=US, sub="", rel=[("employed_by", "panama-line", "L607 载其为巴拿马航线三艘新船的设计者。", "巴拿马航线")]),

    card("C8450", "panama-line-ship-interiors", "work", "巴拿马航线三艘轮船内饰", "Panama Line ship interiors", "L607",
         "罗维为「巴拿马」号、「克里斯托巴尔」号、「安康」号所做的室内设计；1936 年着手，三船 1938—1939 年投入运营。",
         "Loewy's interiors for the three Panama Line ships.",
         [("title_original", "L607", "雷蒙德·罗维为“巴拿马”号、“克里斯托巴尔”号以及“安康”号，这三艘巴拿马航线的轮船所做的内饰设计"),
          ("creator", "L607", "雷蒙德·罗维事务所与他密切配合，设计了船的内饰"),
          ("year", "L607", "罗维1936年开始着手这个项目，这些船于1938年至1939年正式开通")],
         section=US, sub="", rel=[("designed_by", "raymond-loewy", "L607 载罗维事务所与夏普配合设计船内装饰。", "雷蒙德·罗维"), ("commissioned_by", "panama-line", "L607 载该内饰为巴拿马航线三艘轮船所作。", "巴拿马航线")]),

    card("C8451", "lovi-maritime-decor", "concept", "罗维的轮船现代装饰风格", "Loewy's moderne ship interior", "L609",
         "为压过各国设计师同样抗拒的历史风格，罗维在船内采用与纽约现代餐厅、酒吧相近的现代装饰风格：柔和墙面、嵌入式家具、便于开合的抽屉。",
         "Loewy's moderne approach to ship interiors.",
         [("thesis", "L609", "罗维采用了与纽约现代餐厅或酒吧的设计风格相似的现代装饰风格"),
          ("context", "L609", "为了削弱其他国家的设计师也抗拒的历史风格"),
          ("constitutive_terms", "L609", "墙壁被刷成柔和的色调，使顾客感觉舒适")],
         section=US, sub=""),

    card("C8452", "built-in-furniture", "term", "嵌入式家具", "built-in furniture", "L609",
         "与舱壁、墙面结合固定的家具做法；罗维在轮船餐厅、酒吧与卧室中大量使用，抽屉可轻松开合，既省空间又强化整体感。",
         "Built-in furniture as used in Loewy's ship interiors.",
         [("term_original", "L609", "嵌入式的家具"),
          ("definition", "L609", "抽屉可以很容易地开关")],
         section=US, sub=""),

    card("C8453", "industrial-materials-interior", "concept", "工业材料进入室内装饰", "industrial materials in interiors", "L609",
         "不锈钢、铝、胶木等工业材料被广泛用于轮船室内装饰，把交通工具内部变成工业美学的展示面。",
         "Industrial materials brought into interior decoration.",
         [("thesis", "L609", "不锈钢、铝、胶木等其他一些工业材料被广泛用于室内装饰")],
         section=US, sub=""),

    card("C8454", "transport-design-unevenness", "concept", "交通设计变革的不均衡", "uneven pace of transport design", "L601",
         "汽车、火车、飞机三种交通工具的设计变化远大于其他交通模式，构成这一时期交通设计的主线。",
         "The uneven pace of change across transport modes.",
         [("thesis", "L601", "汽车、火车和飞机设计上的变化远大于其他交通模式")],
         section=US, sub=""),

    card("C8455", "lovi-cross-vehicle-consistency", "concept", "罗维跨交通工具设计的一致性", "Loewy's cross-modal consistency", "L609",
         "罗维同期为宾夕法尼亚铁路设计的新火车与三艘轮船内饰彼此关联，共同目标是为富裕乘客提供奢侈而舒适的体验。",
         "Loewy's consistency across rail and sea.",
         [("thesis", "L609", "很明显，罗维同时为宾夕法尼亚铁路设计的新火车与这三艘轮船的设计有些关联"),
          ("context", "L609", "毕竟所有这些交通工具都试图为富裕的乘客提供奢侈而舒适的体验")],
         section=US, sub=""),
]
