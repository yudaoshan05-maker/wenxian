# -*- coding: utf-8 -*-
"""ch33 第 4 批：手工艺学校与阿奇莫塔学院（L88—L106）。"""
import _chapter_util as U
U.CHAPTER = "ch33"
U.CHAPTER_ZH = "非洲（1900—1945）"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "非洲·手工艺教育"

ITEMS = [
    card("C9992", "missionary-craft-training", "concept", "传教士手工艺培训", "Missionary craft training", "L88",
         "19世纪传教士开手工培训，殖民政府延续，为传教目的非产业培育。",
         "Missionaries taught crafts for evangelism, a model colonial governments kept.",
         [("thesis", "L88", "乡村经济模式中手工业者所遵循的传统学徒制，以及城市移民开设的临时企业，这两者与19世纪开始的基督教传教士对手工艺的专业培训存在差异，传教士的做法被之后的殖民政府继续推行。"),
          ("context", "L88", "19世纪50年代，天主教教父在达喀尔（Dakar）对一小群学生传授手工技艺，20世纪早期的法国政府将其作为教化使命的一部分，在该市设立了技工学校——皮内特-拉普拉特学校（the École Pinet-Laprade），在这里学生们开始学习手工技艺。"),
          ("result", "L90", "所有这些早期传教活动的重点并不是要培育产业的发展，而是进一步达到传教本身的目的，通过为不再参与部落生活或为生计而学习技术的年轻教徒提供工作，以维持和发展传道事业。")],
         section=PS),

    card("C9993", "ecole-pinet-laprade", "institution", "皮内特-拉普拉特学校", "École Pinet-Laprade", "L88",
         "20世纪早期法国政府在达喀尔设技工学校教手工技艺。",
         "A French technical school in Dakar teaching crafts.",
         [("official_name", "L88", "20世纪早期的法国政府将其作为教化使命的一部分，在该市设立了技工学校——皮内特-拉普拉特学校（the École Pinet-Laprade），在这里学生们开始学习手工技艺。")],
         section=PS),

    card("C9994", "basel-mission-gold-coast", "institution", "崇真会黄金海岸培训", "Basel Mission in the Gold Coast", "L90",
         "崇真会培训非洲儿童并办工业企业，提供轮匠木匠铁匠等工作。",
         "The Basel Mission trained African children and ran industrial workshops.",
         [("official_name", "L90", "崇真会（The Basel Mission）在黄金海岸的对许多分支机构对非洲儿童进行培训，还开放了若干处为加入者提供工作机会的工业企业，包括轮匠、木匠、铁匠和受过其他机械技艺训练的工人。")],
         section=PS),

    card("C9995", "colonial-craft-education-policy", "concept", "殖民手工艺教育政策", "Colonial craft education policy", "L92",
         "法英教育满足殖民需求，不培工程工业管理，只培低层职员机械技工。",
         "Colonial schooling trained low-level clerks and mechanics, not engineers.",
         [("thesis", "L92", "法国和英国在手工艺教育方面的相关政策，与基督教学校的宗旨一样，前者是为了满足殖民需求，后者的服务对象是赞助他们的诸多教派。"),
          ("critique", "L92", "由于法国和英国对发展其殖民地工业的兴趣不大，所以不会培养非洲青年在先进科技领域（如工程或工业管理）的发展，而更愿意他们从事低层次事务，如在殖民地行政机关的职员，协助维护铁路、进口车辆或少数已有的工业化种植园运营的机械技工，能够在建筑业工作的木匠、建筑工以及家具工匠和金属制造工人。")],
         section=PS),

    card("C9996", "british-schools-nigeria", "concept", "英国在尼日利亚的学校", "British schools in Nigeria", "L94",
         "培训家具办公设备鞋与工具及装订，农村受雇于铁路公共工程印刷厂。",
         "British schools taught furniture, shoes and bookbinding in Nigeria.",
         [("context", "L94", "英国政府的学校在尼日利亚培训学生制作家具、办公室设备、鞋子以及一些工具，同样也培训装订技术。"),
          ("context", "L94", "在农村地区，手工艺人和技工受雇于政府开办的工厂，包括铁路、公共工程部门和印刷业。"),
          ("result", "L94", "手工艺人逐步熟练掌控机械设备，并最终取代了许多欧洲工人。")],
         section=PS),

    card("C9997", "makerere-college-1921", "institution", "马凯雷雷学院", "Makerere College", "L96",
         "1921年乌干达成立，初训木匠与机械技工，后成艺术教育重镇。",
         "A 1921 Ugandan college first training carpenters and mechanics.",
         [("active_period", "L96", "其一是1921年在乌干达（Uganda）成立的马凯雷雷学院（Makerere College），最初培训木匠和机械技工"),
          ("context", "L102", "1937年左右，特罗韦尔（Trowell）开始在马凯雷雷学院（Makerere College）教授一个艺术实验班，并把她的观念付诸教学实践。")],
         section=PS),

    card("C9998", "achimota-college-1924", "institution", "阿奇莫塔学院", "Achimota College", "L96",
         "1924年戈吉斯伯格支持下由阿格雷与弗雷泽在黄金海岸创办。",
         "A 1924 Gold Coast college founded under Governor Guggisberg.",
         [("active_period", "L96", "位于黄金海岸（阿克拉附近）的阿奇莫塔学院（Achimota College），该学院在殖民地总督将军弗雷德里克·戈登·格吉斯伯格（Frederick Gordon Guggisberg）先生的支持下，由瓦格依·阿格雷（Kwegyir Aggrey）博士和Rev. A. G. 弗雷泽（Rev. A. G. Fraser）于1924年共同创办。"),
          ("context", "L104", "1927 年，阿奇莫塔学院（Achimota College）开始教学活动，成立 3 年后，这所学院成为黄金海岸的非洲人精英学校。"),
          ("context", "L104", "它的目的是向学生灌输西方价值观，同时也敦促他们保护自己的传统。")],
         section=PS),

    card("C9999", "margaret-trowell", "person", "玛格丽特·特罗韦尔", "Margaret Trowell", "L98",
         "英国人，1939在马凯雷雷创艺术学校，强调艺术源于内心与日常连续性。",
         "A British teacher who founded an art school at Makerere in 1939.",
         [("birth_death", "L98", "玛格丽特·特罗韦尔（Margaret Trowell，？—1984）"),
          ("education", "L98", "一位在伦敦完成学业的英国人，1929年跟随她的医生丈夫来到肯尼亚，并于1935年到了乌干达。"),
          ("contribution_scope", "L98", "受艺术家、手工艺建筑师威廉·莱瑟比（William Lethaby）思想的影响，她的艺术理论强调艺术在日常生活方方面面的连续性，她坚信艺术来源于个人内心而不是来自对外部的模仿。"),
          ("contribution_scope", "L102", "在马凯雷雷学院（Makerere College）开始教学生涯后，特罗韦尔在1939年以新的教学方式创立艺术学校，进一步发展了她的教学理论。")],
         section=PS),

    card("C10000", "african-art-crafts-book", "work", "《非洲艺术与手工艺》", "African Art and Crafts", "L100",
         "特罗韦尔1937著作，主张遵循传统学徒制教学延续乡村精神，与英政策相悖。",
         "Trowell's 1937 book advocating traditional apprenticeship in art teaching.",
         [("date", "L100", "1937年，特罗韦尔（Trowell）出版了一本重要著作——《非洲艺术与手工艺：在学校的发展》，她在书中提出了非洲学生的艺术教学的指导原则。"),
          ("thesis", "L100", "用她的话来说，当地专业人士应该遵循传统的学徒制进行教学，使得乡村精神得以延续。这个激进的主张与英国的政策背道而驰，政府主张从利物浦委派艺术专家对当地人进行欧洲技术的培训。")],
         section=PS),

    card("C10001", "achimota-traditional-objects", "concept", "阿奇莫塔传统物教学", "Traditional objects at Achimota", "L106",
         "非洲手艺人教雕刻刀具礼仪凳汤勺，但传统语境与实用分离仅作文化符号。",
         "Traditional objects taught as cultural symbols, detached from context.",
         [("thesis", "L106", "非洲手工艺人教授学生雕刻刀具、礼仪凳子、汤勺以及其他传统的日常用物。"),
          ("critique", "L106", "但在阿奇莫塔学院，传统语境与实际应用的现状相分离，这些物品单纯地被当作非洲文化的符号对待。"),
          ("context", "L106", "其他课程还包括编织、装订、金工和银器制作。")],
         section=PS),

    card("C10002", "hans-meyerowitz", "person", "H.V.迈耶罗维茨", "H. V. Meyerowitz", "L108",
         "柏林应用艺术学校研究木雕的德国人，1937任艺术与手工艺主管，以本土技艺替代西式教学。",
         "A German woodcarver who replaced Western art teaching with local craft curricula.",
         [("education", "L108", "迈耶罗维茨（Meyerowitz）是一位在柏林应用艺术学校研究木雕的德国人"),
          ("contribution_scope", "L108", "当H.V.迈耶罗维茨（H.V.Meyerowitz,1900—1945）被聘为艺术与手工艺的主管后，这一切在1937年发生了改变。"),
          ("contribution_scope", "L108", "他创建了新的艺术与手工艺系，以基于当地技能和传统技艺的课程替代西方式的艺术教学。")],
         section=PS),

    card("C10003", "west-african-research-institute", "institution", "西非研究机构计划", "West African research institute plan", "L110",
         "迈耶罗维茨计划的研究所结合传统手工业与现代技术孵化小企业，研究印刷木工金工玻璃。",
         "A planned institute combining crafts and modern technology for small enterprises.",
         [("thesis", "L110", "迈耶罗维茨（Meyerowitz）同时对发展基于手工艺技能的企业感兴趣。"),
          ("institution_type", "L110", "任职后不久，他就开始计划筹办西非的艺术、工业与社会科学的研究所，这个机构将传统手工业与现代技术相结合来孵化小规模企业。"),
          ("collections", "L110", "研究所的具体研究内容有印刷、木工、金工、玻璃手工与森林产品的使用。")],
         section=PS),
]
