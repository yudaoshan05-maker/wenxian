# -*- coding: utf-8 -*-
"""ch33 第 12 批：报纸和杂志——南非早期黑人报刊（L320—L332）。"""
import _chapter_util as U
U.CHAPTER = "ch33"
U.CHAPTER_ZH = "非洲（1900—1945）"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "非洲·报纸和杂志"

ITEMS = [
    card("C10110", "missionary-newspaper-publishing", "concept", "传教士报纸出版", "Missionary newspaper publishing", "L320",
         "传教士协会以本土语言办报，兼作联系与识字教化。",
         "Missionary societies used vernacular newspapers for contact and literacy teaching.",
         [("thesis", "L320", "与非洲人口的规模相比，19世纪和20世纪初的报纸读者数量相对较少。"),
          ("context", "L320", "传教士协会是其中重要的出版商，使用本土语言编辑报纸是他们于当地人民建立联系的重要途径之一。"),
          ("influence", "L320", "他们的出版活动，例如上述的书籍和报纸样的小册子，与他们创建的学校一样，并结合多种方式教授人民识字。")],
         section=PS),

    card("C10111", "umshumayeli-wendaba", "publication", "《新闻发布者》", "Umshumayeli Wendaba", "L322",
         "1837—1841年卫理公会印刷，第一份面向黑人读者的报纸。",
         "The first newspaper published for Black readers, 1837–1841.",
         [("contents", "L322", "在1837年至1841年间，“Umshumayeli Wendaba”（传教士）负责卫理公会传教士协会的报纸印刷业务，它是第一份为黑人读者出版的报纸，并催生了许多独立于传教士团体的报纸。")],
         section=PS),

    card("C10112", "john-tengo-jabavu", "person", "约翰·坦恩格·伽巴乌", "John Tengo Jabavu", "L322",
         "政治家教育家，创办首份黑人掌管撰写的科萨语报纸。",
         "Founder of the first Black-edited Xhosa newspaper.",
         [("contribution_scope", "L322", "1884年，作为一位杰出的政治家、教育家，约翰·坦恩格·伽巴乌（John Tengo Jabavu, 1869—1921）创立了用科萨语出版的《非洲的观点》（Imvo Zabantsundu），它是第一个由黑人掌管与撰写的报纸。"),
          ("result", "L322", "虽然伽巴乌主张黑人应该拥有平等权利，并成为妇女权利和公共教育的倡导者，然而该报纸是在白人的支持下建立的，因此他对白人统治的批评态度相对温和。")],
         section=PS),

    card("C10113", "solomon-plaatje", "person", "所罗门·普拉特耶", "Solomon Tshekisho Plaatje", "L324",
         "通晓多语的黑人编辑，保护茨瓦纳语并参与国民大会。",
         "A multilingual Black editor and early ANC secretary.",
         [("birth_death", "L324", "所罗门·普拉特耶（Solomon Tshekisho Plaatje, 1876—1932）"),
          ("contribution_scope", "L324", "普拉特耶精通至少七种语言，他使用英语写作，也关注茨瓦纳语（Setswana language）的保护，首次编译了语音读本。他是《贝邱瓦纳人公报》（Koranta ea Becoana）的合伙人与编辑。"),
          ("result", "L326", "像其他黑人编辑一样，普拉特耶积极参与到南非黑人争取公平的斗争之中，特别是反对种族隔离和不公平的土地分配。"),
          ("result", "L326", "他被选为南非人国民大会第一任秘书长，该大会于1923年更名为非洲国民大会。")],
         section=PS),

    card("C10114", "bechuana-printing-works", "institution", "贝专纳印刷厂", "Bechuana Printing Works", "L326",
         "普拉特耶为办报购置印刷机并雇佣印刷工的印刷厂。",
         "Plaatje's printing works for publishing his newspaper.",
         [("publishing_roles", "L326", "为了发表文章，普拉特耶创建了贝专纳印刷厂（the Bechuana Printing Works），它涉及购买印刷机和雇佣印刷工。")],
         section=PS),

    card("C10115", "tsala-ea-becoana-and-batho", "publication", "《贝专纳人之友》与《人民之友》", "Tsala ea Becoana and Tsala ea Batho", "L326",
         "普拉特耶兼任编辑的两份短暂运营的报纸。",
         "Two newspapers briefly edited by Plaatje.",
         [("contents", "L326", "公报创办后，他成为该报纸的负责人，还兼任其他两个报纸——《贝专纳人之友》（Tsala ea Becoana）和《人民之友》（Tsala ea Batho）的编辑，持续的时间很有限。")],
         section=PS),

    card("C10116", "john-langalibalele-dube", "person", "约翰·朗格里巴拉勒·杜博", "John Langalibalele Dube", "L328",
         "祖鲁报纸创办人，南非人国民大会创始人及首任主席。",
         "Founder of a Zulu newspaper and first president of the SANNC.",
         [("contribution_scope", "L328", "1903年，约翰·朗格里巴拉勒·杜博（John Langalibalele Dube）与人联合创办了第一家祖鲁人的报纸《本命太阳》（Illanga Lase Natal），后来他参与了该报纸的编辑工作。"),
          ("result", "L328", "如前所述，杜博是美国的黑人领袖布克·华盛顿（Booker T. Washington）的忠实崇拜者，和普拉特耶一样，他也是南非人国民大会的创始人，并成为第一任主席。")],
         section=PS),

    card("C10117", "early-black-press-constraints", "concept", "早期黑人报刊的生存限制", "Constraints on the early Black press", "L328",
         "设备、熟练工与发行网络不足，但为激进报刊奠基。",
         "Equipment, skilled labour and distribution limits, yet a basis for later radical papers.",
         [("thesis", "L328", "正如勒斯·斯威泽（Les Switzer）所讲，早期的黑人报纸面临着很大的生存困难，很少能长时间生存。"),
          ("context", "L328", "它们没有充足的印刷设备，而不得不依赖那些黑人熟练印刷工，并缺乏白人出版业那样更广泛的发行网络。"),
          ("influence", "L328", "尽管如此，它们存活的时间不同，并为后来更激进的黑人报纸的出现奠定了基础。")],
         section=PS),

    card("C10118", "bantu-world", "publication", "《班图世界》", "Bantu World", "L330",
         "1932年创刊的全国发行周报，设编辑、广告与印刷部门。",
         "A nationally distributed weekly with editorial, advertising and printing departments.",
         [("bibliographic_boundary", "L330", "早期黑人报纸的读者群主要是中产阶级，这些读者也是《班图世界》（Bantu World，创办于1932年）周报的目标群体。"),
          ("contents", "L332", "与早期的黑人报纸常常由一到两个人共同经营的模式不同，全国发行的《班图世界》拥有自己的编辑、广告和印刷部门，许多黑人在这里接受了专业培训，成为印刷工、打字员、书记员、推销员和记者。")],
         section=PS),

    card("C10119", "bertram-paver", "person", "伯特伦·佩弗", "Bertram Paver", "L330",
         "白人创办者，与黑人投资者合伙经营《班图世界》。",
         "White founder who co-managed Bantu World with Black investors.",
         [("contribution_scope", "L330", "和《英国小报》一样，《班图世界》由白人伯特伦·佩弗（Bertram Paver）创立。"),
          ("result", "L330", "在白人出版集团阿尔戈斯印刷公司（the Argus Printing Company）接管这家报纸之前，佩弗和一些黑人投资者合伙经营这家报纸近一年的时间。")],
         section=PS),

    card("C10120", "argus-printing-company", "institution", "阿尔戈斯印刷公司", "Argus Printing Company", "L330",
         "白人出版集团，借十家周报在南非黑人出版业占据要位。",
         "A white publishing group dominant in Black publishing through ten weeklies.",
         [("publishing_roles", "L330", "受采矿业影响，阿尔戈斯通过旗下的十家周报，在南非黑人出版业中占据着重要位置。")],
         section=PS),

    card("C10121", "bantu-world-visual-culture", "concept", "《班图世界》的视觉与内容扩展", "Bantu World visual and literary expansion", "L332",
         "设妇女版面、选美照片并刊诗歌小说戏剧与绘画。",
         "Women's page, beauty contest photographs, literature and African art.",
         [("thesis", "L332", "创刊后不久，《班图世界》设立了一个妇女主题的版面，对现代非洲女孩的特点与素质展开了持续讨论。"),
          ("context", "L332", "该报纸举办选美比赛，并刊登主要参赛者的照片，成为南非乃至整个非洲最早使用摄影照片举办类似比赛的报纸之一。"),
          ("influence", "L332", "除了新闻，《班图世界》还出版了诗歌、短篇小说、戏剧以及非洲艺术家的绘画作品。")],
         section=PS),
]
