# -*- coding: utf-8 -*-
"""第 28 章 · 第 35 批：黑山学院、赖特的造型中心、设计实验室（L645—L649）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

EDU = "美国·设计教育"

ITEMS = [
    card("C8506", "black-mountain-college", "institution", "黑山学院", "Black Mountain College", "L645",
         "1933 年成立的实验性学校，设视觉、文化、戏剧、音乐艺术等专业，由前包豪斯教师约瑟夫·亚伯斯延续包豪斯精神；1940 年前后开设建筑与家具设计课程，但从未设正式教学项目。",
         "Black Mountain College, where Josef Albers carried on the Bauhaus spirit.",
         [("official_name", "L645", "黑山学院"),
          ("institution_type", "L645", "这是一所实验性的学校，包含视觉、文化、戏剧和音乐艺术等专业"),
          ("active_period", "L645", "1933年来到美国"),
          ("collections", "L645", "1940年左右，学校开设了一些建筑和家具设计的课程")],
         section=EDU),

    card("C8507", "anni-albers", "person", "安妮·亚伯斯", "Anni Albers", "L645",
         "编织与纺织品设计师（1899—1994），曾在包豪斯师从岗塔·斯托兹学编织；1933 年随丈夫赴美，主持黑山学院的编织与纺织品设计车间，培养学生为工业生产而设计。",
         "Anni Albers, who ran Black Mountain's weaving workshop.",
         [("birth_death", "L645", "安妮（Anni, 1899—1994）"),
          ("education", "L645", "曾在包豪斯的岗塔·斯托兹（Gunta Stözl）手下学习编织"),
          ("contribution_scope", "L645", "安妮·亚伯斯负责编织和纺织品设计车间，培养学生为工业生产设计")],
         section=EDU, rel=[("employed_by", "black-mountain-college", "L645 载其在该校主持编织车间。", "黑山学院")]),

    card("C8508", "black-mountain-textiles", "concept", "黑山学院纺织品的品质", "the Black Mountain textile idiom", "L645",
         "亚伯斯与其学生在黑山学院所织的纺织品有鲜明辨识度：几何图案、以线本身为材料、色彩限定在最基本的黑、白与自然纤维色之间。",
         "The distinctive quality of Black Mountain textiles.",
         [("thesis", "L645", "亚伯斯和她的学生在黑山学院创作的纺织品具有与众不同的品质"),
          ("constitutive_terms", "L645", "这些图案是几何形的，它们以线为材料，色彩被限定为最基本的黑、白和自然纤维色")],
         section=EDU),

    card("C8509", "wright-vs-bauhaus", "concept", "赖特对包豪斯的态度", "Wright's quarrel with the Bauhaus", "L647",
         "赖特反对包豪斯的教育方式，理由是它并非源自美国；但他并不反对格罗皮乌斯在魏玛包豪斯加入的学徒制，而这种制度经埃罗·沙里宁传入克兰布鲁克，赖特本人也偶尔到克兰布鲁克讲学。",
         "Wright rejected the Bauhaus method but not its apprenticeship.",
         [("thesis", "L647", "弗兰克·劳埃德·赖特反对包豪斯的教育方式，因为它并不源自美国"),
          ("context", "L647", "但是他并不反对沃尔特·格罗皮乌斯在魏玛包豪斯加入教学设计中的学徒制度"),
          ("influence", "L647", "并且这种制度被埃罗·沙里宁带到了克兰布鲁克")],
         section=EDU),

    card("C8510", "wright-industrial-styling-centers", "concept", "赖特的工业造型中心构想", "Wright's industrial styling centres", "L647",
         "赖特 1930 年在普林斯顿的六讲中主张在设计与工业生产之间建立新联系，具体方案是在全国边远地区设立由公司资助的分散「工业造型中心」：熟练工艺师带少量学生学习玻璃、陶瓷、纺织、金属工艺、景观与艺术，使用最新机器，学生每日劳作并以售出作品维持中心。",
         "Wright's plan for company-funded styling centres.",
         [("thesis", "L647", "他提出在全国的边远地区，建立公司资助的分散的“工业造型中心”"),
          ("context", "L647", "赖特在他1930年给普林斯顿大学开设的6门课程中，呼吁在设计和工业生产之间建立新联系"),
          ("evolution", "L647", "每个中心的熟练的工艺师指导少量学生学习玻璃工艺、陶瓷、纺织品、金属工艺、景观和艺术"),
          ("critique", "L647", "虽然赖特没有找到经费支持他的理念，但两年后他还是创办了自己的学徒制的学院")],
         section=EDU),

    card("C8511", "taliesin-fellowship", "institution", "塔利埃森团", "Taliesin Fellowship", "L647",
         "赖特在威斯康辛的家与工作室因靠近塔利埃森而得名；这个学徒制学院侧重建筑而非设计，学生主要协助赖特的设计实践，而不是做自己的设计。",
         "The Taliesin Fellowship, Wright's apprentice school.",
         [("official_name", "L647", "“塔利埃森团”"),
          ("location", "L647", "赖特在威斯康辛的家和工作室由于靠近塔利埃森"),
          ("institution_type", "L647", "这个学院侧重建筑而不是设计，并且学生主要协助赖特的设计实践，而不是做自己的设计")],
         section=EDU),

    card("C8512", "design-laboratory", "institution", "设计实验室", "Design Laboratory", "L649",
         "1935—1940 年开办于纽约的设计学校，以德国包豪斯为榜样，初期由 WPA 的联邦艺术项目资助并免学费；1937 年 6 月经费削减后由师生作为私人公司续办至 1940 年。",
         "The Design Laboratory in New York, 1935—1940.",
         [("official_name", "L649", "“设计实验室”"),
          ("active_period", "L649", "1935年到1940年开办于纽约"),
          ("collections", "L649", "主要教师和学生将它作为一家私人公司继续运营直到1940年")],
         section=EDU, rel=[("led_by", "gilbert-rohde", "L649 载该校校长为罗德。", "吉尔伯特·罗德")]),

    card("C8513", "federal-art-project", "institution", "联邦艺术项目", "Federal Art Project", "L649",
         "新政时期由工作项目总署（WPA）设立的联邦艺术项目，资助设计实验室等学校并对学生免学费，也支持社区艺术中心。",
         "The WPA Federal Art Project.",
         [("official_name", "L649", "联邦艺术项目"),
          ("collections", "L649", "它资助了这所学校，并对学生免学费")],
         section=EDU),

    card("C8514", "design-lab-curriculum", "concept", "设计实验室的使命与结构", "the Design Laboratory's programme", "L649",
         "校长罗德提出的使命是综合教授美学、产品设计、机器制造与销售四类知识；学校分设设计学院（工业设计、纺织品、陶瓷）、平面艺术学院与纯艺术学院，教师多出自德绍与柏林包豪斯。",
         "The Design Laboratory's stated mission and structure.",
         [("thesis", "L649", "学校的使命是综合教授美学、产品设计、机器制造和销售的知识"),
          ("constitutive_terms", "L649", "包括一所提供工业设计、纺织品和陶瓷设计课程的设计学院，一所平面艺术学院和一所纯艺术学院"),
          ("evolution", "L649", "1937年6月由于WPA经费削减，设计实验室失去政府支持")],
         section=EDU),

    card("C8515", "hilda-reiss", "person", "希尔达·赖斯", "Hilda Reiss", "L649",
         "设计实验室教师，曾在德绍与柏林包豪斯师从米斯·凡·德罗学习数年。",
         "Hilda Reiss, a Bauhaus-trained teacher at the Design Laboratory.",
         [("occupation", "L649", "其中几位教师，如希尔达·赖斯（Hilda Reiss）"),
          ("education", "L649", "曾在德绍和柏林包豪斯，师从米斯·凡·德罗学习过几年")],
         section=EDU, rel=[("employed_by", "design-laboratory", "L649 载其在该校任教。", "设计实验室")]),

    card("C8516", "leila-ulrich", "person", "莱拉·乌尔里希", "Leila Ulrich", "L649",
         "设计实验室教师（生卒不详），与赖斯同属包豪斯出身的一批教师。",
         "Leila Ulrich, another Bauhaus-trained teacher there.",
         [("occupation", "L649", "莱拉·乌尔里希（LeilaUlrich，生卒不详）")],
         section=EDU, rel=[("employed_by", "design-laboratory", "L649 载其在该校任教。", "设计实验室")]),

    card("C8517", "william-priestley", "person", "威廉姆·普莱斯利", "William Priestley", "L649",
         "设计实验室的第三位教师（生卒不详），在学校关闭之前曾短暂在此工作。",
         "William Priestley, who taught there briefly.",
         [("occupation", "L649", "威廉姆·普莱斯利（William Priestley，生卒不详）在学校关闭之前，曾短暂在这里工作过")],
         section=EDU, rel=[("employed_by", "design-laboratory", "L649 载其在校短期任教。", "设计实验室")]),

    card("C8518", "black-mountain-informal-courses", "concept", "黑山学院的非正式课程", "Black Mountain's informal teaching", "L645",
         "黑山学院的建筑与家具设计课程只是零星开设，学校从未在这两个领域设正式教学项目；其真正的教学着力点，是以设计课改变学生看待环境的方式。",
         "Black Mountain never formalised architecture or furniture teaching.",
         [("thesis", "L645", "尽管黑山学院从未在这些领域有过正式的教学项目"),
          ("context", "L645", "亚伯斯最初是一名画家和印刷技师，他教授了一门设计课程，让学生学习以新的方式看待周围环境")],
         section=EDU),
]
