# -*- coding: utf-8 -*-
"""ch32 第 17 批：工厂兴起、帕尔-贝尔与新贝扎雷（L409—L431）。"""
import _chapter_util as U
U.CHAPTER = "ch32"
U.CHAPTER_ZH = "近东及中东地区"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "近东中东·巴勒斯坦工业与新贝扎雷"

ITEMS = [
    card("C9760", "palestine-factory-count", "concept", "巴勒斯坦工厂数量增长", "Growth of Palestinian factories", "L409",
         "一战后工厂作坊由1236家增至5300家，波兰纺织移民带来Lodzia工厂。",
         "Factories rose from 1236 to 5300; Polish immigrants brought Lodzia mills.",
         [("context", "L409", "根据哈利·卢克爵士（Sir Harry Luke）和爱德华·基斯-罗奇（Edward Keith-Roach）所述，当时巴勒斯坦的工厂和作坊总数达到 5300 家，而在第一次世界大战以前，只有 1236 家。"),
          ("context", "L409", "大约在 1924 年前后，来自波兰 ŁodZ 的犹太移民到达巴勒斯坦，ŁodZ 是纺织品生产的传统中心，移民们带来了纺织品贸易的知识，以及开办工厂进行生产所必需的机器，他们称这些工厂为 Lodzia。")],
         section=PS),

    card("C9761", "pal-bell-company", "institution", "帕尔-贝尔公司", "Pal-Bell Co. Ltd", "L411",
         "专门生产青铜黄铜装饰物与宗教物品的金属工艺公司。",
         "A firm making bronze and brass decorative and ritual objects.",
         [("official_name", "L411", "帕尔-贝尔公司（Pal-Bell Co. Ltd，也称Palbell）"),
          ("collections", "L411", "专门生产供艺术家欣赏的青铜和黄铜物件——装饰性的碗、大口水壶、容器、花瓶、水罐、三脚架和烟灰缸等，这里所列只是其中几个例子。"),
          ("collections", "L411", "帕尔-贝尔公司还制作宗教物品，其中包括阿斯卡隆（Ascalon）设计的传统橄榄枝烛台。")],
         section=PS),

    card("C9762", "maurice-ascalon", "person", "莫里斯·阿斯卡隆", "Maurice Ascalon", "L411",
         "雕刻家，帕尔-贝尔创始人兼首席设计师，引入铜绿工艺。",
         "Sculptor who founded Pal-Bell and introduced the green patina technique.",
         [          ("contribution_scope", "L411", "帕尔-贝尔由雕刻家莫里斯·阿斯卡隆（Maurice Ascalon, 1913—2003）创立，并担任该公司的首席设计师。"),
          ("contribution_scope", "L411", "他引入犹太人的铜绿（green patina或铜锈）金属工艺，将粗铜进行化学反应创造出铜绿。")],
         section=PS),

    card("C9763", "green-patina-technique", "concept", "铜绿工艺", "Green patina technique", "L411",
         "化学处理粗铜生成铜绿，使物品显旧并成为金属工艺行业标准。",
         "Chemically treating copper to create patina became an industry standard.",
         [("thesis", "L411", "这样能够使物品看起来年代更为久远，随即成为了整个金属工艺品行业的标准。")],
         section=PS),

    card("C9764", "ze-eb-raban", "person", " Ze'ev 罗宾", "Ze'ev Raban", "L411",
         "艺术家，与帕尔-贝尔合作生产犹太教物品，在贝扎雷开设压花作坊。",
         "Artist collaborating with Pal-Bell on Judaica and running a Bezalel embossing workshop.",
         [("contribution_scope", "L411", "它还与艺术家罗宾（Ze'ev Raban）合作，共同生产其他的犹太教有关物品，罗宾在以撒列（Bezalel）开设了一家压花作坊。")],
         section=PS),

    card("C9765", "kibbutz-industry", "concept", "基布兹工业", "Kibbutz industry", "L413",
         "集体农庄设小型工厂满足自身需求，包装盒厂发展为最大胶合板生产商。",
         "Kibbutzim ran small factories; a box plant grew into the largest plywood maker.",
         [("thesis", "L413", "其他一些工厂生产化学物品和电器，甚至出现了基布兹工业（kibbutzim，基布兹是一种以农业为主的集体农庄）。"),
          ("context", "L413", "农庄里设有一些小型的工厂和作坊进行生产，主要满足自己的需求：农业机械和农具、家具、玩具和食品装罐。"),
          ("result", "L413", "基布兹有一家为农产品制作包装盒的工厂，随后发展成为巴勒斯坦最大的胶合板和壁板生产商。")],
         section=PS),

    card("C9766", "histadrut", "institution", "犹太人公会总工会", "Histadrut", "L413",
         "20世纪20年代早期成立，与生产商联盟同年创立。",
         "The Jewish labor union founded in the early 1920s alongside producers' alliances.",
         [("official_name", "L413", "20世纪20年代早期，生产商联盟成立，同年犹太人公会（the Jewish labor union）——总工会（the Histadrut）成立。")],
         section=PS),

    card("C9767", "industrial-institutions-1935", "event", "1935年工业机构创立", "Industrial institutions of 1935", "L413",
         "手工业与小规模工业联盟、以色列工业银行相继创立，国有企业发展交通电力。",
         "The crafts alliance and Industrial Bank were founded amid state infrastructure growth.",
         [("date", "L413", "1935年，手工业和小规模工业联盟、以色列工业银行相继创立。"),
          ("context", "L413", "国有企业经济进一步发展，建立了交通运输和电力基础设施。")],
         section=PS),

    card("C9768", "schatz-rebuilt-jerusalem", "work", "《重建耶路撒冷》", "Rebuilding Jerusalem", "L415",
         "斯科特斯1924年的乌托邦小说，描绘东方主义田园牧歌式未来。",
         "Schatz's 1924 utopian novel depicting an Orientalist pastoral future.",
         [("year", "L415", "斯科特斯曾在1924年的乌托邦式小说《重建耶路撒冷》中描绘过他的设想"),
          ("what_it_encodes", "L415", "斯科特斯（Schatz）所设想的东方主义的田园牧歌式的未来景愿，与欧洲犹太人带来的工业化的快速发展极不合拍")],
         section=PS),

    card("C9769", "bezalel-ceramic-signs-proposal", "event", "贝扎雷陶瓷路牌提议", "Bezalel ceramic street-sign proposal", "L415",
         "斯科特斯提议为特拉维夫制作陶瓷路牌，未被采纳。",
         "Schatz proposed ceramic street signs for Tel Aviv, but the idea was rejected.",
         [("participants", "L415", "他向市长提议由贝扎雷为该市制作陶瓷路牌，仿照阿什比（Ashbee）委托欧迪安（David Ohannessian）的做法，但这个提议没有被采纳。"),
          ("context", "L415", "在特拉维夫市的建设中，虽然有一些房屋使用了贝扎雷的陶瓷制品，但设计师们更偏向于欧洲现代主义风格（European modernism），对20世纪20年代特拉维夫市一些建筑师采用的奥斯曼复古主义风格（the Ottoman revivalism）不感兴趣。")],
         section=PS),

    card("C9770", "new-bezalel-academy", "institution", "新贝扎雷工艺美术学校", "New Bezalel Academy of Arts and Crafts", "L417",
         "1935年由德国移民创立，立足欧洲现代主义、强调技能培训。",
         "Founded 1935 by German immigrants, based on European modernism and vocational training.",
         [("active_period", "L417", "1935年，新贝扎雷工艺美术学校（the New Bezalel Academy of Arts and Crafts）在耶路撒冷创立。"),
          ("institution_type", "L417", "新贝扎雷的创办者来自德国，为躲避纳粹而来到这里。"),
          ("collections", "L417", "目睹了20世纪20年代德国的现代主义文明进程，并致力于创办一所基于欧洲现代主义思想的学校。"),
          ("collections", "L417", "他们对于斯科特斯（Schatz）圣经式的浪漫主义没有多少兴趣，反而追求对新一代的巴勒斯坦年轻学生进行技能培训，并不强调美学知识的传授。")],
         section=PS),

    card("C9771", "erich-mendelsohn", "person", "艾里特·门德尔松", "Erich Mendelsohn", "L419",
         "建筑师，新贝扎雷执行委员，将现代主义建筑引入巴勒斯坦。",
         "Architect and New Bezalel executive who brought modernist architecture to Palestine.",
         [          ("birth_death", "L419", "艾里特·门德尔松（Erich Mendelsohn, 1887—1953）"),
          ("representative_works", "L419", "他在德国时曾经名声大噪，代表作是为工业建筑所画的表现主义草图，以及已完成的波茨坦的爱因斯坦塔、柏林的 Schocken 百货大楼和 Universum 电影院。"),
          ("contribution_scope", "L419", "在巴勒斯坦期间（1935—1941），门德尔松作为一名现代风格的建筑师将现代风格引入这里，与之前的地方长官罗纳德·斯托尔斯爵士（Sir Roland Storrs）的浪漫的传统主义背道而驰。")],
         section=PS),

    card("C9772", "joseph-budko", "person", "约瑟夫·布德科", "Joseph Budko", "L421",
         "新贝扎雷首任主管，将犹太传统融入现代艺术技巧。",
         "First head of New Bezalel, fusing Jewish tradition with modern art techniques.",
         [("birth_death", "L421", "约瑟夫·布德科（Joseph Budko, 1880—1940）"),
          ("occupation", "L421", "一名德国艺术家，曾参加过木板印刷的复兴"),
          ("contribution_scope", "L421", "布德科（Budko）将犹太人的传统融入到现代艺术技巧中，促进犹太书本插图向现代媒介转化。")],
         section=PS),

    card("C9773", "rudy-deutsch", "person", "鲁迪·多依奇", "Rudy Deutsch", "L421",
         "图形图像系主任，学生在此学习商业艺术和广告。",
         "Head of graphics, teaching commercial art and advertising.",
         [("birth_death", "L421", "鲁迪·多依奇（Rudy Deutsch, 1908—2004）"),
          ("associated_institutions", "L421", "图形图像系系主任，学生在此学习商业艺术和广告")],
         section=PS),

    card("C9774", "yerachmiel-schechter", "person", "舍希特尔", "Yerachmiel Schechter", "L421",
         "书法系主任，巴勒斯坦第一位希伯来书法老师，创Yerushalmi字体。",
         "Head of calligraphy, first Hebrew calligraphy teacher in Palestine, creator of Yerushalmi.",
         [("birth_death", "L421", "舍希特尔（Yerachmiel Schechter, 1900—1989）"),
          ("occupation", "L421", "他被认为是巴勒斯坦的第一位希伯来书法老师"),
          ("education", "L421", "自学成才的舍希特尔出生于波兰，1934年移居巴勒斯坦。"),
          ("associated_institutions", "L421", "在1921年至1927年间，他曾负责犹太主义复国大会（the Zionist Congresses）的所有官方书写。")],
         section=PS),

    card("C9775", "yerushalmi-typeface", "term", "Yerushalmi 字体", "Yerushalmi typeface", "L427",
         "源于第二神殿碑文与中世纪最早手稿的希伯来书写字体。",
         "A Hebrew typeface drawn from Second Temple inscriptions and medieval manuscripts.",
         [("definition", "L427", "舍希特尔发展了一种新的希伯来书写字体——“Yerushalmi”。"),
          ("scope_note", "L427", "这一字体来源于第二神殿（the Second Temple）中的碑文和中世纪最早的手稿。")],
         section=PS),

    card("C9776", "yehuda-wolpert", "person", "耶胡达·沃尔珀特", "Yehuda Wolpert", "L429",
         "金属车间主管，擅犹太教祭祀物品，曾在法兰克福学习雕刻与金属加工。",
         "Head of metal workshop, maker of Jewish ritual objects trained in Frankfurt.",
         [("birth_death", "L429", "耶胡达·沃尔珀特（Yehuda Wolpert, 1900—1981）"),
          ("education", "L429", "他曾在法兰克福的应用艺术学校（Kunstgewerbeschule）学习雕刻与金属加工。"),
          ("contribution_scope", "L429", "虽然沃尔珀特致力于现代风格，但他最擅长的还是犹太教的宗教祭祀类物品")],
         section=PS),

    card("C9777", "mordechai-ardon", "person", "莫迪凯·阿登", "Mordechai Ardon", "L429",
         "1940年接任新贝扎雷主任，曾在包豪斯学习。",
         "Succeeded Budko as director in 1940, a Bauhaus-trained painter.",
         [          ("education", "L429", "1920年至1925年间在包豪斯（Bauhaus）跟随伊登（Itten）、克利（Klee）、康定斯基（Kandinsky）和费宁格（Feininger）学习"),
          ("associated_institutions", "L429", "他还曾在柏林的伊登（Itten）学校教授绘画课程。"),
          ("contribution_scope", "L429", "1940年，画家莫迪凯·阿登（Mordechai Ardon, 1896—1992）在布德科（Joseph Budko）去世后，接任学校主任的职位。")],
         section=PS),

    card("C9778", "new-bezalel-limits", "concept", "新贝扎雷的局限", "Limits of New Bezalel", "L431",
         "接受现代主义但未成设计学校，地理上隔绝于特拉维夫工业。",
         "Modernist yet not a design school, isolated from Tel Aviv industry.",
         [("thesis", "L431", "新贝扎雷接受现代主义的美学观念，并给旧贝扎雷东方主义装饰艺术和图形设计以有力的反击，但从培养学生全面参与工业化这一角度而言，它仍然不能被称为一所设计学校，只有多依奇（Deutsch）领导下的图形设计系培训了一批专业度较高的商业艺术家。"),
          ("critique", "L431", "另外，新贝扎雷在耶路撒冷的地理位置，限制了它与特拉维夫市蓬勃发展的各类工业建立紧密联系。")],
         section=PS),
]
