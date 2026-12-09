# -*- coding: utf-8 -*-
"""第 28 章 · 第 4 批：赖特的缺席与维也纳—德国移民设计师（L91—L103）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·移民设计师"

ITEMS = [
    card("C8036", "frank-lloyd-wright", "person", "弗兰克·劳埃德·赖特", "Frank Lloyd Wright", "L91",
         "美国现代主义建筑师，建筑与家具设计早在 1911 年已在欧洲颇具影响，却未能在巴黎博览会后成为现代设计推广的主角：他厌恶博览会所见、不屑把摩天大楼当作建筑风格、反对 1938 年包豪斯在 MoMA 的展览，1928 年未被邀参加梅西展，也拒绝大都会 1929 年展与 1933 年芝加哥「世纪进程展」。",
         "Wright, whose influence in Europe was unmatched but who stayed out of the modern-design campaign.",
         [("occupation", "L91", "作为美国著名现代主义的建筑师"),
          ("contribution_scope", "L91", "他的建筑和家具设计早在1911年就已在欧洲很有影响力"),
          ("critique", "L91", "他在纽约的表现并不突出，可能部分是因为他个性自负")],
         section=US, sub=""),

    card("C8037", "anti-style-for-style-s-sake", "term", "「以风格为理由反对风格」", "a movement against 'style' in the name of style", "L91",
         "赖特为弗兰克尔《新维度》所写前言中的提法，指一场以风格之名反对既有风格的现代运动，是移民现代主义者借赖特之名为自己定位的话语资源。",
         "Wright's phrase for a movement against style in the name of style.",
         [("term_original", "L91", "提到了一场“以风格为理由反对‘风格’”的运动"),
          ("definition", "L91", "他说服赖特为这本书撰写了亲切的前言")],
         section=US, sub=""),

    card("C8038", "joseph-urban", "person", "约瑟夫·厄本", "Joseph Urban", "L93",
         "维也纳出身的建筑师与产品设计师（1872—1933），1912 年赴纽约，为大都会剧院与齐格菲歌舞团工作，经营过销售「维也纳工作室」装饰品的短命画廊，并为 1933 年芝加哥「世纪进程展」规划色彩方案。",
         "Joseph Urban, Viennese architect and stage designer in New York.",
         [("birth_death", "L93", "建筑师约瑟夫·厄本（Joseph Urban, 1872—1933）也来自维也纳"),
          ("associated_institutions", "L93", "他也曾管理过一家短命的画廊，销售“维也纳工作室”制作的装饰品"),
          ("contribution_scope", "L93", "为大都会剧院和齐格菲歌舞团（Ziegfeld Follies）工作过几年"),
          ("representative_works", "L93", "为1933年芝加哥举办的“世纪进程展”规划了色彩方案")],
         section=US, sub=""),

    card("C8039", "wolfgang-hoffmann", "person", "沃尔夫冈·霍夫曼", "Wolfgang Hoffmann", "L93",
         "维也纳工作室创始人约瑟夫·霍夫曼之子（1900—1969），1925 年与妻子宝拉移民纽约，随厄本参与芝加哥「世纪进程展」，后任钢管家具制造商豪威尔公司的驻厂设计师。",
         "Wolfgang Hoffmann, son of Josef Hoffmann, designer for Howell Co.",
         [("birth_death", "L93", "沃尔夫冈·霍夫曼（Wolfgang Hoffmann, 1900—1969）"),
          ("contribution_scope", "L93", "他与约瑟夫·厄本一起工作"),
          ("occupation", "L93", "成为了芝加哥大批量生产的钢管家具制造商豪威尔有限公司（Howell Co.）的驻厂设计师")],
         section=US, sub=""),

    card("C8040", "hoffmann-studio", "institution", "霍夫曼工作室", "Hoffmann studio", "L93",
         "沃尔夫冈与宝拉·霍夫曼夫妇离开厄本后开设的私人工作室，为私人客户创作定制家具。",
         "The Hoffmanns' studio for custom furniture.",
         [("official_name", "L93", "开设了自己的工作室"),
          ("institution_type", "L93", "为私人客户创作定制家具")],
         section=US, sub=""),

    card("C8041", "howell-co", "institution", "豪威尔有限公司", "Howell Co.", "L93",
         "芝加哥的钢管家具批量制造商，聘霍夫曼为驻厂设计师，是移民设计师进入大生产的通道之一。",
         "Howell Co., Chicago maker of tubular steel furniture.",
         [("official_name", "L93", "豪威尔有限公司（Howell Co.）"),
          ("institution_type", "L93", "芝加哥大批量生产的钢管家具制造商")],
         section=US, sub=""),

    card("C8042", "vally-wieselthier", "person", "维莉·维丝赛尔", "Vally Wieselthier", "L95",
         "原维也纳工作室陶瓷车间负责人（1895—1945），1929 年赴纽约成为职业设计师，涉猎陶瓷、玻璃器皿、纺织品与家具，并设计珠宝，为施贵宝大厦作金属电梯门。",
         "Vally Wieselthier, from the Wiener Werkstätte ceramics workshop to New York.",
         [("birth_death", "L95", "维莉·维丝赛尔（Vally Wieselthier, 1895—1945）"),
          ("contribution_scope", "L95", "她成为了一名职业设计师，设计从陶瓷到玻璃器皿、纺织品和家具等各种家居用品"),
          ("representative_works", "L95", "为伊利·雅克·卡恩（Ely Jacques Kahn）的施贵宝大厦（Squibb Building）设计了金属电梯门")],
         section=US, sub=""),

    card("C8043", "bruno-paul", "person", "布鲁诺·保罗", "Bruno Paul", "L97",
         "德意志制造联盟 1907 年成立时少数几位应用艺术家创始成员之一，早年在慕尼黑新艺术运动中活跃，1903 年任柏林应用艺术博物馆馆长；其学生构成赴美德国设计师群体。",
         "Bruno Paul, founding member of the Werkbund and teacher of the German émigrés.",
         [("occupation", "L97", "保罗是1907年德意志制造联盟成立时的创始成员中少数几位应用艺术家之一"),
          ("contribution_scope", "L97", "后来1903年被任命为柏林应用艺术博物馆馆长"),
          ("education", "L97", "他最初在慕尼黑的新艺术运动中非常活跃")],
         section=US, sub=""),

    card("C8044", "kem-weber", "person", "克姆·韦伯", "Kem Weber", "L97",
         "布鲁诺·保罗推荐的德国设计师（1889—1963），因设计旧金山巴拿马—太平洋博览会德国展区而赴美、因战争滞留；1921 年入巴克兄弟家具公司任美术总监，1927 年自开工作室并自称工业设计师，与努特拉、辛德勒共建南加州现代主义。",
         "Kem Weber, who brought Werkbund training to California.",
         [("birth_death", "L97", "克姆·韦伯（Kem Weber, 1889—1963）"),
          ("contribution_scope", "L97", "协助设计了旧金山的“巴拿马—太平洋国际博览会”的德国展区"),
          ("associated_institutions", "L97", "加入了家具公司“巴克兄弟”（Barker Bros.），同年成为了美术总监"),
          ("occupation", "L99", "称自己为一名工业设计师")],
         section=US, sub=""),

    card("C8045", "barker-bros", "institution", "巴克兄弟", "Barker Bros.", "L99",
         "旧金山家具公司，1921 年聘韦伯为美术总监，负责商店室内设计与包装设计；韦伯此后长期任其顾问。",
         "Barker Bros., the San Francisco furniture firm Weber joined.",
         [("official_name", "L97", "家具公司“巴克兄弟”（Barker Bros.）"),
          ("institution_type", "L97", "负责商店的室内设计和包装设计")],
         section=US, sub=""),

    card("C8046", "airliner-chair", "work", "「航线」座椅", "Airliner chair", "L101",
         "韦伯 1934—1935 年设计的座椅，后掠外观追随流线型美学；结构含悬臂座位与降低运输成本的巧妙设计。迪斯尼工作室为放映剧院订购 300 张，却无厂商愿为大众市场生产。",
         "Weber's 1934-35 Airliner chair, admired but never mass-produced.",
         [("title_original", "L101", "1934年到1935年设计的“航线”座椅"),
          ("visual_features", "L101", "这款座椅具有后掠的外观，也许追随了“流线型”美学"),
          ("what_it_encodes", "L101", "它的结构包括一个悬臂座位和一个能使运输较为便宜的巧妙设计")],
         section=US, sub="furniture"),

    card("C8047", "walter-von-nessen", "person", "瓦尔特·冯·内森", "Walter Von Nessen", "L103",
         "布鲁诺·保罗的学生（1889—1943），1925 年赴纽约、两年后开设内森工作室；1920 年代末起以镀铬、纺铝、电木与玻璃纤维设计现代灯具，鲜有对手，其早期带摆臂铜灯虽未大批量生产却为产业界立下新标准。",
         "Walter Von Nessen, the leading designer of modern lighting.",
         [("birth_death", "L103", "瓦尔特·冯·内森（Walter Von Nessen, 1889—1943）"),
          ("contribution_scope", "L103", "两年后成立了设计并制作建筑照明和金属家具的内森工作室"),
          ("occupation", "L103", "作为现代灯具设计师他鲜有对手"),
          ("representative_works", "L103", "他最著名的设计之一是20世纪30年代早期设计的一款带摆臂的铜灯")],
         section=US, sub=""),

    card("C8048", "von-nessen-studio", "institution", "内森工作室", "Von Nessen Studio", "L103",
         "冯·内森 1927 年在纽约成立的工作室，设计与制作建筑照明和金属家具，客户中有多位著名建筑师。",
         "Von Nessen's studio for architectural lighting and metal furniture.",
         [("official_name", "L103", "内森工作室"),
          ("collections", "L103", "设计并制作建筑照明和金属家具")],
         section=US, sub=""),
]
