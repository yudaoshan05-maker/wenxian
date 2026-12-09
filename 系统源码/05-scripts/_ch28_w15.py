# -*- coding: utf-8 -*-
"""第 28 章 · 第 15 批：冷点冰箱、年度改型、万国收割机与罗维的零售业务（L303—L321）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·工业设计实践"

ITEMS = [
    card("C8210", "coldspot-refrigerator", "work", "冷点冰箱", "Coldspot refrigerator", "L303",
         "罗维 1932 年受西尔斯委托、1935 年上市的冰箱再设计：外形略圆、前面饰垂直棱条、门侧有镀铬线条，内部存储盒有序并同样饰以镀铬线条；其后连续三年每年改型。",
         "The Coldspot, redesigned by Loewy and restyled yearly.",
         [("title_original", "L303", "西尔斯·罗巴克推出了罗维设计的新款冷点冰箱"),
          ("visual_features", "L303", "形状略圆，但前面装饰着垂直棱条，门旁边有镀铬的线条"),
          ("medium", "L303", "冰箱内部，存储盒安放有序，也装饰着镀铬的线条")],
         section=US, sub=""),

    card("C8211", "clare-hodgman", "person", "克莱尔·霍奇曼", "Clare Hodgman", "L303",
         "美国产品设计师（1911—1992），冷点冰箱项目的主设计师，出身通用汽车公司亨利·厄尔的造型部，把汽车造型经验移用于消费产品。",
         "Clare Hodgman, who brought GM styling to the Coldspot.",
         [("birth_death", "L303", "克莱尔·霍奇曼（Clare Hodgman, 1911—1992）"),
          ("occupation", "L303", "这个项目的主设计师其实是曾在通用汽车公司为亨利·厄尔工作过的克莱尔·霍奇曼"),
          ("contribution_scope", "L303", "他将在通用汽车公司的造型部学到的东西用在消费产品设计上")],
         section=US, sub=""),

    card("C8212", "annual-model-change", "term", "年度改型", "annual model change", "L303",
         "斯隆在通用汽车首创的每年更换款式的策略，西尔斯受冷点冰箱成功鼓舞而仿效；米克尔认为它把工业设计的效果从彻底改造旧产品，降为对成功产品作适度年度调整。",
         "The annual model change, imported from the car industry.",
         [("term_original", "L303", "即通用汽车公司总裁阿尔弗雷德·斯隆首先提出的每年更换汽车款式的策略"),
          ("definition", "L303", "学习汽车产业的“有计划废止”制度"),
          ("scope_note", "L303", "在接下来的3年中，罗维每年都修改冷点冰箱")],
         section=US, sub=""),

    card("C8213", "alfred-sloan", "person", "阿尔弗雷德·斯隆", "Alfred Sloan", "L303",
         "通用汽车公司总裁，首先提出每年更换汽车款式的策略，这一制度经西尔斯等企业引入家电业。",
         "Alfred Sloan, inventor of the yearly model change.",
         [("occupation", "L303", "通用汽车公司总裁阿尔弗雷德·斯隆"),
          ("contribution_scope", "L303", "首先提出的每年更换汽车款式的策略")],
         section=US, sub=""),

    card("C8214", "international-harvester", "institution", "万国收割机公司", "International Harvester", "L305",
         "美国农业机械制造商，1937 年成为罗维客户；罗维为其重设奶油分离器与法尔默拖拉机，并更新标识、零件包装与服务中心，与约翰迪尔竞争。",
         "International Harvester, Loewy's farm-machinery client.",
         [("official_name", "L305", "知名农业机械制造商万国收割机公司"),
          ("collections", "L305", "罗维重新设计的万国收割机公司的奶油分离器")],
         section=US, sub=""),

    card("C8215", "cream-separator", "work", "奶油分离器", "cream separator", "L305",
         "罗维为万国收割机公司再设计的分离器，原设计暴露部件众多、既危险又不卫生，改以机架上的外壳整体包覆。",
         "Loewy's cream separator, cased for safety and hygiene.",
         [("title_original", "L305", "重新设计的万国收割机公司的奶油分离器"),
          ("visual_features", "L305", "他在机架上设计了一个漂亮的外壳"),
          ("what_it_encodes", "L305", "最初包含很多暴露部件，既危险又不卫生")],
         section=US, sub="machine"),

    card("C8216", "farmall-tractor", "work", "法尔默拖拉机", "Farmall tractor", "L305",
         "罗维为万国收割机公司再设计的拖拉机，把油箱、发动机与散热器包入流线型外壳，与德雷夫斯为约翰迪尔所作设计竞争。",
         "The streamlined Farmall, Loewy's answer to John Deere.",
         [("title_original", "L305", "罗维重新设计了万国收割机公司的法尔默拖拉机"),
          ("visual_features", "L305", "将油箱、发动机和散热器包裹在一个流线型的外壳中")],
         section=US, sub="machine"),

    card("C8217", "john-deere", "institution", "约翰迪尔公司", "John Deere", "L305",
         "美国农业机械制造商，与万国收割机公司互为对手，由德雷夫斯提供设计服务；两家公司及整个市场都以功能与价格优先于美学。",
         "John Deere, Dreyfuss's client in farm machinery.",
         [("official_name", "L305", "它的竞争对手约翰迪尔公司"),
          ("institution_type", "L305", "都不以设计大胆而闻名")],
         section=US, sub=""),

    card("C8218", "william-snaith", "person", "威廉姆·T.斯内斯", "William T. Snaith", "L307",
         "建筑师、舞台与室内设计师（1907—1978），主持罗维事务所 1936 年新设的商店规划与设计部门，其早期成果包括长岛的洛德&泰勒郊区百货商场。",
         "William Snaith, head of Loewy's store-planning department.",
         [("birth_death", "L307", "威廉姆·T.斯内斯（William T. Snaith, 1907—1978）"),
          ("occupation", "L307", "这个部门由建筑师、舞台和室内设计师")],
         section=US, sub=""),

    card("C8219", "gordon-bunshaft", "person", "戈登·邦斯恰夫特", "Gordon Bunshaft", "L307",
         "绘图员出身的建筑师（1909—1990），早年在罗维事务所的商店规划部门工作，后成为知名建筑师。",
         "Gordon Bunshaft, who began as a draughtsman at Loewy's.",
         [("birth_death", "L307", "戈登·邦斯恰夫特（Gordon Bunschaft, 1909—1990）"),
          ("contribution_scope", "L307", "他们后来成为了知名的建筑师")],
         section=US, sub=""),

    card("C8220", "minoru-yamasaki", "person", "山崎实", "Minoru Yamasaki", "L307",
         "日裔美国建筑师（1912—1986），早年在罗维事务所商店规划部门任绘图员，后成为知名建筑师。",
         "Minoru Yamasaki, another Loewy draughtsman turned architect.",
         [("birth_death", "L307", "山崎实（Minoru Yamasaki, 1912—1986）")],
         section=US, sub=""),

    card("C8221", "lord-and-taylor-long-island", "building", "洛德&泰勒长岛郊区分店", "Lord & Taylor Long Island branch", "L307",
         "罗维事务所商店规划部门的早期成果，位于长岛的郊区百货商场，被认为是美国的第一家。",
         "The first suburban department store in the United States.",
         [("building_type", "L307", "郊区百货商场"),
          ("location", "L307", "位于长岛"),
          ("commissioner", "L307", "为洛德&泰勒百货公司（Lord & Taylor）设计的")],
         section=US, sub=""),

    card("C8222", "loewy-store-planning", "institution", "罗维事务所商店规划部", "Loewy's store planning department", "L307",
         "罗维 1936 年在事务所内设立的新部门，负责商店规划与设计，由斯内斯主持，雇有邦斯恰夫特、山崎实等绘图员；客户包括大西洋两岸多家百货公司。",
         "Loewy's department for store planning, founded 1936.",
         [("official_name", "L307", "他在事务所中成立了一个新部门负责商店规划和设计"),
          ("active_period", "L307", "最初将零售空间设计作为另一块业务是在1936年")],
         section=US, sub=""),

    card("C8223", "william-lescaze", "person", "威廉·莱斯凯泽", "William Lescaze", "L319",
         "瑞士移民建筑师（1896—1969），1920 年赴美，是少数能像顾问设计师那样承接多领域委托的建筑师：主要设计学校与住宅，也曾设计办公大楼及其室内家具、钟表、书桌。",
         "William Lescaze, architect who worked like a consultant designer.",
         [("birth_death", "L319", "威廉·莱斯凯泽（William Lescaze, 1896—1969）"),
          ("contribution_scope", "L319", "是少数像顾问设计师那样，承建多领域委托项目的建筑师")],
         section=US, sub=""),

    card("C8224", "cbs", "institution", "哥伦比亚广播公司", "CBS", "L319",
         "美国广播网络，总裁佩利希望以现代「外表」树立新广播网形象；1934 年起与莱斯凯泽长期合作，将纽约剧院改造为播音大厅，项目含麦克风外壳与整套视觉识别体系。",
         "CBS, which hired an architect to give it a modern face.",
         [("official_name", "L319", "哥伦比亚广播公司（CBS）"),
          ("collections", "L319", "这个项目还涉及麦克风外壳设计以及一套完整的视觉识别体系")],
         section=US, sub=""),

    card("C8225", "william-paley", "person", "威廉·佩利", "William Paley", "L319",
         "哥伦比亚广播公司总裁，为使初露头角的广播网络具有现代「外表」而与莱斯凯泽合作，先改造播音大厅，再委托新办公大楼（未建成）与好莱坞播音大厅。",
         "William Paley, who wanted CBS to look modern.",
         [("occupation", "L319", "哥伦比亚广播公司（CBS）的总裁威廉·佩利（William Paley）"),
          ("contribution_scope", "L319", "他希望他的初露头角的广播网络具有现代的“外表”")],
         section=US, sub=""),
]
