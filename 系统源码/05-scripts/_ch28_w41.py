# -*- coding: utf-8 -*-
"""第 28 章 · 第 41 批：广告牌、包装与形象商标（L764—L790）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

AD = "美国·广告与平面设计"

ITEMS = [
    card("C8612", "billboard-industry", "concept", "公路广告牌业", "the billboard industry", "L764",
         "广告主要投放在大众杂志，但也出现在横贯美国的高速公路沿线巨型广告牌上；广告牌公司像杂志一样出售广告位，1925 年组成行业组织以确立规则与标准。广告牌以图像为主、文案极少，插画师常同时在两处工作。",
         "Billboards as a parallel advertising medium.",
         [("thesis", "L764", "它们也会出现在穿越美国的高速公路沿线的巨型广告牌上"),
          ("context", "L764", "广告牌与出版广告不同之处在于，广告牌以图像为主，减少了文案")],
         section=AD),

    card("C8613", "outdoor-advertising-association", "institution", "美国户外广告联盟", "outdoor advertising association", "L764",
         "1925 年由广告牌业主组成的行业交易组织，为建立户外广告产业的规则与标准做了大量工作。",
         "The 1925 trade body of billboard owners.",
         [("official_name", "L764", "1925年，广告牌的所有者组成了一个交易组织“美国户外广告联盟”，为建立这个产业的规则和标准做了很多工作")],
         section=AD),

    card("C8614", "foster-and-kleiser", "institution", "福斯特和克莱泽公司", "Foster and Kleiser", "L766",
         "美国西海岸最大的户外广告公司，被认为最先在户外广告中运用现代艺术；1917 年自设美术部门，为客户与广告公司提供全套服务。",
         "Foster and Kleiser, the West Coast outdoor firm.",
         [("official_name", "L766", "这里的福斯特和克莱泽公司（Foster and Kleiser），美国这个地区最大的广告公司，引领了这个方向"),
          ("collections", "L766", "这家公司1917年组建了自己的美术部门，为客户和广告公司提供全套服务")],
         section=AD),

    card("C8615", "otis-shepard", "person", "奥蒂斯·谢巴德", "Otis Shepard", "L766",
         "广告牌设计师（1893—1969），1917 年入福斯特和克莱泽，1923 年任美术总监，1929 年赴芝加哥加入箭牌公司并于 1932 年任其美术总监；其平面人物、强烈色彩与异常透视成为 30 年代最现代的户外广告风格。",
         "Otis Shepard, who modernised billboard design for Wrigley.",
         [("birth_death", "L766", "奥蒂斯·谢巴德（Otis Shepard, 1893—1969）"),
          ("contribution_scope", "L766", "1923年开始担任公司的美术总监，1929年离开")],
         section=AD, rel=[("employed_by", "foster-and-kleiser", "L766 载其在该公司任美术总监。", "福斯特和克莱泽公司")]),

    card("C8616", "shepard-wrigley-style", "concept", "谢巴德的箭牌广告牌风格", "Shepard's Wrigley billboard manner", "L768",
         "谢巴德为箭牌长期创作的广告牌风格：平面化的人物形态、强烈色彩、异常透视角度，很可能是 30 年代户外广告中最现代的一种；其来源很大程度是澳大利亚海报艺术家宾德尔带来的欧洲现代海报语言——强烈简化的图像，而非细节繁多的插图。",
         "The Wrigley billboard style Shepard devised.",
         [("thesis", "L768", "谢巴德创造了一种与众不同的广告牌风格，很可能是20世纪30年代户外广告中最现代的一种风格"),
          ("constitutive_terms", "L768", "广告中平面的人物形态、强烈的色彩和不同寻常的透视角度，成为了他的标志"),
          ("context", "L768", "他带来了一种欧洲现代海报风格，特点是强烈、简化的图像，而不是细节较多的插图")],
         section=AD),

    card("C8617", "joseph-binder", "person", "约瑟夫·宾德尔", "Joseph Binder", "L768",
         "澳大利亚海报艺术家，1934 年在芝加哥开设工作室，不久迁往纽约；属 20—30 年代移居美国的欧洲平面艺术家，把强烈简化的现代海报风格带入美国广告牌。",
         "Joseph Binder, who brought the European poster to America.",
         [("occupation", "L768", "这种风格很大程度上来自澳大利亚海报艺术家约瑟夫·宾德尔（Joseph Binder），他1934年在芝加哥开设了一家工作室，此后不久迁去纽约"),
          ("contribution_scope", "L768", "宾德尔是20世纪20、30年代移民美国的欧洲平面艺术家之一")],
         section=AD),

    card("C8618", "lucian-bernhard", "person", "卢西安·伯恩哈德", "Lucian Bernhard", "L770",
         "战前德国「商品海报」运动的重要海报艺术家，20 年代到纽约；因作品被美国广告公司视为对客户「太过超前」而难觅平面设计职位，却为 REM 止咳糖浆与阿莫科石油制作了近二十年的月度户外广告牌。",
         "Lucian Bernhard, too advanced for American clients.",
         [("occupation", "L770", "卢西安·伯恩哈德是战前德国的“商品海报”运动中的重要的海报艺术家"),
          ("contribution_scope", "L770", "他为REM止咳糖浆公司和阿莫科（石油）公司制作每个月的户外广告牌，差不多持续了20年")],
         section=AD),

    card("C8619", "beauty-as-advertising-tool", "concept", "「美」作为新的广告工具", "beauty as a new advertising tool", "L772",
         "卡尔金斯把「美丽」视为一种新的广告工具，承认诱人的包装能提升销售；1939 年一本包装案例研究著作称，多项公司研究表明改进包装可提升 20% 至 200% 的销售额。",
         "Calkins treating beauty as an instrument of sales.",
         [("thesis", "L772", "恩斯特·艾莫·卡尔金斯认为“美丽”是一种新的广告工具，他承认诱人的包装能提高产品销售"),
          ("context", "L772", "许多公司研究表明，改进包装能提升20%到200%的销售额")],
         section=AD),

    card("C8620", "packaging-design", "concept", "包装设计的两个方面", "the two sides of packaging design", "L774",
         "包装设计一方面关乎容器造型与包装方式，另一方面是为吸引消费者而重绘标签或改形；后者是广告公司与设计公司最关注的部分。",
         "Container form versus the redesign of label and shape.",
         [("thesis", "L774", "包装设计有许多方面"),
          ("constitutive_terms", "L774", "另一个方面是为了吸引消费者，重新设计包装标签或容器造型"),
          ("context", "L774", "后者是广告公司和设计公司最关注的方面")],
         section=AD),

    card("C8621", "calkins-holden-styling-dept", "event", "卡尔金斯 & 霍尔登设立工业造型部门", "the industrial styling department at Calkins & Holden", "L774",
         "1929 年厄内斯特·艾莫加入卡尔金斯 & 霍尔登后，在公司内开设工业造型部门，为众多客户设计与重设计包装——这是广告公司内部制度化的造型能力。",
         "The styling department opened inside an ad agency in 1929.",
         [("date", "L774", "1929年，恩斯特·艾莫加入卡尔金斯&霍尔登广告公司后，在公司内开设了一个工业造型部门"),
          ("result", "L774", "在那里他为许多客户设计和重新设计包装")],
         section=AD, rel=[("occurred_in", "calkins-holden", "L774 载该部门设于该公司内。", "卡尔金斯 & 霍尔登广告公司")]),

    card("C8622", "image-trademarks", "concept", "形象商标", "pictorial trademarks", "L779",
         "以人物或动物形象充当品牌标识的做法始于 19 世纪末，两战之间持续发展；食品与香烟等消费品最流行，石油公司偶或用之为不起眼的产品提供视觉识别（如 1911 年标准石油的飞马）。",
         "The vogue for pictorial trademarks.",
         [("thesis", "L779", "食品和香烟这样的消费产品特别流行使用形象商标"),
          ("context", "L779", "如标准石油1911年采用神话中带翅膀的飞马作为标志")],
         section=AD),

    card("C8623", "camel-cigarettes", "work", "骆驼香烟包装", "Camel cigarettes packaging", "L781",
         "雷诺烟草公司 1913 年为一种美式与土耳其烟草混合香烟选定的品牌：包装上的骆驼站在两座金字塔之间。金字塔在埃及而非土耳其，棕榈与沙漠也非典型土耳其景色，但公司与消费者都不以为意；到 1921 年骆驼占据美国香烟市场的一半。",
         "The Camel pack: a camel between two pyramids.",
         [("title_original", "L781", "1913年，雷诺烟草公司选择用“骆驼”代表一种美国和土耳其烟草制作的混合香烟"),
          ("visual_features", "L781", "包装设计师绘制了一只沙漠中的骆驼，站在两个金字塔之间"),
          ("what_it_encodes", "L781", "到1921年，骆驼香烟占据了一半的美国香烟市场")],
         section=AD),

    card("C8624", "philip-morris-waiter", "work", "菲利普·莫里斯侍者", "the Philip Morris bellboy", "L781",
         "另一家主要烟草公司 1919 年启用的标志：它不在视觉上、而在声音上与骆驼竞争——男侍者「请给菲利普·莫里斯打电话」的叫声在 30—40 年代许多广播节目中出现。",
         "The Philip Morris bellboy, a radio trademark.",
         [("title_original", "L781", "另一家主要烟草公司的标志“菲利普·莫里斯侍者”开始于1919年"),
          ("what_it_encodes", "L781", "它不在视觉上而在声音上与骆驼香烟进行竞争")],
         section=AD),

    card("C8625", "planters-mr-peanut", "work", "华生先生", "Mr. Peanut", "L786",
         "普兰特坚果与巧克力公司 1918 年推出的形象商标，实为一个小男生形象，出自公司组织的一次竞赛。",
         "Mr. Peanut, chosen through a company competition.",
         [("title_original", "L786", "普兰特坚果和巧克力公司（Planters Nut and Chocolate Company）1918年推出了“华生先生”商标，实际上是一个小男生形象，它来自公司组织的一次竞赛")],
         section=AD),

    card("C8626", "green-giant", "work", "绿巨人", "Green Giant", "L786",
         "明尼苏达山谷罐头公司 1925 年为新款豌豆发布的异想天开形象，与华生先生同类。",
         "The Jolly Green Giant, launched in 1925.",
         [("title_original", "L786", "1925年，明尼苏达山谷罐头公司（Minnesota Valley Canning）发布了同样异想天开的形象——“绿巨人”，作为新款豌豆的标志")],
         section=AD),

    card("C8627", "aunt-jemima", "work", "杰迈玛阿姨", "Aunt Jemima", "L788",
         "R.T.戴维斯磨坊 & 制造公司用于煎饼面粉的黑人厨师形象商标：自 1890 年前后多次修改，1917 年前后重绘，以闪亮的白牙为标志，长期是令人不快的刻板形象；1924 年桂格燕麦接管该品牌后其变体仍沿用多年。",
         "Aunt Jemima, a stereotype that long outlived its making.",
         [("title_original", "L788", "R.T.戴维斯磨坊&制造公司（R.T.Davis）采用了他们称为“杰迈玛阿姨”的黑人厨师形象作为他们的煎饼面粉的商标"),
          ("critique", "L788", "“杰迈玛阿姨”有着标志性的闪亮的白色牙齿，一直是一个不讨人喜欢的刻板形象")],
         section=AD),

    card("C8628", "racial-trademarks", "concept", "商标中的种族形象", "racial imagery in trademarks", "L788",
         "当时商标形象几乎都是白人，除非种族形象能标示产品的某种特殊品质：黑人厨师用于煎饼粉，印第安人形象泛滥于煤炭、轮胎到黄油；而广告叙事中黑人女佣与列车服务员的形象反而在各种商品与服务中占主导。",
         "When trademarks used racial types.",
         [("thesis", "L788", "当时商标的形象都是白人，除非种族形象能有助于体现产品的某种特别品质"),
          ("context", "L790", "印第安人作为商标形象四处泛滥，从煤炭、轮胎到蓝德雷黄油（Land O'Lakes）"),
          ("critique", "L790", "但广告中黑人女佣和列车服务员的形象在各种商品和服务中占据主导地位")],
         section=AD),
]
