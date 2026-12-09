# -*- coding: utf-8 -*-
"""ch33 第 9 批：南非背景与传统工艺（L231—L256）。"""
import _chapter_util as U
U.CHAPTER = "ch33"
U.CHAPTER_ZH = "非洲（1900—1945）"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "非洲·南非背景"

ITEMS = [
    card("C10068", "south-africa-manufacturing-culture", "concept", "南非制造业文化", "South African manufacturing culture", "L231",
         "南非南罗得西亚创造成熟制造业，自主发展与熟练欧洲移民为主因，黑人受限。",
         "South Africa and Southern Rhodesia built mature manufacturing cultures.",
         [("thesis", "L231", "1900年到第二次世界大战期间，南非（South Africa）和南罗得西亚（Southern Rhodesia）都曾创造过成熟的制造业文化。"),
          ("cause", "L231", "二者选择的自主发展以及拥有大量熟练技能的欧洲移民，是其得到发展的主要因素。"),
          ("critique", "L231", "南部非洲被严格隔离，黑人受到创业活动的严重限制。")],
         section=PS),

    card("C10069", "sannc-1912", "institution", "南非原住民国民大会", "SANNC", "L231",
         "1912成立1923更名非国大，抵抗种族歧视争取黑人权益。",
         "Founded 1912 and renamed the ANC in 1923 to resist discrimination.",
         [("active_period", "L231", "1912年南非原住民国民大会（SANNC）成立——1923年更名为非洲国民大会（the African National Congress）——以抵抗种族歧视以及为黑人争取权益。"),
          ("context", "L231", "虽然无力扭保持白人经济主导优势的法律现状，但它仍然是抵抗白人力量的一个方面。")],
         section=PS),

    card("C10070", "john-dube", "person", "约翰·杜比", "John Langalibalele Dube", "L233",
         "祖鲁人基督徒，首届SANNC主席，创祖鲁基督教工业学校效塔斯克基。",
         "Zulu Christian and first SANNC president who founded an industrial school.",
         [("contribution_scope", "L233", "第一届南非原住民国民大会（SANNC）主席约翰·杜比（John Langalibalele Dube, 1871—1946，祖鲁人，基督徒），也是祖鲁基督教工业学校（Zulu Christian Industrial School）的创始人，这所学校在1901年更名为欧兰芝研究所（Ohlange Institute）。"),
          ("contribution_scope", "L235", "祖鲁基督教工业学校（Zulu Christian Industrial School）即是模仿华盛顿塔斯克基学院（Washington's Tuskegee Institute）而建的。")],
         section=PS),

    card("C10071", "ohlange-curriculum", "concept", "欧兰芝研究所课程", "Ohlange Institute curriculum", "L235",
         "开设制鞋制衣木工汽车机械农业新闻，实践与理论结合突破高教限制。",
         "Practical and academic subjects combined to bypass higher-education bans.",
         [("collections", "L235", "学校开设制鞋、制衣、木工、汽车机械、农业和新闻专业。"),
          ("result", "L235", "通过实践技能训练与理论课程的结合，使学校突破了白人政府抵制黑人接受高等教育的界限。")],
         section=PS),

    card("C10072", "zulu-traditional-crafts", "concept", "祖鲁传统工艺", "Zulu traditional crafts", "L237",
         "茅草蜂箱木屋、编织睡垫篮勺袋，木雕餐具低凳，陶器泥条盘筑阿姆萨姆帕。",
         "Zulu crafts supplied daily life from huts to pots and beadwork.",
         [("thesis", "L237", "虽然大多数南非部落的生活被白人殖民者破坏，其中也包括他们所创造的工业文化，但他们仍然可以谋生。"),
          ("context", "L237", "特别是在祖鲁，其传统手工业完全可以提供人们的日常生活所需，从茅草蜂箱木屋（the thatched beehive huts）到编织睡垫（woven sleeping mats）、篮子、勺袋（spoon bags）。"),
          ("context", "L237", "木雕师制作餐具，低凳子既可作为坐具也可用作枕头，还有各种各样的碗。"),
          ("context", "L237", "陶艺师——为女性保留的职业——采用泥条盘筑法成型，而不使用陶轮。附在陶器表面的由小黏土颗粒排列而成的传统装饰，被称为阿姆萨姆帕（amasumpa）。"),
          ("result", "L237", "祖鲁珠饰通过珠子排列成的装饰纹样，传达着复杂的社会信息。")],
         section=PS),

    card("C10073", "native-training-schools", "institution", "本土培训学校", "Native Training Schools", "L239",
         "鼓励非洲学生用西方图案，产混合型产品成旅游纪念品，延续原始文化神话。",
         "Schools promoting Western patterns and producing tourist curios.",
         [("thesis", "L239", "与非洲其他地区类似，南非教育专家鼓励非洲手工艺学生采用西方图案。"),
          ("context", "L239", "所谓的现代部落艺术家来自本土培训学校（Native Training Schools），这引起了越来越多的争议，自由主义的教育工作者争论并反对这种传统手工业培训的价值所在，因为这种培训是在现代工业文化背景下并且许多学术性科目被削减甚至被拒绝的情况下完成的。"),
          ("result", "L239", "培训学校出产的混合型产品很少出现在国际展览中，然而，对传统工艺品的偏爱，使它们成为新的旅游纪念品。")],
         section=PS),

    card("C10074", "color-bar-act-1926", "event", "1926年有色人种障碍法", "Color Bar Act 1926", "L239",
         "强化南非原始文化神话，阻止非洲人进入技能行业与白人竞争。",
         "An act barring Africans from skilled trades in competition with whites.",
         [("date", "L239", "1926年颁布的彩色条法（the Color Bar Act）强化了这一神话，它阻止非洲人进入技能型行业与白人工人竞争。")],
         section=PS),

    card("C10075", "south-africa-consumer-class", "concept", "南非白人消费阶层", "White consumer class in South Africa", "L241",
         "金钻财富造白人消费阶层，远离欧洲进口贵，鼓励自造第一产业。",
         "Gold and diamond wealth created a white consumer class favoring local goods.",
         [("thesis", "L241", "在19世纪，黄金和钻石的发现有助于足够的财富的积累，并创造出一个白人消费阶层，他们有能力经营与欧洲中产阶级相当的生活方式。"),
          ("context", "L241", "南非特别鼓励在可能的情况下创造自己的物品。此地远离欧洲，进口物品往往非常昂贵。"),
          ("context", "L241", "第一产业包括食品加工、服装、家具、造船、制革、建筑、建材、货车制造。")],
         section=PS),

    card("C10076", "ox-wagon-great-trek", "work", "牛拉车与大迁徙", "Ox-wagon and Great Trek", "L241",
         "牛拉车用不同木材车轮包铁圈，与1835开普殖民地到大迁徙有关。",
         "Ox-wagons of varied woods with iron-rimmed wheels linked to the Great Trek.",
         [("visual_features", "L241", "牛拉车用不同种类的木材制成，车轮边缘包裹铁圈，它与1835年年初从开普殖民地(Cape Colony)到内陆的大迁徙有关。")],
         section=PS),

    card("C10077", "cape-furniture-style", "concept", "开普家具风格", "Cape furniture style", "L250",
         "18世纪初开普敦工匠创清冷无饰木家具，藤编广泛，类震教徒简朴。",
         "Austere Cape furniture with little ornament and widespread cane seating.",
         [("thesis", "L250", "18世纪初，开普敦的工匠们已经开发出了独特风格的木制家具，这种清冷的审美使许多荷兰殖民者想起自己的加尔文派（Calvinist）过往。"),
          ("visual_features", "L250", "家具没有附加的装饰，除了简单的桌椅板凳会做成各种形状的腿。椅子和长凳有木制、藤编或软垫，藤编被广泛使用。"),
          ("context", "L250", "虽然一些椅子雕刻有装饰图案做椅背装饰，其他的椅子也和震教徒（Shakers）的家具一样简单。"),
          ("context", "L250", "橱柜和箱子往往是巨大的，偶尔有简单的镶嵌。")],
         section=PS),

    card("C10078", "cape-metalware", "concept", "开普金属器皿", "Cape metalware", "L252",
         "19世纪开普敦金属匠制咖啡壶茶壶水壶等，造型独特手柄华丽。",
         "Cape metalworkers made distinctive coffee urns and kettles.",
         [("thesis", "L252", "19世纪开普敦金属匠用黄铜、铁和铜制作了很多功能性的产品，包括咖啡罐、咖啡壶、茶壶、水壶、耐热锅、马克杯、电熨斗。"),
          ("visual_features", "L252", "咖啡壶的造型十分独特，其形状和装饰各不相同。手柄是华丽的，如托马斯·克里斯托弗·法尔克（Thomas Christopher Falck）的咖啡壶（日期不详）（图33.05）。"),
          ("context", "L252", "通过从金属底座切割出来小的图形形状也可以创造装饰。")],
         section=PS),

    card("C10079", "cape-furniture-1902-change", "concept", "1902年后开普家具变化", "Cape furniture after 1902", "L254",
         "布尔战争后人口增需求涨，伊萨克公司1896蒸汽设备产优价廉家具。",
         "Post-war growth raised demand; steam-powered factories undercut imports.",
         [("thesis", "L254", "19世纪末，开普家具风格开始发生变化。截至1902年布尔战争后，人口迅速增加，这导致对家具的需求日益增长。"),
          ("context", "L254", "开普制造商D.伊萨克公司成立于1874年，1896年宣布已经建造了节省人力的蒸汽动力设备工厂，能够生产出比进口货质量更好、成本更低的家具。"),
          ("context", "L254", "贝儿、韦伯和贝尔（Bell, Webb, and Bell）是另一家进入开普敦市场的公司，并带来了从欧洲引进的新的制造技术。")],
         section=PS),

    card("C10080", "cape-cottage-furniture", "concept", "开普乡村家具", "Cape cottage furniture", "L256",
         "20世纪初开普敦主产地，木材熟练工充足，简单朴素乡村家具销国内外。",
         "Simple 'cottage furniture' from the Cape sold at home and abroad.",
         [("thesis", "L256", "20世纪初，开普敦及其周边地区仍然是南非主要的家具生产区域，主要是由于开普家具制造的悠久传统，并且该市拥有大量本土木材和丰富的熟练劳动力供应。"),
          ("result", "L256", "它生产的家具中，大部分的风格简单朴素，因而被称为“乡村家具”（cottage furniture）。它们在南非以及国外均有销售。")],
         section=PS),
]
