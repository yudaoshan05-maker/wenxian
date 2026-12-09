# -*- coding: utf-8 -*-
"""ch32 第 25 批：托管出版、讽刺杂志、旅游海报与阿拉伯半岛（L763—L800）。"""
import _chapter_util as U
U.CHAPTER = "ch32"
U.CHAPTER_ZH = "近东及中东地区"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "近东中东·托管出版与半岛"

ITEMS = [
    card("C9905", "mandate- presses-beirut", "concept", "托管时期贝鲁特出版", "Mandate-era Beirut publishing", "L763",
         "宗教与非宗教出版社续出阿法英语书并出口，亚美尼亚人办出版社。",
         "Presses kept publishing in Arabic, French and English for export.",
         [("thesis", "L763", "在托管时期，19世纪主要的宗教和非宗教出版社继续用阿拉伯语、法语和英语出版书籍，并把出版物出口至其他阿拉伯地区。"),
          ("context", "L763", "亚美尼亚人为了逃避土耳其人的迫害来到这一地区，创办了一个出版社发行亚美尼亚语书籍。"),
          ("context", "L763", "法国托管行政管理局在贝鲁特成立了自己的出版社——最高指挥部出版社（Imprimerie du Haut-Commissariat），出版官方文件和叙利亚和黎巴嫩地图。")],
         section=PS),

    card("C9906", "syria-lebanon-newspapers-mandate", "concept", "托管时期报刊", "Mandate-era newspapers", "L765",
         "二战后超40种报纸发行，叙报粗糙寿命短，编辑与审核争论。",
         "Over 40 papers circulated after WWII; Syrian papers were rough and short-lived.",
         [("context", "L765", "20世纪二三十年代，大量的报纸和杂志在叙利亚和黎巴嫩发行。第二次世界大战结束后，超过40种报纸在该地区发行。"),
          ("context", "L765", "根据阿亚隆（Ami Ayalon）的记录，叙利亚的报纸较少，大部分在外观和制造上比较粗糙。许多出版物的寿命很短。"),
          ("context", "L765", "编辑通常不得不与审核人进行争论，如小部分观众的问题以及竞争对手的问题。设计很少被列为一个议题，大部分时候，编辑自己常常会根据传统报纸的格式为报纸排版，但是报头可能必须使用具有表现力的书法来描绘。")],
         section=PS),

    card("C9907", "al-dabbur", "publication", "《黄蜂》", "al-Dabbur", "L767",
         "黎巴嫩讽刺周刊，1923年创建，雇自由艺术家绘封面漫画，重男轻女。",
         "A Lebanese satirical weekly founded in 1923 with commissioned cartoons.",
         [("title_original", "L767", "《黄蜂》（al-Dabbur，诗人Yusuf Mukarzal创建于1923年）"),
          ("contents", "L767", "《黄蜂》（al-Dabbur）雇佣了自由艺术家绘制封面，制作漫画（图32.42），主要是针对男性读者，有时候会开一些损害女性利益的玩笑，大体上维持着一种重男轻女的态度。")],
         section=PS),

    card("C9908", "al-sayyad", "publication", "《猎人》", "al-Sayyad", "L767",
         "黎巴嫩讽刺周刊，1943年黎巴嫩独立同年创建。",
         "A satirical weekly founded in 1943, the year of Lebanese independence.",
         [("title_original", "L767", "《猎人》（al-Sayyad，创建于1943年，同年黎巴嫩独立）")],
         section=PS),

    card("C9909", "al-naqid", "publication", "《批判》", "al-Naqid", "L767",
         "大马士革流行杂志，粗体报头配有翼女祭司，亦刊取笑女性漫画。",
         "A Damascus magazine with bold masthead and winged priestess figure.",
         [("visual_features", "L767", "该杂志封面是图形报头，用粗体字书写杂志名称，并画了一个长着翅膀的女性，她的双手放在下巴下面，好像是一名神秘的女祭司。"),
          ("context", "L767", "《批判》（al-Naqid）与贝鲁特的同类杂志《黄蜂》（al-Dabbur）一样，也发布了一些取笑女性的漫画，根据不同的人物原型来表现女性，如盛气凌人的妻子形象。")],
         section=PS),

    card("C9910", "women-magazines-1920s", "publication", "面向女性杂志群", "Women's magazines of the 1920s", "L769",
         "《新女性》《黎明》等创于20年代，批判社会政治但图形无特色。",
         "Women's magazines founded in the 1920s with unremarkable graphics.",
         [("title_original", "L769", "《新女性》（Julia Dimashqiya's al-Mar'a al'jadida，创办于1921年），之后依次创办了《黎明》（Najla Abu al-Lam's al-Fajr）、《大马士革之光》（Nazik 'Abid's Nur al-Fayha'）和《闺房》（al-Khidr，创办人Afifa Fandi）。"),
          ("context", "L769", "与讽刺类周报针对大部分男性读者的定位不同，少数在20世纪20年代创办的杂志将目标群体定在女性，虽然它们对黎巴嫩的社会和政治进行了广泛的批判。"),
          ("visual_features", "L769", "《新女性》以新闻的格式发行，其封面包含两个文本框和一个报头，以及手写标题和一个女性怀抱熟睡的婴儿的形象。")],
         section=PS),

    card("C9911", "professional-magazines-1945", "concept", "1945年专业杂志", "Professional magazines of 1945", "L771",
         "1945年300多种专业杂志发行，涉文学政治女性电影，部分刊登广告。",
         "Over 300 specialized magazines launched in 1945, some carrying ads.",
         [("date", "L771", "1945 年，300 多个专业杂志在叙利亚和黎巴嫩开始发行，涉及文学、政治讽刺、女性话题和电影等各个主题。"),
          ("context", "L771", "和埃及与伊朗一样，其中一些出版物也会刊登广告，为香水、电器和护发产品等进口产品做宣传。")],
         section=PS),

    card("C9912", "plm-tourism-posters", "concept", "PLM 旅游海报", "PLM tourism posters", "L773",
         "1920—1930法国铁路等推动旅游，委任画家作平板彩色海报吸引游客。",
         "French rail and travel firms commissioned color posters for tourism.",
         [("thesis", "L773", "1920年至1930年间，法国铁路、航空公司和旅行公司推动叙利亚和黎巴嫩成为主要的旅游目的地。"),
          ("context", "L773", "他们用描绘着宁静的风景、生动的港口城市或伟大遗迹的彩色海报来吸引潜在旅游者。"),
          ("context", "L773", "在两次世界大战期间，PLM（法国铁路——巴黎到里昂和地中海）委任法国的画家和商业艺术家设计了一组平板海报。"),
          ("context", "L773", "该系列海报的想法可能来自1911年前后埃及国家铁路公司创作的描绘名胜景观的旅行海报。PLM海报在法国设计和印制，然后装船运往黎巴嫩和叙利亚发行。")],
         section=PS),

    card("C9913", "dabo-posters", "person", "达沃", "Dabo (Geoffroy d'Aboville)", "L775",
         "海报设计师，以丰富调色板加深风景色调，绘帕尔米拉巴尔夏明神庙。",
         "A poster artist whose palette deepened landscapes, including Palmyra.",
         [("contribution_scope", "L775", "海报设计师达沃(Dabo, Geoffroy d'Aboville, 生卒不详)描绘了一系列风景画，设计师用自己丰富的调色板加深了风景画的色调。"),
          ("representative_works", "L775", "在对叙利亚的帕尔米拉进行描绘时，他通过描绘戏剧性的橘色天空背景下的巴尔夏明神庙（Ba'alsamin），突出考古的地点（彩图66）。")],
         section=PS),

    card("C9914", "andre-fremond", "person", "安德烈·弗雷蒙德", "André Frémond", "L780",
         "法国海报艺术家，巴勒贝克海报绘本土小人物，加入东方主义形象。",
         "A French poster artist depicting Baalbek with local figures and Orientalism.",
         [("contribution_scope", "L780", "的其他艺术家进行海报设计，包括安德烈·弗雷蒙德（André Frémond, 1884—1965）——其为黎巴嫩巴勒贝克的考古地设计的海报与达沃（Dabo）设计的海报的不同之处在于，达沃表现的是突出背景之下巴尔夏明神庙的自身形象，而弗雷蒙德的海报描绘的是巴勒贝克包含穿着本土服装的富有特色的小人物形象，如骑着骆驼的男子，因而通过将该地视为一种原始文明，在画面中加入东方主义者的形象。")],
         section=PS),

    card("C9915", "arabian-peninsula-context", "concept", "阿拉伯半岛与也门背景", "Arabian Peninsula and Yemen context", "L784",
         "半岛多沙漠部落，1932沙特立国，1918也门王国独立于奥斯曼。",
         "A desert peninsula of tribes; Saudi Arabia formed 1932, Yemen independent 1918.",
         [("context", "L784", "阿拉伯半岛由超过100万平方公里的陆地组成，大部分是沙漠地区。那里人烟稀少，在世纪之交，阿拉伯半岛主要包含一些部落区域。"),
          ("context", "L784", "沙特阿拉伯王国将一些分散的部落聚在一起，于1932年成立了王国。"),
          ("context", "L784", "也门在1918年以前处在奥斯曼帝国的统治下，1918年奥斯曼帝国瓦解后，伊玛目·叶哈雅·穆罕穆德（Imam Yahya Muhammad）自己成立了也门王国。")],
         section=PS),

    card("C9916", "yemen-dhow-building", "concept", "也门单桅三角帆船", "Yemeni dhow building", "L786",
         "也门造船史悠久，单桅三角帆船按船体分型，命名如繁荣百合扎鲁克战舰。",
         "Yemen had a long dhow-building tradition with named boat types.",
         [("thesis", "L786", "也门主要以工业为主，但是它有着悠久的造船历史。"),
          ("context", "L786", "造船者专门制作单桅三角帆船——带有一个或几个桅杆的小型帆船。不同的单桅三角帆船因船体构造的不同分为很多种类。"),
          ("context", "L786", "对船的命名——如繁荣（boum）、百合（sanbuq）、扎鲁克（zaruq）、战舰（baghlah）等，也与拥有独特船首和船尾的单桅三角帆船有关（图32.43）。")],
         section=PS),

    card("C9917", "yemen-jewish-craftspeople", "concept", "也门犹太工匠", "Yemen's Jewish craftspeople", "L788",
         "工匠多为犹太人世代相传，铁匠最受尊敬，贝扎雷金银匠多来自也门。",
         "Jewish craftspeople dominated, with smiths most respected.",
         [("thesis", "L788", "也门的工匠主要是犹太人，他们将自己的手工艺一代代往下传。"),
          ("context", "L788", "在该区域，铁匠这个职位最受人尊敬，也门的银器匠和金器匠因为能够制造复杂的首饰和其他手工艺品而被人熟知。"),
          ("result", "L788", "在耶路撒冷贝扎雷工艺美术学校工作的金银器匠中，大部分人实际上是来自也门的犹太人。")],
         section=PS),

    card("C9918", "bahrain-crafts-and-oil", "concept", "巴林工艺与油气", "Bahrain crafts and oil", "L790",
         "巴林工匠制帆苇垫与船，半岛战前几无工业，油气造就制造业弱于油的石油国。",
         "Bahrain crafts persisted as oil created states with weak manufacturing.",
         [("context", "L790", "巴林(Bahrain)的工匠因制造船帆、用芦苇制作垫子和建造船只而闻名，其他的工匠为游牧部落文明制作所"),
          ("thesis", "L795", "与伊朗、约旦的情况一样，这里在第二次世界大战以前几乎没有工业，油气的发现逐渐蔓延至阿拉伯半岛，因此造就了一系列的石油国家，这些国家的制造业经济弱于石油产业。")],
         section=PS),

    card("C9919", "persia-qajar-modernization", "event", "波斯卡扎尔现代化", "Qajar modernization in Persia", "L799",
         "19世纪中期纳赛尔·阿丁·沙哈支持西学，首相建第一所现代大学与工艺学校。",
         "Nasser al-Din Shah backed Western science; Amir Kabir founded modern schools.",
         [("date", "L799", "波斯的现代化开始于19世纪中期，当时波斯处于卡扎尔王朝（Qajar）统治者纳赛尔·阿丁·沙哈（Nasser al-Din Shah）的统治之下。"),
          ("context", "L799", "沙哈（Nasser al-Din Shah）支持西方自然科学和教育方式，其首相埃米尔·卡比尔（Amir Kabir）建立了波斯第一所现代化大学——Dar-al Fonoun。"),
          ("context", "L799", "卡比尔（Kabir）还开办了第二所学校手工艺品工艺美术学校（Majma'-e Dar-al-Sanayeh），在那里，著名的艺术家向学生传授各种传统和现代的手工艺技巧和方法。"),
          ("result", "L799", "卡比尔也组织了多次改革和市政工程，如鼓励出口贸易、建立德黑兰集市。")],
         section=PS),

    card("C9920", "mozaffar-constitution", "event", "莫扎法立宪与分裂", "Mozaffar's constitution and Persia's partition", "L801",
         "莫扎法挥霍借款，1906同意立宪，继承者试图废宪，波斯被俄英势力分割。",
         "Mozaffar conceded a constitution in 1906 but succession struggles partitioned Persia.",
         [("context", "L801", "纳赛尔·阿-丁·沙哈（Nasser al-Din Shah）于1896年遭人暗杀，他的儿子莫扎法（Mozaffar-e-din Shah）是个无能的君主。"),
          ("cause", "L801", "波斯没有税收，从俄国两次借来的巨额贷款都被莫扎法（Mozaffar-e-din Shah）挥霍一空。"),
          ("result", "L801", "为了应对公众的不满和抗议，他在1906年同意立宪并成立议会（Majles）。"),
          ("result", "L801", "然而，在那之后，莫扎法（Mozaffar-e-din）的儿子、继承者穆罕默德（Mohammad Ali Shah）试图废除宪法，此后波斯分裂，被俄国和英国纳入自己的势力版图——阻止了君主立宪制的诞生。")],
         section=PS),
]
