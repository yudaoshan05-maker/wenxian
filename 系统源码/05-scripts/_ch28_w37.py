# -*- coding: utf-8 -*-
"""第 28 章 · 第 37 批：世界博览会·1933—1934 世纪进程展（L653—L680）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

FAIR = "美国·世界博览会"

ITEMS = [
    card("C8530", "century-of-progress-expo", "event", "世纪进程展", "Century of Progress Exposition", "L657",
         "1933—1934 年在芝加哥举办的世界博览会，以庆祝建城 100 周年为题，建筑采用现代风格与多彩主题；开幕式同时新「科学与工业博物馆」开馆。",
         "The Century of Progress Exposition, Chicago 1933—34.",
         [("date", "L657", "1933年至1934年在芝加哥举办的“世纪进程展”"),
          ("result", "L657", "这次展会举办开幕式的同时，芝加哥的新“科学与工业博物馆”开馆")],
         section=FAIR),

    card("C8531", "fair-shared-theme", "concept", "两次世博会的共同主题", "the shared theme of the two fairs", "L657",
         "芝加哥与纽约两次世博会共享同一主题：科学与工业如何帮助人们创造更美好的生活；在芝加哥，这一主题表达得更明确——产品展示从属于「一种实际过程中的动态展示」，用以示范基础科学发现如何变成改善生活的生意。",
         "The theme shared by the Chicago and New York fairs.",
         [("thesis", "L657", "这两次展会共享的主题是科学和工业在帮助人们创造更美好生活中所起的作用"),
          ("context", "L657", "组织者的目的是使产品的展示从属于“一种实际过程中的动态展示”"),
          ("evolution", "L657", "他们希望展现基础科学的发现如何转变成能改善人的生活的富有成效的公司")],
         section=FAIR),

    card("C8532", "chicago-centennial-theme", "concept", "芝加哥建城百年主题", "the centennial theme", "L661",
         "世纪进程展以芝加哥建城 100 周年为构思起点，创意主力是建筑师而非工业设计师，这与 1939 年纽约世博会由工业设计师主导形成对照。",
         "The centennial framing of the Chicago fair.",
         [("thesis", "L661", "“世纪进程展”的设计以庆祝芝加哥建立100周年为主题展开构思，创意更多来自建筑师而不是工业设计师")],
         section=FAIR),

    card("C8533", "fair-building-committee", "institution", "世纪进程展建设委员会", "the fair's building committee", "L661",
         "负责世纪进程展整体设计策略的委员会，成员包括美国当时最著名的一批建筑师（科贝特、胡德、克瑞特、霍拉伯德、斯基德莫尔），贝尔·盖迪斯任灯光顾问。",
         "The building committee that set the fair's design strategy.",
         [("official_name", "L661", "负责整体设计策略的建设委员会中包括一些美国最著名的建筑师"),
          ("collections", "L661", "诺曼·贝尔·盖迪斯担任了这个委员会的灯光顾问")],
         section=FAIR),

    card("C8534", "harvey-wiley-corbett", "person", "哈维·威利·科贝特", "Harvey Wiley Corbett", "L661",
         "纽约建筑师，世纪进程展建设委员会成员；曾提出改造曼哈顿的规划蓝图。",
         "Harvey Wiley Corbett, committee member from New York.",
         [("occupation", "L661", "来自纽约的哈维·威利·科贝特（Harvey Wiley Corbett）"),
          ("contribution_scope", "L661", "胡德和科贝特都提出了改造曼哈顿的规划蓝图")],
         section=FAIR),

    card("C8535", "raymond-hood", "person", "雷蒙德·胡德", "Raymond Hood", "L661",
         "纽约建筑师，世纪进程展建设委员会成员；1922 年以典型传统新哥特式设计赢得芝加哥论坛报大楼竞赛，与科贝特同提曼哈顿改造蓝图。",
         "Raymond Hood, who won the Tribune Tower competition.",
         [("occupation", "L661", "和雷蒙德·胡德（Raymond Hood）"),
          ("contribution_scope", "L661", "1922年胡德赢得芝加哥论坛报大楼设计竞赛的作品是典型的传统新哥特式设计")],
         section=FAIR),

    card("C8536", "paul-phillipe-cret", "person", "保罗·菲利普·克瑞特", "Paul Phillipe Cret", "L661",
         "费城建筑师，世纪进程展建设委员会成员。",
         "Paul Phillipe Cret of Philadelphia, a committee member.",
         [("occupation", "L661", "费城的保罗·菲利普·克瑞特（Paul Phillipe Cret）")],
         section=FAIR),

    card("C8537", "john-holabird", "person", "约翰·霍拉伯德", "John Holabird", "L661",
         "芝加哥建筑师，世纪进程展建设委员会成员。",
         "John Holabird of Chicago, a committee member.",
         [("occupation", "L661", "芝加哥的约翰·霍拉伯德（John Holabird）")],
         section=FAIR),

    card("C8538", "louis-skidmore", "person", "路易斯·斯基德莫尔", "Louis Skidmore", "L661",
         "芝加哥建筑师，世纪进程展建设委员会成员。",
         "Louis Skidmore of Chicago, a committee member.",
         [("occupation", "L661", "路易斯·斯基德莫尔（Louis Skidmore）")],
         section=FAIR),

    card("C8539", "bel-geddes-fair-proposals", "concept", "贝尔·盖迪斯的世博建筑构想", "Bel Geddes's schemes for the fair", "L661",
         "作为灯光顾问的贝尔·盖迪斯为世纪进程展提出过若干大胆构想，如建在高楼顶上的旋转「空中餐厅」与建在水下堤坝内的「水族餐厅」；委员会最终没有采纳。",
         "Bel Geddes's unbuilt ideas for the Chicago fair.",
         [("thesis", "L661", "后来为展览提出了一些大胆的建筑构思，其中包括建在高楼上的旋转的“空中餐厅”和建在水下堤坝内的“水族餐厅”"),
          ("critique", "L663", "委员会同意沿城市湖畔建造的展厅建筑采用现代风格")],
         section=FAIR),

    card("C8540", "fair-colour-scheme", "concept", "世纪进程展的色彩方案", "the fair's colour scheme", "L663",
         "为与 1893 年芝加哥博览会的「白城」相对照，委员会采用多彩建筑主题，由舞台设计师厄本任色彩协调总监，选定 23 种颜色统一全展馆，其中三四色用于多数建筑，制造万花筒式的节日效果。",
         "The polychrome scheme devised by Joseph Urban.",
         [("thesis", "L663", "声名显赫的舞台设计师约瑟夫·厄本被任命为色彩协调总监"),
          ("constitutive_terms", "L663", "他选择了23种颜色统一整个展馆"),
          ("context", "L663", "他们决定与1893年芝加哥博览会的“白城”形成对比")],
         section=FAIR),

    card("C8541", "gm-assembly-line-exhibit", "work", "通用汽车装配流水线展示", "GM's assembly line exhibit", "L668",
         "世纪进程展商业展区的重要展示之一：通用汽车按展览「展示工业流程」的意图，在现场展出一套装配流水线，并以夜间灯光强化。",
         "General Motors' assembly-line exhibit.",
         [("title_original", "L668", "通用汽车根据展览试图展示工业流程的意图，展出了一套装配流水线"),
          ("what_it_encodes", "L668", "商业展区最重要的部分是福特汽车和通用汽车的展厅")],
         section=FAIR),

    card("C8542", "ford-exhibit-1933", "work", "福特展厅（1933）", "the Ford building at the Century of Progress", "L670",
         "由卡恩以巨大齿轮为造型设计的圆形建筑，内部展示由提革策划：环形红河工厂照片墙环绕汽车、制造流程与大豆生产线展示、以及可沿 100 英尺长的 19 号公路复制路段体验驾驶。",
         "The Ford building, designed by Kahn and staged by Teague.",
         [("title_original", "L670", "卡恩以巨大的齿轮为造型，创造了令人印象深刻的圆形建筑"),
          ("creator", "L670", "提革不得不配合亨利·福特的红河工厂建筑群的建筑师的阿尔伯特·卡恩（Albert Kahn）设计的福特展厅工作"),
          ("visual_features", "L670", "在他的展览构成中，有一个巨大的红河工厂的环形照片墙，环绕着汽车的展示"),
          ("what_it_encodes", "L670", "其他特色还包括制造流程的展示、大豆生产线展示以及参观者可以沿着100英尺长的著名的19号高速公路的复制道路体验驾驶")],
         section=FAIR),

    card("C8543", "teague-exhibition-philosophy", "concept", "提革的展览观", "Teague's philosophy of exhibition", "L668",
         "提革认为展示本身与建筑一样应被当作艺术作品；其展示工业的方式区别于同代人的关键，在于重视整体情感体验、兼顾娱乐与信息。芝加哥的成功使福特展厅成为公司展厅的新标准，并预示了 1939 年纽约世博会上大量精彩展示。",
         "Teague's conviction that display is an art work.",
         [("thesis", "L668", "他认为展示本身和建筑一样，都应该被当作艺术作品"),
          ("context", "L670", "提革展示工业的概念，与当时其他展览相比，最与众不同之处在于他重视整体的情感体验，既注重娱乐也注重提供信息"),
          ("influence", "L670", "他在芝加哥获得的成功，让福特展厅为公司展厅设立了新标准")],
         section=FAIR),

    card("C8544", "house-of-tomorrow", "work", "明日住宅", "House of Tomorrow", "L672",
         "凯克在世纪进程展「家庭与工业艺术」展区所建、全场最受欢迎的展区；以中央实用中心、钢框架与覆盖 12 面的大玻璃面板回应柯布西耶「居住的机器」，但建造方式仍是传统的，一楼甚至自带飞机库，室内多镀铬钢管家具。",
         "Keck's House of Tomorrow, the fair's most popular exhibit.",
         [("title_original", "L672", "芝加哥建筑师乔治·弗瑞德·凯克建造了他的“明日住宅”，成为了展览上最受欢迎的展区"),
          ("creator", "L672", "这个项目是凯克对勒·柯布西耶的房屋是“居住的机器”的理念的一种回应"),
          ("visual_features", "L672", "虽然“明日住宅”的中央的实用中心、钢框架和覆盖12个面的大玻璃面板使得其具有工业化的外观，但凯克采用了传统的建造方式"),
          ("what_it_encodes", "L672", "“明日住宅”的一楼有自己的飞机库，住宅里面充满了现代风格的家具，其中许多都采用镀铬钢管制成")],
         section=FAIR, rel=[("created_by", "george-fred-keck", "L672 载该住宅为凯克所建。", "乔治·弗瑞德·凯克")]),

    card("C8545", "silver-arrow", "work", "银箭轿车", "Silver Arrow", "L674",
         "利箭公司在世纪进程展展出的流线型轿车，仅生产 5 辆，是博览会交通展区中最具宣传效果的新车之一。",
         "The Silver Arrow, of which only five were built.",
         [("title_original", "L674", "利箭公司展示了新的流线型“银箭”轿车，这款车仅生产了5辆")],
         section=FAIR),

    card("C8546", "steel-tube-furniture-at-fair", "concept", "钢管家具在博览会的普及", "steel tube furniture at the fair", "L672",
         "钢管家具在世纪进程展中被广泛使用，这一曝光有助于在更广泛的文化环境中提高人们对它的接受度。",
         "How the fair helped legitimate steel tube furniture.",
         [("thesis", "L672", "钢管家具广泛用在这次展览中，这种现象有助于在更广泛的文化环境中，增加人们对它的接受程度")],
         section=FAIR),

    card("C8547", "black-exclusion-at-fair", "concept", "黑人被排除在博览会之外", "the exclusion of Black Chicagoans", "L678",
         "博览会的信息只传递给全国多数白人群体：尽管芝加哥黑人人口众多（多在大移民中自南方迁来），几乎没有展览允许他们参加，黑人雇员也多做清洁卫生间一类工作。",
         "The fair addressed only part of the public.",
         [("thesis", "L678", "博览会的信息只传递给了一部分公众，即这个国家的多数白人群体"),
          ("context", "L678", "但没有几场展览允许他们参加"),
          ("critique", "L678", "只有少数黑人雇员在世博会中承担清洁卫生间之类的工作")],
         section=FAIR),

    card("C8548", "du-sable-cabin", "work", "杜·塞布尔小木屋复制品", "replica of Du Sable's cabin", "L678",
         "芝加哥缔造者、海地黑人杜·塞布尔 1779 年所建小木屋的复制品，是世纪进程展中少数涉及非洲裔美国人成就的展区之一。",
         "The replica of Jean Baptiste Point du Sable's cabin.",
         [("title_original", "L678", "芝加哥的缔造者，海地黑人吉恩·巴普蒂斯·波因特·杜·塞布尔（Jean Baptiste Point du Sable）1779年建造的小木屋的复制品是展览中少数涉及非洲裔美国人成就的展区之一")],
         section=FAIR),

    card("C8549", "national-urban-league-exhibit", "work", "全国城市联盟展区", "the National Urban League exhibit", "L678",
         "设于社会科学展厅，由黑人艺术家道森设计：包括描绘黑人移民北上历程的油画，并以图表呈现黑人在经济与社会条件上的统计数据和成就。",
         "The National Urban League exhibit designed by Dawson.",
         [("title_original", "L678", "另一个是社会科学展厅中的“全国城市联盟”的展区"),
          ("creator", "L678", "这个展区由黑人艺术家查尔斯·C.道森（Charles C. Dawson, 1889—1980）设计"),
          ("visual_features", "L678", "还用图表展现了黑人获得的经济和社会的有利条件的统计数据以及他们的成就")],
         section=FAIR),

    card("C8550", "charles-c-dawson", "person", "查尔斯·C.道森", "Charles C. Dawson", "L678",
         "黑人艺术家（1889—1980），为世纪进程展设计全国城市联盟展区，以油画与统计图表呈现黑人的迁徙与成就。",
         "Charles C. Dawson, who designed the Urban League exhibit.",
         [("birth_death", "L678", "查尔斯·C.道森（Charles C. Dawson, 1889—1980）"),
          ("contribution_scope", "L678", "包括他许多的油画，描绘了来到北方的黑人移民")],
         section=FAIR),

    card("C8551", "african-american-exposition-1933", "event", "非洲和美国黑人展", "Negro Exposition of 1933", "L680",
         "1933 年 5 月与世纪进程展同时在芝加哥南部举办的展览，展示非洲古代艺术与建筑、当代艺术与商品，以及黑人在科学、军队、职业与文化上的成就编年。",
         "The 1933 exhibition of Black achievement on Chicago's South Side.",
         [("date", "L680", "这个展览于1933年5月与“世纪进程展”同时在芝加哥南部举办"),
          ("location", "L680", "历史学家克利斯多夫·里德详尽描述了“非洲和美国黑人展”上展示的黑人成就"),
          ("result", "L680", "同时还有当代艺术、商品和黑人在科学、军队、职业和文化上的成就的编年史")],
         section=FAIR),
]
