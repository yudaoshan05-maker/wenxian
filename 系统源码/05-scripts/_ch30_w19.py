# -*- coding: utf-8 -*-
"""ch30 第 19 批：乌拉圭地域主义与工业学校（L427—L451）。"""
import _chapter_util as U
U.CHAPTER = "ch30"
U.CHAPTER_ZH = "拉丁美洲：智利、阿根廷、哥伦比亚、委内瑞拉和乌拉圭"
U.VERSION = "1.4.0"
from _chapter_util import card

UR = "拉丁美洲·乌拉圭地域主义"
URB = "拉丁美洲·乌拉圭书籍设计"

ITEMS = [
    card("C9154", "escuela-nacional-artes-y-oficios", "institution", "国立工艺美术学院", "Escuela Nacional de Artes y Oficios", "L427",
         "装饰艺术课程在此充分发展，1915—1917 年菲加里任校长，引入土著设计研究以创造国家认同。",
         "Figari introduced indigenous design studies at the national arts school.",
         [("publishing_roles", "L427", "在国立工艺美术学院（Escuela Nacional de Artes y Oficios），这些课程得到了更充分的发展"),
          ("context", "L427", "律师和艺术家佩德罗·菲加里（Pedro Figari, 1861—1938）在1915年至1917年间担任该校的校长"),
          ("contribution_scope", "L427", "菲加里是一个有争议的人物，因为他在课程中引进了土著设计研究，他认为将源自乌拉圭印第安文化的视觉图案和形式结合起来，以此创造国家认同是十分重要的")],
         section=UR),

    card("C9155", "pedro-figari", "person", "佩德罗·菲加里", "Pedro Figari", "L427",
         "律师艺术家，国立工艺美术学院校长，拥护地域主义，引入土著设计研究，支持源于自然与文化的综合图画。",
         "Pedro Figari championed regionalism and indigenous design.",
         [("birth_death", "L427", "佩德罗·菲加里（Pedro Figari, 1861—1938）"),
          ("occupation", "L427", "律师和艺术家"),
          ("contribution_scope", "L427", "菲加里支持源于自然和文化的综合图画，这体现在国立工艺美术学院于1916年举办的区域艺术展（Exhibition of Regional Art）所展出的家具、柳条物品、陶瓷、彩色玻璃和织物上"),
          ("contribution_scope", "L429", "由于菲加里本人和其课程的争议，他的教学生涯终止于1917年"),
          ("contribution_scope", "L429", "随后，他在绘画上投入了大量精力，以其地域和土著主题绘画而众所周知"),
          ("contribution_scope", "L431", "菲加里在拥护地域主义上并不是孤立无援的")],
         section=UR),

    card("C9156", "regional-art-exhibition-1916", "event", "1916 年区域艺术展", "Exhibition of Regional Art (1916)", "L427",
         "国立工艺美术学院 1916 年举办，展出家具、柳条物品、陶瓷、彩色玻璃与织物，体现菲加里的综合图画理念。",
         "The 1916 regional art show displayed indigenous-influenced crafts.",
         [("date", "L427", "1916年举办的区域艺术展（Exhibition of Regional Art）"),
          ("result", "L427", "所展出的家具、柳条物品、陶瓷、彩色玻璃和织物")],
         section=UR),

    card("C9157", "architecture-school-critique-figari", "concept", "建筑学院对菲加里的批评", "Architecture school's critique of Figari", "L429",
         "建筑学院评论家崇尚法国古典主义理性主义，指责菲加里模仿洞穴居民、用原始生产方式忽视科学进步。",
         "Rationalist critics attacked Figari's primitivist approach.",
         [("thesis", "L429", "建筑学院的评论家崇尚源自法国古典主义的理性主义，指责菲加里和他的学生为了模仿洞穴居民的风俗习惯，采用原始的生产方式从而忽视了科学和进步的原则")],
         section=UR),

    card("C9158", "roman-berro-regionalism", "person", "罗曼·贝罗", "Roman Berro", "L431",
         "建筑师，1920 年第一届泛美建筑师大会提议建筑师应在地域性装饰中寻求创造美洲建筑的机会。",
         "Roman Berro urged architects to seek regional expression.",
         [("contribution_scope", "L431", "建筑师罗曼·贝罗（Roman Berro, 1889—？）也在这个方向进行了探索"),
          ("contribution_scope", "L431", "他在1920年蒙得维的亚举行的第1届泛美建筑师大会（Pan American Congress of Architects）上提议，建筑师应该在表达各地区种族灵魂的地域性装饰上，寻求创造美洲建筑的机会"),
          ("context", "L431", "战争年代，地域主义和民族主义的融合，特别是种族认同感的主张，在乌拉圭和诸如巴西、墨西哥和智利等其他国家的装饰艺术和建筑中得以展现")],
         section=UR),

    card("C9159", "mira-beretta-interiors", "person", "米洛·贝雷塔", "Mira Beretta", "L433",
         "画家，菲加里合作者，1920 年左右设计瓦斯·费雷拉住宅，以土著图案融入天花与橡木家具，兼新艺术风格别墅与灯具。",
         "Beretta adapted indigenous motifs to a modern residence.",
         [("birth_death", "L433", "画家米洛·贝雷塔（Mira Beretta, 1875—1935）的室内设计是罗曼·贝罗所呼吁的土著主题如何适应建筑的一个范例"),
          ("contribution_scope", "L433", "米洛·贝雷塔是菲加里的合作者，他在1920年左右设计了哲学家卡洛斯·瓦斯·费雷拉（Carlos Vaz Ferreira）的住宅"),
          ("contribution_scope", "L433", "他为瓦兹·费雷拉的书房设计了一个天花板，将色彩丰富的土著图案融入到设计中"),
          ("contribution_scope", "L433", "他在橡木家具装饰上重复运用了这些装饰母题"),
          ("contribution_scope", "L433", "他还为房子设计了一些现代风格的灯具"),
          ("influence", "L433", "贝雷塔的综合设计回顾了赫克多·吉马德、维克托·霍塔和约瑟夫·霍夫曼的新艺术风格别墅。19世纪90年代，贝雷塔曾在巴黎学习绘画，当然很熟稔此类案例")],
         section=URB),

    card("C9160", "casa-vaz-ferreira-significance", "building", "瓦斯·费雷拉住宅", "Casa Vaz Ferreira", "L433",
         "贝雷塔设计的住宅证明装饰艺术支持者呼吁的与建筑师合作正确，且土著图案可成功用于现代住宅装饰。",
         "The house showed indigenous motifs working in a modern home.",
         [("building_type", "L433", "他在1920年左右设计了哲学家卡洛斯·瓦斯·费雷拉（Carlos Vaz Ferreira）的住宅"),
          ("what_it_encodes", "L433", "卡萨·瓦斯·费雷拉的住宅设计很好地证明了之前各类装饰艺术的支持者一直呼吁的与建筑师的合作是正确的，并且表明土著图案可以成功应用于现代住宅的装饰")],
         section=URB),

    card("C9161", "uruguay-superior-industrial-education-commission", "institution", "高等工业教育委员会", "Comisión de Educación Industrial Superior", "L437",
         "1916 年依法成立，先由菲加里领导后由维亚勒接任，督导蒙得维的亚三所工业学校创建及全国工人晚间课程。",
         "The commission oversaw Uruguay's industrial schools.",
         [("active_period", "L437", "1916年，政府大力开展工业艺术培训。同年还通过一项法律，要求成立一个高等工业教育委员会"),
          ("publishing_roles", "L437", "该委员会最初由菲加里领导，后来由艺术家佩德罗·布兰斯·维亚勒（Pedro Blanes Viale, 1879—1926）继续领导"),
          ("publishing_roles", "L437", "维亚勒督导了首都蒙得维的亚三所工业学校的创建：一所针对建筑行业，一所针对装饰艺术，还有一所针对“女性工业”（feminine industries）的学校——妇女工业学校（Escuela Industria Feminina）"),
          ("publishing_roles", "L437", "此外，为工人设置的晚间课程也在全国其他城镇的工业课程中得以引入"),
          ("publishing_roles", "L439", "高等工业教育委员会出版了一本杂志《工作》（Trabajo），其中记载了各类学生的设计"),
          ("result", "L439", "这本刊物发行渠道甚广，对助力学生成就颇具成效")],
         section=UR),

    card("C9162", "uruguay-industrial-schools-purpose", "concept", "乌拉圭工业学校培养目标", "Purpose of Uruguay's industrial schools", "L439",
         "学校培养学生塑造工业产品形态与装饰的能力，毕业生成为建筑师、家具公司、装饰工作室、纺织厂与平面产业渴求人才。",
         "The schools trained designers for architecture and industry.",
         [("thesis", "L439", "官方文献显示，学校目的是培养学生塑造工业产品形态和装饰的能力"),
          ("result", "L439", "事实上，学校的毕业生的确成为了建筑师、家具公司、装饰艺术工作室、纺织工厂和平面艺术产业所渴求的人才")],
         section=UR),

    card("C9163", "guillermo-laborde", "person", "吉列尔莫·拉博德", "Guillermo Laborde", "L441",
         "多才多艺的画家，在美术圈与工业学校任教，宣扬乌拉圭装饰艺术精神，以壁画绘画闻名，设计海报、套装戏服与木门浮雕。",
         "Laborde was a versatile promoter of Uruguayan art deco.",
         [("contribution_scope", "L441", "一些艺术家，如吉列尔莫·拉博德，同时在“美术圈”和工业艺术学院教授课程"),
          ("contribution_scope", "L441", "尽管主要以画家身份活动，但拉博德也是一个多才多艺的人，在乌拉圭艺术装饰精神的宣扬上发挥了重要作用"),
          ("representative_works", "L441", "拉博德以其壁画和画作闻名，偶尔也设计海报，并在为乌拉圭百年庆典创造体育海报的比赛中赢得过若干奖项"),
          ("representative_works", "L441", "他还设计过套装和戏服，另外也为私人别墅的木门制作过浮雕")],
         section=UR),

    card("C9164", "laborde-decorative-workshop", "concept", "拉博德的装饰画工作室", "Laborde's decorative workshop", "L443",
         "让学生设计挂毯、窗帘、靠垫与建筑装饰腰线，采用风格化花朵、叶子、鸟类等固定装饰母题，类似波雷特马丁学校。",
         "Laborde's students used fixed stylized natural motifs.",
         [("thesis", "L443", "在拉博德的工业学校装饰画工作室中，他让学生设计了挂毯、窗帘、靠垫、建筑装饰腰线和其他装饰物品"),
          ("constitutive_terms", "L443", "这些设计中都运用了一套固定的装饰母题，有点像顶尖法国装饰艺术风格的设计师运用的装饰图案"),
          ("influence", "L443", "例如，在保罗·波雷特（Paul Poiret）的马丁学校（École Martine）的设计中，拉博德的学生们采用了风格化的花朵、叶子、鸟类和其他自然形式的一系列图案")],
         section=UR),

    card("C9165", "uruguay-industrial-expositions", "event", "乌拉圭工业展览", "Uruguayan industrial expositions", "L445",
         "1928 年国家工业展览会与 1931 年乌拉圭周推广国家工业。",
         "Industrial fairs promoted Uruguayan products in 1928 and 1931.",
         [("thesis", "L445", "1928年的国家工业展览会（Exposición de las Industrias Nacionales）和1931年的乌拉圭周（Semana Uruguaya）使国家工业得到了推广")],
         section=UR),

    card("C9166", "universidad-del-trabajo", "institution", "工作大学", "Universidad del Trabajo", "L445",
         "1942 年政府成立，何塞·F.阿里亚斯为主要推手，巩固扩大工业教育计划，设机械、建筑、海军工程、装饰艺术、平面设计等课程。",
         "The Universidad del Trabajo was founded in 1942 to expand technical education.",
         [("official_name", "L445", "工作大学（Universidad del Trabajo）"),
          ("active_period", "L445", "政府在1942年成立了新的机构"),
          ("publishing_roles", "L445", "何塞·F.阿里亚斯博士（José F. Arias，生卒不详）是该大学成立的主要推手，早在1925年他就提出过要建立这样一所大学"),
          ("collections", "L445", "该大学巩固和扩大了早期的工业教育计划，并制定了从机械、建筑到海军工程，以及装饰艺术、平面设计、工人晚间课程等方面的课程"),
          ("context", "L445", "阿里亚斯是一位政府官员，一直试图提高技术教育的声望，反对轻视工业学校的倾向"),
          ("context", "L445", "技术博物馆的建设也包含在内")],
         section=UR),

    card("C9167", "uruguay-furniture-companies", "concept", "乌拉圭领军家具公司", "Leading Uruguayan furniture companies", "L449",
         "卡维利亚与吉奥瑞里奥·珂丹诺由意大利移民创立，承欧洲木工传统，卡维利亚提供木工定制到总体环境建造。",
         "Italian immigrants founded Uruguay's leading furniture firms.",
         [("thesis", "L449", "这个时期，两家领军的家具公司卡维利亚（Mueblería"),
          ("context", "L451", "都是由意大利移民创立的。它们保持的高标准手艺来源于欧洲木工的悠久传统"),
          ("constitutive_terms", "L451", "卡维利亚家具公司的服务范围涵盖木工定制到总体环境建造"),
          ("context", "L451", "该公司还可以提供雕塑、墙上挂毯、地毯、照明和各种其他装饰物品"),
          ("context", "L451", "除了私人住宅外，卡维利亚家具店还建造各种商业空间，如私人俱乐部、零售店和酒店"),
          ("context", "L451", "意大利移民也是制作门、围栏和窗格等铁艺的主要生力军")],
         section=UR),
]
