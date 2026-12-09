# -*- coding: utf-8 -*-
"""第 27 章 · 第 2 批：意大利·第二未来主义（L62—L91）。

马里内蒂、巴拉、德佩罗、普兰波利尼等核心人物；只收有逐字引文支撑的真实体。
"""
import _chapter_util as U

U.CHAPTER = "ch27"
U.CHAPTER_ZH = "意大利、德国、苏联和葡萄牙"
U.VERSION = "1.4.0"
from _chapter_util import card

FU = "意大利·未来主义"

ITEMS = [
    card("C7634", "second-futurism", "concept", "第二未来主义运动", "Second Futurism", "L66",
         "一战以后由马里内蒂招募的新一代未来主义者，用以区别于战前那场广受争议的先锋派运动；成员趣味各异，与法西斯的关系也各不相同。",
         "Second Futurism, the post-war generation recruited by Marinetti.",
         [("thesis", "L66", "他们属于后来所称的“第二未来主义运动”，以区别于早期的那场广受争议的先锋派艺术运动"),
          ("context", "L66", "马里内蒂战后一直为未来主义运动招募新成员"),
          ("critique", "L111", "“第二未来主义”的参与者远比开创这场运动的少数艺术家人数要多得多，并且后期的未来主义者的趣味也各不相同")],
         section=FU, sub=""),

    card("C7635", "les-mots-en-liberte-futuriste", "publication", "《自由的未来主义的诗》", "Les Mots en Liberté Futuriste", "L66",
         "马里内蒂 1919 年出版的著作，保持其富有戏剧性的版式，但大部分内容创作于一战前和一战期间。",
         "Marinetti's 1919 volume of futurist free-word poetry.",
         [("title_original", "L66", "马里内蒂在1919年出版了他的著作《自由的未来主义的诗》（Les Mots en Liberté Futuriste）"),
          ("format", "L66", "保持了其富有戏剧性的版式，但大部分内容创作于一战前和一战期间")],
         section=FU, sub=""),

    card("C7636", "aeropittura", "term", "飞行绘画", "Aeropittura", "L66",
         "1929 年由马里内蒂推出的新未来主义宣言式展览，展出与航空相关的绘画与雕塑；未来主义对飞机与飞翔的兴趣与法西斯对飞行的兴趣如出一辙。",
         "Aeropittura, the 1929 futurist manifesto-exhibition of aviation painting.",
         [("term_original", "L66", "但马里内蒂在1929年确实举办了一场新的未来主义的宣言——“飞行绘画”展（Aeropittura）"),
          ("definition", "L66", "展出一些与航空相关的绘画和雕塑"),
          ("scope_note", "L66", "未来主义对飞机和飞翔的兴趣与法西斯对飞行的兴趣如出一辙")],
         section=FU, sub=""),

    card("C7637", "italo-balbo", "person", "伊塔诺·巴尔博", "Italo Balbo", "L66",
         "1926 年任意大利航空部长的法西斯要员，1933 年率 24 架 S-55 飞机完成罗马至芝加哥的往返飞行，成为航空宣传的象征。",
         "Italo Balbo, air minister from 1926 and leader of the 1933 Rome-Chicago formation flight.",
         [("occupation", "L66", "1926年担任航空部长的伊塔诺·巴尔博（Italo Balbo）"),
          ("contribution_scope", "L66", "他带领24架意大利S-55飞机，完成了从罗马到伊利诺伊州芝加哥“世纪成就展”的往返飞行")],
         section=FU, sub=""),

    card("C7638", "futurist-reconstruction-universe", "publication", "《世界的未来主义重建》", "Ricostruzione futurista dell'universo", "L68",
         "巴拉与德佩罗 1915 年合撰的宣言，呼吁创造适应动态世界的新物品，主张设计对象没有边界，只与梦想和希望有关。",
         "The 1915 manifesto by Balla and Depero calling for objects fit for a dynamic world.",
         [("title_original", "L68", "1915年，贾科莫·巴拉(Giacomo Balla, 1871—1958)和福尔图纳托·德佩罗（Fortunato Depero, 1892—1960）撰写了一份宣言《世界的未来主义重建》"),
          ("contents", "L68", "其中他们呼吁去创造适应一个动态世界的新物品"),
          ("bibliographic_boundary", "L82", "这种建筑和广告牌的组合与他和巴拉1915年在《世界的未来主义重建》中倡导的“动态物体”相关")],
         section=FU, sub=""),

    card("C7639", "giacomo-balla", "person", "贾科莫·巴拉", "Giacomo Balla", "L68",
         "意大利未来主义画家（1871—1958），1915—1920 年间绘制台灯、地毯、靠垫、扇子、瓷砖等草图并制作屏风、椅子和梳妆台，以木质飞机组成花朵植物构筑「人造景观」。",
         "Giacomo Balla, futurist painter who extended the idiom to furnishings and interiors.",
         [("birth_death", "L68", "贾科莫·巴拉(Giacomo Balla, 1871—1958)"),
          ("representative_works", "L70", "1915年到1920年间，巴拉绘制了许多草图，包括带图案的台灯和灯罩、地毯、靠垫、扇子和瓷砖"),
          ("contribution_scope", "L70", "他用木质飞机组成巨大的花朵和植物，来强调他和德佩罗的“人造景观”的概念")],
         section=FU, sub=""),

    card("C7640", "fortunato-depero", "person", "福尔图纳托·德佩罗", "Fortunato Depero", "L68",
         "意大利未来主义艺术家（1892—1960），未来主义阵营中第一位专任广告艺术家；创办「德佩罗艺术之家」，以字体建筑与螺钉装订书籍把未来主义理念做成实物。",
         "Fortunato Depero, futurist artist and the movement's first dedicated advertising designer.",
         [("occupation", "L91", "德佩罗是第一位专门担任广告艺术家的未来主义者"),
          ("contribution_scope", "L68", "对巴拉和德佩罗而言，所做之事并无边界"),
          ("representative_works", "L75", "德佩罗在法西斯时期是这两者中比较活跃的一位")],
         section=FU, sub=""),

    card("C7641", "casa-darte-depero", "institution", "德佩罗艺术之家", "Casa d'Arte Depero", "L75",
         "德佩罗 1919 年在故乡罗韦雷托创办的工坊，仿巴拉「艺术之家」模式，生产限量家具、玩具、挂毯、枕头与衣服，由妻子带一队妇女编织、另一队男人制作家具与木玩具。",
         "Depero's Casa d'Arte in Rovereto, modelled on Balla's Casa d'Arte.",
         [("official_name", "L75", "1919年在他的家乡——罗韦雷托，他创办了他的“德佩罗艺术之家”"),
          ("institution_type", "L75", "类似巴拉的“艺术之家”（Casa d'Arte）"),
          ("collections", "L75", "德佩罗设计一次性或使用次数有限的家具、玩具、挂毯、枕头和衣服")],
         section=FU, sub=""),

    card("C7642", "depero-futurista", "publication", "《德佩罗未来主义》", "Depero Futurista", "L77",
         "1927 年德佩罗与飞行员阿扎瑞合作出版的广告平面设计著作，不用普通装订，页面与封面以两颗螺钉和螺母固定，以实物形式表达未来主义理念。",
         "Depero Futurista, the bolted 1927 volume of Depero's advertising work.",
         [("title_original", "L77", "出版了一本他的广告平面设计的著作《德佩罗未来主义》"),
          ("format", "L77", "这本书没有采用普通装订，页面和封面用两颗螺钉和螺母订起来"),
          ("contents", "L77", "将这本书的未来主义理念以实物的形式表达出来")],
         section=FU, sub=""),

    card("C7644", "hotel-devil", "building", "魔鬼酒店", "Hotel Devil", "L77",
         "罗马的酒店，德佩罗为其做狂野的装饰设计，按但丁《神曲》设地狱、炼狱、天堂三个主题房间。",
         "The Rome hotel for which Depero designed three Dantean theme rooms.",
         [("official_name", "L77", "他为罗马的“魔鬼酒店”所做的狂野的装饰设计"),
          ("structure", "L77", "他根据但丁的叙事诗《神曲》，设计了三个主题房间，分别为地狱、炼狱和天堂"),
          ("building_type", "L77", "除了设计物品，德佩罗偶尔也做室内设计")],
         section=FU, sub=""),

    card("C7645", "campari", "institution", "堪培利公司", "Campari", "L77",
         "生产开胃酒与其他饮料的意大利公司，长期委托德佩罗以抽象形象和装饰设计古怪广告，是未来主义进入商业广告的重要客户。",
         "Campari, the aperitif firm that commissioned Depero's eccentric advertisements.",
         [("official_name", "L77", "特别是生产开胃酒和其他饮料的堪培利公司（Campari）"),
          ("collections", "L77", "他为他们设计了许多使用抽象形象和装饰的古怪广告"),
          ("institution_type", "L82", "虽然德佩罗为堪培利（Campari）提出了相似的建议，但并没有实现")],
         section=FU, sub=""),

    card("C7646", "bestetti-treves-pavilion", "work", "贝斯提尼、图米内利和特里尔出版社展厅", "Bestetti, Tuminelli & Treves pavilion", "L82",
         "德佩罗 1927 年为第 3 届蒙扎双年展设计的出版社展厅，被称为「字体建筑」的典型：巨大三维字母拼出社名，每侧由字母组成柱子重复立面。",
         "Depero's 1927 Monza pavilion of giant three-dimensional letters.",
         [("title_original", "L82", "德佩罗最耗费心力的广告项目是1927年为贝斯提尼、图米内利和特里尔（Bestetti, Tuminelli & Treves）出版社设计的展厅"),
          ("creator", "L82", "是德佩罗所称的“字体建筑”的典型例子"),
          ("visual_features", "L82", "这个小建筑上贴着巨大的三维字母，拼出出版社的名字")],
         section=FU, sub=""),

    card("C7647", "tipografia-architettura", "term", "字体建筑", "typographic architecture", "L82",
         "德佩罗自创的术语，指以三维字母充当建筑构件、把广告牌与建筑合为一体的做法，后来影响了法西斯政府若干建筑的立面处理。",
         "Depero's 'typographic architecture', in which letters become building elements.",
         [("term_original", "L82", "德佩罗所称的“字体建筑”"),
          ("definition", "L82", "德佩罗在建筑内继续使用字体的建筑方式"),
          ("scope_note", "L82", "蒙扎展厅却似乎影响了后来为法西斯政府设计的一些建筑，它们的立面上使用了巨大三维字母")],
         section=FU, sub=""),

    card("C7648", "pipo-rizzo", "person", "皮波·里佐", "Pipo Rizzo", "L84",
         "未来主义设计师（1897—1934），把未来主义理念带到西西里巴勒莫，在自己的「艺术之家」组织团队制作家具、装饰品、时装与广告，1923—1930 年间在蒙扎与米兰展出。",
         "Pipo Rizzo, who carried futurism to Palermo.",
         [("birth_death", "L84", "其中有皮波·里佐（1897—1934）"),
          ("contribution_scope", "L84", "他将未来主义的理念往南带去了西西里的巴勒莫"),
          ("representative_works", "L84", "这个工作室的作品不仅在本地，也在蒙扎和米兰的一些大型装饰艺术和设计展上展出")],
         section=FU, sub=""),

    card("C7649", "tullio-dalbisola", "person", "图立诺·D.奥比索拉", "Tullio d'Albisola", "L86",
         "诗人、辩论家兼艺术家（1899—1971），在父亲创办的马佐蒂之家设计未来主义陶瓷，创造「航空陶瓷」一词，1938 年与马里内蒂合出《未来主义陶瓷宣言》。",
         "Tullio d'Albisola, futurist ceramicist at the Mazzotti works.",
         [("birth_death", "L86", "图立诺·D.奥比索拉（1899—1971）"),
          ("contribution_scope", "L86", "他父亲创建的陶瓷厂“马佐蒂之家”设计和制造未来主义陶瓷作品"),
          ("representative_works", "L86", "1938年他和马里内蒂一起出版了《未来主义陶瓷宣言》")],
         section=FU, sub=""),

    card("C7650", "mazzotti-house", "institution", "马佐蒂之家", "Mazzotti House", "L86",
         "奥比索拉家族在奥比索拉小镇的陶瓷厂，1920 年代末起生产未来主义陶瓷，1930 年代迁址后邀请米诺·罗索、布鲁诺·莫那、法尔法等设计师供稿。",
         "The Mazzotti ceramics works producing futurist wares.",
         [("official_name", "L86", "他父亲创建的陶瓷厂“马佐蒂之家”"),
          ("active_period", "L86", "从20世纪30年代开始，马佐蒂工厂搬迁新址"),
          ("collections", "L86", "奥比索拉邀请了其他一些未来主义设计师为工厂设计可生产的陶瓷制品")],
         section=FU, sub=""),

    card("C7651", "aeroceramics", "term", "航空陶瓷", "aeroceramics", "L86",
         "奥比索拉自创的术语，指以飞机图案装饰的未来主义陶瓷制品；这类作品使相关设计师被称为「飞机未来主义者」。",
         "Aeroceramics, d'Albisola's term for futurist ceramics decorated with aircraft motifs.",
         [("term_original", "L86", "他创造了“航空陶瓷”（aeroceramics）这个词语"),
          ("definition", "L86", "马佐蒂工厂制造的一些未来主义陶瓷制品装饰着飞机的图案，因此人们将他们称为“飞机未来主义者”"),
          ("scope_note", "L86", "他试图以他的作品挑战更传统的塞夫尔和威尼斯陶瓷")],
         section=FU, sub=""),

    card("C7653", "futurism-and-commodity-design", "concept", "未来主义与商品设计的错位", "futurism and commodity design", "L68",
         "未来主义装饰器物美学趣味非凡，却对商品设计影响甚微：迷恋机器成为风格而非实际，多数家具与装饰品实为手工制作，其真正影响力落在平面设计领域。",
         "The paradox that futurist objects were hand-made and barely touched commodity design.",
         [("thesis", "L68", "最终，未来主义对机器的迷恋成为一种风格而非实际"),
          ("context", "L68", "矛盾的是，大多数他们完成的家具作品和装饰品都是手工制作的"),
          ("influence", "L91", "未来主义装饰器物具有非凡的美学趣味，但对商品设计影响甚微")],
         section=FU, sub=""),
]
