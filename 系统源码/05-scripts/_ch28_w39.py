# -*- coding: utf-8 -*-
"""第 28 章 · 第 39 批：广告业与商业插画（L721—L739）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

AD = "美国·广告与平面设计"

ITEMS = [
    card("C8574", "advertising-as-sales-science", "concept", "广告作为销售科学", "advertising as a sales science", "L725",
         "一战结束后，增强广告效果的理论在美国发展得比任何地方都快；产业界想把广告变成一门销售的科学，为此向心理学求援。",
         "American advertisers set out to make advertising a science of selling.",
         [("thesis", "L725", "产业界渴望将广告发展成一门销售的科学"),
          ("context", "L725", "第一次世界大战末，增强广告效果的理论在美国比其他任何地方都得到了更快的发展")],
         section=AD),

    card("C8575", "john-b-watson", "person", "约翰·B.华生", "John B. Watson", "L725",
         "行为主义心理学的创立者，受雇于智威汤逊广告公司；以实验方法研究心理学，并把实验方法用于广告，以激发消费者购买广告所推销的商品。",
         "John B. Watson, the behaviourist hired by JWT.",
         [("occupation", "L725", "华生是行为主义的创立者，曾受雇于智威汤逊广告公司"),
          ("contribution_scope", "L725", "他将实验方法用于广告，激发消费者购买广告促销")],
         section=AD),

    card("C8576", "psychological-advertising-frame", "concept", "心理学框架对创作的约束", "the psychological frame imposed on art staff", "L729",
         "以心理学为工具设计广告，压缩了美术总监、插画师与文案的自发性，他们必须在指导广告创作的动机框架下工作；这与欧洲广告——艺术家有很大余地去创作有视觉吸引力的海报——形成根本差异。",
         "How psychology narrowed the illustrator's latitude.",
         [("thesis", "L729", "依赖心理学作为一种工具设计广告活动减少了美术总监、插画师、文案的自发性，他们不得不在一个指导广告创作的动机框架下工作"),
          ("context", "L729", "在欧洲广告中，艺术家有很大的余地去创造有视觉吸引力的海报或其他平面媒介")],
         section=AD),

    card("C8577", "calkins-holden", "institution", "卡尔金斯 & 霍尔登广告公司", "Calkins & Holden", "L731",
         "厄内斯特·埃尔莫·卡尔金斯主持的广告公司，在赋予广告非凡视觉品质方面居同业之首；聘有莱恩德克等名家，并自设美术部，成为其他广告公司的榜样，提革出道前曾在此工作数年。",
         "Calkins & Holden, the agency known for visual quality.",
         [("official_name", "L731", "卡尔金斯 & 霍尔登公司"),
          ("institution_type", "L729", "在广告管理者中，欧内斯特·埃尔莫·卡尔金斯和他的卡尔金斯&霍尔登公司，在赋予广告非凡的视觉品质方面处于领先地位"),
          ("collections", "L731", "聘用了几位著名艺术家和插画师")],
         section=AD),

    card("C8578", "jc-leyendecker", "person", "J.C. 莱恩德克", "J. C. Leyendecker", "L731",
         "以《星期六晚邮报》封面与广告插图闻名的插画家（1874—1951），为卡尔金斯 & 霍尔登绘制箭牌衣领广告，塑造出温文尔雅、衣着无可挑剔的男性形象；亦为多家男装公司作画。",
         "J. C. Leyendecker, the illustrator behind the Arrow Collar man.",
         [("occupation", "L731", "以《星期六晚邮报》的封面和广告插图而闻名的 J.C. 莱恩德克（J. C. Leyendecker, 1874—1951）"),
          ("contribution_scope", "L731", "他为这些客户创作了许多衣冠楚楚的男性形象，他们可以轻而易举地从弗朗西斯·斯科特·菲茨杰拉德的小说中走出来")],
         section=AD, rel=[("employed_by", "calkins-holden", "L731 载其为该公司聘请的插画师。", "卡尔金斯 & 霍尔登广告公司")]),

    card("C8579", "tom-hall", "person", "汤姆·霍尔", "Tom Hall", "L731",
         "卡尔金斯 & 霍尔登公司的美术总监（生卒不详），决定为箭牌衣领的广告绘制一位把衣领作为整体着装一部分来呈现的英俊男士，而非孤立展示衣领。",
         "Tom Hall, art director at Calkins & Holden.",
         [("occupation", "L731", "卡尔金斯 & 霍尔登公司的美术总监汤姆·霍尔（TomHall，生卒不详）")],
         section=AD),

    card("C8580", "calkins-holden-art-department", "concept", "广告公司自设美术部", "the in-house art department", "L733",
         "除聘用自由插画师外，卡尔金斯 & 霍尔登自设美术部，成为其他广告公司的榜样；提革在成为工业设计师前曾在该部门工作数年，其装饰性「提革花边」即出于对洛可可装饰的兴趣。",
         "The in-house art department as a model for the trade.",
         [("thesis", "L733", "卡尔金斯&霍尔登公司还拥有自己的美术部，它成为了其他广告公司的榜样"),
          ("context", "L733", "沃尔特·道文·提革成为工业设计师之前，曾在这个部门工作过几年")],
         section=AD),

    card("C8581", "rene-clarke", "person", "任·克拉克", "René Clarke", "L733",
         "插画师（1886—1969），入职卡尔金斯 & 霍尔登后升任设计总监；其韦森烹饪油广告以油从金属罐倾入煎锅的画面，说服家庭主妇尽快以液态油替代酥油。",
         "René Clarke, who rose to design director at Calkins & Holden.",
         [("birth_death", "L733", "任·克拉克（René Clarke, 1886—1969）"),
          ("contribution_scope", "L733", "他为韦森烹饪油制作的广告，通过描绘烹饪油从一个韦森金属罐倾倒到煎锅上，说服家庭主妇应尽快将酥油替换为液态烹饪油")],
         section=AD, rel=[("employed_by", "calkins-holden", "L733 载其在该公司由插画师升任设计总监。", "卡尔金斯 & 霍尔登广告公司")]),

    card("C8582", "wesson-oil-ad", "work", "韦森烹饪油广告", "the Wesson Oil advertisement", "L733",
         "克拉克为韦森烹饪油所作的广告：金属罐中的油倾入煎锅，画面常配多叶沙拉或丰盛蛋糕；卡尔金斯称克拉克在此找到了商业实际需求与艺术可能性之间的交汇点。",
         "Clarke's Wesson Oil advertisement.",
         [("title_original", "L733", "他为韦森烹饪油制作的广告"),
          ("what_it_encodes", "L733", "这个图像有时还伴随着多叶的沙拉或丰盛的蛋糕")],
         section=AD, rel=[("created_by", "rene-clarke", "L733 载该广告出自克拉克。", "任·克拉克")]),

    card("C8583", "combined-sales", "term", "联合销售", "combined sales", "L733",
         "广告技巧之一：在一幅广告中同时呈现客户与另一家公司的产品（如油与沙拉、蛋糕），使广告公司一次为多家客户宣传。",
         "Combined sales, a device pairing several advertisers' products.",
         [("term_original", "L733", "被称为“联合销售”的技巧"),
          ("definition", "L733", "广告公司同时为其他公司做宣传")],
         section=AD),

    card("C8584", "clarence-underwood", "person", "克拉伦斯·安德伍德", "Clarence Underwood", "L735",
         "插画家（1871—1929），模特娴静而不张扬，但足以推销伍德伯里与棕榄香皂。",
         "Clarence Underwood, illustrator for soaps.",
         [("birth_death", "L735", "克拉伦斯·安德伍德（Clarence Underwood, 1871—1929）"),
          ("contribution_scope", "L735", "选用的娴静的模特不那么大胆，但仍有足够的吸引力以销售伍德伯里和棕榄香皂")],
         section=AD),

    card("C8585", "albert-staehle", "person", "阿尔伯特·施特勒", "Albert Staehle", "L735",
         "插画家（1899—1974），以画动物见长而又多才多艺；其奶牛以波顿牛奶喂牛犊的图画促成了波顿的「埃尔西奶牛运动」，1944 年又创作了最早的「护林熊」海报。",
         "Albert Staehle, who drew Elsie the Cow and Smokey Bear.",
         [("birth_death", "L735", "阿尔伯特·施特勒（Albert Staehle, 1899—1974）"),
          ("occupation", "L735", "尽管擅长画动物，但也是一位多才多艺的艺术家")],
         section=AD),

    card("C8586", "elise-the-cow", "work", "埃尔西奶牛", "Elsie the Cow", "L735",
         "施特勒为波顿牛奶绘制的奶牛以一瓶牛奶喂养牛犊的图像，直接催生了波顿的「埃尔西奶牛运动」，是广告形象反过来塑造品牌的早期例子。",
         "Elsie the Cow, born of a Borden advertisement.",
         [("title_original", "L735", "他绘制的奶牛用一瓶波顿牛奶喂养牛犊的图像导致了波顿的“埃尔西奶牛运动”")],
         section=AD, rel=[("created_by", "albert-staehle", "L735 载该形象出自施特勒之笔。", "阿尔伯特·施特勒")]),

    card("C8587", "smokey-bear", "work", "护林熊", "Smokey Bear", "L735",
         "施特勒 1944 年创作的最早的「护林熊」海报：一头穿护林人员制服的漫画熊，成为美国森林防火标志。",
         "Smokey Bear, first drawn by Staehle in 1944.",
         [("title_original", "L735", "施特勒 1944年还创作了最早的“护林熊”（森林防火标志，是一头穿着护林人员制服的漫画熊）海报")],
         section=AD, rel=[("created_by", "albert-staehle", "L735 载该海报出自施特勒。", "阿尔伯特·施特勒")]),

    card("C8588", "lucille-patterson-marsh", "person", "露西尔·帕特森·马什", "Lucille Patterson Marsh", "L737",
         "女性插画师（1890—?），专为家电制造商作画，诉求对象是妇女的家庭购物冲动与烹饪能力。",
         "Lucille Patterson Marsh, who drew for appliance makers.",
         [("birth_death", "L737", "露西尔·帕特森·马什（Lucille Patterson Marsh, 1890—?）"),
          ("contribution_scope", "L737", "马什专门为家电制造商工作，试图向妇女的家庭购物冲动和她们的烹饪能力提出诉求")],
         section=AD),

    card("C8589", "rose-oneill", "person", "罗斯·奥尼尔", "Rose O'Neill", "L737",
         "女性插画师（1875—1944），擅长画腼腆的孩子，其形象被吉露果冻、家乐氏与奥克多采用；她广告中的「丘比特娃娃」或许是最早被单独商品化的广告形象。",
         "Rose O'Neill, creator of the Kewpie.",
         [("birth_death", "L737", "罗斯·奥尼尔（Rose O'Neill, 1875—1944）"),
          ("contribution_scope", "L737", "奥尼尔擅长表现腼腆的孩子，他们的形象被吉露果冻、家乐氏和奥克多（Oxydol）公司采用")],
         section=AD),

    card("C8590", "neysa-mcmein", "person", "尼萨·麦克梅恩", "Neysa McMein", "L737",
         "女性插画师（1888—1949），笔下女性比传统形象更有深度，常被画成埃及公主、护士或社会名流；1936 年为通用磨坊创作「贝蒂妙厨」并多年更新该商标。",
         "Neysa McMein, who created Betty Crocker.",
         [("birth_death", "L737", "尼萨·麦克梅恩（Neysa McMein, 1888—1949）"),
          ("contribution_scope", "L737", "尼萨·麦克梅恩笔下的妇女绘画形象比传统形象更有深度")],
         section=AD),

    card("C8591", "kewpie-doll", "work", "丘比特娃娃", "Kewpie doll", "L737",
         "奥尼尔用于部分广告的形象，可能是第一款被单独做成商品出售的广告角色。",
         "The Kewpie, perhaps the first merchandised advertising figure.",
         [("title_original", "L737", "奥尼尔在她的一些广告中使用的“丘比特娃娃”，也许是第一款被单独做成商品的广告形象")],
         section=AD, rel=[("created_by", "rose-oneill", "L737 载该形象出自奥尼尔。", "罗斯·奥尼尔")]),

    card("C8592", "betty-crocker", "work", "贝蒂妙厨", "Betty Crocker", "L737",
         "麦克梅恩 1936 年为通用磨坊食品公司创作的形象商标，此后多年持续更新。",
         "Betty Crocker, drawn by McMein in 1936.",
         [("title_original", "L737", "1936年，她为通用磨坊食品公司创作了“贝蒂妙厨”的形象，并且多年持续更新这个商标")],
         section=AD, rel=[("created_by", "neysa-mcmein", "L737 载该形象由麦克梅恩创作。", "尼萨·麦克梅恩")]),

    card("C8593", "illustrators-between-ad-and-magazine", "concept", "插画师在广告与杂志之间流通", "illustrators moving between ads and magazines", "L739",
         "两次大战之间的插画师同时在广告与杂志两个世界工作，二者互相支撑：广告多刊于发行广泛的杂志，而广告收入实际养活了杂志出版；为《星期六晚邮报》画封面又反过来提升插画师在广告业的地位。",
         "Illustrators worked across both advertising and magazines.",
         [("thesis", "L739", "他们在两次世界大战之间的日子里，在广告和杂志两个世界之间流通"),
          ("context", "L739", "因为大部分广告会发表在流通广泛的杂志上，而广告实际上支撑了杂志出版")],
         section=AD),
]
