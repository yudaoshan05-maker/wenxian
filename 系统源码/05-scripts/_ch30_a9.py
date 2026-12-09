# -*- coding: utf-8 -*-
"""第 30 章 · 自动逐字抽取批次（仅取原文完整句，不扩写、不拼断行）。"""
import _chapter_util as U
U.CHAPTER = "ch30"; U.CHAPTER_ZH = "世界设计史"; U.VERSION = "1.3.19"
from _chapter_util import card

ITEMS = [
    card("C7438", "curtiss-wright", "institution", '则是由飞机制造商柯蒂斯·莱特', 'Curtiss-Wright', "L41",
         '排在福特和通用汽车公司之后的最富野心的装配公司，则是由飞机制造商柯蒂斯·莱特（Curtiss-Wright）创办并经营的一家分公司，名为智利柯蒂斯-莱特飞机厂（Fabrica Chilena de Aviones',
         'Curtiss-Wright',
         [("description", "L41", '排在福特和通用汽车公司之后的最富野心的装配公司，则是由飞机制造商柯蒂斯·莱特（Curtiss-Wright）创办并经营的一家分公司，名为智利柯蒂斯-莱特飞机厂（Fabrica Chilena de Aviones')],
         section='私营企业的出现', sub="organization"),
]
