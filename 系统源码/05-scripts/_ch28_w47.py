# -*- coding: utf-8 -*-
"""ch28 第 47 批：美国政府项目（L976—L982）——FAP 海报部、NRA 标志、REA 招贴与图表统计。"""
import _chapter_util as U
U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·政府项目"

ITEMS = [
    card("C8729", "fap-poster-division", "institution", "联邦艺术项目海报部", "Federal Art Project Poster Division", "L976",
         "FAP 的海报部门 1935—1943 年间制作 35000 张海报，总部在纽约，1938 年扩展到 18 个州，并打破种族歧视藩篱。",
         "The FAP Poster Division produced 35,000 posters between 1935 and 1943.",
         [("official_name", "L976", "海报部"),
          ("location", "L976", "它的主工作室在纽约，但到了1938年，有18个州建立了工作室"),
          ("active_period", "L976", "这个部门在1935年到1943年之间制作了35000张海报"),
          ("publishing_roles", "L978", "海报部打破了种族歧视的藩篱，雇佣了许多非洲裔艺术家")],
         section=US),

    card("C8730", "richard-floethe", "person", "理查德·弗洛斯", "Richard Floethe", "L976",
         "曾在魏玛包豪斯学习的德国印刷工艺师和插画师，领导 FAP 纽约工作室，该工作室比其他工作室创作更多海报。",
         "Richard Floethe, a Bauhaus-trained German printmaker, led the FAP's New York poster workshop.",
         [("birth_death", "L976", "理查德·弗洛斯（Richard Floethe, 1901—1988）"),
          ("education", "L976", "曾在魏玛包豪斯学习的德国印刷工艺师和插画师"),
          ("associated_institutions", "L976", "领导了纽约工作室，这个工作室比其他工作室创作了更多海报")],
         section=US),

    card("C8731", "fap-poster-influences", "concept", "FAP 海报的欧洲现代主义影响", "European modernist influences on FAP posters", "L978",
         "FAP 设计师多以欧洲现代主义者为榜样，其中考弗、卡桑德拉与宾德尔对海报影响较大，远超商业设计师的参照。",
         "FAP poster artists looked to European modernists more than commercial designers did.",
         [("thesis", "L978", "欧洲现代主义者是许多“联邦艺术项目”（FAP）的设计师的主要榜样，远远超过那些为商业客户服务的设计师"),
          ("constitutive_terms", "L978", "在这些海报艺术家中，对FAP海报影响较大的有E.麦克奈特·考弗、A.M.卡桑德拉和约瑟夫·宾德尔")],
         section=US),

    card("C8732", "fap-women-designers", "event", "FAP 海报部的女性设计师", "Women designers at the FAP Poster Division", "L978",
         "海报部雇佣许多非洲裔艺术家，也有许多女性设计师为其设计海报。",
         "Many women designers made posters for the FAP Poster Division.",
         [("participants", "L978", "许多女性设计师也为这个部门设计海报"),
          ("source_basis", "L978", "就像“联邦艺术计划”所做的那样，海报部打破了种族歧视的藩篱，雇佣了许多非洲裔艺术家")],
         section=US),

    card("C8733", "fap-poster-topics", "concept", "FAP 海报的主题与丝印工艺", "FAP poster topics and silkscreen", "L980",
         "海报宣告文化活动、宣传健康安全、鼓励旅游；多采用丝印工艺，色彩更丰富且比平版印刷成本低。",
         "FAP posters announced cultural events, health and safety, and tourism, often made by silkscreen.",
         [("thesis", "L980", "海报宣告文化活动，宣传健康和安全，鼓励旅游"),
          ("constitutive_terms", "L980", "许多海报用丝印的方式制作出来，它能体现更多的色彩，而比平版印刷成本较低")],
         section=US),

    card("C8734", "fap-poster-artists", "event", "FAP 海报艺术家群", "FAP poster artists", "L980",
         "除弗洛斯外，为该项目工作的艺术家包括博克、韦罗尼斯、萨拉、罗兹与米尔豪斯；许多人离开 WPA 后转向绘画或印刷。",
         "FAP poster artists included Vera Bock, Anthony Velonis, Cleo Sara, Jerome Roth and Katherine Milhous.",
         [("participants", "L980", "除了理查德·弗洛斯以外，许多为这个项目工作的艺术家中还包括维拉·博克（Vera Bock，1905—?）、安东尼·韦罗尼斯（Anthony Velonis, 1911—1997）、克莱奥·萨拉（Cleo Sara，生卒不详）、杰罗姆·罗兹（Jerome Roth，生卒不详）和凯瑟琳·米尔豪斯（Katherine Milhous, 1894—1977）"),
          ("result", "L980", "虽然许多FAP的海报设计师是艺术家，并且当他们离开“工作项目总署”（WPA）后转向绘画或印刷制作，但其他人作为插画师或平面设计师继续职业生涯")],
         section=US),

    card("C8735", "nra-eagle", "work", "NRA 蓝鹰标志", "NRA Blue Eagle", "L982",
         "1933 年查尔斯·科恩为国家复兴总署设计的标志，蓝色美国鹰一爪握齿轮代表工业，一爪抓三道闪电代表能源和决心。",
         "Charles Cohen designed the NRA Blue Eagle in 1933 to signify industrial recovery.",
         [("title_original", "L982", "科恩选择了蓝色的美国鹰"),
          ("creator", "L982", "费城艾耶父子广告公司的美术总监查尔斯·科恩收到“国家复兴总署”（NRA）标志设计的委托"),
          ("year", "L982", "1933年"),
          ("visual_features", "L982", "一个爪握着齿轮表示工业，另一个爪抓着三道闪电代表能源和决心"),
          ("what_it_encodes", "L982", "他们想设计一个贴纸或窗卡，让商家可以展示出来，表明他们得到了来自NRA的支持")],
         section=US),

    card("C8736", "rea-posters", "work", "农村电气化管理局招贴", "REA posters", "L982",
         "1937 年莱斯特·比尔为 REA 设计的农村招贴，用灯泡、水龙头、洗衣机等简单形象和照片表现电力优点。",
         "Lester Beall designed REA posters in 1937 showing the benefits of electricity to rural Americans.",
         [("title_original", "L982", "“农村电气化管理局”（REA）委托莱斯特·比尔设计一套招贴在农村地区宣传REA"),
          ("creator", "L982", "比尔创作了一些简单的形象描述电力的优点，灯泡、水龙头、洗衣机，中间写着“radio”（收音机）（彩图48）"),
          ("year", "L982", "1937年，那时候还没有电"),
          ("medium", "L982", "他还用照片设计了两种主要针对农村居民的其他系列的招贴，表达对这个项目的满意程度和项目的益处")],
         section=US),

    card("C8737", "rudolph-modley", "person", "鲁道夫·莫德利", "Rudolph Modley", "L982",
         "纽拉特的学生，将维也纳发明的「图形统计」技术引入美国，撰写许多相关主题书籍。",
         "Rudolph Modley, a student of Neurath, brought the Vienna method of Isotype to the US.",
         [("contribution_scope", "L982", "被纽拉特的学生，许多此类主题书籍的作者鲁道夫·莫德利（Rudolph Modley，生卒不详）在美国推广开来"),
          ("education", "L982", "这种方式由奥托·纽拉特在维也纳发明出来（见第25章）")],
         section=US),

    card("C8738", "us-government-design-commissions", "concept", "美国政府的职业设计师委托", "US government commissions to professional designers", "L982",
         "政府除救济性项目外也为特殊项目雇佣职业设计师，如 NRA 标志、REA 招贴和用图形统计表达社会数据。",
         "The US government also commissioned professional designers for specific projects.",
         [("thesis", "L982", "政府也为一些特殊项目雇佣职业设计师"),
          ("constitutive_terms", "L982", "政府也利用了“图形统计”这项技术表达社会数据")],
         section=US),
]
