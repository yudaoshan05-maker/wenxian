# -*- coding: utf-8 -*-
"""第 26 章 · 第 8 批：阿尔托与阿尔泰克（L223—L267）。

已存在卡（alvar-aalto、giedion、siegfried-giedion-ch24、hvittrask、finmar-ltd）不重复建卡。
"""
import _chapter_util as U

U.CHAPTER = "ch26"
U.CHAPTER_ZH = "斯堪的纳维亚"
U.VERSION = "1.4.0"
from _chapter_util import card

FI = "芬兰"

ITEMS = [
    card("C7575", "temple-or-kennel", "publication", "《殿堂或者狗窝》", "Temple or Kennel", "L225",
         "布鲁诺批评阿尔托家具的论文，指其产品不能满足普通民众需要，称其为「贵族创造」，并断定其形式语言难以纳入民族主义修辞。",
         "Brummer's essay 'Temple or Kennel', attacking the Aaltos' furniture as aristocratic.",
         [("title_original", "L225", "在一篇题名《殿堂或者狗窝》的论文中"),
          ("contents", "L225", "奥托·布鲁诺指出阿尔瓦·奥托的家具产品并不能满足普通民众的需要，称其为“贵族创造”"),
          ("bibliographic_boundary", "L225", "布鲁诺批评奥托的形式语言，因为它太过独创性而推断它很难成为民族主义修辞的一部分")],
         section=FI, sub=""),

    card("C7576", "paimio-sanatorium", "building", "拜米欧疗养院", "Paimio Sanatorium", "L237",
         "阿尔托 1929—1933 年的结核病疗养院，被视为芬兰第一栋新国际风格建筑，其家具与装置由阿尔托夫妇整套设计。",
         "Paimio Sanatorium (1929–33), possibly Finland's first International Style building.",
         [("building_type", "L237", "拜米欧疗养院"),
          ("built_when", "L237", "或许是建在芬兰的第一栋新国际风格建筑"),
          ("commissioner", "L239", "阿尔瓦与奥托·柯霍勒合作为拜米欧疗养院制作了几把使用弯曲桦木和模压胶合板的椅子")],
         section=FI, sub=""),

    card("C7577", "viipuri-library", "building", "维普瑞图书馆", "Viipuri Library", "L229",
         "阿尔托 1930—1935 年的图书馆，为其设计三腿堆叠凳，是弯曲桦木家具的首次公共委托。",
         "Viipuri Library (1930–35), for which Aalto designed the three-legged stacking stool.",
         [("building_type", "L229", "维普瑞·莱布瑞（Viipuri Library, 1930—1935）"),
          ("commissioner", "L235", "维普瑞·莱布瑞设计了一个三腿堆叠凳")],
         section=FI, sub=""),

    card("C7578", "three-leg-stool", "work", "三腿堆叠凳", "three-legged stacking stool", "L235",
         "阿尔托为维普瑞图书馆设计的堆叠凳，弯曲 L 形桦木腿承托可更换圆顶，是他木质家具路线的原型。",
         "Aalto's three-legged stacking stool with bent L-shaped birch legs.",
         [("creator", "L235", "他为维普瑞·莱布瑞设计了一个三腿堆叠凳"),
          ("structure", "L235", "采用弯曲的L形桦木腿支撑可更换的圆顶")],
         section=FI, sub=""),

    card("C7579", "otto-korhonen", "person", "奥托·柯霍勒", "Otto Korhonen", "L235",
         "图尔库家具与建筑工厂的联合创始人与总经理（1884—1935），协助阿尔托研究凳腿弯曲，并承制其全部家具。",
         "Otto Korhonen, the Turku factory director who solved Aalto's bentwood problems.",
         [("occupation", "L235", "奥托·柯霍勒（Otto Korhonen 1884—1935）协助他完成如何使凳腿弯曲的研究"),
          ("contribution_scope", "L235", "柯霍勒是在图尔库的家具和建筑工厂的联合创始人和总经理"),
          ("associated_institutions", "L235", "这家工厂从事制造凳子和所有奥托的其他家具的任务")],
         section=FI, sub=""),

    card("C7580", "bentwood-technique", "term", "弯曲木技术", "bentwood technique", "L241",
         "阿尔托与柯霍勒开发的木材弯曲法，被称为「弯曲的膝盖」，在实木一端锯槽、嵌入薄木条后弯折，使僵硬木材获得弹性有机形式。",
         "The 'bent knee' technique that turned rigid timber into elastic organic form.",
         [("term_original", "L241", "“弯曲的膝盖”"),
          ("definition", "L241", "它能使常规僵硬的木材转变成灵活具有弹性的有机形式"),
          ("scope_note", "L241", "为了使木材更具灵活性，工人在橡树实心的一端锯槽，然后将薄木条粘在槽中，并将木材弯曲到一个合适的角度")],
         section=FI, sub=""),

    card("C7581", "chair-41", "work", "拜米欧 41 号扶手椅", "Paimio chair 41", "L243",
         "阿尔托 1932 年的扶手椅，坐垫与靠背用单张弯曲压合板，框架为闭合弯曲榉木，取代四腿并降低椅背以增舒适。",
         "The Paimio chair 41 (1932) in bent plywood with a closed bent-beech frame.",
         [("description", "L243", "更为人熟知的41号扶手椅基于相似的想法，坐垫和靠背采取更多弯曲的单张压合木板，而且椅背放得更低，使人感觉更加舒适"),
          ("structure", "L243", "代替四条腿，框架支撑由闭合弯曲榉木构成"),
          ("visual_features", "L243", "其有机形式使曲线形的胶合板更加完美")],
         section=FI, sub=""),

    card("C7582", "chair-51", "work", "51 号扶手椅", "chair 51", "L243",
         "阿尔托最简单的扶手椅，坐垫与靠背仅由一片弯曲压合木构成，以弯曲层压桦木框架支撑。",
         "Chair 51, whose seat and back are a single piece of bent plywood.",
         [("description", "L243", "最简单的51号扶手椅，坐垫和靠背只由一片弯曲压合木组成"),
          ("structure", "L243", "并由弯曲的层压桦木框架做支撑")],
         section=FI, sub=""),

    card("C7583", "aalto-cantilever-chair", "work", "阿尔托悬臂扶手椅", "Aalto cantilever chair", "L243",
         "阿尔托与柯霍勒首件悬臂椅试验，以弯曲层压桦木代替弹性钢管，后以黑色编织织带替代原始网胶合板。",
         "Aalto's first cantilever chair, substituting bent birch for elastic steel.",
         [("description", "L243", "第三把椅子是奥托和柯霍勒的第一个悬臂扶手椅试验，他们用弯曲的层压桦木代替弹性钢管"),
          ("what_it_encodes", "L243", "但是悬臂原理被应用到更优雅的版本上——用黑色编织条制成的织带代替原始网胶合板")],
         section=FI, sub=""),

    card("C7584", "artek", "institution", "阿尔泰克公司", "Artek", "L255",
         "1935 年成立、销售阿尔托家具、玻璃与纺织品的公司，名取「艺术与技术差距的缩小」，附设画廊推广现代艺术并承接室内装饰委托。",
         "Artek, founded to sell Aalto furniture, glass and textiles, with its own gallery.",
         [("official_name", "L255", "阿尔泰克公司"),
          ("description", "L255", "其目的是销售奥托家具，玻璃和纺织品"),
          ("active_period", "L255", "公司还承担了许多公共场所室内装饰的委托")],
         section=FI, sub=""),

    card("C7585", "maire-gullichsen", "person", "梅尔·古利齐森", "Maire Gullichsen", "L255",
         "奥尔斯特罗姆家族成员（1907—1990），以木料收益支持阿尔托，为阿尔泰克公司创始股东之一。",
         "Maire Gullichsen of the Ahlström family, co-founder of Artek.",
         [("occupation", "L255", "梅尔·古利齐森（Maire Gullichsen, 1907—1990）"),
          ("contribution_scope", "L255", "一起成立阿尔泰克公司")],
         section=FI, sub=""),

    card("C7586", "nils-gustav-hahl", "person", "尼尔斯-古斯塔夫·哈赫勒", "Nils-Gustav Hahl", "L255",
         "芬兰艺术史学家（1904—1941），阿尔泰克创始人与首任管理者之一，战时去世后由艾诺·阿尔托独自掌管公司。",
         "Nils-Gustav Hahl, art historian and Artek's first managing director.",
         [("occupation", "L255", "艺术史学家尼尔斯-古斯塔夫·哈赫勒（Nils-Gustav Hahl, 1904—1941）"),
          ("contribution_scope", "L255", "尼尔斯-古斯塔夫·哈赫勒和艾诺·阿尔托是首批管理者"),
          ("influence", "L255", "艾诺在二战时哈赫勒死后仍独自掌管公司")],
         section=FI, sub=""),

    card("C7587", "morton-shand", "person", "莫顿·尚德", "Morton Shand", "L253",
         "英国评论家，参观 1930 年斯德哥尔摩展后提出「瑞典恩典」主题，在伦敦办阿尔托家具展并合伙创办 Finmar 公司。",
         "Morton Shand, the British critic who coined 'Swedish Grace'.",
         [("occupation", "L253", "英国评论家莫顿·尚德（Morton Shand）"),
          ("contribution_scope", "L253", "在访问1930年的斯德哥尔摩展览后创造了持久主题“瑞典恩典”"),
          ("influence", "L253", "使得尚德和几个合伙人创办Finmar公司")],
         section=FI, sub=""),

    card("C7588", "paris-1937-finnish-pavilion", "work", "1937 年巴黎世博会芬兰馆", "Finnish pavilion, Paris 1937", "L267",
         "芬兰政府委托阿尔托设计的世博展馆之一，与 1939 年纽约馆并列为阿尔托的国家形象工程。",
         "The Finnish pavilion at the 1937 Paris World's Fair.",
         [("description", "L267", "芬兰政府委托奥托为1937年巴黎世界博览会和1939年纽约世界博览会设计展馆"),
          ("what_it_encodes", "L267", "他们定位于民族主义，而不是简单的艺术")],
         section=FI, sub=""),

    card("C7589", "new-york-1939-finnish-pavilion", "work", "1939 年纽约世博会芬兰馆", "Finnish pavilion, New York 1939", "L267",
         "阿尔托设计、艾诺合作室内的纽约世博芬兰馆，主图为嵌入芬兰生活摄影的木板波纹墙，把森林表述为民族神话与资源。",
         "The Finnish pavilion at the 1939 New York World's Fair.",
         [("visual_features", "L267", "但是其主图是一面木板波纹墙，其中嵌入了芬兰生活的巨大摄影图像"),
          ("what_it_encodes", "L267", "他们的1939年世界博览会展示了芬兰民族主义的最深刻的神话之一，也就是作为灵感、身份、财富资源的森林")],
         section=FI, sub=""),
]
