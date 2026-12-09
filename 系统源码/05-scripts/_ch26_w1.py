# -*- coding: utf-8 -*-
"""第 26 章 · 第 1 批：斯堪的纳维亚·瑞典（简介与瑞典设计体系，L5—L60）。

人工精读：只收有 ≥2 处逐字引文支撑、可指称的真实体；句子碎片不建卡。
已存在卡（deutscher-werkbund、hermann-muthesius、gustavsberg、josef-frank、
alvar-aalto、ericsson、axel-wenner-gren）不重复建卡，留待关系层引用。
"""
import _chapter_util as U

U.CHAPTER = "ch26"
U.CHAPTER_ZH = "斯堪的纳维亚"
U.VERSION = "1.4.0"
from _chapter_util import card

SE = "瑞典"

ITEMS = [
    card("C7455", "folkhemmet", "concept", "人民之家", "Folkhemmet", "L9",
         "瑞典社会民主党 1930 年代改革项目的核心表述，把瑞典社会界定为可以照顾全体民众需求的「人民之家」，由时任总理汉森首次提出。",
         "Folkhemmet, the 'people's home' framing of Sweden's 1930s social reform programme.",
         [("thesis", "L9", "瑞典30年代的改革项目可以用“人民之家”（Folkhemmet）这一术语进行阐述"),
          ("context", "L9", "它把瑞典社会定义为一个可以照顾民众需求的人民之家"),
          ("influence", "L9", "该术语由当时的总理佩尔·阿尔宾·汉森（Per Albin Hansson）首次提出")],
         section=SE, sub=""),

    card("C7456", "svenska-slojdforeningen", "institution", "瑞典手工艺与设计协会", "Svenska Slöjdföreningen", "L13",
         "瑞典推动设计与工业结合的核心组织；受德意志制造联盟影响重新定位，1917 年办展把良好设计带给工人阶级，并与家具厂商合作量产。",
         "The Swedish Society of Crafts and Design, the central body linking designers to industry between the wars.",
         [("official_name", "L13", "瑞典手工艺与设计协会（Svenska Slojdföreningen）"),
          ("description", "L17", "1917年，瑞典手工艺与设计协会在斯德哥尔摩举办的当地的展览会中，发起了一场将良好的设计带给工人阶级的讨论"),
          ("related_terms", "L54", "瑞典的工艺与设计还会与例如AB瑞典家具厂（AB Svenska Möbelfabrikerna）等家具制造商进行业务合作，从而大规模生产大众的高品质家具")],
         section=SE, sub=""),

    card("C7457", "erik-wettergren", "person", "艾瑞克·韦特格伦", "Erik Wettergren", "L13",
         "协会秘书、批评家（1883—1961），与艺术史家波尔森共同促成瑞典工业与年轻设计师之间的合作。",
         "Erik Wettergren, critic and secretary of the Swedish Society of Crafts and Design.",
         [("occupation", "L13", "协会秘书是批评家艾瑞克·韦特格伦（Erik Wettergren, 1883—1961）"),
          ("contribution_scope", "L13", "他与在瑞典国家博物馆工作的艺术史家格雷格尔·波尔森（Gregor Paulsson, 1889—1977）一起，致力于促进瑞典工业与试图创造适应规模化生产的现代审美的年轻设计师之间的合作")],
         section=SE, sub=""),

    card("C7458", "gregor-paulsson", "person", "格雷格尔·波尔森", "Gregor Paulsson", "L13",
         "瑞典设计改革的核心推动者（1889—1977），1920—1933 年任协会会长，1919 年著《更多美好的日用物品》，主张以批量化实现人人共享的工业美学。",
         "Gregor Paulsson, the leading reformer of Swedish design and author of Vackrare vardagsvara (1919).",
         [("associated_institutions", "L13", "从1916年加入瑞典手工艺与设计协会起至30年代均是该协会的核心成员"),
          ("contribution_scope", "L13", "波尔森在1920至1933年间任协会会长并在1920至1934年编辑其期刊《瑞典手工艺和设计协会杂志》（Svenska Slojdföreningens Tidskrift）"),
          ("influence", "L15", "波尔森认为，艺术家先创建美的形式，这种美的形式通过批量化生产可以使人人共享")],
         section=SE, sub=""),

    card("C7459", "ellen-key", "person", "艾伦·凯", "Ellen Key", "L13",
         "早期瑞典设计改革者（1849—1926），1899 年小册子《每个人的美丽》论证道德与美学密切相关，认为提高大众品位可带来社会变革。",
         "Ellen Key, early Swedish reformer whose pamphlet Skönhet åt alla (1899) tied aesthetics to morality.",
         [("birth_death", "L13", "Ellen Kay, 1849—1926"),
          ("contribution_scope", "L13", "艾伦在她1899年出版的小册子《每个人的美丽》（Skönhet at alla）中论证了道德和美学是密切相关的"),
          ("influence", "L13", "凯认为提高大众的品位及提高大众设计的标准有助于带来社会变革")],
         section=SE, sub=""),

    card("C7460", "gunnar-asplund", "person", "冈纳·阿斯普朗德", "Gunnar Asplund", "L17",
         "瑞典建筑师（1885—1940），1925 年巴黎博览会瑞典馆陈设与 1930 年斯德哥尔摩博览会主体结构的设计者；作品介于民族浪漫主义与现代主义之间。",
         "Gunnar Asplund, Swedish architect of the 1925 Paris pavilion interiors and the 1930 Stockholm exhibition.",
         [("occupation", "L17", "著名的瑞典建筑师和设计师冈纳·阿斯普朗德（Gunar Asplund, 1885—1940）"),
          ("representative_works", "L32", "由建筑师冈纳·阿斯普朗德（1885—1940）设计的昂贵的成套家具"),
          ("contribution_scope", "L80", "建筑师冈纳·阿斯普朗德设计了其主体结构，包括玻璃墙壁、屋顶花园和平坦的展览大厅")],
         section=SE, sub=""),

    card("C7461", "carl-malmsten", "person", "卡尔·玛姆斯登", "Carl Malmsten", "L17",
         "瑞典家具设计师（1888—1972），“传统主义者”的领袖，捍卫个体工匠地位，1925 年瑞典馆陈设其传统椅子。",
         "Carl Malmsten, Swedish furniture designer and leader of the 'tradis' traditionalists.",
         [("occupation", "L17", "卡尔·玛姆斯登（Carl Malmsten, 1888—1972）"),
          ("representative_works", "L32", "其间的陈设是卡尔·玛姆斯登（1888—1972）设计的传统椅子"),
          ("contribution_scope", "L78", "在家具设计师卡尔·玛姆斯登的领导下，“传统主义者”纷纷站出来捍卫个体工匠的地位")],
         section=SE, sub=""),

    card("C7462", "orrefors", "institution", "奥列佛玻璃厂", "Orrefors", "L17",
         "瑞典玻璃厂，1916 年聘戈特、1917 年聘哈尔德为驻厂艺术家，其玻璃器在 1925 年巴黎国际装饰艺术博览会获金牌。",
         "Orrefors, the Swedish glassworks that hired Gate and Hald as resident artists.",
         [("official_name", "L17", "玻璃制造商奥列佛（Orrefors）"),
          ("active_period", "L23", "奥列佛玻璃厂在1916年聘请了西蒙·戈特（Simon Gate, 1883—1945），在1917年聘请了爱德华·哈尔德（Edward Hald, 1883—1980）"),
          ("description", "L32", "奥列佛工厂由戈特和哈尔德设计的玻璃器具大受欢迎，在1925年法国国际艺术和装饰博览会上获得一枚金牌")],
         section=SE, sub=""),

    card("C7463", "wilhelm-kage", "person", "威廉·科格", "Wilhelm Käge", "L19",
         "前海报设计师（1889—1960），1917 年入古斯塔夫斯贝里陶瓷厂，设计平民价成套餐具“蓝色百合”，1933 年又作布拉格提卡系列。",
         "Wilhelm Käge, designer of the affordable Blue Lily service and later the Praktika range at Gustavsberg.",
         [("occupation", "L19", "威廉·科格（Wilhelm Käge, 1889—1960），前海报设计师，1917年加入古斯塔夫斯贝里陶瓷厂"),
          ("representative_works", "L19", "在这一年设计了平民价格的成套餐具，带三种不同类型的装饰，名为“蓝色百合”"),
          ("contribution_scope", "L80", "在这次展览以及之后那几年此类商品的翘楚要数威廉·科格在1933年为古斯塔夫斯贝里地区设计的布拉格提卡（Praktika）陶器制品")],
         section=SE, sub=""),

    card("C7464", "blue-lily-service", "work", "蓝色百合餐具", "Blue Lily service", "L19",
         "科格 1917 年为古斯塔夫斯贝里设计的平民价成套餐具，蓝花与蓝边施于白地，被设想为工人阶级买得起的良好设计。",
         "Käge's Blue Lily service (1917), an inexpensive tableware aimed at the working class.",
         [("title_original", "L19", "名为“蓝色百合”"),
          ("visual_features", "L19", "餐具以科格式的蓝色花朵和边（设计在白色平素的地面上）为特征"),
          ("what_it_encodes", "L19", "它的价格足够低以使之成为工人阶级人人皆知的产品")],
         section=SE, sub=""),

    card("C7465", "swedish-design-exhibition-1917", "event", "1917 年协会斯德哥尔摩展览", "Swedish Society exhibition, 1917", "L17",
         "协会在斯德哥尔摩举办的本土博览会，以廉价室内陈设与 23 例小公寓样板间，把良好设计推向工人阶级。",
         "The 1917 Stockholm exhibition of the Swedish Society of Crafts and Design.",
         [("date", "L17", "1917年，瑞典手工艺与设计协会在斯德哥尔摩举办的当地的展览会"),
          ("associated_works", "L21", "协会之前举行的本土博览会，有着廉价的室内装饰品和高质量的工业化生产的产品"),
          ("result", "L21", "组织者们准备有大量的作品去展示为小公寓设计的23例样板间")],
         section=SE, sub=""),

    card("C7466", "simon-gate", "person", "西蒙·戈特", "Simon Gate", "L23",
         "瑞典画家（1883—1945），1916 年入奥列佛玻璃厂，创“圣杯”套色切割技法，偏好新古典深浮雕。",
         "Simon Gate, Swedish painter at Orrefors and originator of the Graal technique.",
         [("occupation", "L23", "西蒙·戈特（Simon Gate, 1883—1945）"),
          ("contribution_scope", "L23", "戈特形成了一种被称作“圣杯”（Graal）类型的方法"),
          ("representative_works", "L23", "戈特喜欢新古典风格的物品，大部分制作成深浮雕的形式")],
         section=SE, sub=""),

    card("C7467", "edward-hald", "person", "爱德华·哈尔德", "Edward Hald", "L23",
         "瑞典画家（1883—1980），曾在巴黎从马蒂斯学习，1917 年入奥列佛，以持火炬的男女形象装饰玻璃。",
         "Edward Hald, Swedish painter at Orrefors, formerly a pupil of Matisse.",
         [("occupation", "L23", "爱德华·哈尔德（Edward Hald, 1883—1980）"),
          ("contribution_scope", "L23", "哈尔德描绘出手持火炬的男性和女性形象"),
          ("education", "L23", "哈尔德曾在巴黎跟亨利·马蒂斯学习过")],
         section=SE, sub=""),

    card("C7468", "graal-technique", "term", "“圣杯”技法", "Graal technique", "L23",
         "奥列佛玻璃厂的套色玻璃装饰技法：在彩色玻璃上切割形状后加热，再覆一层透明水晶，使图案嵌于玻璃层内。",
         "Graal, the Orrefors technique of cutting coloured glass then casing it in clear crystal.",
         [("term_original", "L23", "“圣杯”（Graal）"),
          ("definition", "L23", "包括从有着一个光洁表面的彩色玻璃上切割形状，然后加热玻璃，并覆盖一层清澈透明的水晶"),
          ("scope_note", "L23", "两人都创新了绘画，然后把绘画加工在热熔玻璃层里面")],
         section=SE, sub=""),

    card("C7469", "senna-chair", "work", "赛纳椅", "Senna chair", "L32",
         "阿斯普朗德为 1925 年巴黎博览会瑞典馆设计的成套家具中的椅子，红木、皮革与象牙制成，形态近于民族浪漫主义。",
         "Asplund's Senna chair (1925), rosewood, leather and ivory.",
         [("title_original", "L32", "赛纳椅（Senna）"),
          ("medium", "L32", "其由红木、皮革、象牙制成"),
          ("visual_features", "L32", "看起来更像是民族浪漫主义运动而不是先前的法国装饰设计或德国的钢制家具")],
         section=SE, sub=""),

    card("C7470", "uno-ahren", "person", "乌诺·阿伦", "Uno Åhrén", "L34",
         "瑞典最早一批现代建筑师之一（1897—?），阿斯普朗德的门生，1930 年斯德哥尔摩博览会主要组织者之一，并援引勒·柯布西耶的新精神亭。",
         "Uno Åhrén, one of Sweden's earliest modern architects and a key organiser of the 1930 Stockholm exhibition.",
         [("occupation", "L34", "乌诺·阿伦是一名瑞典的最早的现代建筑师之一，跟从阿斯普朗德，在1930年的斯德哥尔摩展览会中扮演主要角色"),
          ("contribution_scope", "L34", "他还在一个1934年社会公共住宅设计中与瑞典社会学家和社会改革者贡纳尔·默达尔进行合作"),
          ("representative_works", "L34", "他之后在1930—1931年间为福特汽车公司设计了一个瑞典式厂房")],
         section=SE, sub=""),

    card("C7471", "helmer-mas-olle", "person", "埃尔默·马斯·奥尔", "Helmer Mas Olle", "L36",
         "瑞典肖像画家（1884—1969），为沃尔沃 ÖV4 设计十种原型车身，目标是一款适合北欧气候而非进口美国车的汽车。",
         "Helmer Mas Olle, portrait painter who drew ten body prototypes for the Volvo ÖV4.",
         [("occupation", "L36", "肖像画家埃尔默·马斯·奥尔（Helmer Mas Olle, 1884—1969）"),
          ("contribution_scope", "L36", "马斯·奥尔为ÖV4设计了十种原型体，其中一款沃尔沃在1927年开始出售")],
         section=SE, sub=""),

    card("C7472", "volvo-ov4", "work", "沃尔沃 ÖV4", "Volvo ÖV4", "L36",
         "沃尔沃 1927 年开始出售的首款车型，由马斯·奥尔设计以适配北欧气候；其后公司转向以美国车为范本以求稳妥。",
         "The Volvo ÖV4, the company's first model, sold from 1927.",
         [("creator", "L36", "马斯·奥尔为ÖV4设计了十种原型体"),
          ("what_it_encodes", "L36", "其目的是制造一款更适合北欧的气候而不是美国进口的汽车"),
          ("description", "L36", "然而，出于一些原因，沃尔沃随后转变设计功能，工程师开始使用美国汽车作为模范，走更安全的路线")],
         section=SE, sub=""),

    card("C7473", "jean-heiberg", "person", "让·海尔伯格", "Jean Heiberg", "L42",
         "挪威艺术家兼画家（1884—1976），为听筒电话设计外壳，方案被瑞典爱立信采纳，后与布赫克利斯合作手摇电话。",
         "Jean Heiberg, Norwegian painter who designed the handset adopted by Ericsson.",
         [("occupation", "L42", "另一位挪威的艺术家兼画家，让·海尔伯格（1884—1976）"),
          ("contribution_scope", "L42", "为听筒电话创造了一个成功的设计，此设计被瑞典的爱立信电话公司所采纳")],
         section=SE, sub=""),

    card("C7474", "johan-christian-bjerknes", "person", "约翰·克利斯蒂安·布赫克利斯", "Johan Christian Bjerknes", "L42",
         "挪威工程师（1889—1983），与海尔伯格在爱立信挪威子公司共事，1932 年共同完成胶木外壳手摇电话。",
         "Johan Christian Bjerknes, Norwegian engineer who co-designed the 1932 Ericsson handset.",
         [("occupation", "L42", "挪威工程师约翰·克利斯蒂安·布赫克利斯"),
          ("contribution_scope", "L52", "他们共同设计了一个现代雕塑手摇电话，并于1932年开始投产")],
         section=SE, sub=""),

    card("C7475", "ericsson-dhb-1001", "work", "爱立信 DHB 1001 电话", "Ericsson DHB 1001", "L52",
         "1932 年投产的手摇式电话，以胶木外壳取代金属，弯曲底座内藏拨号机构，上置圆形话筒，成为瑞典电话公司的标准机型。",
         "The Ericsson DHB 1001 (1932), a bakelite-cased handset telephone.",
         [("visual_features", "L52", "它采用胶木外壳代替现有的金属材料"),
          ("format", "L52", "由一个弯曲的底座构成，底座中具备拨号机制，上面放置了一个圆形的手提话筒"),
          ("what_it_encodes", "L52", "爱立信手机成为瑞典电话公司的标准模型手机")],
         section=SE, sub=""),
]
