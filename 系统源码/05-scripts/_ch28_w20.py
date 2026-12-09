# -*- coding: utf-8 -*-
"""第 28 章 · 第 20 批：女性与有色人种设计师及其发明路径（L378—L394）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·性别与族裔"

ITEMS = [
    card("C8280", "irene-pasinski", "person", "艾琳·帕森斯基", "Irene Pasinski", "L378",
         "卡耐基理工学院工业设计专业毕业生（1923—2002），在该领域非常成功的少数女性设计师之一。",
         "Irene Pasinski, among the few women to succeed in industrial design.",
         [("birth_death", "L378", "艾琳·帕森斯基（Irene Pasinski, 1923—2002）"),
          ("education", "L378", "卡耐基理工学院工业设计专业的毕业生")],
         section=US, sub=""),

    card("C8281", "belle-kogan", "person", "贝尔·科根", "Belle Kogan", "L378",
         "美国工业设计师（1902—2000），1932 年在纽约开设事务所并获成功；聘其他女性入工作室，被认为是第一位雇佣非洲裔美国设计师的人。",
         "Belle Kogan, who hired women and the first African American designer.",
         [("birth_death", "L378", "贝尔·科根（Belle Kogan, 1902—2000）"),
          ("contribution_scope", "L378", "1932年开设了纽约事务所"),
          ("critique", "L378", "还被认为是第一位雇佣非洲裔美国设计师的人")],
         section=US, sub=""),

    card("C8282", "gender-barrier", "concept", "女性进入工业设计的阻力", "the gender barrier in industrial design", "L378",
         "制造商相信女性更能感知客户需求，却又有抵触的制造商与怀疑的工程师不相信女性能具备设计成功产品所需的机械能力；这种矛盾使多数女性转向室内、纺织品或纤维设计。",
         "The double bind facing women designers.",
         [("thesis", "L378", "她曾经描述作为一名女设计师所面对的困难"),
          ("context", "L378", "她会遇到一些抵触的制造商和怀疑的工程师，他们不相信女性能有设计一款成功产品的机械方面的能力"),
          ("critique", "L378", "许多女性改为进入一些相关领域，如室内、纺织品或纤维设计")],
         section=US, sub=""),

    card("C8283", "vernon-winslow", "person", "弗农·温斯洛", "Vernon Winslow", "L380",
         "非裔美国艺术家与评论者（？—1993），1940 年在《财富》月刊上赞扬黑人艺术家创造了「黑人的文艺复兴」，同时指出白人工业攫取了艺术信息、黑人被排除在工业所有权与参与权之外。",
         "Vernon Winslow, who named a Black renaissance and its limits.",
         [("birth_death", "L380", "弗农·温斯洛（Vernon Winslow, ?—1993）"),
          ("contribution_scope", "L380", "赞扬黑人艺术家，提出他们创造了“黑人的文艺复兴”"),
          ("critique", "L380", "当前白人艺术家的信息被白人的工业重新捕获，我们沦为一个贫困无助的群体，没有工业的所有权或参与权")],
         section=US, sub=""),

    card("C8284", "industrial-translation", "term", "「工业化的翻译」", "translation into industry", "L380",
         "温斯洛的诊断：黑人艺术家缺少把创作转化为工业产品的中介机制——白人画家可转商业摄影或广告，雕塑家可参与汽车、电熨斗、收音机、电话的设计，黑人艺术家则被局限在绘画与神话题材雕塑。",
         "The missing translation of art into industry.",
         [("term_original", "L380", "根据温斯洛所言，缺乏“工业化的翻译”的方式"),
          ("definition", "L380", "在白人的世界，画家可以从事商业摄影或广告设计，雕塑家可以帮助设计汽车或电熨斗、收音机或电话等大量的产品")],
         section=US, sub=""),

    card("C8285", "regional-art-centers", "institution", "区域艺术中心", "regional art centres", "L382",
         "罗斯福「工作项目总署」（WPA）下属机构，其中心与海报、家具工作室让黑人与白人并肩工作，是温斯洛看到的突破口。",
         "The WPA art centres where Black and white artists worked together.",
         [("official_name", "L382", "“区域艺术中心”"),
          ("parent_institution", "L382", "作为富兰克林·D.罗斯福的“工作项目总署”（WPA）的一部分的"),
          ("institution_type", "L382", "在这些中心以及WPA为海报和家具制作设立的工作室中，黑人和白人可以并肩工作")],
         section=US, sub=""),

    card("C8286", "independent-inventor-route", "concept", "独立发明人路径", "the independent-inventor route", "L384",
         "在两战之间缺少社会藩篱的领域：黑人以独立发明人身份提交效果图取得专利，再出售专利或自行市场化；女性同样有悠久的发明史。",
         "Patents as the route open to those shut out of firms.",
         [("thesis", "L384", "黑人活跃地成为了独立发明人"),
          ("context", "L384", "他们可以提交适当的效果图获得专利，接着出售专利或找到途径自己将产品市场化"),
          ("critique", "L384", "对女性而言同样如此，从美国共和国的初期开始，她们就有了丰富的发明史")],
         section=US, sub=""),

    card("C8287", "garrett-morgan", "person", "加勒特·摩根", "Garrett Morgan", "L386",
         "非裔美国发明家（1877—1963），先以办报致富；早期专利包括保护救援者的气体面具，另有交通信号改进，最终把专利卖给通用电气获 4 万美元，成为「大公司低价买专利、数倍获利」的典型。",
         "Garrett Morgan, inventor of the gas mask and a traffic signal.",
         [("birth_death", "L386", "加勒特·摩根（Garrett Morgan, 1877—1963）"),
          ("contribution_scope", "L386", "最初通过创办非洲裔美国人的报纸致富"),
          ("representative_works", "L386", "他最早获得专利的发明之一是一种气体面具")],
         section=US, sub=""),

    card("C8288", "morgan-traffic-signal", "work", "摩根交通信号", "Morgan traffic signal", "L386",
         "摩根发明的 T 型杆交通信号，三位置为停止、通行与全向停止以保障行人过街；在波茨 1920 年底特律信号基础上加装机械连杆，可在一定距离外控制。",
         "Morgan's T-shaped three-position traffic signal.",
         [("title_original", "L386", "他还发明了一种交通信号"),
          ("visual_features", "L386", "那是一种T型杆，有三个位置：停止、走和停止所有方向的交通以保障行人安全穿过马路的第三个位置"),
          ("what_it_encodes", "L386", "摩根添加了通过机械链接在一定距离外控制灯的可能性")],
         section=US, sub=""),

    card("C8289", "william-potts", "person", "威廉·波茨", "William Potts", "L386",
         "美国警官，1920 年在底特律最先发明人们熟悉的交通指示灯，摩根的信号即其变更版。",
         "William Potts, who built the first familiar traffic light.",
         [("occupation", "L386", "这是1920年在底特律由威廉·波茨（William Potts）最先发明的我们熟悉的交通指示灯的一种变更版")],
         section=US, sub=""),

    card("C8290", "mary-jane-reynolds", "person", "玛丽·琼·雷诺兹", "Mary Jane Reynolds", "L388",
         "1920 年代非裔美国女性发明家（生卒不详），发明吊装重型物品的齿轮机构。",
         "Mary Jane Reynolds, who invented a hoisting gear.",
         [("contribution_scope", "L388", "她发明了一种吊装重型物品的齿轮机构")],
         section=US, sub=""),

    card("C8291", "marjorie-joyner", "person", "马乔里·斯图尔特·乔伊娜", "Marjorie Stuart Joyner", "L390",
         "非裔美国女性发明家（1896—1994），1928 年取得烫发机专利（钩在吹风机罩上的一套细棒），并转让给 C. J. 沃克夫人制造公司，广泛用于发型沙龙。",
         "Marjorie Joyner, whose permanent-wave machine went to Madam Walker's.",
         [("occupation", "L390", "凭借一种烫发机取得专利"),
          ("contribution_scope", "L390", "乔伊娜将这个专利转让给 C. J. 沃克夫人制造公司，他们将这项设备广泛地用在发型沙龙内")],
         section=US, sub=""),

    card("C8292", "madam-cj-walker-company", "institution", "C.J.沃克夫人制造公司", "Madam C. J. Walker Manufacturing Company", "L390",
         "非裔美国企业，收购乔伊娜的烫发机专利并在发型沙龙中广泛使用，使发明人获得可观收入。",
         "Madam Walker's company, which put Joyner's machine to work.",
         [("official_name", "L390", "C. J. 沃克夫人制造公司"),
          ("collections", "L390", "他们将这项设备广泛地用在发型沙龙内")],
         section=US, sub=""),

    card("C8293", "beulah-louise-henry", "person", "比乌拉·路易斯·亨利", "Beulah Louise Henry", "L392",
         "美国白人女性发明家（1887—1973），人称「爱迪生女士」，一生获 110 项专利；首项为 1912 年真空冰淇淋冰柜，另有手袋、可换布盖阳伞、带弹簧腿的肥皂玩偶与 1930 年的「原型图」复制设备。",
         "Beulah Louise Henry, 'Lady Edison', with 110 patents.",
         [("birth_death", "L392", "比乌拉·路易斯·亨利（Beulah Louise Henry，1887—1973）"),
          ("occupation", "L392", "经常被称为“爱迪生女士”"),
          ("contribution_scope", "L392", "亨利一生中获得了多达110项专利")],
         section=US, sub=""),

    card("C8294", "henry-umbrella-company", "institution", "亨利雨伞和阳伞公司", "Henry Umbrella and Parasol Company", "L392",
         "亨利为销售自己设计的多色可换盖阳伞而创办的公司，另有第二家亨利公司销售其他专利产品。",
         "The company Henry founded to sell her own parasols.",
         [("official_name", "L392", "亨利创办了“亨利雨伞和阳伞公司”销售她的阳伞")],
         section=US, sub=""),

    card("C8295", "maude-adams", "person", "玛迪·亚当斯", "Maude Adams", "L394",
         "美国发明家（1872—1953），在通用电气开发用于彩色电影放映机的白炽灯泡，并改进彩色电影投射灯。",
         "Maude Adams, who developed a projector lamp at GE.",
         [("birth_death", "L394", "玛迪·亚当斯（Maude Adams, 1872—1953）"),
          ("contribution_scope", "L394", "在通用电气公司开发了一种白炽灯泡，被广泛应用在彩色电影放映机中")],
         section=US, sub=""),

    card("C8296", "edith-clarke", "person", "伊迪丝·克拉克", "Edith Clarke", "L394",
         "美国电气工程师（1883—1959），曾在通用电气工作，1925 年获专利的计算机可监控并预测输电线路与其他设备的运行状况。",
         "Edith Clarke, who patented a power-line computer.",
         [("birth_death", "L394", "伊迪丝·克拉克（Edith Clarke, 1883—1959）"),
          ("representative_works", "L394", "1925年获得了一项专利，是一台能够监控和预测电力传输线和其他设备的运行情况的计算机")],
         section=US, sub=""),

    card("C8297", "opportunity-not-talent", "concept", "机会而非天赋", "opportunity, not talent", "L394",
         "本书对女性与有色人种在工业设计领域缺席的解释：并非天赋不足，而是偏见造成的机会匮乏；同期女性在家庭维护、农业与医药等领域仍有大量发明。",
         "Absence from industrial design was a matter of access.",
         [("thesis", "L394", "女性和有色人群并非因为缺乏天赋，才在工业设计师的领域中并不活跃，而是由于各种偏见导致缺乏机会"),
          ("context", "L394", "在这段时期，女性还在多个领域创造了其他一些发明，如家庭维护、农业和医药类")],
         section=US, sub=""),
]
