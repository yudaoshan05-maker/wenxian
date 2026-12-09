# -*- coding: utf-8 -*-
"""第 26 章 · 第 2 批：瑞典的工业产品与功能主义争论（L60—L90）。"""
import _chapter_util as U

U.CHAPTER = "ch26"
U.CHAPTER_ZH = "斯堪的纳维亚"
U.VERSION = "1.4.0"
from _chapter_util import card

SE = "瑞典"

ITEMS = [
    card("C7476", "v-type-vacuum-cleaner", "work", "伊莱克斯 V 型真空吸尘器", "Electrolux Model V", "L63",
         "伊莱克斯 1921 年推出的卧式真空吸尘器，以滑动圆筒接延长软管，成为此后同类产品的原型。",
         "The Electrolux Model V (1921), the prototype of later cylinder vacuum cleaners.",
         [("creator", "L63", "阿克塞尔·温纳·格伦（Axel Wenner Gren, 1881—1961）发明了第一个真空吸尘器"),
          ("visual_features", "L63", "采用了滑动圆筒并且带有一个清洁器连接一个延长软管上"),
          ("what_it_encodes", "L63", "多年来，这种模式一直是其他真空吸尘器的原型")],
         section=SE, sub=""),

    card("C7477", "husqvarna", "institution", "富世华公司", "Husqvarna", "L72",
         "瑞典最古老的工业公司之一（1689 年创立），由枪管、铸造转为家用器具，1896 年造自行车、1903 年起造摩托车，两次大战之间主导瑞典摩托车制造。",
         "Husqvarna, founded 1689, the dominant Swedish motorcycle maker between the wars.",
         [("official_name", "L72", "富世华公司"),
          ("active_period", "L72", "该公司成立于1689年，是瑞典最古老的工业公司之一"),
          ("description", "L72", "在1896年，该公司生产了第一辆自行车，从1903开始生产摩托车")],
         section=SE, sub=""),

    card("C7478", "folke-mannerstedt", "person", "福克·曼纳斯特", "Folke Mannerstedt", "L72",
         "工程师兼设计师（1901—1987），1929 年加入富世华，以轻质合金改进发动机与车身，使公司在欧洲市场取得优势。",
         "Folke Mannerstedt, engineer-designer at Husqvarna who introduced light alloys.",
         [("occupation", "L72", "工程师兼设计师福克·曼纳斯特（Folke Mannerstedt, 1901—1987）"),
          ("contribution_scope", "L76", "他善于在发动机以及车身设计上利用轻质合金"),
          ("influence", "L76", "曼纳斯特帮助公司逐渐发展壮大，成为市场的佼佼者")],
         section=SE, sub=""),

    card("C7479", "funkis", "term", "功能主义", "funkis", "L78",
         "瑞典对功能主义的本土称呼，1920 年代末与「传统主义」激烈争论后占据主导，主张设计服务于每个人的进步性社会环境。",
         "Funkis, the Swedish term for functionalism, which prevailed over 'tradis' after the late 1920s.",
         [("term_original", "L78", "功能主义（funkis）"),
          ("context", "L78", "与传统主义（tradis）之间的争论加剧"),
          ("definition", "L88", "功能主义哲学体现了其构建进步性社会环境的愿望，以满足每个人的需求")],
         section=SE, sub=""),

    card("C7481", "stockholm-exhibition-1930", "event", "1930 年斯德哥尔摩博览会", "Stockholm Exhibition 1930", "L78",
         "波尔森组织、阿斯普朗德设计主体结构的博览会，全面展示功能主义家居与建筑，把瑞典设计推向低成本大批量生产。",
         "The 1930 Stockholm Exhibition, the breakthrough of Swedish functionalism.",
         [("date", "L78", "在1930年，波尔森带领组织了斯德哥尔摩展览"),
          ("associated_works", "L80", "展出的是全系列的家居用品，如家具、纺织品、杯具、陶瓷和金属制品"),
          ("result", "L80", "展览为计划着“共享美丽事物”的社会注入了新的活力，并导致家具用品设计朝着低成本和大规模生产方向深入发展，诞生了大量功能性风格的商品")],
         section=SE, sub=""),

    card("C7482", "praktika-tableware", "work", "布拉格提卡陶器", "Praktika tableware", "L80",
         "科格 1933 年为古斯塔夫斯贝里设计的陶器系列，每件施一枚素绿圆环以摆脱民族样式，可嵌套收纳。",
         "Käge's Praktika tableware (1933) for Gustavsberg, deliberately stripped of national reference.",
         [("visual_features", "L82", "这种布拉格提卡陶器餐具的每个碗碟上都有一个简易绿色圆环，从而避免参照任何一个民族的传统"),
          ("what_it_encodes", "L82", "这些盘子还被设计成可以彼此间嵌套以便于经济存储"),
          ("description", "L82", "尽管饱受好评，布拉格提卡陶器餐具并没有像马森设计于 1934 年的 Eva 椅那样吸引瑞典的大众市场")],
         section=SE, sub=""),

    card("C7483", "bruno-mathsson", "person", "布鲁诺·马森", "Bruno Mathsson", "L82",
         "瑞典家具设计师（1907—1988），以弯曲层压木与网状织物制成的 Eva 椅突破当时的生产技术与传统，凸出北欧对自然材料的偏好。",
         "Bruno Mathsson, designer of the Eva chair in bent laminated wood and webbing.",
         [("occupation", "L82", "木匠布鲁诺·马森（Bruno Mathsson, 1907—1988）"),
          ("contribution_scope", "L82", "马森通过研究发现，这种弯木的曲线形式和网状织物带来的弹性可以为人们提供最舒适的坐姿"),
          ("representative_works", "L82", "由于找不到现有的制造商来生产这种椅子，马森只能在他自己的工作车间进行加工")],
         section=SE, sub=""),

    card("C7484", "eva-chair", "work", "Eva 椅", "Eva chair", "L82",
         "马森 1934 年的椅子，弯曲压层木框架配网状织物，因无厂商可造而只能自设工坊生产，成为瑞典现代家具的样板。",
         "Mathsson's Eva chair (1934), bent laminated wood with webbing.",
         [("creator", "L82", "木匠布鲁诺·马森（Bruno Mathsson, 1907—1988）创作的 Eva 椅"),
          ("medium", "L82", "其中 Eva 椅由弯曲的压层木和网状的织物制作而成"),
          ("what_it_encodes", "L82", "马森对木材与织物的选择是北欧偏爱自然材料风格的典范，这样的选材体现了瑞典现代特征")],
         section=SE, sub=""),

    card("C7485", "acceptera-manifesto", "publication", "《接受》宣言", "acceptera", "L86",
         "1931 年由五位建筑师与波尔森联署的功能主义宣言，主张接受功能主义、标准化与大批量生产作为新文化价值体系。",
         "Acceptera (1931), the functionalist manifesto signed by five architects and Paulsson.",
         [("title_original", "L86", "宣言的辩论议题为“接受”"),
          ("author", "L86", "五位建筑师——乌诺·阿伦、冈纳·阿斯普朗德、沃尔特·甘（Wolter Gahn, 1890—1985）、斯文·马克利乌斯（Sven Markelius, 1889—1972）和斯基尔·森达尔联合瑞典设计大师雷格尔·波尔森发行了一本宣言书来支持功能主义"),
          ("contents", "L86", "以此来呼吁大众意识到功能主义、标准化、大批量生产是新文化价值体系的重要组成部分")],
         section=SE, sub=""),

    card("C7486", "sven-markelius", "person", "斯文·马克利乌斯", "Sven Markelius", "L86",
         "瑞典建筑师兼策划人（1889—1972），服务舱住宅区的设计者，以住宅设计回应职业女性兼顾育儿与家务的压力。",
         "Sven Markelius, architect of the collective house for working women.",
         [("occupation", "L86", "斯文·马克利乌斯（Sven Markelius, 1889—1972）"),
          ("contribution_scope", "L88", "建筑师兼策划人斯文·马克利乌斯与社会学家阿尔瓦·麦达尔（Alva Myrdal, 1902—1986）合作设计的服务舱住宅区"),
          ("representative_works", "L88", "并通过为其日托功能提供基础设施来实现家庭性功能")],
         section=SE, sub=""),

    card("C7487", "alva-myrdal", "person", "阿尔瓦·麦达尔", "Alva Myrdal", "L88",
         "瑞典社会学家（1902—1986），与马克利乌斯合作设计服务舱住宅区，把家庭照护功能纳入住宅规划。",
         "Alva Myrdal, Swedish sociologist and co-planner of the collective house.",
         [("occupation", "L88", "社会学家阿尔瓦·麦达尔（Alva Myrdal, 1902—1986）"),
          ("contribution_scope", "L88", "合作设计的服务舱住宅区")],
         section=SE, sub=""),

    card("C7488", "collective-house", "building", "服务舱住宅区", "Collective house", "L88",
         "马克利乌斯与麦达尔设计的住宅类型，为已生育的职业女性提供日托等基础设施，把家庭职能部分社会化。",
         "The collective house, a housing type providing daycare infrastructure for working mothers.",
         [("building_type", "L88", "服务舱住宅区"),
          ("plan", "L88", "马克利乌斯设计这种住宅区的目的是缓解已经生育的职业女性面对照顾小孩、洗衣做饭的压力"),
          ("commissioner", "L88", "与一些20世纪30年代莫西·金斯伯格（Moisei Ginzburg）在俄国开展的构建主义实验相似")],
         section=SE, sub=""),

    card("C7489", "hjalmar-olson", "person", "亚尔莫·奥尔森", "Hjalmar Olson", "L90",
         "古斯塔夫斯贝里陶瓷厂主持人（1902—1990），在古斯塔夫斯贝里并入瑞典合作联盟后被视为设计管理先驱，带强烈社会责任感。",
         "Hjalmar Olson, head of Gustavsberg and a pioneer of design management.",
         [("occupation", "L90", "亚尔莫·奥尔森（Hjalmar Olson, 1902—1990）"),
          ("contribution_scope", "L90", "该公司作为设计管理领域的先驱带着强烈的社会责任感")],
         section=SE, sub=""),

    card("C7490", "kf-swedish-cooperative", "institution", "瑞典合作联盟", "Kooperativa Förbundet", "L90",
         "瑞典消费合作组织（瑞典合作批发协会），1937 年收购古斯塔夫斯贝里瓷器厂，使该厂转向关注社会需求。",
         "Kooperativa Förbundet, the Swedish cooperative that acquired Gustavsberg in 1937.",
         [("official_name", "L90", "瑞典合作联盟(瑞典合作批发协会)"),
          ("description", "L90", "古斯塔夫斯贝里瓷器工厂开始显著关注社会需求")],
         section=SE, sub=""),
]
