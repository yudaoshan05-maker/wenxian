# -*- coding: utf-8 -*-
"""第 28 章 · 第 19 批：R.巴克敏斯特·富勒（L357—L374）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·富勒"

ITEMS = [
    card("C8266", "buckminster-fuller", "person", "R.巴克敏斯特·富勒", "R. Buckminster Fuller", "L357",
         "美国发明家兼设计师，其身份超越一般顾问设计师：反对有计划废止制，主张以最小能耗经济地利用世界资源；在 1930 年代设计师中几乎是唯一关心能源有效利用与工业回收的人。",
         "Buckminster Fuller, inventor-designers' conscience on resources.",
         [("occupation", "L357", "R. 巴克敏斯特·富勒既是一位发明家又是设计师"),
          ("contribution_scope", "L357", "他反对有计划废止制度，支持经济地利用世界的资源的设计理念"),
          ("critique", "L357", "20世纪二三十年代，设计领域很少有设计师意识到要对环境管理的问题负责")],
         section=US, sub=""),

    card("C8267", "dymaxion-idea", "term", "「以最小能耗获得最大益处」", "maximum gain from minimum energy", "L361",
         "富勒的设计纲领：1927 年提出发展「一种归纳和预期设计能力的艺术与科学」，为社会需求而设计，并以最小能耗取得最大效益。",
         "Fuller's principle of maximum gain from minimum energy.",
         [("term_original", "L359", "提出要发展 “一种归纳和预期设计能力的艺术与科学”，致力于为社会需求而设计"),
          ("definition", "L361", "表达了他“以最小能耗获得最大益处”的理念")],
         section=US, sub=""),

    card("C8268", "shelter-4d", "work", "「节能住宅」", "Dymaxion House", "L361",
         "富勒 1927 年设计的第一栋节能住宅，由模块化元素构成、地板自中心悬空，可经气舱送风，打好地基后一天内建成；含高效过滤循环与废物处理系统。",
         "Fuller's 1927 Dymaxion House.",
         [("title_original", "L361", "他设计了他的第一栋“节能住宅”"),
          ("visual_features", "L361", "这栋住宅由模块化元素构成，地板从中心悬空"),
          ("what_it_encodes", "L361", "房子可以通过气舱传递空气，并且在打好地基的情况下可以在一天内建成")],
         section=US, sub=""),

    card("C8269", "dymaxion-car", "work", "「节能」汽车", "Dymaxion Car", "L366",
         "富勒 1930 年代开发的泪滴形三轮汽车，两轮在前、一轮在转向装置之后；时速逾 100 迈、可载 11 人，但止于原型阶段。",
         "The Dymaxion Car, a teardrop on three wheels.",
         [("title_original", "L366", "他设计了“节能”汽车（Dymaxion Car）"),
          ("visual_features", "L366", "这款汽车具有泪滴形造型和三个轮子，两个轮子在前面，一个在转向装置后面"),
          ("what_it_encodes", "L366", "虽然这种汽车能够达到每小时100迈以上的速度，并且能搭载11名乘客，但它并没有超出原型的阶段")],
         section=US, sub=""),

    card("C8270", "wichita-house", "work", "威奇塔住宅", "Wichita House", "L372",
         "富勒家具与住宅兴趣的延续，圆形住宅，地板如「节能住宅」那样自中央桅杆悬空。",
         "The circular Wichita House hung from a central mast.",
         [("title_original", "L372", "开发了威奇塔住宅（Wichita House）"),
          ("visual_features", "L372", "这是一栋圆形的住宅，地板就像前面的“节能住宅”那样，从中间桅杆处悬空")],
         section=US, sub=""),

    card("C8271", "dymaxion-deployment-unit", "work", "「节能部署单元」", "Dymaxion Deployment Unit", "L372",
         "富勒 1940—1941 年与巴特勒制造公司合作的产品，把瓦楞钢板粮食储存箱改造为单元房屋；逾千套被造作战时临时房屋，充雷达站、医院与宿舍，后因钢材优先供应军备而减产。",
         "The Dymaxion Deployment Unit, a grain bin turned shelter.",
         [("title_original", "L372", "他与巴特勒制造公司（Butler Manufacturing Company）合作制造“节能部署单元”（Dymaxion Deployment Unit）"),
          ("what_it_encodes", "L372", "“节能部署单元”的目的是将巴特勒公司的瓦楞钢板粮食储存箱改为单元房屋"),
          ("format", "L372", "后来1000多个这样的房屋被设计出来作为战时的临时房屋，充当雷达站、医院和宿舍")],
         section=US, sub=""),

    card("C8272", "butler-manufacturing", "institution", "巴特勒制造公司", "Butler Manufacturing Company", "L372",
         "美国钢制储粮箱制造商，与富勒合作把瓦楞钢板粮箱改造为「节能部署单元」住房。",
         "Butler, which turned grain bins into wartime housing.",
         [("official_name", "L372", "巴特勒制造公司（Butler Manufacturing Company）"),
          ("collections", "L372", "将巴特勒公司的瓦楞钢板粮食储存箱改为单元房屋")],
         section=US, sub=""),

    card("C8273", "nine-chains-to-the-moon", "publication", "《月亮的九条锁链》", "Nine Chains to the Moon", "L374",
         "富勒 1938 年的著作，其中文章与为《财富》杂志所作的调查报告提出大量重新利用工业材料的计划，并附世界能源地图。",
         "Fuller's 1938 book on reusing industrial materials.",
         [("title_original", "L374", "富勒在1938年出版的著作《月亮的九条锁链》中的文章"),
          ("contents", "L374", "提出许多重新利用工业材料的计划，同时还制定了一张世界能源地图")],
         section=US, sub="monograph"),

    card("C8274", "fortune-magazine", "institution", "《财富》杂志", "Fortune", "L374",
         "美国商业杂志，1930 年代委托富勒开展调查报告，成为其能源与材料再利用构想发表渠道之一。",
         "Fortune, where Fuller published his energy research.",
         [("official_name", "L374", "为《财富》杂志开展的调查报告")],
         section=US, sub=""),

    card("C8275", "world-energy-map", "work", "世界能源地图", "World Energy Map", "L374",
         "富勒依据新的地图投影方式绘制的能源地图，用以把人口分布与可利用能源对应起来。",
         "Fuller's map linking population to available energy.",
         [("title_original", "L374", "制定了一张世界能源地图"),
          ("what_it_encodes", "L374", "这张地图基于一种新的地图投影方式，便于将人口分布和可利用的能源联系起来")],
         section=US, sub=""),

    card("C8276", "resource-conscious-design", "concept", "资源意识的设计", "resource-conscious design", "L374",
         "富勒在 1930 年代独自提出的立场：设计应对能源有效利用与工业回收负责；这一议题直到很久以后才成为设计领域的中心问题。",
         "Design answerable for energy and recycling, decades early.",
         [("thesis", "L374", "20世纪30年代的设计师中，富勒几乎是唯一一位关心有效能源利用和工业回收问题的设计师"),
          ("context", "L374", "这些问题在此后多年中没成为设计领域的中心问题")],
         section=US, sub=""),

    card("C8277", "fuller-bathroom-unit", "work", "富勒卫浴组合系统", "Fuller bathroom unit", "L361",
         "富勒 1931 年为美国散热器公司开发的第一款大批量生产卫浴组合系统，1936 年在菲尔普斯-道奇公司支持下重作改造；其思路来自船与飞机上的用水方式。",
         "Fuller's prefabricated bathroom, first mass-produced in 1931.",
         [("title_original", "L361", "他为美国散热器公司开发了他的第一款大批量生产的卫浴组合系统"),
          ("what_it_encodes", "L361", "1936年他又在菲尔普斯-道奇（Phelps-Dodge）公司的支持下重新改造了这套系统")],
         section=US, sub=""),

    card("C8278", "world-town-planning", "concept", "世界城镇规划", "world town planning", "L361",
         "富勒 1927 年在「4-D 时钟锁链」论文中提出的全球性方案，以先进的科学与技术方式解决世界住房问题。",
         "Fuller's planetary scheme for world housing.",
         [("thesis", "L361", "在1927年的“4-D时钟锁链”的论文中，富勒提出了他的“世界城镇规划”"),
          ("context", "L361", "这个方案提出了解决世界住房问题的先进的科学和技术方式")],
         section=US, sub=""),

    card("C8279", "4d-timelock", "publication", "「4-D 时钟锁链」", "4D Timelock", "L361",
         "富勒 1927 年的论文，首次公开其「世界城镇规划」与「全球性设计方案」的偏好，是其设计思想的纲领性文本。",
         "Fuller's 1927 tract on planetary design.",
         [("title_original", "L361", "在1927年的“4-D时钟锁链”的论文中"),
          ("contents", "L361", "显露了他偏好的“全球性设计方案”")],
         section=US, sub=""),
]
