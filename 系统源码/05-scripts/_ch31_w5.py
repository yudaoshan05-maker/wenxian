# -*- coding: utf-8 -*-
"""ch31 第 5 批：沿海省份工艺项目与斯堪的纳维亚匠人（L91—L105）。"""
import _chapter_util as U
U.CHAPTER = "ch31"
U.CHAPTER_ZH = "英联邦国家：加拿大、澳大利亚和新西兰"
U.VERSION = "1.4.0"
from _chapter_util import card

NA = "英联邦·加拿大工艺品运动"

ITEMS = [
    card("C9222", "provincial-craft-development", "concept", "各省手工业就业政策", "Provincial craft employment policies", "L91",
         "各省意识到手工业是创造就业财富的手段，尤其工业不发达的长春省份如新不伦瑞克、新斯科舍等。",
         "Provinces saw crafts as a means of employment.",
         [("thesis", "L91", "除了加拿大手工艺品行会积极的活动推广外，许多加拿大的省份也已经意识到手工业是创造就业和财富的一种手段"),
          ("context", "L91", "这一现象主要发生在工业发展不发达或发展缓慢的省份，尤其是沿海省份——新不伦瑞克省（New Brunswick）、新斯科舍省（Nova Scotia）、爱德华王子岛（Prince Edward Island）、纽芬兰（Newfoundland）和拉布拉多（Labrador）")],
         section=NA),

    card("C9223", "grenfell-mission", "institution", "格伦费尔使命组织", "Grenfell Mission", "L91",
         "1907 年格伦费尔医生创立，发展纽芬兰拉布拉多家庭手工业产毛皮大衣靴子地毯，30 年代初建大型工业中心。",
         "The Grenfell Mission developed home industries in Newfoundland.",
         [("official_name", "L91", "格伦费尔使命组织（Grenfell Mission）"),
          ("active_period", "L91", "由威廉·格伦费尔医生（Dr. William Grenfell）于1907年创立，此人是一名致力于改善纽芬兰和拉布拉多人民生活的内科医生"),
          ("publishing_roles", "L91", "他建立了工业部门来发展家庭手工业，包括生产毛皮大衣、靴子和地毯"),
          ("context", "L91", "20世纪30年代初，该组织建造了一个大型的工业中心，来培训当地人专业的工艺技术"),
          ("context", "L91", "这项活动有助于补偿当地人季节性的工作，如捕鱼、狩猎和伐木")],
         section=NA),

    card("C9224", "nonia", "institution", "纽芬兰出境护理和工业协会", "Newfoundland Outport Nursing and Industrial Association (NONIA)", "L91",
         "纽芬兰州长夫人支持，使渔业社区妇女在家针织编织并在圣约翰零售店销售成果。",
         "NONIA helped fishing-community women sell home textiles.",
         [("official_name", "L91", "纽芬兰出境护理和工业协会（the Newfoundland Outport Nursing and Industrial Association，简称NONIA）"),
          ("publishing_roles", "L91", "在其项目中有一个计划，是使渔业社区的妇女能够在家中针织和编织，随后在圣约翰（St. John）的零售店销售她们的劳作成果"),
          ("context", "L91", "久而久之，妇女们制作了各式各样的手工缝制的服饰，其中有许多都是在渔民自制的织机上编织而成的")],
         section=NA),

    card("C9225", "nova-scotia-craft-program-1943", "event", "新斯科舍省手工艺项目", "Nova Scotia craft program (1943)", "L93",
         "1943 年省贸易工业部开展，政府教员教织造纺纱皮革木雕首饰，办手工艺中心连接工匠与客户。",
         "Nova Scotia launched a government craft program in 1943.",
         [("date", "L93", "1943年，新斯科舍省贸易和工业部（the Nova Scotia Department of Trade and Industry）开展了一个手工艺项目"),
          ("constitutive_terms", "L93", "提供政府教员教授织造、纺纱、皮革工具制造、木雕和首饰制作"),
          ("context", "L93", "政府还创办了一个手工艺品中心，尽管政府并非最终产品的买主，但他们期待通过该中心尝试通过将工匠与潜在的客户联系起来"),
          ("publishing_roles", "L93", "手工艺推广的形式之一，是《手工艺品》（Handicrafts）的出版，在这份小报中从地方到国际各个层面的手工艺品都得到了介绍")],
         section=NA),

    card("C9226", "humphrey-glass-company", "institution", "汉弗莱玻璃公司", "the Humphrey Glass Company", "L95",
         "19 世纪玻璃厂中最成功者，产威士忌瓶药瓶灯具，1908 年日产 25000 片，引进欧美玻璃鼓风机产压制玻璃盘。",
         "The Humphrey Glass Company was a leading pressed-glass maker.",
         [("official_name", "L95", "汉弗莱玻璃公司（the Humphrey Glass Company）"),
          ("contribution_scope", "L95", "在成立于19世纪的众多玻璃工厂中，最成功的是主要生产威士忌酒瓶、药瓶、灯具、玻璃滚筒针和水果罐的汉弗莱玻璃公司"),
          ("result", "L95", "1908年，该公司每天生产25000片玻璃"),
          ("context", "L95", "随着公司的扩大，它引进了来自欧美的玻璃鼓风机，开始生产更多的艺术品，如压制玻璃盘"),
          ("active_period", "L95", "1920年，由于天然气价格的上涨，该厂才停止运营"),
          ("context", "L95", "大萧条时期，手工艺品成为新斯科舍省数千家庭的谋生手段"),
          ("context", "L95", "其中一个在19世纪末行业基础上发展起来的品类是压制玻璃器皿——包括玻璃水杯、玻璃容器和家用玻璃餐具在内——的设计和生产")],
         section=NA),

    card("C9227", "new-brunswick-youth-training", "event", "新不伦瑞克青年培训项目", "New Brunswick youth training program", "L97",
         "1937 年教育部设，教木工纺织刺绣地毯，两年内超 2000 名女孩参与，男孩用桦木枫木培训家具制造。",
         "New Brunswick trained youth in disappearing crafts.",
         [("date", "L97", "在新不伦瑞克省，教育部于1937年设立了一个青年培训项目，为年轻人提供逐渐失传的手工艺课程"),
          ("constitutive_terms", "L97", "课程包括在各个社区教授木工、纺织、刺绣和地毯制作"),
          ("result", "L97", "在短短两年内，超过2000名女孩参与了该课程，同时许多男孩利用当地的桦木和枫木进行家具制造的培训")],
         section=NA),

    card("C9228", "rudy-renzius", "person", "鲁迪·瑞恩祖斯", "Håkon Rudolph 'Rudy' Renzius", "L101",
         "瑞典金属匠，1930 年抵多伦多创办工作室陈列室，设计镜烛台茶具等家居用品，1936 年起在皮克林学院教手工艺。",
         "Rudy Renzius was a Swedish-born Canadian silversmith.",
         [("birth_death", "L101", "哈康·鲁道夫“鲁迪”瑞恩祖斯（Håkon Rudolph “Rudy” Renzius, 1899—1968）"),
          ("nationality", "L101", "许多加拿大手艺人都是来自斯堪的纳维亚半岛的移民，那里有着悠久的工艺生产传统"),
          ("education", "L101", "他曾在马尔默（Malmö）向其父学习技艺，并于1930年来到多伦多"),
          ("contribution_scope", "L101", "瑞恩祖斯创办了一家工作室和产品陈列室，主要用白银而非白银进行加工"),
          ("representative_works", "L101", "他设计了各种各样的家居用品——镜子、烛台、咖啡杯、茶具、鸡尾酒调酒器、酒杯、托盘、花瓶和珠宝"),
          ("visual_features", "L101", "尽管瑞恩祖斯培训的几位金属匠都受到现代设计形式的影响，但他自己的设计仍保留着一些传统元素，如华丽的手柄和曲线造型"),
          ("contribution_scope", "L101", "1936年，瑞恩祖斯开始在纽马基特镇（the town of Newmarket）附近的皮克林学院（Pickering College）教授手工艺")],
         section=NA),

    card("C9229", "dykelands-pottery", "institution", "戴克兰德陶器", "Dykelands Pottery", "L103",
         "1934 年丹麦移民德希曼夫妇创办，用新省新不伦瑞克混黏土制形状釉面，产品简约，为加拿大陶艺工作室先驱。",
         "Dykelands Pottery was a Danish-Canadian studio.",
         [("official_name", "L103", "戴克兰德陶器（Dykelands Pottery）"),
          ("active_period", "L103", "一对丹麦移民夫妇——凯尔德(Kjeld, 1900—1963)和埃里卡·德希曼(Erica Deichmann，生卒不详）于1934年一同创办了戴克兰德陶器"),
          ("context", "L103", "两人都在丹麦受过训练，他们的设计汲取了斯堪的纳维亚的人情味"),
          ("material", "L103", "他们使用来自新斯科舍省和新不伦瑞克省的混黏土来尝试制作新颖的形状、微妙的釉面、独特的纹理和悦人的表面涂装"),
          ("visual_features", "L103", "产品形态简单，反映出简约装饰的现代趋势"),
          ("contribution_scope", "L103", "德希曼夫妇是加拿大陶艺工作室陶工的先驱"),
          ("context", "L103", "尽管最开始时，他们只在新不伦瑞克售卖工作室的产品，直到1940年，其陶瓷销售业务才逐渐发展到省外")],
         section=NA),

    card("C9230", "karen-bulow", "person", "卡伦·布洛", "Karen Bulow", "L105",
         "1929 年定居蒙特利尔的丹麦移民，创加拿大家庭纺织工作室，擅活力色彩，参考斯堪的纳维亚工艺哲学。",
         "Karen Bulow founded Canada Homespuns.",
         [("birth_death", "L105", "卡伦·布洛（Karen Bulow, 1899—1982）于1929年定居蒙特利尔"),
          ("contribution_scope", "L105", "她是加拿大家庭纺织工作室（Canada Homespuns）的创始人"),
          ("contribution_scope", "L105", "布洛不仅与一些前沿的室内装潢师，例如蒙特利尔的马塞尔·帕利苏（Marcel Parizeau）展开了合作，还管理了一家纺织学校，许多加拿大顶尖的纺织工都曾在那里接受过培训"),
          ("visual_features", "L105", "布洛以善于运用充满活力的色彩而闻名，而这也是其设计特点所在"),
          ("context", "L105", "许多人将该工作室视为加拿大最专业的纺织工坊，它雇佣的纺织工多达70名，其中还包括一些在家工作的工人"),
          ("critique", "L105", "虽然布洛在蒙特利尔工作，但她并不认可同省的魁北克政府或让·马利·高夫雷的手工艺品民族主义观点"),
          ("contribution_scope", "L105", "她参考的是斯堪的纳维亚的工艺哲学，而非法国装饰师或魁北克农民的作品"),
          ("context", "L105", "她将手工艺看作一种逐渐习得的文化实践而非业余爱好者的活动")],
         section=NA),
]
