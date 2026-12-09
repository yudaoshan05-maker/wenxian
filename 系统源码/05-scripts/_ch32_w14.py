# -*- coding: utf-8 -*-
"""ch32 第 14 批：巴勒斯坦与贝扎雷工艺美术学校起源（L298—L328）。"""
import _chapter_util as U
U.CHAPTER = "ch32"
U.CHAPTER_ZH = "近东及中东地区"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "近东中东·巴勒斯坦贝扎雷"

ITEMS = [
    card("C9718", "palestine-ottoman-periphery", "concept", "奥斯曼边缘的巴勒斯坦", "Palestine as an Ottoman periphery", "L298",
         "奥斯曼投入有限，海法支线为主要建设，土地多由外地阿拉伯地主持有。",
         "Ottoman investment in Palestine was limited.",
         [("thesis", "L298", "第一次世界大战以前，巴勒斯坦属于奥斯曼帝国的一部分"),
          ("context", "L298", "尽管巴勒斯坦是奥斯曼议会中的一员，但帝国的统治者认为该地区地处偏远，在其发展上只投入少量的资源"),
          ("context", "L298", "最大的投入是建设海法支线，将其作为广阔的汉志铁路的一部分"),
          ("context", "L298", "在19世纪晚期，生活在开罗、大马士革或者贝鲁特的阿拉伯地主，拥有着这里的大部分土地")],
         section=PS),

    card("C9719", "first-jewish-immigration", "event", "第一次犹太移民浪潮", "First wave of Jewish immigration", "L300",
         "19 世纪 80 年代东欧和也门犹太人购地建农场，引发与阿拉伯人的土地紧张。",
         "Jewish land purchases created tension with Arab tenants.",
         [("date", "L300", "第一次犹太人移民浪潮发生在19世纪80年代，来自东欧和也门的犹太人进入巴勒斯坦"),
          ("cause", "L300", "这些犹太人用自己的随身积蓄，或者在欧洲犹太人组织的支持下，购买土地并开始经营自己的农场"),
          ("result", "L300", "犹太人和阿拉伯人之间的紧张关系，归根结底是犹太人不断地购买阿拉伯人原本可以用来发展农业的土地"),
          ("result", "L300", "为了建立一个犹太人社区，犹太农场主也倾向于雇佣其他犹太人而非阿拉伯人")],
         section=PS),

    card("C9720", "zionist-movement-1897", "event", "1897 年犹太复国主义运动", "Zionist movement, 1897", "L304",
         "郝茨尔发起官方运动，大会呼吁农场主、工匠和制造商定居巴勒斯坦。",
         "Herzl launched a political movement for a Jewish homeland.",
         [("date", "L304", "1897年，西奥多·郝茨尔（Theodore Herzl）发起了一次官方运动——犹太复国主义运动，旨在在巴勒斯坦建立犹太人家园"),
          ("result", "L304", "第一次犹太复国主义大会上通过了方案草案，呼吁农场主、工匠、制造商们在巴勒斯坦定居")],
         section=PS),

    card("C9721", "theodore-herzl", "person", "西奥多·郝茨尔", "Theodore Herzl", "L304",
         "发起犹太复国主义运动，主张在巴勒斯坦建立犹太人家园。",
         "Herzl initiated the Zionist movement.",
         [("contribution_scope", "L304", "西奥多·郝茨尔（Theodore Herzl）发起了一次官方运动——犹太复国主义运动，旨在在巴勒斯坦建立犹太人家园")],
         section=PS),

    card("C9722", "boris-schatz", "person", "鲍里斯·斯科特兹", "Boris Schatz", "L304",
         "1867—1932 年，俄国雕塑家，提议以贝扎雷命名工艺美术学校。",
         "Boris Schatz proposed the Bezalel school's name.",
         [("contribution_scope", "L304", "1905年第七次犹太复国主义大会上，俄国雕塑家鲍里斯·斯科特兹（Boris Schatz, 1867—1932）提了一个建议，以圣经人物贝扎雷·本·尤里（Bezalel ben Uri）的名字为工艺美术学校命名")],
         section=PS),

    card("C9723", "alliance-israelite-school-jerusalem", "institution", "全球犹太教联盟耶路撒冷学校", "Alliance Israélite Universelle school", "L306",
         "1882 年开设，向贫困犹太男青年传授实用技能，课程涵盖木工、锻造、石雕等。",
         "The Alliance school taught practical trades in Jerusalem.",
         [("official_name", "L306", "全球犹太教联盟（the Alliance Israélite Universelle）"),
          ("location", "L306", "在耶路撒冷（Jerusalem）开设了一所学校"),
          ("collections", "L306", "学校的课程包括木工、锻造、锁匠、铜器加工、制鞋、石雕、金属铸造和木雕"),
          ("institution_type", "L306", "旨在传授犹太男青年一些实用性的技能，尤其是那些来自底层和贫困阶层的人")],
         section=PS),

    card("C9724", "bezalel-school-founding", "institution", "贝扎雷艺术与手工艺学校", "Bezalel School of Arts and Crafts", "L308",
         "1906 年由斯科特兹开设，受犹太复国主义、拉斯金和索菲亚学校启发。",
         "Bezalel was founded in 1906 as a Zionist craft school.",
         [("official_name", "L308", "贝扎雷艺术与手工艺学校"),
          ("active_period", "L308", "于1906年在巴勒斯坦开设"),
          ("context", "L308", "借助犹太复国主义运动，在瓦尔特·克拉内（Walter Crane）和约翰·拉斯金的理论的启发下，并对索菲亚工艺美术学校进行调查了解后")],
         section=PS),

    card("C9725", "bezalel-board-vs-schatz", "concept", "贝扎雷董事会与斯科特兹分歧", "Bezalel board versus Schatz", "L308",
         "董事会定位盈利与德国中产市场，斯科特兹主张学校创造新犹太文化。",
         "Commercial board goals clashed with cultural idealism.",
         [("thesis", "L308", "起初，斯科特兹（Boris Schatz）和位于柏林的董事会之间关系紧张"),
          ("context", "L308", "董事会将学校定位为盈利机构，可以生产诸如织毯之类的可供在欧洲销售的商品"),
          ("context", "L308", "在犹太人的问题上，董事会更关心在商业活动中的产品设计，以吸引德国的中产阶级"),
          ("influence", "L308", "然后，在理想主义者斯科特兹（Boris Schatz）看来，贝扎雷学校应该是创造新犹太文化的媒介")],
         section=PS),

    card("C9726", "bezalel-three-parts", "concept", "贝扎雷三部分结构", "Bezalel's three divisions", "L310",
         "学校分艺术学校、工作坊夜校和博物馆，涵盖银器、木石雕刻、镶嵌画与平版印刷。",
         "Bezalel combined school, workshops and museum.",
         [("thesis", "L310", "斯科特兹（Boris Schatz）将学校分为3个部分：艺术学校，针对最有才华的学生；工作坊、夜校，针对各种各样的手工技能；博物馆，用来收藏犹太艺术珍品、文物、该地区的动植物"),
          ("context", "L310", "1909年，贝扎雷学校拥有银器工艺、木石雕刻、木工等专业，以及一个专门研究镶嵌画的部门"),
          ("evolution", "L310", "之后，开设了金属镶嵌工作室（Damascene work）——一种起源于大马士革的金属切割技艺、藤编家具、金属模锻和平版印刷等专业，工作坊的数量也在持续增加")],
         section=PS),

    card("C9727", "bezalel-teachers", "concept", "贝扎雷教师群体", "Bezalel teachers", "L312",
         "教师来自俄国、波兰和也门，利林、拉班、古尔-阿里、珀苏和班-戴维主导各工艺系。",
         "Teachers from eastern Europe and Yemen staffed Bezalel.",
         [("context", "L312", "俄国艺术家埃弗兰·摩西·利林（Ephraim Moshe Lilien, 1874—1925）在学校创立时加入，他来到巴勒斯坦并在贝扎雷学校教授艺术，但没有停留太长时间"),
          ("context", "L312", "其他教师来自波兰和俄国，主要有担任贝扎雷模压金属系系主任的 Ze'ev 拉班（Ze'ev Raban, 1890—1970），他曾在慕尼黑应用艺术学校学习"),
          ("context", "L312", "俄国人迈尔·古尔-阿里（Meir Gur-Arie, 1891—1951），他从贝扎雷学校毕业并留校教授牙雕"),
          ("context", "L312", "来自俄国的希姆尔·珀苏（Shmuel Persov, 1885—1961），曾在大马士革学习银丝工艺，之后来到巴勒斯坦并在贝扎雷学校担任银丝工艺系系主任"),
          ("context", "L312", "希姆尔·班-戴维（Shmuel Ben-David, 1884—1927），是鲍里斯·斯科特兹（Boris Schatz）在索菲亚艺术学校的校友，负责管理贝扎雷织毯工作室")],
         section=PS),

    card("C9728", "bezalel-jewish-style", "concept", "贝扎雷犹太风格", "Bezalel Jewish style", "L314",
         "以犹太复国符号、巴勒斯坦风物和历史图像构成图像系统，并加入希伯来字母。",
         "Bezalel built a visual system from Zionist and local motifs.",
         [("thesis", "L314", "斯科特兹（Boris Schatz）试图建立一种“犹太风格”，可以通过一种独特的图像系统实现"),
          ("constitutive_terms", "L314", "第一种类型是犹太人及犹太复国主义者（Jewish and Zionist）的符号和图像，包括六角大卫之星（the six-pointed Star of David）、西奥多·赫茨尔（Theodore Herzl）和其他犹太复国主义杰出代表的肖像画，大卫六角之星曾被作为第1次犹太复国主义大会的会徽"),
          ("constitutive_terms", "L314", "第二种类型的图像取材于巴勒斯坦地区的风景和社会生活——当地的动植物，对不同种族、历史上的宗教遗址和非宗教遗址的描述"),
          ("constitutive_terms", "L314", "第三种是具有历史意义的图像——古老的钱币、考古文物、圣经中的场景"),
          ("influence", "L314", "这3种类型的图像被融入贝扎雷学校的教学中，不仅用来作为训练素描和雕塑的主题，也作为工作坊生产物品的装饰图案"),
          ("context", "L314", "希伯来字母（犹太语字母）也是这一图像系统的资料来源")],
         section=PS),

    card("C9729", "bezalel-products-and-tourism", "concept", "贝扎雷产品与旅游市场", "Bezalel products and tourism", "L316",
         "生产仪式用品、镶嵌木箱、珠宝、瓷砖、地毯等，并在雅法门附近与阿拉伯工匠竞争。",
         "Bezalel sold craft goods into the tourist market.",
         [("context", "L316", "贝扎雷学校重视出口物品的生产，强调为在国内出售的商品，特别是纪念品，进行适当的价格调整"),
          ("context", "L316", "除去类似犹太教灯台这样的仪式用物品，工作坊还生产其他多种物品，包括带有镶嵌物的木箱、珠宝、办公用品、瓷砖、藤制家具、地毯、香烟盒以及各种各样的印刷品（图32.20）"),
          ("context", "L322", "除了在专门组织的贝扎雷手工制品展览会上向海外犹太社区大力促销学校的产品外，斯科特兹（Boris Schatz）在耶路撒冷老城雅法门（Jaffa Gate）附近的亭子里出售贝扎雷的商品，在这里，贝扎雷学校同附近的阿拉伯工匠竞争旅游市场的份额")],
         section=PS),

    card("C9730", "bezalel-independent-workshops", "event", "贝扎雷独立工作室", "Bezalel independent workshops", "L324",
         "1913 年后教职员开设独立工作室，以联合商店形式在斯科特兹管辖下运作。",
         "Staff founded affiliated workshops after 1913.",
         [("date", "L324", "因经济困难而引起的一系列解雇事件后，自1913年起，一些贝扎雷学校的教职人员开始在巴勒斯坦开设独立的工作室"),
          ("result", "L324", "这些工作室以贝扎雷学校的分支机构或者子公司的形式运作，在斯科特兹（Boris Schatz）的管辖之下"),
          ("context", "L324", "它们被称为贝扎雷手工制品联合商店，这个名字与“手工联盟”（the United Crafts）类似")],
         section=PS),

    card("C9731", "bezalel-workshop-names", "concept", "贝扎雷工作室名称", "Bezalel workshop names", "L326",
         "橄榄、枣椰树、石榴、烛台、王冠等工作室各有专门工艺，不以大批量生产为目标。",
         "Named workshops specialized in distinct crafts.",
         [("context", "L326", "第一个贝扎雷工作室是橄榄（Zayit，Olive），制作带有镶嵌物的木制品和蜡染布料"),
          ("context", "L326", "其后开办的是枣椰树（Hatomer，Date Palm），专业从事在丝绸和天鹅绒上绘画；石榴（Rimmon，Pomegranate）工作室主要在织物上绘画"),
          ("context", "L326", "烛台（Menorah，Lamp）工作室，其产品包括家居用品和儿童玩具；王冠（Keter，Crown），主要制作银、金、象牙、石、贝壳和模锻工艺产品"),
          ("context", "L326", "象牙（Shenav，Ivory）工作室的业务包括象牙雕刻、木雕和石刻；蓓蕾（Nitzan，Bud）工作室专门从事金属工艺；阿亚拉工作室（Ayalah，Doe）生产铜版画；Marvadia（该词来自希伯来语中的“地毯”一词“Marvad”）工作室主要生产地毯"),
          ("thesis", "L326", "耶路撒冷的这些工作室仍旧建立在工艺文明的基础上，并无意向大批量生产发展")],
         section=PS),
]
