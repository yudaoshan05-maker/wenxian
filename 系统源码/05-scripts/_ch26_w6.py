# -*- coding: utf-8 -*-
"""第 26 章 · 第 6 批：芬兰·工艺意识形态与玻璃业（L167—L195）。"""
import _chapter_util as U

U.CHAPTER = "ch26"
U.CHAPTER_ZH = "斯堪的纳维亚"
U.VERSION = "1.4.0"
from _chapter_util import card

FI = "芬兰"

ITEMS = [
    card("C7538", "finnish-craft-ideology", "concept", "芬兰工艺导向的设计意识形态", "Finnish craft ideology", "L171",
         "芬兰 20 世纪初民族浪漫时期把设计辩论强烈地视为工艺活动，这一取向在脱离俄国之后延续，并以农业经济结构为基础。",
         "The craft-centred design ideology that dominated Finnish national romanticism.",
         [("thesis", "L171", "在20世纪初国家浪漫时期的设计辩论被强烈地视为工艺活动，而这一倾向在芬兰与俄罗斯分离之后仍然存在"),
          ("context", "L171", "当时芬兰是一个以农业为主的国家，这种状况支撑其向重工艺方向发展")],
         section=FI, sub=""),

    card("C7539", "carl-gustaf-estlander", "person", "卡尔·古斯塔夫·耶斯特兰达", "Carl Gustaf Estlander", "L173",
         "芬兰教育家（1834—1910），1871 年创办艺术与工艺品学校，四年后又促成芬兰工艺品和设计协会接手管理该校。",
         "Carl Gustaf Estlander, founder of Finland's first school of arts and crafts (1871).",
         [("occupation", "L173", "教育家卡尔·古斯塔夫·耶斯特兰达（Carl Gustaf Estlander, 1834—1910）"),
          ("contribution_scope", "L173", "建立了一所新的艺术和工艺品学校，为其工作在芬兰手工制品行业的年轻人提供更好的训练"),
          ("representative_works", "L173", "4年后，耶斯特兰达又帮助创立了芬兰工艺品和设计协会（Konstfitföreningen i Finland）来接手管理学校")],
         section=FI, sub=""),

    card("C7540", "konstflit-foreningen", "institution", "芬兰工艺品和设计协会", "Konstflitföreningen i Finland", "L173",
         "耶斯特兰达协助创立、接手管理工艺学校的协会，是芬兰 19 世纪末工艺教育体系的组织载体。",
         "The Finnish Society of Crafts and Design, which took over the craft school.",
         [("official_name", "L173", "芬兰工艺品和设计协会（Konstfitföreningen i Finland）"),
          ("description", "L173", "15年后又发展为国家工业艺术中心学校")],
         section=FI, sub=""),

    card("C7541", "central-school-industrial-art", "institution", "国家工业艺术中心学校", "Central School of Industrial Art", "L173",
         "由工艺学校发展而成的芬兰设计教育中枢，培养家具、装饰艺术与平面设计人才，布鲁诺、洪格尔、维克斯特均出自此校。",
         "The Central School of Industrial Art, Finland's main design school.",
         [("official_name", "L173", "国家工业艺术中心学校"),
          ("description", "L177", "作为工业艺术中心学校一名训练有素的家具设计师")],
         section=FI, sub=""),

    card("C7542", "ornamo", "institution", "设计师协会阿多诺", "Ornamo", "L175",
         "1911 年由林格伦门下学生创立，旨在提高应用艺术领域建筑师与艺术家的社会地位，制定竞赛规则并争取政府资金筹办 1925 年巴黎博览会芬兰馆。",
         "Ornamo, the Finnish designers' association founded in 1911.",
         [("official_name", "L175", "设计师协会阿多诺（Ornamo）"),
          ("description", "L175", "这个协会旨在提高在应用艺术领域建筑师和艺术家的社会地位"),
          ("active_period", "L175", "阿多诺还制定了竞争规则并从政府获得资金支持")],
         section=FI, sub=""),

    card("C7543", "arttu-brummer", "person", "奥托·布鲁诺", "Arttu Brummer", "L177",
         "芬兰最强有力的工艺品提倡者（1891—1951），工业艺术中心学校教师、阿多诺合作者，主张手工比机器更具人性，深刻影响数代设计师。",
         "Arttu Brummer, Finland's most forceful advocate of craft production.",
         [("occupation", "L177", "奥托·布鲁诺（Arttu Brummer, 1891—1951）是芬兰最强有力的工艺品生产提倡者"),
          ("contribution_scope", "L177", "作为工业艺术中心学校一名训练有素的家具设计师，布鲁诺于1919年开始在那儿教学，并对几代学生产生深远影响"),
          ("influence", "L177", "他大力提倡手工艺品，认为其比机器生产更具有人性化")],
         section=FI, sub=""),

    card("C7544", "paris-1925-finnish-pavilion", "event", "1925 年巴黎博览会芬兰馆", "Finnish pavilion, Paris 1925", "L175",
         "阿多诺争取政府资金筹办的芬兰展馆，布鲁诺为其设计家具，是芬兰工艺路线在国际博览会的首次整体亮相。",
         "The Finnish pavilion at the 1925 Paris Exposition, funded through Ornamo's lobbying.",
         [("participants", "L175", "以筹办1925年在巴黎举行的国际艺术博览会（Exposition Internationale des Arts Décoratifs）的芬兰馆"),
          ("associated_works", "L179", "如1925年用于国际艺术博览会（Exposition Internationale des Arts Décoratifs）的芬兰馆")],
         section=FI, sub=""),

    card("C7545", "finnish-parliament-house", "building", "芬兰国会大厦", "Parliament House, Helsinki", "L179",
         "西伦设计、1931 年完工的古典风格建筑，布鲁诺为其设计家具，是芬兰国家项目委托设计的代表。",
         "The Finnish Parliament House by J.S. Sirén, completed 1931.",
         [("building_type", "L179", "国会大厦"),
          ("built_when", "L179", "由建筑师约翰·西格福瑞德·西伦（Johan Sigfrid Sirén, 1889—1961）设计于1931年完工")],
         section=FI, sub=""),

    card("C7546", "karhula", "institution", "卡尔胡拉玻璃厂", "Karhula", "L179",
         "1889 年建立的芬兰玻璃厂，1917 年收购伊塔拉，此后专攻瓶器与压制玻璃；1930 年代以设计竞赛引入功能主义。",
         "Karhula, the Finnish glassworks that acquired Iittala in 1917.",
         [("official_name", "L179", "卡尔胡拉玻璃工厂（Karhula）"),
          ("active_period", "L185", "卡尔胡拉工厂于1917年收购了伊塔拉"),
          ("description", "L185", "最开始卡尔胡拉厂模仿别人的设计销售瓶子和家用玻璃制品")],
         section=FI, sub=""),

    card("C7547", "iittala", "institution", "伊塔拉玻璃厂", "Iittala", "L185",
         "1881 年建立、芬兰最古老的玻璃厂，1917 年被卡尔胡拉收购后专产吹制玻璃，至 1959 年共用卡尔胡拉-伊塔拉名义。",
         "Iittala, Finland's oldest glassworks (1881), specialised in blown glass after 1917.",
         [("official_name", "L185", "伊塔拉玻璃厂（Iittala）"),
          ("active_period", "L185", "而伊塔拉则专门生产吹制玻璃"),
          ("description", "L185", "新公司以卡尔胡拉-伊塔拉的名义销售其玻璃器皿，直到1959年")],
         section=FI, sub=""),

    card("C7548", "riihimaki", "institution", "德利玛基玻璃厂", "Riihimäki", "L185",
         "1910 年建立的芬兰玻璃厂，三家中规模最大也最多样，1927 年起为塔伊托·奥伊制造照明玻璃与容器玻璃。",
         "Riihimäki, the largest and most diversified of the three Finnish glassworks.",
         [("official_name", "L185", "德利玛基厂（Riihimäki）"),
          ("description", "L185", "德利玛基是三家公司中规模最大，也可能是最多样化的公司"),
          ("active_period", "L185", "从1927年起为塔伊托·奥伊公司（Taito Oy）制造照明玻璃以及用作容器和家用的玻璃")],
         section=FI, sub=""),

    card("C7549", "taito-oy", "institution", "塔伊托·奥伊公司", "Taito Oy", "L185",
         "1918 年由工匠、艺术家与厂主合办的芬兰金属制造商，产品从教堂银器到国会大厦铜门，1930 年代以照明灯具为主。",
         "Taito Oy, the Finnish metalware firm founded in 1918, later focused on lighting.",
         [("official_name", "L185", "塔伊托·奥伊公司（Taito Oy）"),
          ("description", "L211", "金属产品的领导品牌塔伊托·奥伊是一家由许多工匠、艺术家、工厂主成立于1918年的制造商"),
          ("active_period", "L211", "20世纪30年代初期Taito主要经营照明灯具")],
         section=FI, sub=""),

    card("C7550", "goran-hongell", "person", "格伦·洪格尔", "Göran Hongell", "L187",
         "工业艺术中心学校出身的装饰艺术家（1902—1973），1932 年任卡尔胡拉兼职艺术顾问，1938 年推出压制玻璃丝绸系列。",
         "Göran Hongell, decorative artist and part-time art adviser at Karhula from 1932.",
         [("occupation", "L187", "格伦·洪格尔（Goran Hongell, 1902—1973）作为一名在工业艺术中心学校训练有素的装饰艺术家"),
          ("contribution_scope", "L187", "于1932年被卡尔胡拉公司聘用为兼职艺术顾问"),
          ("representative_works", "L191", "然而卡尔胡拉-伊塔拉公司在1938年推出了格伦·洪格尔的压制玻璃丝绸（Silko）")],
         section=FI, sub=""),

    card("C7551", "aino-aalto", "person", "艾诺·阿尔托", "Aino Aalto", "L189",
         "芬兰设计师（1894—1949），以波纹状容器在 1932 年卡尔胡拉压制玻璃竞赛获奖，把「为所有人设计良品」带入玻璃业，其成就常被忽视。",
         "Aino Aalto, designer of the Bölgeblick glassware and co-founder of Artek.",
         [("occupation", "L189", "设计师艾诺·阿尔托（Aino Aalto, 1894—1949）"),
          ("contribution_scope", "L189", "其入围的作品由一个喝水杯、瓶樽、小碗、糖罐和奶油浅盘构成"),
          ("representative_works", "L191", "1933年艾诺和她的丈夫，建筑师阿尔瓦·阿尔托（1898—1976）赢得了一个由德利玛基赞助的奖项")],
         section=FI, sub=""),

    card("C7552", "bolgeblick", "work", "波纹状容器", "Bölgeblick", "L189",
         "艾诺·阿尔托 1932 年竞赛入围的压制玻璃器皿系列，表面阶状螺纹，造型简单耐用，体现北欧功能主义的「为所有人设计良品」。",
         "Bölgeblick, Aino Aalto's pressed-glass series with stepped ridges.",
         [("title_original", "L189", "“波纹状容器”（Bölgeblick）"),
          ("visual_features", "L189", "表面由阶状螺纹构成"),
          ("what_it_encodes", "L189", "这种玻璃器皿造型简单且耐用，展现了与“为所有人设计良品”的特征")],
         section=FI, sub=""),

    card("C7553", "riihimaki-flower-series", "work", "德利玛基花朵系列", "Riihimäki flower series", "L191",
         "阿尔托夫妇 1933 年获奖的玻璃系列，喇叭口杯、碗、盘可层层堆叠；最小件过于极端，迟至 1953 年才投产。",
         "The Riihimäki flower series by Aino and Alvar Aalto, stackable pressed glass.",
         [("format", "L191", "由许多大小各异带喇叭口的玻璃杯、碗和盘子组成"),
          ("what_it_encodes", "L191", "以便能够堆叠起来"),
          ("description", "L191", "由于最小号的器皿过于极端，所以这套器皿直到1953年才投入生产")],
         section=FI, sub=""),
]
