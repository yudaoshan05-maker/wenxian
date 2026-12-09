# -*- coding: utf-8 -*-
"""ch30 第 18 批：乌拉圭背景与美术圈（L411—L425）。"""
import _chapter_util as U
U.CHAPTER = "ch30"
U.CHAPTER_ZH = "拉丁美洲：智利、阿根廷、哥伦比亚、委内瑞拉和乌拉圭"
U.VERSION = "1.4.0"
from _chapter_util import card

UR = "拉丁美洲·乌拉圭背景"
URA = "拉丁美洲·乌拉圭设计教育"

ITEMS = [
    card("C9148", "uruguay-background-1900", "concept", "乌拉圭 20 世纪初背景", "Uruguay in the early 20th century", "L411",
         "大量意大利西班牙移民，财富来自牛肉皮革羊毛出口，人口不足百万难开发国内市场，依赖进口至一战才自给。",
         "Uruguay relied on exports and immigration in the early 20th century.",
         [("thesis", "L411", "20 世纪初，就像其邻国阿根廷一样，乌拉圭也迎来了来自欧洲的大量移民，主要是意大利和西班牙人"),
          ("constitutive_terms", "L411", "乌拉圭的大部分财富来自牛肉、皮革和羊毛的出口"),
          ("context", "L411", "1900 年，乌拉圭的人口不足百万，第二次世界大战结束时全国也只有二百万人口"),
          ("context", "L411", "因此乌拉圭难以开发自制品的国内市场，只能像其他拉美国家一样，大量依赖进口，直到第一次世界大战国家才开始实现自给自足"),
          ("context", "L411", "小型企业主要聚集在蒙得维的亚，生产了包括服装、葡萄酒和烟草在内的一系列商品"),
          ("context", "L411", "来自意大利的大量工匠成立了建筑行业中生产家具、装饰铁器、彩色玻璃和瓷砖的车间")],
         section=UR),

    card("C9149", "jose-batlle-y-ordonez", "person", "何塞·巴特列·奥多涅斯", "José Batlle y Ordóñez", "L413",
         "1903—1907 与 1911—1915 两届总统，1929 去世前主宰乌拉圭政治，推行改革并致力工业发展与工业艺术教育。",
         "Batlle y Ordóñez dominated Uruguayan politics and backed industry.",
         [("contribution_scope", "L413", "何塞·巴特列·奥多涅斯（José Batlle y Ordóñez）是1903年至1907年和1911年至1915年两届任期的总统，直到1929年去世前，他都主宰着乌拉圭的政治"),
          ("contribution_scope", "L415", "他实行大量经济、社会和政治改革，包括通过总统和国家行政委员会分权的宪法修正案"),
          ("contribution_scope", "L415", "与拉丁美洲其他领导人不同，巴特列·奥多涅斯坚决致力于该国的工业发展，结果之一就是广泛的工业艺术教育计划")],
         section=UR),

    card("C9150", "uruguay-circulo-de-bellas-artes", "institution", "乌拉圭“美术圈”", "Circulo de Bellas Artes (Uruguay)", "L419",
         "1905 年商人知识分子艺术家成立，提供工业艺术与平面艺术培训，设石膏、铁工、木工、建筑装饰工作室。",
         "Uruguay's Circulo de Bellas Artes trained industrial and graphic artists.",
         [("active_period", "L419", "1905年，巴特列·奥多涅斯任职两年后，一群商人、知识分子和艺术家在蒙得维的亚举行会议，成立了“美术圈”（Circulo de Bellas Artes）"),
          ("collections", "L419", "该团体对画家和雕塑家的教育兴致勃勃，但也提供工业艺术和平面艺术的培训"),
          ("publishing_roles", "L419", "他们认为，工业艺术是国家经济发展的重点，为此新学校中建立了石膏作业、铁工、木工、建筑装饰物的工作室"),
          ("publishing_roles", "L419", "学生还可以学习平面艺术，为从事广告工作做准备"),
          ("context", "L419", "画家卡洛斯·玛丽亚·埃雷拉（Carlos María Herrera, 1875—1914）作为第一任校长，将自己生命的最后9年奉献给了这所学校")],
         section=URA),

    card("C9151", "planismo", "concept", "普兰西莫", "Planismo", "L421",
         "“美术圈”毕业生形成的乌拉圭现代艺术运动核心，名称起源于塞尚建立飞机图像的技术。",
         "Planismo was the core of Uruguay's modern art movement.",
         [("thesis", "L421", "“美术圈”的毕业生却形成了乌拉圭现代艺术运动的核心普兰西莫（Planismo）"),
          ("constitutive_terms", "L421", "这个称呼起源于塞尚建立飞机图像的技术")],
         section=URA),

    card("C9152", "circulo-education-europe", "concept", "美术圈的欧洲艺术教育", "European training at the Circulo", "L421",
         "政府资助学生赴欧学习，学生与学院了解欧洲趋势，但师生倾向学院派画家，不提倡前卫运动或包豪斯。",
         "Circulo students studied in Europe but favored academic painting.",
         [("thesis", "L421", "乌拉圭许多顶尖艺术家毕业于“美术圈”，其中一些人回校任教"),
          ("context", "L421", "政府资助了部分学生去欧洲学习，因此学生和学院了解欧洲的各种趋势和艺术发展"),
          ("critique", "L421", "求学国外的学生都倾向于师从学院派画家，他们和他们的教授都不提倡前卫运动或像包豪斯这样的学校")],
         section=URA),

    card("C9153", "circulo-1923-curriculum-shift", "event", "美术圈 1923 年课程转向", "Circulo's 1923 curriculum shift", "L423",
         "1923 年美术圈为专注纯艺术，停开没有工业经验艺术家教授的装饰艺术课程，教学以绘画技能与自然形态描绘为主。",
         "The Circulo dropped decorative arts courses in 1923.",
         [("date", "L423", "直到1923年"),
          ("result", "L423", "“美术圈”为了专注于纯艺术，不再开设由没有工业经验的艺术家所教授的装饰艺术课程"),
          ("constitutive_terms", "L423", "艺术家们授课以绘画技能为主，正如英国设计学院的教员早期所做的那样，学生们从中学会了描绘自然形态，如叶子和花朵以及鸟类、哺乳动物和昆虫"),
          ("context", "L423", "在“美术圈”学习或教学，并参与装饰艺术或绘画艺术的艺术家中，作为设计师的教师有卡梅尔·阿尔扎敦（Carmelo de Arzadun, 1888—1968）、吉列尔莫·拉博德（Guillermo Laborde, 1886—1940）、多明戈·巴祖罗（Domingo Bazurro, 生卒不详）、温贝托·卡萨（Humberto Causa, 1890—1925）、吉列尔莫·罗德里格斯（Guillermo Rodríguez, 1889—？）和维森特·普格（Vicente Puig, 生卒不详）")],
         section=URA),
]
