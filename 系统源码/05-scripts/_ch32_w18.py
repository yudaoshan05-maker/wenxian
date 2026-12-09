# -*- coding: utf-8 -*-
"""ch32 第 18 批：工业展览、黎凡特展会与纽约世博（L433—L470）。"""
import _chapter_util as U
U.CHAPTER = "ch32"
U.CHAPTER_ZH = "近东及中东地区"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "近东中东·工业展览与黎凡特展会"

ITEMS = [
    card("C9779", "industrial-exhibitions-1920s", "event", "20世纪20年代工业展览", "Industrial exhibitions of the 1920s", "L433",
         "举办系列工业展览，宣传当地生产并增加产品在国外销售机会。",
         "Exhibitions promoted local production and overseas sales.",
         [("cause", "L433", "推动以上新产业在巴勒斯坦和海外发展的主要方式，是20世纪20年代早期举办的一系列工业展览。"),
          ("result", "L433", "展览的目的是宣传日益发展的当地生产，增加当地产品在国外销售的机会。")],
         section=PS),

    card("C9780", "alexander-ezer", "person", "亚历山大·泽尔", "Alexander Ezer", "L439",
         "犹太复古主义者，生于乌克兰，1921年从上海来到巴勒斯坦，1929年将展览推向国际。",
         "A Jewish revivalist from Ukraine who internationalized the fairs in 1929.",
         [("birthplace", "L439", "泽尔出生在乌克兰，1921年从上海来到巴勒斯坦。"),
          ("contribution_scope", "L439", "通过自己的贸易和工业公司，泽尔在1929年将展览推广到国际范围。")],
         section=PS),

    card("C9781", "levant-fair-1932", "event", "第一届黎凡特展会", "First Levant Fair", "L439",
         "1932年开办，Levant指地中海大部与西亚部分地区。",
         "First held in 1932; Levant denotes the Mediterranean and parts of West Asia.",
         [("date", "L439", "第一届黎凡特（Levant）展览会在1932年开办（Levant：指代包括今天的地中海大部分地区和西亚部分地区在内的区域）。")],
         section=PS),

    card("C9782", "levant-fair-1934", "event", "1934年黎凡特展会", "Levant Fair of 1934", "L441",
         "设计上的里程碑，74个展馆、逾60万观众，白色长方体建筑散发地中海气息。",
         "A design milestone with 74 pavilions and 600,000 visitors in white Mediterranean forms.",
         [("date", "L441", "从设计方面看，1934年的黎凡特（Levant）展览会是一个里程碑事件。"),
          ("result", "L441", "展览共包含了74个展馆，接待了超过60万观展人数——特拉维夫市人口的6倍。"),
          ("location", "L441", "展览召开的地址位于雅康河（the Yarkon River）与地中海之间的一个沙区，其中以白色调为主的长方形建筑散发着地中海的气息。"),
          ("context", "L441", "犹太族建筑师制定了该展会的计划并设计了展会的建筑，整个过程没有阿拉伯人参与其中。最终，该区域的大部分阿拉伯人联合抵制这次展会（图32.24）。")],
         section=PS),

    card("C9783", "levant-fair-modern-tradition", "concept", "展会的现代与传统之争", "Modern versus traditional fair design", "L443",
         "1934展会以现代主义布局反击斯托尔斯与阿什比的传统主义方案。",
         "The 1934 fair countered Storrs and Ashbee's traditionalism with modernist planning.",
         [("thesis", "L443", "建造现代化的露天展馆和保留耶路撒冷传统设计是两种截然不同的思路，后者是10年前完成的由斯托尔斯爵士（Sir Roland Storrs）和阿什比(Charles Ashbee)提出的计划。"),
          ("context", "L443", "与斯托尔斯和阿什比在传统风格基础上使用当地材料，依靠当地工匠和建筑师的想法相反，1934年的黎凡特（Levant）展会规划人则设想了各种新的事物，从现代主义布局和展馆设计到园林绿化、内部展览和图像系统。")],
         section=PS),

    card("C9784", "levant-technical-office", "institution", "黎凡特展会科技办公室", "Levant Fair technical office", "L445",
         "由埃尔-哈纳尼与威尔斯克主管，指导展会各方面设计工作。",
         "An office led by El-Hanani and Weltsch directing all fair design.",
         [("official_name", "L445", "由艺术家、建筑师阿里耶·埃尔-哈纳尼（Arieh El-Hanani, 1898—1985）和工程师威利·威尔斯克（Willie Weltsch, 1887—1978）担任主管的一个科技办公室，指导了这场展会各方面的设计工作。")],
         section=PS),

    card("C9785", "arieh-sharon", "person", "亚利耶·沙隆", "Arieh Sharon", "L445",
         "出生于加利西亚的包豪斯学生，为特拉维夫设计多座现代风格建筑。",
         "A Bauhaus student from Galicia who designed modern buildings in Tel Aviv.",
         [("education", "L445", "出生于加利西亚，之前是包豪斯的学生"),
          ("contribution_scope", "L445", "曾为特拉维夫市设计了多座现代风格建筑")],
         section=PS),

    card("C9786", "genia-averbuch", "person", "吉尼亚·埃弗巴克", "Genia Averbuch", "L445",
         "年轻设计师，展会圆形Café Galina的设计者之一。",
         "A young designer and co-designer of the round Café Galina.",
         [("contribution_scope", "L445", "一位年轻的设计师，是这次展会圆形Café Galina的设计者之一。")],
         section=PS),

    card("C9787", "yaakov-nitzan", "person", "雅各·尼特辛", "Yaakov Nitzan", "L447",
         "景观设计先驱，为露天展会进行景观设计。",
         "A landscape pioneer who designed the fair's open-air grounds.",
         [("birth_death", "L447", "雅各·尼特辛（Yaakov Nitzan, 1900—2000）"),
          ("contribution_scope", "L447", "是景观设计的先驱，积极参与当地的园林景观文化发展，为露天展会进行了景观设计。")],
         section=PS),

    card("C9788", "moshe-raviv", "person", "摩西·拉维夫", "Moshe Raviv", "L447",
         "摄影师，为总工会展馆创作多层蒙太奇照片宣传犹太复国主义。",
         "Photographer who made montage photos for the Histadrut pavilion.",
         [("birth_death", "L447", "摩西（Moshe Vorobeichic, 1904—1995），之后改名为摩西·拉维夫（Moshe Raviv）"),
          ("education", "L447", "摩西·拉维夫（Moshe Raviv）在来巴黎学习摄影之前，与克利（Klee）、康定斯基（Kandinsky）和阿尔博斯（Albers）一起在德绍的包豪斯（Dessau Bauhaus）学习。"),
          ("contribution_scope", "L447", "他为总工会（Histadrut）展馆创造了一系列多层次的蒙太奇照片来宣传犹太复国主义运动。")],
         section=PS),

    card("C9789", "flying-camel-logo", "work", "飞行中的骆驼标志", "The Flying Camel", "L449",
         "埃尔-哈纳尼为1932年黎凡特展会设计的标志，寓意沙漠文明飞向未来。",
         "El-Hanani's 1932 fair logo symbolizing desert civilization soaring to the future.",
         [("title_original", "L449", "“飞行中的骆驼”（The Flying Camel）"),
          ("creator", "L449", "由阿里耶·埃尔-哈纳尼（Arieh El-Hanani）为1932年的黎凡特（Levant）展会（彩图64）而设计"),
          ("what_it_encodes", "L449", "该标志的含义是传统的沙漠文明翅膀飞向未来，着重强调这种精神动力。")],
         section=PS),

    card("C9790", "arab-revolt-1936", "event", "1936年阿拉伯起义", "Arab Revolt of 1936", "L449",
         "致1936年黎凡特展会因罢工抗议中断，1939年升级为暴力冲突。",
         "Strikes and protests ended the 1936 fair; revolt turned violent by 1939.",
         [("date", "L449", "这次起义始于1936年，至1939年升级为暴力冲突。"),
          ("result", "L449", "“飞行中的骆驼”在1936年的黎凡特（Levant）展会上再次被使用，展会因阿拉伯人起义引起的罢工和政治抗议而前功尽弃。"),
          ("cause", "L449", "这次起义的原因有许多，包括1933年至1936年间犹太族移民潮的大量涌入、英国军队谋杀阿拉伯宗教领导人事件以及普遍存在的贫困和失业现象。")],
         section=PS),

    card("C9791", "levant-paris-exhibitions", "event", "黎凡特展会参加巴黎展览", "Levant Fair at Paris exhibitions", "L451",
         "由泽尔的城市与工业组织参加1931年殖民地展与1937年世界展。",
         "Ezer's Town & Industry represented Palestine at two Paris exhibitions.",
         [("date", "L451", "黎凡特（Levant）展会参加了巴黎的两个巴勒斯坦展——1931年的殖民地展览会和1937年的世界展览会，由亚历山大·泽尔（Alexander Ezer）的“城市与工业”（Town & Industry）组织。")],
         section=PS),

    card("C9792", "meyer-weisgal", "person", "迈耶·威斯格尔", "Meyer Weisgal", "L451",
         "美国剧院经理人、犹太复国主义活跃分子，组织1939年纽约世博巴勒斯坦馆。",
         "US theater manager and Zionist who organized the 1939 Palestine pavilion.",
         [("contribution_scope", "L451", "世界展览会是由美国犹太复国主义者发起，美国的剧院经理人、犹太复国主义活跃分子迈耶·威斯格尔（Meyer Weisgal）组织的一项活动。")],
         section=PS),

    card("C9793", "new-york-pavilion-1939", "event", "1939年纽约世博巴勒斯坦馆", "Palestine pavilion at the 1939 New York World's Fair", "L451",
         "威斯格尔拒绝盖茨，改由埃尔-哈纳尼设计；旨在描绘犹太人对巴勒斯坦的影响。",
         "Weisgal rejected Geddes and chose El-Hanani; the pavilion depicted Jewish influence.",
         [("date", "L451", "“城市与工业”（原文为Town & Country，此处原文可能有误）还积极参与了1939年在纽约举办的世界博览会巴勒斯坦展馆的设计工作。"),
          ("participants", "L451", "威斯格尔（Weisgal）的一位同事建议由诺曼·贝尔·盖茨（Norman Bel Geddes）设计巴勒斯坦展馆，被威斯格尔拒绝，而最终选择担任黎凡特（Levant）展会技术部门主管的设计师阿里耶·埃尔-哈纳尼（Arieh El-Hanani）设计。"),
          ("cause", "L453", "在纽约，威斯格尔（Weisgal）的目的是描绘犹太人对巴勒斯坦的影响，以此表现在巴勒斯坦的犹太人的存在。"),
          ("result", "L453", "因此，该展馆集中描述了犹太人的事迹，将阿拉伯人排除在外。")],
         section=PS),

    card("C9794", "lee-simonson", "person", "李·西门森", "Lee Simonson", "L455",
         "美国著名舞台设计师，纽约世博巴勒斯坦馆主要设计者。",
         "American stage designer and principal designer of the pavilion.",
         [("occupation", "L455", "一位美国著名的舞台设计师，因绚丽夺目的灯光和富有表现力的舞台设计而闻名"),
          ("contribution_scope", "L455", "纽约展览会的主要设计者是李·西门森（Lee Simonson）"),
          ("representative_works", "L455", "由他设计的戏剧有埃尔默·赖斯（Elmer Rice）的《加算器》（The Adding Machine）等。")],
         section=PS),

    card("C9795", "pavilion-symbolic-objects", "concept", "展馆象征物与入口雕像", "Pavilion symbols and entrance sculptures", "L455",
         "展出大理石地基、犹太教灯台，入口三座铜浮雕代表学者劳动者耕作者。",
         "The pavilion displayed sacred relics and three reliefs of scholar, worker, tiller.",
         [("context", "L455", "展馆充满了各种各样具有象征意义的物品，包括从一所古代的犹太教会堂挖掘出来的大理石地基，以及从罗马提图斯凯旋门的一座雕像得来的一个巨型犹太教灯台。"),
          ("visual_features", "L455", "三座巨型铜制压花浮雕雕像装饰在展馆入口，分别代表学者、劳动者和耕作者（图32.25）。")],
         section=PS),

    card("C9796", "pavilion-journey-gallery", "concept", "展馆天际航行画廊", "Pavilion sky-journey gallery", "L461",
         "观众经移民者兴起、开拓者雕像、改革厅进入描绘犹太精神生活的画廊。",
         "Visitors passed immigrant rise, pioneer statue and reform hall into galleries of Jewish life.",
         [("thesis", "L461", "与在通用汽车公司由盖茨（Norman Bel Geddes）设计的未来世界展示馆一样，观众们通过内部空间经历了一场天际航行。"),
          ("visual_features", "L461", "他们登上一段楼梯，那里展示着移民者的兴起，在顶部见到了开拓者的雕像。经过改革厅后是许多相互连通的画廊，那里展示了一幅幅描绘巴勒斯坦犹太人精神生活的图画。")],
         section=PS),

    card("C9797", "pavilion-dioramas", "work", "展馆动态实景模型", "Pavilion dioramas", "L463",
         "耶路撒冷新城等模型借太阳光线变换场景，与通用、德雷弗斯展品呼应。",
         "Dioramas of Jerusalem and cities used light to shift scenes, echoing GM and Dreyfuss.",
         [("visual_features", "L463", "在一座附加建筑物中展示着一些动态实景模型。其中之一是耶路撒冷新城，通过模仿太阳运动发出的光线来不停地变换场景。"),
          ("context", "L463", "结合艺术照明和舞台艺术，这些实景模型与这次展会GM未来世界展厅里盖茨设计的实景模型以及亨利·德雷弗斯（Henry Dreyfuss）的实景模型相呼应，盖茨建造的是一座高速公路贯通的现代化大都市，德雷弗斯建造的则是民主城。"),
          ("what_it_encodes", "L463", "这三个展品的共同点在于都是由美国舞台布景设计师们创造，而他们均因其戏剧性的灯光和技术创新而闻名。")],
         section=PS),
]
