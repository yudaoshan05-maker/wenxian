# -*- coding: utf-8 -*-
"""第 27 章 · 第 1 批：意大利·法西斯主义与宣传机构（L8—L60）。

人工精读：只收有逐字引文支撑、可指称的真实体；句子碎片、图注不建卡。
已存在卡（benito-mussolini、marcello-nizzoli）不重复建卡，留待关系层引用。
"""
import _chapter_util as U

U.CHAPTER = "ch27"
U.CHAPTER_ZH = "意大利、德国、苏联和葡萄牙"
U.VERSION = "1.4.0"
from _chapter_util import card

IT = "意大利"
FA = "意大利·法西斯主义"

ITEMS = [
    card("C7612", "fascist-bundle", "term", "法西斯束棒", "fasces", "L26",
         "法西斯政权的党徽，由一束榆木或桦木杆与一把斧子构成，源出古罗马扈从所携带的权力象征，在法西斯时代被用于几乎一切物品与建筑立面。",
         "The fasces, the bundle of rods and an axe adopted as the Fascist emblem.",
         [("term_original", "L26", "他将法西斯束棒作为党徽，那是一束榆木或桦木杆和一把斧子"),
          ("definition", "L28", "这些“束棒”在法西斯主义时代是无处不在的"),
          ("scope_note", "L26", "罗马士兵最早称之为扈从（lictors），携带它作为组织和权力的象征")],
         section=FA, sub=""),

    card("C7613", "blackshirts", "term", "黑衫军", "Blackshirts", "L20",
         "墨索里尼准军事部队的俗称，因所穿黑衣得名，与十九世纪意大利统一运动中加里波第追随者的红衣相对。",
         "The Blackshirts, Mussolini's paramilitary squads named after their black uniforms.",
         [("term_original", "L20", "他们以所穿的黑衣服得名"),
          ("definition", "L43", "（Blackshirts）"),
          ("related_terms", "L20", "那使他们有别于19世纪60年代曾为意大利统一而战斗的朱塞佩·加里波第（Giuseppe Garibaldi）的追随者所穿的红衣服")],
         section=FA, sub=""),

    card("C7614", "il-popolo-ditalia", "publication", "《意大利人民》", "Il Popolo d'Italia", "L24",
         "墨索里尼 1914 年创办的报纸，法西斯掌权后成为政权宣传的主要喉舌，报社另出法西斯年鉴与周刊。",
         "Il Popolo d'Italia, the newspaper Mussolini founded in 1914 and turned into the regime's mouthpiece.",
         [("title_original", "L24", "1914年他创建了自己的报纸《意大利人民》(Il Popolo d'Italia)"),
          ("publisher", "L24", "报社也出版一本法西斯主义年鉴"),
          ("contents", "L24", "这份报纸成为法西斯政权宣传的主要喉舌")],
         section=FA, sub="periodical"),

    card("C7615", "la-rivista-illustrata", "publication", "《意大利人民画报》", "La Rivista Illustrata del Popolo d'Italia", "L24",
         "《意大利人民》报社出版的周刊，封面由当时意大利最优秀的现代插画家与设计师绘制，是法西斯宣传图像的重要载体。",
         "La Rivista Illustrata del Popolo d'Italia, the illustrated weekly whose covers were made by Italy's leading modern designers.",
         [("title_original", "L24", "《意大利人民画报》（La Rivista Illustrata del Popolo d'Italia）"),
          ("contents", "L24", "它的封面由意大利最优秀的现代插画家、设计师创作"),
          ("author", "L24", "其中包括桑迪·沙文斯基（Xanti Schawinsky）、福尔图纳托·德佩罗（Fortunato Depero）")],
         section=FA, sub="periodical"),

    card("C7616", "opera-nazionale-balilla", "institution", "法西斯青年志愿者", "Opera Nazionale Balilla", "L43",
         "受法西斯政党控制的青少年组织，成员着专门设计的制服（短裤、黑衣与带流苏的黑帽），政权为该组织炮制了大量出版物。",
         "The Opera Nazionale Balilla, the Fascist youth organisation under party control.",
         [("official_name", "L43", "“法西斯青年志愿者”（Opera Nazionale Balilla）"),
          ("parent_institution", "L43", "他们是受法西斯政党控制的"),
          ("collections", "L43", "政权为青年志愿者组织炮制了很多出版物")],
         section=FA, sub=""),

    card("C7617", "fascist-youth-publication", "publication", "《法西斯青年》", "Fascist Youth", "L43",
         "法西斯政权为青年组织出版的刊物，封面由多位知名设计师以当代风格设计，是政权向少年群体输送意识形态的样本。",
         "The regime's youth publication, whose covers were designed by well-known designers in a contemporary idiom.",
         [("title_original", "L43", "政府还出版了《法西斯青年》"),
          ("contents", "L43", "它的封面是由许多知名设计师设计的，具有当代风格")],
         section=FA, sub="periodical"),

    card("C7618", "cv-testi", "person", "C. V. 泰斯提", "C. V. Testi", "L45",
         "生卒不详的法西斯宣传海报设计师，1933 年所作宣传罗马法西斯革命展的海报以三名方下巴军团战士与强对角构图著称。",
         "C. V. Testi, designer of the 1933 poster advertising the Fascist Revolution exhibition.",
         [("occupation", "L45", "C. V. 泰斯提（C. V. Testi，生卒不详）1933年的一张宣传罗马法西斯革命展的海报就是典型代表"),
          ("contribution_scope", "L45", "三名被称为罗马军团的战士的有方下巴的军国主义分子"),
          ("representative_works", "L45", "这种强烈的对角构图是许多法西斯招贴和出版物的常用构图方式")],
         section=FA, sub=""),

    card("C7619", "attilio-calzavera", "person", "安提里奥·卡泽瓦若", "Attilio Calzavera", "L47",
         "意大利设计师（1901—1952），1932 年起与公共工程部合作十余年，把先锋派元素与法西斯的强制语言结合，为该部设计出版物与展览。",
         "Attilio Calzavera, the designer who worked for the Ministry of Public Works from 1932.",
         [("birth_death", "L47", "安提里奥·卡泽瓦若（Attilio Calzavera, 1901—1952）"),
          ("contribution_scope", "L47", "他从1932年开始与公共工程部合作"),
          ("representative_works", "L47", "他设计的出版物和展览，将先锋派元素与强制性的法西斯语言结合在一起")],
         section=FA, sub=""),

    card("C7620", "public-works-1922-1932", "work", "《公共工程 1922—1932》", "Public Works 1922-1932", "L47",
         "卡泽瓦若为公共工程部设计的长篇报告，记录法西斯执政十年完成的工程项目；封面以罗马数字 X 充当承托年代数字的建筑体。",
         "Calzavera's report volume on the public works of the regime's first decade.",
         [("title_original", "L47", "他在出版物设计中最重要的成就是一篇长篇报告《公共工程1922—1932》"),
          ("creator", "L47", "其中记录了10年中法西斯政府完成的工程项目"),
          ("visual_features", "L47", "卡泽瓦若用罗马数字10（X）作为建筑物，支撑起这10年间包含的年代数字")],
         section=FA, sub=""),

    card("C7621", "mostra-rivoluzione-fascista", "event", "法西斯革命展", "Mostra della Rivoluzione Fascista", "L52",
         "1932 年在罗马举办的大型展览，纪念法西斯执政第一个十年，为后续政治展览确立了规模与风格基础。",
         "The 1932 exhibition in Rome marking the first decade of Fascist rule.",
         [("date", "L52", "1932年在罗马举办的“法西斯革命展”，它为后来的展览制定了规模和风格的基础"),
          ("cause", "L52", "它的目的是通过歌颂“罗马游行”和此后的几年历史，纪念法西斯执政的第一个十年"),
          ("result", "L60", "这次展览取得了巨大的成功，推进了许多其他政治和经济展览")],
         section=FA, sub=""),

    card("C7622", "dino-alfieri", "person", "迪诺·阿尔菲里", "Dino Alfieri", "L52",
         "法西斯政治家（1886—1966），法西斯革命展的主管与首席设计师，后任新闻和宣传部副部长、人民文化部部长。",
         "Dino Alfieri, Fascist politician and chief designer of the 1932 exhibition.",
         [("birth_death", "L52", "迪诺·阿尔菲里（Dino Alfieri, 1886—1966）"),
          ("contribution_scope", "L52", "这位法西斯政治家后来成为新闻和宣传部副部长"),
          ("occupation", "L52", "以及后来的人民文化部部长")],
         section=FA, sub=""),

    card("C7623", "giuseppe-terragni", "person", "朱赛普·特拉尼", "Giuseppe Terragni", "L54",
         "意大利建筑师（1904—1943），理性主义运动代表人物、七人组成员；为法西斯革命展设计 1922 年展厅，1932 年设计科莫法西斯公寓。",
         "Giuseppe Terragni, Rationalist architect and member of Gruppo 7.",
         [("birth_death", "L54", "朱赛普·特拉尼（Giuseppe Terragni，1904—1943）"),
          ("contribution_scope", "L54", "他常与新兴的理性主义运动联系在一起"),
          ("representative_works", "L54", "他设计的1922年展厅中，戏剧化地展现了法西斯主义者接管政权之前的一些事件")],
         section=FA, sub=""),

    card("C7624", "hall-of-the-chorus", "work", "大集会", "Hall of the Chorus", "L56",
         "特拉尼为法西斯革命展设计的标志性三维墙结构：以巨大飞机螺旋桨为骨架，叶片覆满大众集会照片，背景是数以百计行法西斯致敬礼的石膏手臂。",
         "Terragni's three-dimensional wall of propellers and plaster arms in the 1932 exhibition.",
         [("title_original", "L56", "他的标志性设计是一堵被命名为“大集会”的三维墙结构"),
          ("creator", "L56", "它以几个巨大的飞机螺旋桨为特色，螺旋桨的叶片上覆盖着大众集会的照片"),
          ("what_it_encodes", "L56", "它们代表了“法西斯的崛起”")],
         section=FA, sub=""),

    card("C7625", "mario-sironi", "person", "马里奥·西罗尼", "Mario Sironi", "L58",
         "意大利画家（1885—1961），保守的「20 世纪艺术运动」领袖，为法西斯革命展创作「法斯克画廊」，并在 ISIA 任教。",
         "Mario Sironi, painter and leader of the Novecento movement.",
         [("birth_death", "L58", "画家马里奥·西罗尼（Mario Sironi, 1885—1961）"),
          ("occupation", "L58", "“法斯克画廊”由保守的“20世纪艺术运动”（Novecento Art Movement）的领袖"),
          ("contribution_scope", "L119", "广告和招贴设计是这所学校的优势专业，因为其教员包括福尔图纳托·德佩罗、马赛罗·尼佐里（Marcello Nizzoli, 1887—1969）以及马里奥·西罗尼（Mario Sironi, 1885—1961）")],
         section=FA, sub=""),

    card("C7626", "adalberto-libera", "person", "阿戴尔博托·里贝拉", "Adalberto Libera", "L58",
         "意大利理性主义建筑师（1903—1963）、七人组成员，与德尔·瑞兹合作设计法西斯革命展的现代主义立面，该立面以四根巨型程式化束棒为特征。",
         "Adalberto Libera, Rationalist architect of the exhibition's modernist facade.",
         [("birth_death", "L58", "阿戴尔博托·里贝拉（Adalberto Libera, 1903—1963）"),
          ("contribution_scope", "L58", "里贝拉和马里奥·德尔·瑞兹（Mariodel Renzi, 1897—1967）一起，还设计了这座展馆的现代主义立面"),
          ("representative_works", "L58", "它以四个巨大的程式化的束棒为特点，还伴着古典立柱以及拼出展览名称的巨大三维立体字母")],
         section=FA, sub=""),

    card("C7627", "mariodel-renzi", "person", "马里奥·德尔·瑞兹", "Mariodel Renzi", "L58",
         "意大利建筑师（1897—1967），与里贝拉合作设计法西斯革命展主立面的巨型束棒构图。",
         "Mariodel Renzi, co-architect of the exhibition's facade.",
         [("birth_death", "L58", "马里奥·德尔·瑞兹（Mariodel Renzi, 1897—1967）"),
          ("occupation", "L58", "一起，还设计了这座展馆的现代主义立面")],
         section=FA, sub=""),

    card("C7628", "minculpop", "institution", "流行文化部", "Minculpop", "L34",
         "1937 年建立的意大利全面宣传部门，合并此前各宣传办公室，首次从负面审核转向在社会生活各方面积极宣传法西斯理论。",
         "Minculpop, the Ministry of Popular Culture created in 1937.",
         [("official_name", "L34", "叫作“流行文化部”（Minculpop）"),
          ("active_period", "L34", "直到1937年，他的政府才建立了一个职能全面的宣传部门"),
          ("institution_type", "L34", "它合并了以前的各个宣传办公室")],
         section=FA, sub=""),

    card("C7629", "mussolini-forum", "building", "墨索里尼论坛", "Mussolini Forum", "L32",
         "法西斯政权试图借以恢复罗马旧日辉煌的宏伟建筑工程，是罗马成为法西斯活动中心的物质标志。",
         "The Mussolini Forum, the monumental building project meant to revive Roman glory.",
         [("official_name", "L32", "例如墨索里尼论坛（Mussolini Forum）"),
          ("building_type", "L32", "建筑师也试图通过宏伟的工程恢复早期的辉煌")],
         section=FA, sub=""),

    card("C7630", "roman-cult-of-fascism", "concept", "罗马式崇拜", "Roman cult", "L30",
         "法西斯主义借古罗马礼制自我合法化的一套仪式与符号实践：以「领袖」比附恺撒，用罗马致敬礼取代握手，改用罗马数字与法西斯历纪年。",
         "The Fascist cult of Rome, ritualising the regime as the revival of the Roman Empire.",
         [("thesis", "L30", "他支持一种罗马式的邪教，试图通过它将法西斯定义为能恢复罗马帝国旧时荣耀的政党"),
          ("constitutive_terms", "L30", "他们推崇罗马帝国的致敬仪式，用它取代了握手"),
          ("context", "L30", "1922年后多年使用罗马数字计数，并用e.f.（法西斯历）替代了传统的公元（a.d.）")],
         section=FA, sub="ideology"),

    card("C7631", "dennis-doordan", "person", "丹尼斯·道丹", "Dennis Doordan", "L26",
         "设计史学者，指出束棒在法西斯时代无处不在，并将法西斯宣传符号与德国建筑立面的「卍」标志并置比较。",
         "Dennis Doordan, design historian writing on Fascist symbolism.",
         [("occupation", "L26", "历史学家丹尼斯·道丹（Dennis"),
          ("contribution_scope", "L28", "Doordan）指出，这些“束棒”在法西斯主义时代是无处不在的"),
          ("representative_works", "L155", "历史学家丹尼斯·多丹（Dennis Doordan）指出，无论是未来主义者不断将手工艺生产作为其创意物品的来源")],
         section=FA, sub=""),

    card("C7632", "falasca-zamponi", "person", "西莫尼卡·法拉斯卡-赞波尼", "Simonetta Falasca-Zamponi", "L32",
         "历史学家，把法西斯主义与罗马帝国联系起来，认为墨索里尼要说服人民相信这场运动是意大利历史的必然结果。",
         "Simonetta Falasca-Zamponi, historian of Fascist political symbolism.",
         [("occupation", "L32", "历史学家西莫尼卡·法拉斯卡-赞波尼（Simonetta Falasca-Zamponi）将法西斯主义和罗马帝国联系起来"),
          ("contribution_scope", "L32", "认为墨索里尼想要说服人民，这场运动是意大利历史的必然结果")],
         section=FA, sub=""),

    card("C7633", "fascist-exhibitions-after-1935", "concept", "法西斯政治展览序列", "Fascist political exhibitions", "L60",
         "1932 年法西斯革命展成功后衍生的一批政治与经济展览（1934 航空展、1937 罗马奥古斯丁展、1942 种族展）；1935 年后官方展览中现代主义渐被排除，但先锋派展陈技巧仍服务于宣传。",
         "The series of political exhibitions that followed the 1932 success.",
         [("thesis", "L60", "其中有1934年的“航空展”、1937年的“罗马奥古斯丁展”以及1942年的“种族展”"),
          ("context", "L60", "1935年后，现代主义建筑和设计在官方的法西斯展览和展览举办的建筑物中很少见到"),
          ("influence", "L60", "展览自身的设计中，先锋派的技巧仍可以用来服务于政治宣传的目的")],
         section=FA, sub=""),
]
