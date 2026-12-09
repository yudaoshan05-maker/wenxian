# -*- coding: utf-8 -*-
"""ch33 第 10 批：装饰艺术、帝国展览与平面设计导论（L258—L284）。"""
import _chapter_util as U
U.CHAPTER = "ch33"
U.CHAPTER_ZH = "非洲（1900—1945）"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "非洲·南非现代设计"

ITEMS = [
    card("C10081", "hyman-ospovat", "person", "海曼·奥斯波瓦特", "Hyman Ospovat", "L258",
         "犹太移民，1903开普敦创杜洛斯公司，产批量价廉装饰艺术家具。",
         "A Jewish immigrant who founded the Duros decorative furniture firm.",
         [("contribution_scope", "L258", "犹太移民海曼·奥斯波瓦特（Hyman Ospovat，生卒不详）于1903年在开普敦成立了杜洛斯（Duros）公司，开始生产具有装饰的艺术家具。")],
         section=PS),

    card("C10082", "duros-company", "institution", "杜洛斯公司", "Duros", "L258",
         "批量生产低价装饰家具，覆盖休闲室餐厅卧室全套及灯具，设计改编巴黎。",
         "A firm mass-producing affordable Art Deco furniture adapted from Paris.",
         [("institution_type", "L258", "然而，与巴黎不同的是，杜洛斯公司采用批量生产，并以较低的价格提供。"),
          ("collections", "L258", "其产品覆盖面很广，诸如休闲室全套家具、茶水推车、边桌、餐厅全套家具、餐边柜、卧室全套家具、鸡尾酒柜及照明灯具等。"),
          ("critique", "L258", "为了迎合南非市场对大体量家具的青睐，尽管杜洛斯公司的设计做出了明显的变化，但其设计资料是衍生或改编自巴黎的。因此，杜洛斯公司的生产线在设计创新方面没有突出的成就，而更多证明了南非在大规模现代化生产方面所做出的努力。")],
         section=PS),

    card("C10083", "transvaal-pottery-studio", "institution", "德兰士瓦陶瓷工作室", "Transvaal Pottery Studio", "L258",
         "1925约翰斯通与肖特创，制瓷砖建筑陶器雕塑花瓶餐具，深绿色受欢迎。",
         "A 1925 studio making tiles, architectural ceramics and tableware.",
         [("active_period", "L258", "1925年由马乔里·约翰斯通（Marjorie Johnstone，生卒不详）和格拉迪斯·肖特（Gladys Short，生卒不详）成立的德兰士瓦陶瓷工作室的作品，更为明显地体现了对装饰艺术风格的原创改造。"),
          ("education", "L258", "约翰斯通和肖特都曾在德班与约翰·亚当斯（生卒不详）一起学习，三人都毕业于伦敦皇家艺术学院。"),
          ("collections", "L258", "陶瓷工作室制作有瓷砖、建筑陶器、纪念性雕塑、花瓶和餐具。深绿色是一种受欢迎的颜色。"),
          ("result", "L258", "一直活跃至1942年，由于员工流失以及难以获取进口黏土、釉料等方面的问题，工作室被出售。")],
         section=PS),

    card("C10084", "dipti-bhagat", "person", "迪波提·巴贾特", "Dipti Bhagat", "L258",
         "指出陶瓷工作室须与南非富人首选外国奢侈品竞争。",
         "A commentator noting the studio's struggle against foreign luxury imports.",
         [("contribution_scope", "L258", "正如迪波提·巴贾特（Dipti Bhagat）指出的，陶瓷工作室的开办不是件容易的事，因为陶艺家必须与大部分南非富人首选的外国奢侈品竞争。")],
         section=PS),

    card("C10085", "johannesburg-modernity", "concept", "约翰内斯堡现代化", "Johannesburg modernity", "L264",
         "1886建城因金矿迅速发展，1939矿区工厂密集追欧美，缺传统反促现代性。",
         "Founded 1886, Johannesburg rapidly industrialized around gold mines.",
         [("thesis", "L264", "约翰内斯堡在1886年才得以建立，但发展迅速，部分原因是金山附近金矿的发现。"),
          ("context", "L264", "到1939年，约翰内斯堡周边地区的矿山和工厂的密集度已经赶上了欧洲和美国的工业区。这个城市缺乏传统也许是其追求现代性的动力。"),
          ("result", "L264", "美国的摩天大楼和欧洲的装饰艺术鼓舞着建筑师们，20世纪30年代初，一连串的新建筑拔地而起，使约翰内斯堡成为非洲最具现代化特征的城市。")],
         section=PS),

    card("C10086", "empire-exhibition-1936", "event", "1936年帝国展览", "Empire Exhibition 1936", "L264",
         "颂约翰内斯堡现代化纪念50年，精选装饰艺术馆推向世界观众。",
         "An exhibition celebrating Johannesburg's modernization and 50 years.",
         [("date", "L264", "在1936年的帝国展览中，歌颂了约翰内斯堡的现代化，以此纪念它的第一个50年。"),
          ("result", "L264", "为了能够认识南非在艺术、工业和文化方面的进步，展览精选了一系列装饰艺术展览馆，以此将约翰内斯堡推向世界观众。")],
         section=PS),

    card("C10087", "tower-of-light", "building", "灯塔", "Tower of Light", "L266",
         "展览标志建筑，照明柱数英里可见，展馆大空白面结合塔与鳍片形状。",
         "The exhibition's landmark illuminated tower visible for miles.",
         [("building_type", "L266", "展览的标志建筑是灯塔（the Tower of Light），一个引人注目的照明柱，方圆几英里都可以看到。"),
          ("visual_features", "L266", "大量的装饰风格展馆都有大的空白表面，并结合了诸如塔和鳍片等多种形状。"),
          ("visual_features", "L266", "用来标识英联邦本土和殖民地的三维网格无衬线字体，使人联想到意大利未来派艺术家福尔图纳托·德佩罗（Fortunato Depero）的字体结构风格。")],
         section=PS),

    card("C10088", "jennifer-robinson-exhibition", "person", "詹尼弗·罗宾逊", "Jennifer Robinson", "L268",
         "指展品坚持新旧对比：牛车汽车、手工工业、棚户区摩天楼，钢铁馆置铁匠对比。",
         "Robinson noted the fair's old-versus-new contrasts.",
         [("contribution_scope", "L268", "詹尼弗·罗宾逊（Jennifer Robinson）指出，展品本身倾向于坚持传统的新旧对比，例如牛车和汽车的对比、传统手工和现代工业的对比、约翰内斯堡原始的棚户区和摩天大楼的对比。"),
          ("context", "L268", "在钢铁企业（ISCOR）的展馆中，安排了一群来自德兰士瓦的当地铁匠，用来与政府工业现代化进程比较。")],
         section=PS),

    card("C10089", "exhibition-racial-privilege", "concept", "展览的种族特权", "Racial privilege in the exhibition", "L270",
         "历史叙述赋白人特权，非洲人边缘化，黑人被剥合法公民权。",
         "Historical displays privileged whites and marginalized Africans.",
         [("thesis", "L270", "詹尼弗·罗宾逊也指出，在某些地区展馆和声势浩大的非洲盛会等展览中所呈现的历史性描述里，赋予了白人一些特权，包括南非白人和英国人，而将非洲人作为国家发展的边缘化代表。"),
          ("context", "L270", "这些描述构成了南非具有异国情调的过去，尽管如此，对于那些渴望有一次真实的非洲体验的游客们来说，南非依然能勾起他们的兴趣。"),
          ("critique", "L270", "从这一层面上来说，帝国展览与欧洲殖民展览的情况不相上下，不同的是，南非的黑人不是住在远离繁华区的殖民地的臣民，而是被所在地少数白人剥夺了作为合法公民权利的南非本土大多数居民。")],
         section=PS),

    card("C10090", "southern-rhodesia-economy", "concept", "南罗得西亚经济", "Southern Rhodesian economy", "L278",
         "英南非公司促食品水泥面粉，一战进口替代产鞋服皂烟食，战后人欧移民推工业。",
         "The BSAC promoted industry; wartime import substitution expanded factories.",
         [("context", "L278", "英国南非公司在促进食品加工、水泥制造、面粉加工等企业的发展中发挥了重要的作用，尽管它的大部分投资是针对采矿、农业和木材工业。"),
          ("result", "L278", "第一次世界大战期间，南罗得西亚在进口替代产品上取得了很大的进展，出现了生产鞋类、服装、肥皂、香烟和食品的工厂。"),
          ("context", "L278", "为了满足军事需求，工厂开始制造烟雾弹、飞机部件和一系列照明工程产品。战后大规模的欧洲移民进一步推动了工业化发展，特别是在住房建设方面。")],
         section=PS),

    card("C10091", "southern-rhodesia-nationalization", "event", "南罗得西亚工业化与国有化", "Southern Rhodesia industrialization", "L280",
         "1938约300家企业多为小型，1940设工业发展咨询委员会，1942国有企业主导。",
         "By 1942 state enterprises became the main vehicle of industrialization.",
         [("context", "L280", "1938年进行普查的制造业企业大约有300家，但大多数规模较小。"),
          ("date", "L280", "1940年之前，政府对工业保持中立，为了推动工业发展，允许开办私营企业。然而，战时的物资短缺促使首相采取了更强有力的措施，并于1940年成立了工业发展咨询委员会。"),
          ("result", "L280", "到1942年，政府开始把推动国有企业发展作为工业化的主要手段，从而实现了各个行业的国有化，同时政府决定生产半成品，并以低价出售给私人公司进行再加工，以便它们能够在与进口商品的竞争中胜出。")],
         section=PS),

    card("C10092", "african-graphic-design-forms", "concept", "涉非欧洲平面设计三形式", "Three forms of European graphic design on Africa", "L282",
         "印刷出版受限，涉非欧洲设计三类：面向非洲包装广告、旅游海报、用非洲图像的欧包装。",
         "European graphic design about Africa took three distinct forms.",
         [("thesis", "L282", "20世纪初，非洲文化仍然主要是口头的，尽管在世界大战期间有所扩大，但是印刷和出版仍然受限。非洲人开始进行对口头语言的抄写，包括音节文字创作，而非洲设计集中在少数报纸和一些临时的杂志里。"),
          ("constitutive_terms", "L282", "相比之下，涉及非洲的欧洲平面设计采取3种形式。第一种是面向非洲人的包装和一些报纸广告等；第二种是面向欧洲人的设计，尤其是旅游海报、旅行手册和其他与非洲旅游业相关的文学；第三种是面向欧洲人的包装和广告，使用了非洲的图像。")],
         section=PS),

    card("C10093", "african-image-representation", "concept", "非洲人形象表达", "Representation of Africans", "L284",
         "面向非洲的棉包标签多正面，旅游广告先外人或原始后同情，欧洲广告多贬低种族主义。",
         "Ads for Africans were positive; European ads were often racist.",
         [("thesis", "L284", "这3种形式表现出不同程度的或积极或消极的形象。"),
          ("context", "L284", "尽管非洲人被认为比白人地位低下，但是面向非洲人的设计中，如棉包的标签一般都是正面描写。"),
          ("context", "L284", "在旅游广告中，非洲人最初被描述为外来者，有时也被描述为原始人群，而后期的北非广告海报中更多地描绘了富有同情心的形象。"),
          ("result", "L284", "最终，在欧洲广告中的非洲人形象往往带有贬低色彩和彻底的种族主义。")],
         section=PS),
]
