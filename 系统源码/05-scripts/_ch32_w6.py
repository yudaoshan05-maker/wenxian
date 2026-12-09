# -*- coding: utf-8 -*-
"""ch32 第 6 批：埃及工业化、百货公司与民族主义经济（L141—L157）。"""
import _chapter_util as U
U.CHAPTER = "ch32"
U.CHAPTER_ZH = "近东及中东地区"
U.VERSION = "1.4.0"
from _chapter_util import card

EG = "近东中东·埃及工业化"

ITEMS = [
    card("C9640", "egypt-colonial-industrial-constraint", "concept", "埃及殖民工业约束", "Colonial constraints on Egyptian industry", "L141",
         "英国占领、基础设施与资本短缺共同限制埃及工业自主发展。",
         "Colonial rule and missing infrastructure constrained Egyptian industry.",
         [("thesis", "L141", "之后，埃及自1882年成为英殖民地起，一直都无法自由地追求自己的经济利益"),
          ("context", "L141", "即使没有英国的侵占，它的工业化之路依然会十分艰难"),
          ("context", "L141", "只有当少数有钱的埃及人成为了企业家，他们才会被吸引到工业、贸易和金融领域"),
          ("constitutive_terms", "L141", "但是埃及也缺乏培养工程师、技术专家的基础设施"),
          ("context", "L141", "19世纪埃及的三大开发项目——铁路、苏伊士运河和阿斯旺水坝都是由外国人修建的")],
         section=EG),

    card("C9641", "lord-cromer", "person", "劳德·克罗莫", "Lord Cromer", "L143",
         "1883—1907 年英国总理事，反对棉纺织关税保护，坚持英国经济优先。",
         "Lord Cromer opposed Egyptian tariff protection for British interests.",
         [("occupation", "L143", "劳德·克罗莫（Lord Cromer）1883年至1907年期间在埃及担任英国总理事"),
          ("contribution_scope", "L143", "在埃及，劳德·克罗莫（Lord Cromer）主要反对棉纺织业的保护性关税，而这实际上挫败了印度潜在的主要的工业动力"),
          ("nationality", "L143", "他支持将英国的经济利益放在首位的殖民主义原则")],
         section=EG),

    card("C9642", "egypt-economy-and-literacy-1907-1917", "concept", "埃及经济与识字率", "Egyptian economy and literacy, 1907-1917", "L145",
         "农业主导、识字率极低、制造业劳动占比小，构成埃及工业化社会基础。",
         "Agriculture, low literacy and a small manufacturing workforce.",
         [("thesis", "L145", "埃及只有为数不多的成功的企业，如酿酒厂、比利时水泥厂和繁荣的烟草工业，主要的国民经济是农业，而且大部分的人们都没有受过正规教育"),
          ("context", "L145", "根据1907年的人口普查结果，男性识字率仅有3%，而女性则为0.3%"),
          ("context", "L145", "1917年时，棉花是主要出口产品，而只有5.9%的劳动力参与制造业"),
          ("context", "L145", "大多数人在一些小商店打工或者在工厂对农业产品进行精加工，制造水泥、陶瓷、砖或肥皂，抑或受雇于小型卷烟厂，生产“欧洲”品牌用于出口或者内销"),
          ("context", "L145", "还有一些生产、维修大型仪器的工程和铸造车间，这些大型设备主要用于灌溉、清淤和开垦土地")],
         section=EG),

    card("C9643", "cairo-shopping-culture", "concept", "开罗购物文化", "Cairo shopping culture", "L147",
         "一战前开罗百货商店激增，以建筑与购物环境竞争，引用欧洲最新商品。",
         "Cairo's department stores competed through architecture and ambience.",
         [("thesis", "L147", "第一次世界大战前的几年里，开罗的购物文化高速发展，拥有无数百货商店，以更为引人注目的建筑和优雅的购物环境而激烈竞争"),
          ("context", "L147", "这些商店大部分都属于犹太人，但其中一位业主是来自叙利亚的拿撒勒人瑟德纳欧（Sednaoui）"),
          ("context", "L147", "瑟德纳欧（Sednaoui）百货公司由法国设计师乔治·帕尔克（George Parcq, 1874—1939）设计"),
          ("context", "L149", "开罗以及埃及其他地方的百货公司，出售来自巴黎、伦敦和欧洲其他国家首都的最新商品")],
         section=EG),

    card("C9644", "george-parcq", "person", "乔治·帕尔克", "George Parcq", "L147",
         "1874—1939 年，法国设计师，为两次大战间的开罗设计新艺术风格建筑。",
         "French designer of Art Nouveau-inspired Cairo buildings.",
         [("birth_death", "L147", "乔治·帕尔克（George Parcq, 1874—1939）"),
          ("contribution_scope", "L147", "这位设计师在两次世界大战期间，为开罗设计了许多新艺术风格（Art Nouveau-inspired）的建筑，包括开罗政券交易所")],
         section=EG),

    card("C9645", "department-stores-and-modernity", "concept", "百货商店与现代化参与", "Department stores and participation in modernity", "L149",
         "法国视为文化时尚麦加，中产阶层通过购买外国商品参与埃及现代化。",
         "Buying foreign goods was framed as participating in modernity.",
         [("thesis", "L149", "对于那些受过教育的埃及人来说，法国是文化和时尚的“麦加”"),
          ("evolution", "L149", "在埃及，最初只有富裕阶层光顾的百货商店，更多地将目标转向正在壮大的中产阶级"),
          ("influence", "L149", "对于中产阶级来说，购买具有身份意义的外国商品，就是有效参与了埃及的现代化进程")],
         section=EG),

    card("C9646", "manual-trade-workers-union", "institution", "手工业者联盟", "Manual Trade Workers' Union", "L151",
         "1909 年由瓦克夫成立的手工业者联盟，推动 1919 年民族主义起义与罢工浪潮。",
         "The union linked artisans to the 1919 nationalist uprising.",
         [("official_name", "L151", "the Manual Trade Workers' Union"),
          ("active_period", "L151", "该联盟由民族主义党派“瓦克夫”（Waqf）于1909年成立")],
         section=EG),

    card("C9647", "egypt-1919-nationalist-uprising", "event", "1919 年埃及民族主义起义", "1919 Egyptian nationalist uprising", "L151",
         "手工业者联盟促成民族主义起义、罢工浪潮与新联盟形成。",
         "Artisan union activity fed the 1919 uprising and strikes.",
         [("cause", "L151", "许多手工业者对传统的行会组织和国外的竞争心灰意冷，积极参与到缓慢崛起的民族主义运动中，反对英国的殖民统治"),
          ("result", "L151", "在该联盟的努力下达到的一个成就是1919年发动了民族主义起义，罢工浪潮出现，同时诸多新的联盟形成了")],
         section=EG),

    card("C9648", "board-of-commerce-and-industry-1916", "event", "1916 年工商业委员会", "Board of Commerce and Industry, 1916", "L153",
         "一战进口中断后英国政府设立委员会，批评农业特权并呼吁工业复兴。",
         "A wartime board called for industrial revival and import substitution.",
         [("cause", "L153", "第一次世界大战期间，进口商品的通道中断，自给自足的工业需求变得明显"),
          ("participants", "L153", "一方面受到来自中产阶级的压力，另一方面为了给本国投资者创造新的发展机会，英国政府于1916年成立了一个工商业委员会，其职能是制定政策以增强工业的积极性"),
          ("result", "L153", "因此，委员会强烈批评了过去把享有特权的农业以及英国殖民政策的基本原则作为埃及大地主的经济引擎的错误思想，呼吁工业复兴，振兴手工业者，同时在生产进口替代品方面，进行不断尝试")],
         section=EG),

    card("C9649", "misr-bank-industrial-group", "concept", "埃及银行工业集团", "Misr Bank industrial group", "L155",
         "1920 年成立的埃及银行出资建立近 20 家企业，横跨印刷、运输、纺织、旅游与电影。",
         "Misr Bank built a diversified national business group.",
         [("thesis", "L155", "随后，私有制的埃及银行（Misr Bank）于1920年由埃及政府出资建立"),
          ("context", "L155", "1920年至1930年间，该银行成立了近20家涉及商品与服务的企业，其经营范围包括印刷出版业、运输业、渔业、织造业、矿业、旅游业，甚至还有电影业"),
          ("influence", "L155", "由于缺乏资金，政府对工业发展的介入微乎其微")],
         section=EG),

    card("C9650", "misr-spinning-and-weaving-scale", "concept", "埃及纺纱织造公司规模", "Misr Spinning and Weaving Company scale", "L155",
         "1927 年成立的纺织企业在二战晚期雇员超过 25000，成为中东最大工业企业。",
         "The Misr spinning firm became the largest industrial enterprise in the Middle East.",
         [("context", "L155", "其领军企业是成立于1927年的埃及纺纱织造公司（the Misr Spinning and Weaving Company）"),
          ("thesis", "L155", "第二次世界大战晚期，这家企业的机械车间雇佣了超过25000名雇员，成为中东规模最大的工业企业")],
         section=EG),

    card("C9651", "egypt-tariff-autonomy-1930", "event", "埃及 1930 年关税自主", "Egyptian tariff autonomy, 1930", "L155",
         "1930 年埃及获得关税自主权，保护本国工业并吸引资本转向工业投资。",
         "Tariff autonomy protected Egyptian industry and redirected investment.",
         [("date", "L155", "1930年，埃及获得关税自主权，能够在与国外竞争时保护本国工业，这一年工业发展取得了提升"),
          ("result", "L155", "因此吸引了一些富有的埃及人从房地产行业转而投资工业企业")],
         section=EG),

    card("C9652", "interwar-egyptian-consumer-industry", "concept", "两次大战间埃及消费品工业", "Interwar Egyptian consumer industry", "L157",
         "实业公司从原料生产转向商品生产，本地工厂覆盖酒、烟、火柴、鞋、水泥、灯具和家具。",
         "Egyptian firms shifted from raw materials to consumer goods.",
         [("thesis", "L157", "在两次世界大战期间，埃及有相当一部分实业公司从原材料生产过渡到商品生产，因而埃及的独立性越来越强"),
          ("context", "L157", "当地工厂生产酒精和啤酒、香烟、火柴、鞋子、水泥、玻璃灯具和家具"),
          ("context", "L157", "为促进工业向海外扩展，埃及政府组织参加了1936年的伊兹密尔国际展览会以及1937年的巴黎国际博览会")],
         section=EG),
]
