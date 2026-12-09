# -*- coding: utf-8 -*-
"""第 28 章 · 第 25 批：豪华车与小公司的造型、纳什与女设计师（L491—L493）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·职业化与汽车"

ITEMS = [
    card("C8356", "gordon-buehrig", "person", "戈登·布厄瑞格", "Gordon Buehrig", "L491",
         "美国汽车造型师（1904—1990），在车身制造企业学艺、1920 年代后期短暂在通用为厄尔工作，其后为施图茨、达森伯格、奥本等豪华车厂设计，以「科德810」知名。",
         "Gordon Buehrig, stylist to America's luxury marques.",
         [("birth_death", "L491", "戈登·布厄瑞格（Gordon Buehrig, 1904—1990）"),
          ("education", "L491", "在他任职于几家车身制造企业时学习了汽车设计"),
          ("contribution_scope", "L491", "为许多这样的制造商工作过，为这个市场设计了一些非常独特的车型")],
         section=US, sub=""),

    card("C8357", "cord-810", "work", "「科德810」", "Cord 810", "L491",
         "布厄瑞格为奥本汽车公司设计的车型，以凸出的独立前挡泥板、向内收敛如「棺材头」的百叶窗式引擎盖、以及自车头延伸包裹两侧的水平金属格栅条著称；外形出众但技术小问题令其未能持续成功。",
         "The Cord 810, striking but troublesome.",
         [("title_original", "L491", "布厄瑞格设计了“科德810”"),
          ("visual_features", "L491", "具有凸出的独立前挡泥板，向内收敛（“棺材头一般”）的百叶窗式的引擎盖"),
          ("what_it_encodes", "L491", "虽然布厄瑞格的设计外形出众，但技术上的小问题导致这款汽车在短暂地引起大众关注后并没有持续获得成功")],
         section=US, sub=""),

    card("C8358", "marmon-16", "work", "「马蒙16」", "Marmon 16", "L491",
         "马蒙委托提革设计的豪华车型，属小公司依靠外部设计师的典型做法。",
         "The Marmon 16, designed by Teague.",
         [("title_original", "L491", "帕卡德公司（Packard）的马蒙委托沃尔特·道文·提革设计“马蒙16”型")],
         section=US, sub=""),

    card("C8359", "packard-120", "work", "「帕卡德120」", "Packard 120", "L491",
         "帕卡德在大萧条中求生的中价车型，以大批量制造技术生产，而同期豪华车型仍需大量手工与工艺知识；帕卡德是豪华车竞争者中最成功的一家。",
         "The Packard 120, mass-produced to survive the Depression.",
         [("title_original", "L491", "这家公司推出了中等价格的“帕卡德120”车型"),
          ("what_it_encodes", "L491", "它以大批量制造的技术生产，而它的豪华车型仍旧要求大量的手工作业和工艺知识")],
         section=US, sub=""),

    card("C8360", "nash-motors", "institution", "纳什汽车公司", "Nash Motors", "L493",
         "美国中档汽车制造商，造型不及通用、克莱斯勒对手起眼，但研发投入大：借 1937 年并入的开尔文公司之力领先于空气加热与通风系统，1939 年空调系统加装恒温器。",
         "Nash, the middle-market firm that invested in research.",
         [("official_name", "L493", "纳什（Nash）"),
          ("institution_type", "L493", "这家公司在研发上投资较大"),
          ("collections", "L493", "后来，纳什公司的一种可选择的空气加热和通风系统处于领先地位")],
         section=US, sub=""),

    card("C8361", "kelvinator", "institution", "开尔文公司", "Kelvinator", "L493",
         "厨房家电企业，1937 年并入纳什，其工程师与纳什合作开发车厢空气加热与通风系统。",
         "Kelvinator, whose engineers gave Nash its climate system.",
         [("official_name", "L493", "它的一部分来自1937年并入的一家厨房家电公司开尔文（Kelvinator）"),
          ("collections", "L493", "这套系统是与开尔文公司的工程师合作的结果")],
         section=US, sub=""),

    card("C8362", "car-bed", "work", "「车上之床」", "the car bed", "L493",
         "纳什 1936 年（并入开尔文之前）发布的成果：改变后座位置，把靠背椅转为睡眠区，两人可将头肩置于坐垫、腿伸入行李厢。",
         "Nash's car bed, a precursor of the reclining seat.",
         [("title_original", "L493", "纳什发布了另一项意义深远的成果“车上之床”"),
          ("visual_features", "L493", "它能改变后座的位置，将靠背椅转为睡觉的区域，允许两个人将头和肩膀放在坐垫上，腿放在行李厢里睡觉")],
         section=US, sub=""),

    card("C8363", "betty-thatcher", "person", "贝蒂·撒切尔", "Betty Thatcher", "L493",
         "美国汽车内饰设计师（生卒不详），1939 年加入哈德森公司，为 1941 年车型设计仪表盘，是该业少数全职受雇的女性设计师。",
         "Betty Thatcher, who designed Hudson's 1941 dashboard.",
         [("occupation", "L493", "贝蒂·撒切尔（Betty Thatcher，生卒不详）加入这家公司"),
          ("contribution_scope", "L493", "她为1941年的哈德森汽车设计了仪表盘")],
         section=US, sub=""),

    card("C8364", "hudson", "institution", "哈德森公司", "Hudson", "L493",
         "美国中档汽车制造商，可能为第一家全职雇佣女性设计师的车企，1939 年聘撒切尔设计仪表盘。",
         "Hudson, possibly the first car firm to hire a woman full-time.",
         [("official_name", "L493", "哈德森公司"),
          ("institution_type", "L493", "可能是第一家全职雇佣女设计师的汽车公司")],
         section=US, sub=""),

    card("C8365", "women-in-car-design", "concept", "汽车业的女设计师", "women in car design", "L493",
         "1930 年代少数车企雇佣女性设计师，多集中于内饰：屈莱登以顾问身份为斯图特贝克与罗维工作，撒切尔则为哈德森全职设计仪表盘。",
         "Women designers, largely confined to interiors.",
         [("thesis", "L493", "纳什公司也是20世纪30年代少数几家雇佣女设计师的汽车公司之一"),
          ("context", "L493", "屈莱登主要是作为一名顾问设计师")],
         section=US, sub=""),
]
