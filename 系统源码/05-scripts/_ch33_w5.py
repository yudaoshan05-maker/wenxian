# -*- coding: utf-8 -*-
"""ch33 第 5 批：陶瓷企业与制造业努力（L112—L148）。"""
import _chapter_util as U
U.CHAPTER = "ch33"
U.CHAPTER_ZH = "非洲（1900—1945）"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "非洲·制造业努力"

ITEMS = [
    card("C10004", "harry-davis-ceramics", "person", "哈里·戴维斯", "Harry Davis", "L112",
         "英国陶艺家，曾与伯纳德·利奇共事，赴黄金海岸研究陶瓷生产。",
         "A British potter who researched ceramics in the Gold Coast.",
         [("contribution_scope", "L112", "任职后不久，他聘请了英国陶艺家哈里·戴维斯（Harry Davis, 1910—1986），这位陶艺家在英国曾与伯纳德·利奇（Bernard Leach）一起工作过，利奇在艺术创作上颇受日本风格的影响。"),
          ("contribution_scope", "L112", "戴维斯受聘该校的任务之一是研究各种陶瓷品制造的可能性。")],
         section=PS),

    card("C10005", "davis-ceramic-enterprise", "institution", "戴维斯陶瓷企业", "Davis ceramic enterprise", "L112",
         "1942回英办瓷砖瓦片釉面陶器水冷却器企业，瓦片替瓦楞铁，冷却器抵制德国进口。",
         "A ceramic firm making tiles and water coolers that resisted German imports.",
         [("active_period", "L112", "1942年回到英国的时候，在学徒们的帮助下，戴维斯创办了制造瓷砖、瓦片、釉面陶器、水冷却器等的陶瓷企业。"),
          ("collections", "L112", "瓦片取代临时瓦楞铁片成为屋面材料，而陶瓷的水冷却器成功地抵制了来自德国的进口产品。")],
         section=PS),

    card("C10006", "michael-cardew", "person", "迈克尔·卡迪尤", "Michael Cardew", "L114",
         "英国陶艺家扩大陶器生产，制乳胶收集碗、绝缘设备与可可粉所赤陶盆。",
         "A potter who expanded production to latex bowls and insulation ware.",
         [("birth_death", "L114", "(Michael Cardew, 1901—1983)"),
          ("contribution_scope", "L114", "扩大了陶器生产，包括尼日利亚橡胶工业订购的用来收集乳胶的釉面陶瓷碗，还有绝缘设备和黄金海岸的一个可可粉研究所使用的赤陶土盆。")],
         section=PS),

    card("C10007", "institute-demise-1945", "event", "研究所关闭", "Closure of the research institute", "L114",
         "二战后研究所损失惨重陶器生产中辍，1945迈耶罗维茨自杀后彻底关闭。",
         "The institute closed in 1945 after Meyerowitz's suicide.",
         [("cause", "L114", "然而，至第二次世界大战结束时，研究所遭受了相当大的损失，导致陶器生产中断。"),
          ("result", "L114", "由于最忠实的捍卫者迈耶罗维茨（Meyerowitz）的自杀，研究所在1945年彻底关闭。")],
         section=PS),

    card("C10008", "local-industry-political-rhetoric", "concept", "本土产业与政治修辞", "Local industry and political rhetoric", "L140",
         "英法不愿支持本土制造，经济发展需求成非洲政治自由华丽辞藻。",
         "Economic demands became part of political rhetoric for African freedom.",
         [("thesis", "L140", "法国和英国政府不太愿意支持东非或西非的本土制造企业，使得经济发展的需求变成了非洲的政治自由华丽辞藻的一部分。"),
          ("context", "L140", "鉴于从非洲银行获得资金的困难，一些准企业家们向美国的黑人或者白人寻求财政支持。")],
         section=PS),

    card("C10009", "marcus-garvey", "person", "马库斯·加维", "Marcus Garvey", "L140",
         "牙买加人1917赴纽约建全球黑人进步协会美国支部，主张工商造就民族伟大。",
         "A Jamaican who founded the UNIA's US branch and preached black enterprise.",
         [("contribution_scope", "L140", "许多非洲领导人，尤其是英属东非和西非的领导人，被马库斯·加维（Marcus Garvey）的观点所吸引。"),
          ("contribution_scope", "L140", "马库斯·加维（Marcus Garvey）是牙买加人，1917年来到纽约，建立了全球黑人进步协会的美国支部。"),
          ("thesis", "L140", "马库斯·加维（Marcus Garvey）思想言论的核心在于，他认为民族的伟大在于创建企业、培养贸易，以及使人们变成他所称的商人与企业家。")],
         section=PS),

    card("C10010", "garvey-washington-comparison", "concept", "加维与华盛顿对比", "Garvey versus Washington", "L140",
         "加维崇拜布克·华盛顿的塔斯克基学院，但更进一步强调企业家精神是独立之路。",
         "Garvey admired Washington but stressed entrepreneurship as the road to independence.",
         [("context", "L140", "马库斯·加维（Marcus Garvey）崇拜布克·华盛顿（Booker T. Washington），布克·华盛顿在美国阿拉巴马州创办了塔斯克基学院，教授黑人青年学习手工业技术和机械技术。"),
          ("critique", "L140", "但是，马库斯·加维（Marcus Garvey）比佩布克·华盛顿（Booker T. Washington）更进一步，他强调企业家精神，并认为企业家精神是通向非洲独立的道路。")],
         section=PS),

    card("C10011", "black-star-line", "institution", "黑人之星航线", "Black Star Line", "L142",
         "加维创办的航运企业，在美非间运人运货，购船后因经营不善失败。",
         "Garvey's shipping line that failed through poor management.",
         [("official_name", "L142", "马库斯·加维（Marcus Garvey）创办了航运企业——黑人之星航线，在美国和非洲两地之间运送人和货物。"),
          ("result", "L142", "他设法购买了几条船，但是由于业务实践不佳，企业失败。")],
         section=PS),

    card("C10012", "negro-world", "publication", "《黑人世界》", "Negro World", "L142",
         "加维创办的成功报纸期刊，另有通用印刷厂与黑人制造公司。",
         "Garvey's successful newspaper alongside his printing house and factories corp.",
         [("title_original", "L142", "以及获得成功的报纸期刊《黑人世界》（Negro World）。"),
          ("context", "L142", "他还创办了通用印刷厂（the Universal Printing House）、黑人制造公司（the Negro Factories Corporation）")],
         section=PS),

    card("C10013", "negro-factories-corporation", "institution", "黑人制造公司", "Negro Factories Corporation", "L142",
         "旨在美国主要城市建厂为非裔美国人提供工作，为黑人消费市场造商品。",
         "A plan to build factories in US cities for Black employment and consumers.",
         [("institution_type", "L142", "黑人制造公司的主旨是在美国主要城市建立工厂，为非裔美国人提供工作，为黑人专属消费市场制造商品。"),
          ("result", "L142", "有几个企业在短时间内获得了成功，但与黑人之星航线类似，因为管理不善和不现实的目标导致了最终倒闭。")],
         section=PS),

    card("C10014", "alfred-sam", "person", "阿尔弗雷德·萨姆", "Alfred Sam", "L142",
         "黄金海岸人、加维追随者，1913赴俄克拉何马销股购船欲运黑人回非，终失败。",
         "A Gold Coast Garveyite whose back-to-Africa ship venture failed.",
         [("birth_death", "L142", "非洲人阿尔弗雷德·萨姆（1881—1930）是一位黄金海岸的原住民，是马库斯·加维（Marcus Garvey）的追随者。"),
          ("active_period", "L142", "阿尔弗雷德·萨姆于1913年到俄克拉何马州，在加维的阿吉姆（Akim）贸易公司销售股票。"),
          ("result", "L142", "像加维一样，萨姆购买了一条船，据称运送美国黑人到非洲，但与加维的境况类似，他的企业也受很多问题的困扰而最终失败。")],
         section=PS),

    card("C10015", "west-african-national-council-1920", "event", "1920年英属西非国民议会", "West African National Congress 1920", "L144",
         "1920黄金海岸首次会议发经济自制呼吁，提联合协会、银行航运与合作社。",
         "A 1920 congress calling for economic self-reliance in British West Africa.",
         [("date", "L144", "1920年，在黄金海岸举行的英属西非国民议会第一次会议上，经济自制的呼吁被发起。"),
          ("result", "L144", "会议提出设立英国西非联合协会，并提议推动银行和航运设施的建设，以及建立合作商店和购买中心。")],
         section=PS),

    card("C10016", "winifried-tete-ansa", "person", "温弗里德·特特-恩萨", "Winifried Tete-Ansa", "L144",
         "商人，在银行、西非联合制造及美国可可购买公司创建中发挥重要作用。",
         "A merchant who helped found banks and a manufacturing association.",
         [("contribution_scope", "L144", "对推动大会项目发展最具贡献的是温弗里德·特特-恩萨（Winifried Tete-Ansa, 1889—1941），这位商人在创建如下企业方面发挥了重要作用，即银行、西非联合制造以及美国的一家公司。"),
          ("context", "L144", "美国的这家公司可以购买可可，并以便宜的价格向非洲出售制成品。")],
         section=PS),

    card("C10017", "j-b-danquah", "person", "J.B.丹卡", "J. B. Danquah", "L146",
         "黄金海岸律师报人，1943《自助和扩张》主张工业化与购买国货、合作社。",
         "A Gold Coast lawyer and editor who called for industrialization.",
         [("birth_death", "L146", "J.B.丹卡（J.B.Danquah,1895—1965）"),
          ("occupation", "L146", "丹卡是黄金海岸的一位律师和报纸编辑"),
          ("contribution_scope", "L146", "1943年出版了名为《自助和扩张》（Self-Help and Expansion）的小册子，其中他强烈地主张黄金海岸的非洲人必须制造和购买自己的商品。"),
          ("contribution_scope", "L146", "丹卡声称“我们必须使我们的国家工业化”，他同时主张掌握外国产品的进口和销售。丹卡呼吁建立生产者和消费者合作社，以保持在国外商业活动的利润。")],
         section=PS),

    card("C10018", "import-substitution-constraints", "concept", "进口替代的制约", "Constraints on import substitution", "L148",
         "非洲领袖缺资本与专业，合作社共享资源，但投资短缺使进口替代缓慢。",
         "Leaders lacked capital and expertise, slowing import substitution.",
         [("thesis", "L148", "丹卡（Danquah）、特特-恩萨（Tete-Ansa）、阿德尼依-琼斯（Adeniyi-Jones）和其他有关非洲经济独立的强烈倡导者都雄心壮志，但缺乏足够的资本和专业知识来实现这些目标。"),
          ("context", "L148", "他们组织合作社的战略是有意义的，因为共享资源一方面可以为小生产者提供更多的杠杆作用，另一方面为新企业提供资本。"),
          ("result", "L148", "因为投资资本的短缺，如同两次世界大战期间的其他发展中地区一样，进口替代品发展缓慢，在非洲更加缓慢。")],
         section=PS),
]
