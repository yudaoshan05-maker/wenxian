# -*- coding: utf-8 -*-
"""第 28 章 · 第 21 批：设计职业的成长与福特汽车（L398—L428）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·职业化与汽车"

ITEMS = [
    card("C8298", "design-profession-growth", "concept", "工业设计职业的成长", "the growth of industrial design", "L398",
         "1920 年代至二战期间，工业设计作为职业迅速扩张：设计不仅改善外观、常也改善功能，还能以更低成本更高效地制造，并显著提升销售；二战中大批设计师入伍效力。",
         "Industrial design becomes a profession, on the strength of sales.",
         [("thesis", "L398", "工业设计职业在20世纪20年代到二战时成长迅猛"),
          ("context", "L398", "不断有案例表明，工业设计不仅能改进产品外观，经常也能改进产品功能")],
         section=US, sub=""),

    card("C8299", "designer-as-artist", "concept", "设计师作为商业世界的艺术家", "the designer as artist", "L400",
         "贝尔·盖迪斯在《地平线》中把设计师描述为在商业世界创造美丽的艺术家，并以 14 世纪艺术家因大教堂而被铭记类推：20 世纪的设计师将因其工厂与产品被记住。",
         "Bel Geddes's romantic image of the designer as artist.",
         [("thesis", "L400", "贝尔·盖迪斯也将设计师描述为在商业世界创造美丽的艺术家"),
          ("context", "L400", "“正如14世纪的艺术家凭借他们创作的大教堂被人铭记，”他写道，“20世纪的（艺术师）也会因为他们的工厂和那些工厂的产品被人记住。”")],
         section=US, sub=""),

    card("C8300", "design-professionalisation", "concept", "设计的常规化", "the routinisation of design", "L402",
         "八年后凡·杜伦出版《工业设计：实用手册》时，设计已从浪漫阶段转向与制造过程紧密结合；他以大批量制造与销售竞争为雇佣设计师的两个最重要理由，把设计纳入商业轨道。",
         "From romance to routine: design tied to production and sales.",
         [("thesis", "L402", "这种职业已经从浪漫阶段变得与制造过程结合更加紧密"),
          ("context", "L402", "他通过将大批量制造和销售竞争定义为雇佣设计师的两个最重要的理由")],
         section=US, sub=""),

    card("C8301", "non-functional-streamlining", "term", "「非功能的流线型」", "non-functional streamlining", "L404",
         "凡·杜伦把流线型等同于广义现代形式的做法：以盖住暴露机械、按钮替代操作杆、控制面板与指针的视觉整合为「标准设计技巧」，而非空气动力学功能。",
         "Non-functional streamlining as a standard design technique.",
         [("term_original", "L404", "“非功能的流线型”现在是标准设计技巧"),
          ("definition", "L404", "盖住暴露的机械结构，用按钮替代操作杆，在视觉上将控制面板和指针更有效地与它们所实现机械功能联系起来")],
         section=US, sub="style_term"),

    card("C8302", "ford-motor-company", "institution", "福特汽车公司", "Ford Motor Company", "L410",
         "美国三大汽车公司之一，与通用、克莱斯勒共控国内市场；以垂直整合的红河工厂与 T 型车闻名，1927 年转产 A 型车，1930 年代建立造型部门。",
         "Ford, the vertically integrated motor company.",
         [("official_name", "L422", "福特汽车公司"),
          ("collections", "L410", "三家大型公司——福特、通用汽车和克莱斯勒控制了国内市场")],
         section=US, sub=""),

    card("C8303", "model-t", "work", "T 型车", "Model T", "L412",
         "福特的大批量生产车型，1927 年停产前共造逾 1500 万辆；亨利·福特拒绝更改其设计，成为公司 1924 年后销售下滑的主因。",
         "The Model T, unchanged until sales fell.",
         [("title_original", "L412", "拒绝更改 T 型车的设计"),
          ("what_it_encodes", "L422", "在 1927 年福特停止生产 T 型车之前，共制造了超过 1500 万辆")],
         section=US, sub=""),

    card("C8304", "henry-ford", "person", "亨利·福特", "Henry Ford", "L414",
         "美国汽车企业家，垂直整合大师，以红河工厂控制从原料到成品的全部环节；拒绝聘请外观设计师、坚持自控设计变化，导致 T 型车迟迟不改款。",
         "Henry Ford, master of vertical integration, enemy of styling.",
         [("occupation", "L414", "他拒绝聘请外观设计师，喜欢保持自己对设计变化的控制权"),
          ("contribution_scope", "L414", "他是一位垂直整合的大师，擅长协调制造和销售产品所需的所有要素"),
          ("critique", "L412", "很大程度是因为亨利·福特拒绝更改 T 型车的设计")],
         section=US, sub=""),

    card("C8305", "river-rouge-plant", "building", "红河工厂", "River Rouge plant", "L414",
         "福特 1917 年始建、1928 年完工的巨型综合工厂：93 栋建筑，占地 1 英里长、1.5 英里宽，配 120 多英里传送带、100 英里铁轨与 15 英里公路；多由卡恩设计，以钢筋混凝土替代木材。",
         "The Rouge: 93 buildings on a mile by a mile and a half.",
         [("building_type", "L414", "将这一点体现在建造他的巨型的红河工厂上"),
          ("built_when", "L414", "红河工厂始建于1917年，1928年完工"),
          ("scale", "L414", "包括93栋建筑，占地1英里长，1.5英里宽"),
          ("material", "L414", "使用钢筋混凝土替代了当时许多工厂结构使用的木材")],
         section=US, sub=""),

    card("C8306", "albert-kahn", "person", "阿尔伯特·卡恩", "Albert Kahn", "L414",
         "美国工业建筑师（1869—1942），设计红河工厂大部分建筑，以钢筋混凝土替代当时通行的木结构。",
         "Albert Kahn, architect of the Rouge.",
         [("birth_death", "L414", "阿尔伯特·卡恩（Albert Kahn, 1869—1942）"),
          ("occupation", "L414", "公司擅长工业建筑的建筑师")],
         section=US, sub=""),

    card("C8307", "vertical-integration-ford", "term", "垂直整合", "vertical integration", "L414",
         "福特以红河工厂实现的组织方式：把从原料处理到最终成品的全部资源纳入一家企业，自建焦炉、炼钢炉、轧钢厂与工具模具车间，减少外购、降低成本并控制质量。",
         "Vertical integration, Ford's answer to cost and quality.",
         [("term_original", "L414", "他是一位垂直整合的大师"),
          ("definition", "L416", "福特对红河工厂的目标是，一家拥有超10万名员工的企业，能控制从原料处理到最终成品的所有汽车制造所需的资源")],
         section=US, sub=""),

    card("C8308", "laminated-safety-glass", "work", "夹层安全玻璃", "laminated safety glass", "L416",
         "福特玻璃工厂的产品，是第一种用于低价汽车的夹层安全玻璃，垂直整合策略带来的创新之一。",
         "Ford's laminated safety glass for cheap cars.",
         [("title_original", "L416", "他的玻璃工厂制造了第一种用于低价汽车上的夹层安全玻璃")],
         section=US, sub=""),

    card("C8309", "model-a", "work", "A 型车", "Model A", "L422",
         "福特 1927 年转产的 T 型车后继车型，名字象征新的开始；机械设计由亨利·福特亲自领导，车身由埃德塞尔设计为林肯车的缩小版。",
         "The Model A, a new start for Ford.",
         [("title_original", "L422", "1927 年公司开始拟定计划生产 A 型车"),
          ("creator", "L422", "埃德塞尔将这款车设计为林肯车的缩小版"),
          ("what_it_encodes", "L426", "A型车作为一款大众汽车非常成功")],
         section=US, sub=""),

    card("C8310", "edsel-ford", "person", "埃德塞尔·福特", "Edsel Ford", "L422",
         "福特汽车公司继任总裁（1893—1943），亨利·福特之子；将 A 型车设计为林肯车的缩小版，并以林肯车展现汽车造型天分，1939 年推出水星轿车。",
         "Edsel Ford, the stylist his father refused to be.",
         [("birth_death", "L422", "他的儿子埃德塞尔（Edsel, 1893—1943）"),
          ("occupation", "L422", "继任的福特汽车公司总裁"),
          ("contribution_scope", "L428", "通过制造林肯车，埃德塞尔·福特获得了一个展现他在汽车造型方面的天分的极佳机会")],
         section=US, sub=""),

    card("C8311", "jozef-galamb", "person", "约瑟夫·加兰", "Józef Galamb", "L424",
         "匈牙利移民工程师（1881—1955），1905 年赴美入福特，后任总工程师；1913 年规划产品线并设计 T 型车许多部件，参与福特森拖拉机、A 型车与 V-8 的设计。",
         "Józef Galamb, Ford's chief engineer from Hungary.",
         [("birth_death", "L424", "约瑟夫·加兰（Józef Galamb, 1881—1955）"),
          ("contribution_scope", "L424", "后来成为公司总工程师"),
          ("representative_works", "L424", "参与了福特 V-8 型车的设计")],
         section=US, sub=""),

    card("C8312", "lincoln", "work", "林肯车", "Lincoln", "L422",
         "福特 1922 年购入林肯汽车公司后制造的豪华车型，由埃德塞尔开发为顶级豪华车，与凯迪拉克、帕卡德竞争；A 型车即其缩小版。",
         "Lincoln, the luxury marque Edsel made his own.",
         [("title_original", "L428", "他将林肯车开发为顶级豪华车"),
          ("context", "L422", "林肯车是福特公司 1922 年购买了林肯汽车公司后制造的一款豪华车型")],
         section=US, sub=""),

    card("C8313", "mercury", "work", "水星轿车", "Mercury", "L428",
         "埃德塞尔 1939 年推出的低档豪华车，为与通用别克而非凯迪拉克竞争而设。",
         "Mercury, pitched against Buick rather than Cadillac.",
         [("title_original", "L428", "埃德塞尔推出了“水星”轿车"),
          ("what_it_encodes", "L428", "是为与通用别克，而非凯迪拉克竞争而推出的")],
         section=US, sub=""),

    card("C8314", "et-gregorie", "person", "E.T.格里高利", "E.T. Gregorie", "L428",
         "福特造型部门的首任领导者（1908—2002），1932 年加入福特；其部门规模与作用远小于通用汽车的同类部门。",
         "E.T. Gregorie, head of Ford's much smaller styling studio.",
         [("birth_death", "L428", "E.T.（鲍勃）·格里高利［E.T.（Bob）Gregorie,1908—2002］"),
          ("occupation", "L428", "建立了造型部门")],
         section=US, sub=""),
]
