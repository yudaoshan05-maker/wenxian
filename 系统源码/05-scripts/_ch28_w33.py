# -*- coding: utf-8 -*-
"""第 28 章 · 第 33 批：克兰布鲁克学院（L623—L631）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

EDU = "美国·设计教育"

ITEMS = [
    card("C8469", "cranbrook-academy", "institution", "克兰布鲁克艺术学院", "Cranbrook Academy of Art", "L623",
         "1932 年创办于密歇根布卢姆菲尔德山的艺术学院，植根于艺术与工艺美术运动和斯堪的纳维亚民族浪漫主义；首任院长埃利尔·沙里宁，由底特律报业出版商布斯出资供地，1941 年增设工业设计系。",
         "Cranbrook Academy of Art, founded 1932 in Bloomfield Hills, Michigan.",
         [("official_name", "L625", "克兰布鲁克学院"),
          ("active_period", "L623", "1932年在密歇根布卢姆菲尔德山"),
          ("institution_type", "L625", "植根于艺术和工艺美术运动和斯堪的纳维亚民族浪漫主义的理念")],
         section=EDU),

    card("C8470", "eliel-saarinen", "person", "埃利尔·沙里宁", "Eliel Saarinen", "L625",
         "芬兰建筑师（1873—1950），1923 年赴美、在密歇根大学教授建筑；长期想办一所把建筑与绘画、雕塑、手工艺结合的教育学院，成为克兰布鲁克的首任院长与校园设计者。",
         "Eliel Saarinen, Cranbrook's first director.",
         [("birth_death", "L625", "埃利尔·沙里宁（Eliel Saarinen, 1873—1950）"),
          ("occupation", "L625", "芬兰建筑师"),
          ("contribution_scope", "L625", "他1923年来到美国，在密歇根大学教授建筑"),
          ("education", "L625", "他长期想建立一所建筑教育学院，同时也将相关的绘画艺术、雕塑和手工艺结合起来")],
         section=EDU, rel=[("employed_by", "cranbrook-academy", "L625 载其出任该校首任院长。", "克兰布鲁克艺术学院")]),

    card("C8471", "george-booth", "person", "乔治·布斯", "George Booth", "L625",
         "底特律报纸出版商、艺术与手工艺的迷恋者；作为沙里宁的搭档，为克兰布鲁克学院提供了土地与资金。",
         "George Booth, Cranbrook's land-and-money partner.",
         [("occupation", "L625", "他是一名底特律的报纸出版商，也是艺术与手工艺的迷恋者"),
          ("contribution_scope", "L625", "他为克兰布鲁克学院提供了土地和资金")],
         section=EDU, rel=[("patronized_by", "cranbrook-academy", "L625 载其出资供地促成该校。", "克兰布鲁克艺术学院")]),

    card("C8472", "cranbrook-community-ideal", "concept", "克兰布鲁克的社区式教育理想", "Cranbrook as a community of teachers and students", "L627",
         "沙里宁为克兰布鲁克设定的目标不是一所传统趣味的学校，而是由有经验的教师带学生一起工作的社区；为此他从斯堪的纳维亚聘请各车间的领导人。",
         "Cranbrook as a community rather than a conventional school.",
         [("thesis", "L627", "它不是一所传统趣味的学校，而是有经验的教师指导学生工作的社区"),
          ("context", "L627", "按照沙里宁提出的克兰布鲁克学院的目标"),
          ("evolution", "L627", "沙里宁从斯堪的纳维亚聘请了一些教师担任克兰布鲁克工作车间的领导")],
         section=EDU),

    card("C8473", "cranbrook-campus", "building", "克兰布鲁克教学区建筑", "Cranbrook campus", "L627",
         "沙里宁亲自设计的教学区建筑群，可与格罗皮乌斯设计的德绍包豪斯校舍相比拟；其中除克兰布鲁克艺术学院、金斯伍德女子学院与克兰布鲁克男子学院外，还有博物馆和图书馆。",
         "The Cranbrook campus buildings designed by Saarinen.",
         [("building_type", "L627", "沙里宁也设计了许多克兰布鲁克学院教学区的建筑"),
          ("plan", "L627", "除了克兰布鲁克艺术学院、金斯伍德女子学院和克兰布鲁克男子学院以外，还有克兰布鲁克的博物馆和图书馆")],
         section=EDU, rel=[("designed_by", "eliel-saarinen", "L627 载该组建筑由沙里宁设计。", "埃利尔·沙里宁")]),

    card("C8474", "saarinen-house-furniture", "work", "院长住宅定制家具", "furniture for the director's house", "L627",
         "沙里宁为克兰布鲁克院长住宅设计的定制家具，其手工艺水准与节制的优雅被认为可与维也纳、巴黎工作室的出品相媲美。",
         "Saarinen's furniture for the director's house.",
         [("title_original", "L627", "沙里宁为院长住宅设计了定制家具"),
          ("visual_features", "L627", "它们能与维也纳和巴黎的工作室的精湛的手工艺和有节制的优雅相媲美")],
         section=EDU, rel=[("designed_by", "eliel-saarinen", "L627 载该家具出自沙里宁。", "埃利尔·沙里宁")]),

    card("C8475", "loja-saarinen", "person", "洛哈·沙里宁", "Loja Saarinen", "L627",
         "编织工艺师（1879—1968），埃利尔·沙里宁之妻；主持克兰布鲁克编织车间，并为院长住宅等多处校舍设计、织造以斯堪的纳维亚民族主题为灵感的地毯与挂毯。",
         "Loja Saarinen, who ran Cranbrook's weaving workshop.",
         [("birth_death", "L627", "洛哈（Loja, 1879—1968）"),
          ("occupation", "L627", "是一位编织工艺师，有自己的工作室"),
          ("contribution_scope", "L627", "她除了领导编织车间，还为包括院长住宅在内的许多克兰布鲁克学院的建筑物设计和编织灵感来自斯堪的纳维亚民族主题的地毯和挂毯")],
         section=EDU, rel=[("employed_by", "cranbrook-academy", "L627 载其领导该校编织车间。", "克兰布鲁克艺术学院")]),

    card("C8476", "marianne-strengell", "person", "玛丽安·斯特伦格尔", "Marianne Strengell", "L627",
         "芬兰编织工艺家（1909—1998），1937 年自赫尔辛基到克兰布鲁克任编织导师；在校期间设计出多款商业成功的纺织品，客户包括诺尔家具、联合航空、拉塞尔·赖特与通用汽车。",
         "Marianne Strengell, Cranbrook's weaving instructor from 1937.",
         [("birth_death", "L627", "玛丽安·斯特伦格尔（Marianne Strengell, 1909—1998）"),
          ("occupation", "L627", "另一位芬兰编织工艺家"),
          ("contribution_scope", "L627", "1937年从赫尔辛基来到克兰布鲁克担任编织导师")],
         section=EDU, rel=[("employed_by", "cranbrook-academy", "L627 载其在该校任编织导师。", "克兰布鲁克艺术学院")]),

    card("C8477", "strengell-textiles", "work", "斯特伦格尔的克兰布鲁克纺织品", "Strengell's Cranbrook textiles", "L627",
         "斯特伦格尔在克兰布鲁克数年间设计的纺织品，以商业成功著称，被诺尔家具、联合航空、拉塞尔·赖特和通用汽车等客户采用，是学院与产业少有的直接接口。",
         "The commercially successful textiles Strengell designed at Cranbrook.",
         [("title_original", "L627", "设计了许多商业成功的纺织品"),
          ("what_it_encodes", "L627", "被诺尔家具、联合航空、拉塞尔·赖特和通用汽车等客户采用")],
         section=EDU, rel=[("created_by", "marianne-strengell", "L627 载该批纺织品出自斯特伦格尔。", "玛丽安·斯特伦格尔")]),

    card("C8478", "maija-grotell", "person", "麦加·格罗泰尔", "Maija Grotell", "L627",
         "芬兰工艺家（1899—1973），在克兰布鲁克教授陶瓷，主持陶瓷车间。",
         "Maija Grotell, who taught ceramics at Cranbrook.",
         [("birth_death", "L627", "麦加·格罗泰尔（Maija Grotell, 1899—1973）"),
          ("occupation", "L627", "另一位芬兰工艺家"),
          ("contribution_scope", "L627", "教授陶瓷")],
         section=EDU, rel=[("employed_by", "cranbrook-academy", "L627 载其在讲授陶瓷。", "克兰布鲁克艺术学院")]),

    card("C8479", "carl-milles", "person", "卡尔·米勒斯", "Carl Milles", "L627",
         "瑞典雕塑家（1875—1955），主持克兰布鲁克雕塑车间，并为校园及当地制作大量单体与群像雕塑。",
         "Carl Milles, head of sculpture at Cranbrook.",
         [("birth_death", "L627", "卡尔·米勒斯（Carl Milles, 1875—1955）"),
          ("nationality", "L627", "瑞典雕塑家"),
          ("contribution_scope", "L627", "领导了雕塑车间，并为克兰布鲁克校园和当地其他一些地方制作了大量单一人物和群体雕塑")],
         section=EDU, rel=[("employed_by", "cranbrook-academy", "L627 载其领导该校雕塑车间。", "克兰布鲁克艺术学院")]),

    card("C8480", "baermann-cranbrook-report", "concept", "贝尔曼的克兰布鲁克报告", "Baermann's report on Cranbrook", "L627",
         "1941 年贝尔曼受命就克兰布鲁克的现状与未来提交报告：他认为学校最大的成就是卓越教师与学徒式学生之间的关系，气氛「浪漫」，因此建议为本科、研究生与大专项目设严格课程体系；建议遭强烈抵触，他短期任教后转往华盛顿国防办公室。",
         "Baermann's report and its rejection at Cranbrook.",
         [("thesis", "L627", "贝尔曼提出学校最大的成绩来自成就卓越的教师和他们学徒式的学生之间的关系"),
          ("context", "L627", "他觉得这种氛围非常“浪漫”"),
          ("critique", "L627", "并建议为本科、研究生以及大专项目设置一套严格的课程体系"),
          ("evolution", "L627", "他的建议受到了很大抵触，他在克兰布鲁克短期任教后离开，在华盛顿的国防办公室找到了一份工作")],
         section=EDU),

    card("C8481", "cranbrook-car-design-plan", "concept", "克兰布鲁克汽车设计系计划的落空", "the aborted car-design department", "L627",
         "与汽车设计师戈登·布厄瑞格商议创办汽车设计系、借此让克兰布鲁克靠近底特律汽车制造商的计划，因与贝尔曼报告同样的抵触而化为泡影。",
         "The plan for a car-design department that came to nothing.",
         [("thesis", "L627", "与汽车设计师戈登·布厄瑞格（Gordon Buehrig）商议创办汽车设计系，使克兰布鲁克学院靠近底特律的汽车制造商的计划也化为泡影")],
         section=EDU),

    card("C8482", "pipsan-swanson", "person", "皮普姗·斯旺森", "Pipsan Swanson", "L629",
         "沙里宁之女（1905—1979），克兰布鲁克出身、30 年代起在校任教，负责培养家具设计学生。",
         "Pipsan Swanson, Saarinen's daughter and Cranbrook teacher.",
         [("birth_death", "L629", "皮普姗·斯旺森（Pipsan Swanson, 1905—1979）"),
          ("occupation", "L629", "他的女儿"),
          ("contribution_scope", "L629", "皮普姗·斯旺森培养家具设计的学生")],
         section=EDU),

    card("C8483", "harry-bertoia", "person", "哈里·贝尔托亚", "Harry Bertoia", "L629",
         "克兰布鲁克出身的设计师（1915—1978），学生时期即负责管理银与金属车间，该车间作品与其他车间同样出色。",
         "Harry Bertoia, who ran Cranbrook's metal workshop as a student.",
         [("birth_death", "L629", "哈里·贝尔托亚（Harry Bertoia, 1915—1978）"),
          ("contribution_scope", "L629", "贝尔托亚还是学生的时候，就负责管理银和金属车间，这个车间的项目和其他车间一样出色")],
         section=EDU),

    card("C8484", "cranbrook-students-as-teachers", "concept", "克兰布鲁克学生转为教师", "Cranbrook students becoming teachers", "L629",
         "一批在克兰布鲁克学习过的学生自 30 年代起留校任教——埃罗·沙里宁、皮普姗·斯旺森、查尔斯与蕾·埃姆斯、哈利·威斯、本杰明·鲍德温、哈里·贝尔托亚——形成自我再生产的人才循环。",
         "Cranbrook students returning as teachers.",
         [("thesis", "L629", "一些曾经在克兰布鲁克学习过的学生，20世纪30年代开始在这里任教"),
          ("influence", "L631", "但20世纪30年代末，在这里学习的学生后来为美国设计带来了重要的新方法"),
          ("context", "L631", "他们对工艺充满感情，并且尊重技术，热衷于实验各种材料和重大突破，尤其在家具设计方面")],
         section=EDU),

    card("C8485", "cranbrook-craft-industry-gap", "concept", "克兰布鲁克与产业界的疏离", "Cranbrook's distance from industry", "L631",
         "克兰布鲁克的社区认同植根于艺术与手工艺传统，只经过现代斯堪的纳维亚感性的过滤；战前它与美国产业界联系较少，其影响要待 30 年代末的学生毕业后才显现。",
         "Cranbrook's prewar distance from American industry.",
         [("thesis", "L631", "虽然，战前学院与美国产业界的联系较少"),
          ("context", "L631", "克兰布鲁克社区植根于对艺术和手工艺传统的强烈认同，又经过现代斯堪的纳维亚的感性的过滤")],
         section=EDU),

    card("C8486", "cranbrook-at-organic-design-1941", "event", "克兰布鲁克在 1941 年有机家居设计展", "Cranbrook at the 1941 Organic Design exhibition", "L631",
         "克兰布鲁克方式的力量集中体现在现代艺术博物馆 1941 年「有机家居设计展」上：埃姆斯与埃罗·沙里宁的获奖作品、威斯与鲍德温的家具、斯特伦格尔的编织同场展出。",
         "Cranbrook's showing at MoMA's 1941 Organic Design exhibition.",
         [("date", "L631", "克兰布鲁克方式的力量首先表现在克兰布鲁克的学生、前学生和教师设计的在现代艺术博物馆1941年“有机家居设计展”上展出的令人印象深刻的作品中"),
          ("participants", "L631", "其中包括查尔斯·埃姆斯和埃罗·沙里宁的获奖作品、哈利·威斯和本杰明·鲍德温的家具以及玛丽安·斯特伦格尔的编织作品")],
         section=EDU, rel=[("occurred_in", "organic-design-exhibition-1941", "L631 载该批作品在 1941 年该展展出。", "有机家居设计展")]),

    card("C8487", "cranbrook-industrial-design-dept", "event", "克兰布鲁克工业设计系设立", "Cranbrook's industrial design department", "L627",
         "1941 年设立工业设计系，沙里宁从帕萨迪纳请来沃尔特·贝尔曼主持，是学院由手工艺教育转向工业设计的关键一步。",
         "The industrial design department set up at Cranbrook in 1941.",
         [("date", "L627", "1941年，沙里宁从帕萨迪纳邀请沃尔特·贝尔曼领导新建立的工业设计系")],
         section=EDU, rel=[("occurred_in", "cranbrook-academy", "L627 载该系设于克兰布鲁克。", "克兰布鲁克艺术学院"),
                            ("involves_person", "walter-baermann", "L627 载贝尔曼受邀请主持该系。", "沃尔特·贝尔曼")]),
]
