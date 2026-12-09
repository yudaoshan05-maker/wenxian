# -*- coding: utf-8 -*-
"""ch31 第 1 批：英联邦简介与加拿大政治经济背景（L3—L19）。"""
import _chapter_util as U
U.CHAPTER = "ch31"
U.CHAPTER_ZH = "英联邦国家：加拿大、澳大利亚和新西兰"
U.VERSION = "1.4.0"
from _chapter_util import card

INTRO = "英联邦·简介"
CA = "英联邦·加拿大政治经济"
CAF = "英联邦·加拿大家具"

ITEMS = [
    card("C9177", "british-commonwealth-1917", "event", "英联邦成立", "Formation of the British Commonwealth", "L5",
         "1917 年英联邦成立，承认部分成员为自治领；1931 年威斯敏斯特法令使成员成为独立国家。",
         "The Commonwealth was formed in 1917 with dominion status for members.",
         [("date", "L5", "1917年，英联邦成立，承认联盟的部分成员为自治领而非殖民地"),
          ("result", "L5", "1931年的威斯敏斯特法令结束了英国国会对联邦议会成员内部事务的干涉，并使之成为了独立国家"),
          ("context", "L5", "尽管如此，这些国家仍需效忠于英国皇室"),
          ("context", "L5", "加拿大和新西兰很快通过了该法案，而澳大利亚直到1942年才拥有自己国家的法令")],
         section=INTRO),

    card("C9178", "commonwealth-shared-ties", "concept", "英联邦国家的共同联系", "Shared ties of Commonwealth nations", "L5",
         "三国同说英语、与欧美联系类似；美国开拓市场，加拿大因邻近美国联系最密，法裔加拿大人与法国独有联系。",
         "Canada, Australia and New Zealand shared language and trade ties.",
         [("thesis", "L5", "尽管三个国家在经济发展历史上有些不同，但它们确实有着一些共通的因素，特别是它们都说英语，并有着类似的与欧洲和美国联系的活动"),
          ("context", "L5", "美国制造商在各国都进行了商品市场开拓，但加拿大凭借毗邻美国的地缘优势，在美加两国间发展出远远超过澳大利亚、新西兰与美国之间的密切联系"),
          ("context", "L5", "法裔加拿大人还与法国建立了联系，这种关系在三国之中也是独一无二的")],
         section=INTRO),

    card("C9179", "wilfrid-laurier", "person", "威尔弗里德·劳雷尔", "Wilfrid Laurier", "L9",
         "1896—1911 年加拿大总理，坚定民族主义者，力求联合各省创建统一政治实体，希望政策脱离英国。",
         "Wilfrid Laurier was a nationalist Canadian prime minister.",
         [("contribution_scope", "L9", "1896 年至 1911 年间任加拿大总理的威尔弗里德·劳雷尔（Wilfrid Laurier），是一名坚定的民族主义者"),
          ("contribution_scope", "L9", "他期待联合各省份及各地区创建一个统一的政治实体。1905 年，这项工作得以完成"),
          ("contribution_scope", "L9", "劳雷尔希望加拿大政策能与英国分离，并使加拿大成为在大英帝国内的一个独立国家")],
         section=CA),

    card("C9180", "canada-boer-war-test", "event", "布尔战争与加拿大自主权", "Boer War test of Canadian autonomy", "L11",
         "1899 年布尔战争，英国要求加拿大派兵，加方承诺派志愿军听英号令，成其获得自主权的一次考验。",
         "The Boer War tested Canada's autonomy under Britain.",
         [("date", "L11", "1899年，布尔战争①（Anglo-Boer War）期间"),
          ("cause", "L11", "当时英国要求加方派兵支援皇家军队"),
          ("result", "L11", "加拿大承诺派遣志愿军奔赴前线听从英国的号令")],
         section=CA),

    card("C9181", "henri-bourassa", "person", "亨利·布拉萨", "Henri Bourassa", "L13",
         "法国民族主义运动领袖，反与英国合作争取自主权，1903 年创民族联盟，1910 年办《责任》报。",
         "Henri Bourassa led French-Canadian nationalism.",
         [("contribution_scope", "L13", "由亨利·布拉萨（Henri Bourassa）领导的法国民族主义运动强烈反对与英国合作，想为加拿大争取自主权"),
          ("contribution_scope", "L13", "1903年，布拉萨成立了民族联盟（Ligue Nationaliste），在讲法语的人群中推动一种“泛加拿大精神”（broad Canadian spirit）"),
          ("contribution_scope", "L13", "1910年，该运动的成员还创办了一份名为《责任》（Le Devoir）的报纸来拥护其观点")],
         section=CA),

    card("C9182", "canada-conscription-crisis", "event", "加拿大义务兵役制危机", "Canada's conscription crisis", "L15",
         "一战中加拿大在英军推行义务兵役制造成国家分裂，加剧法裔反抗；同时与美国经济联系增强，成最大贸易伙伴。",
         "Conscription divided Canada while US trade grew.",
         [("thesis", "L15", "一战中，劳雷尔卸任总理期间，加拿大政府在英军中制定了义务兵役制，但是该政策却造成了国家分裂，尤其加剧了法裔加拿大人对英国的军事支援要求的反抗"),
          ("context", "L15", "随着美国成为加拿大最大的贸易伙伴，20世纪见证了两国之间的一种全新的关系"),
          ("context", "L15", "不过，加拿大依然只是一个重要的原材料制造商，其资源主要来自矿业与农业，同时它也成为了纸浆和纸张的主要生产者")],
         section=CA),

    card("C9183", "canada-ww1-production-limits", "concept", "加拿大一战生产与工业局限", "Canadian wartime production and its limits", "L17",
         "一战工厂生产战争物资增强批量生产能力，但未形成美国式创新工业体系，企业家倾向获美国专利授权。",
         "Canadian wartime industry did not match US innovation systems.",
         [("thesis", "L17", "一战期间，加拿大工厂生产了一系列从包装箱到训练飞机的战争物资，增强了加拿大批量生产的能力"),
          ("critique", "L17", "但是，不同于美国，这些工厂绝大多数都没有合并形成一个基于持续创新，拥有高度发达基础设施的工业体系，也没有形成纵向的公司整合，发展成大型的制造企业集团"),
          ("critique", "L17", "除了少数特例之外，加拿大的企业家更倾向于获得美国专利的授权，而非发展自身的产品开发文化"),
          ("context", "L17", "加拿大最大的企业主要集中在纺织品、运输和农业设备领域，而诸如家用电器之类的其他商品的生产则规模有限"),
          ("context", "L17", "加拿大的确也有着自己的家具产业，但家具制造商们更愿意追随国外的风格而非创造自己的风格样式")],
         section=CA),

    card("C9184", "quebec-craft-production-policy", "concept", "魁北克手工业政策", "Quebec's craft-based production policy", "L19",
         "两次大战间魁北克倡导手工业小规模生产而非批量生产，与美国公司合作少于安大略等英语区。",
         "Quebec favored crafts over mass production.",
         [("thesis", "L19", "在两次世界大战期间，魁北克信奉一种独立的经济发展政策：大力倡导手工业和小规模生产，而非批量生产"),
          ("context", "L19", "结果是，相比于安大略省和以英语为母语的加拿大其他地区的企业家，魁北克省的企业家与寻求建立子公司或出售专利的美国公司展开的合作就要少得多了"),
          ("context", "L19", "不过，在大萧条期间，整个国家的工业和原材料生产都遭受了打击，直到1939年经济才略有复苏")],
         section=CA),

    card("C9185", "canada-furniture-industry-slow-adoption", "concept", "加拿大家具产业的缓慢现代化", "Slow modernization of Canadian furniture", "L23",
         "现代家具在加拿大接受缓慢，公司多复制历史风格；19 世纪 80 年代起西安大略成产业中心。",
         "Canadian furniture firms mostly copied historical styles.",
         [("thesis", "L23", "现代家具设计在加拿大经历了一个缓慢的接受过程"),
          ("context", "L23", "除了魁北克与法国的联系之外，在二战前，加拿大人与当时欧洲风起云涌的各类文化运动的联系相对较少"),
          ("context", "L23", "大部分家具公司依然专门生产复制历史风格的家具"),
          ("constitutive_terms", "L23", "从19世纪80年代起，已吸引了大量经验丰富的商人移民的西安大略省，成为了加拿大家具产业的中心，堪比美国密歇根的大急流城（Grand Rapids）"),
          ("constitutive_terms", "L23", "加拿大家具公司包括安德鲁·马尔科姆（Andrew Malcolm）、亚当斯家具公司（the Adams Furniture Company）、克内希特尔家具公司（Knechtel）和有别于上述公司的落户于魁北克省的基尔古尔（J. W. Kilgour）公司")],
         section=CAF),

    card("C9186", "canada-institutional-furniture", "concept", "加拿大机构家具", "Canadian institutional furniture", "L25",
         "环球家居为学校教堂制家具，帝国藤等做藤家具，多伦多藤制公司艺术里德系列结合藤框与几何设计彩色织物。",
         "Canadian makers produced furniture for institutions.",
         [("constitutive_terms", "L25", "环球家居公司（Globe Furniture Company）专门为学校和教堂的设计家具，帝国藤公司（the Imperial Rattan Company）和多伦多藤制公司（Toronto Rattan Company）从事藤制家具"),
          ("constitutive_terms", "L25", "后者大部分都遵循传统风格的设计，但多伦多藤制公司的艺术里德家具（Art-Reed Furniture）的设计师们却在追求一种现代气息：将藤制框架与几何设计相结合，垫子则覆盖着彩色抽象图案织物"),
          ("context", "L25", "正如历史学家弗吉尼亚·怀特（Virginia Wright）所指出的，加拿大早期的现代家具由金属和模压胶合板制成，是为诸如学校、医院、礼堂和食堂之类的机构而设计制作的"),
          ("context", "L25", "多伦多的金属工艺公司（The Metal Craft Company）是一家为诊所、医院和医生办公室制造金属家具的公司，生产一系列由钢板或钢管制成的桌子、椅子和橱柜"),
          ("context", "L25", "如今我们还可以在午餐柜台和咖啡馆里找到这样的镀铬钢凳，位于多伦多辛普森百货公司（Simpson's Department Store）地下室的那张金属凳子便是一例")],
         section=CAF),

    card("C9187", "canada-cantilever-chair", "work", "加拿大第一把悬臂椅", "Canada's first cantilever chair", "L27",
         "标准管公司生产，以密斯 MR20 管状钢扶手椅为原型的便宜版本，用带图案织物替代帆布皮革椅垫。",
         "Canada's first cantilever chair copied Mies's MR20.",
         [("creator", "L27", "第一把加拿大悬臂椅是由标准管公司（The Standard Tube Company）——一家医院设备制造商生产的"),
          ("context", "L27", "这把椅子是以密斯·凡·德·罗（Mies van der Rohe）1927年设计的MR20管状钢扶手椅为原型的便宜版本"),
          ("visual_features", "L27", "二者的区别在于加拿大的悬臂椅使用带图案的织物取代了原本由帆布或皮革制成的椅垫和靠背")],
         section=CAF),

    card("C9188", "canada-licensed-foreign-furniture", "concept", "加拿大授权国外家具设计", "Canadian furniture under foreign license", "L27",
         "马尔科姆与麦克拉贡生产罗德设计木家具，斯奈德委赖特设计“现代枫木”系列，克内希特尔产“现代主义”系列。",
         "Canadian firms produced furniture by foreign designers.",
         [("thesis", "L27", "怀特还指出，加拿大家具倾向于以国外流行或是国外设计师所设计的产品为基础来制造家具"),
          ("constitutive_terms", "L27", "安德鲁·马尔科姆家具公司（Andrew Malcolm Furniture Company）和麦克拉贡家具公司（McLagan Furniture）都推出了木制家具系列，这些家具均来自密歇根州的赫尔曼米勒公司（Herman Miller Company）的设计总监——吉尔伯特·罗德(Gilbert Rohde)的作品"),
          ("constitutive_terms", "L27", "斯奈德（Snyder），安大略省滑铁卢市的一家家具制造商，则委托美国设计师罗素·赖特（Russel Wright）设计了一系列客厅、餐厅和餐桌家具，名为“现代枫木”（Modern Maple）"),
          ("visual_features", "L27", "该系列家具都具有柔和的圆角，并包括带有曲线扶手的一张起居室躺椅和若干扶手椅"),
          ("context", "L27", "这些作品的现代之处在于它们的简朴及其对历史风格的摒弃，却十分舒适，不像密斯或勒·柯布西耶工作室设计的家具那样苛求极简的造型和现代材料的使用"),
          ("context", "L27", "甚至以制作历史风格家具著称的克内希特尔家具公司（Knechtel Furniture Company）也生产了一系列名为“现代主义”的餐厅家具，尽管这些设计是对不同来源的各种元素的模仿拼凑")],
         section=CAF),

    card("C9189", "kenneth-noxon-metalsmiths", "person", "肯尼思·诺克森", "Kenneth Noxon", "L29",
         "建筑师，金工有限公司董事长，专事家庭定制金属制品，家具风格多变，兼用铸铁、藤与玻璃。",
         "Kenneth Noxon designed custom metal furniture.",
         [("birth_death", "L29", "肯尼思·诺克森（Kenneth Noxon, 1900—1979）是一名建筑师"),
          ("contribution_scope", "L29", "从20世纪20年代中期开始，多伦多的一家小公司——金工有限公司（Metalsmiths Co. Ltd）也开始生产现代家具"),
          ("contribution_scope", "L29", "金工有限公司是一家专业从事家庭定制金属制品的企业，它不仅生产家具，还制造门廊和室内楼梯栏杆、火炉栏、壁炉柴架、植物架和许多其他物件"),
          ("visual_features", "L29", "诺克森（Noxon）的家具风格多变。例如，涂漆的铸铁框架上也许会有现代或历史的图案，又或许是完全通过幻想而来的图案"),
          ("context", "L29", "除了铸铁，诺克森还运用藤和玻璃来创作"),
          ("context", "L29", "他曾一度经营自己的零售店，在那里可以购买或订购家具")],
         section=CAF),
]
