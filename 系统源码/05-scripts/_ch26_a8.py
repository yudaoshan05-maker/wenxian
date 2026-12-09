# -*- coding: utf-8 -*-
"""第 26 章 · 自动逐字抽取批次（仅取原文完整句，不扩写、不拼断行）。"""
import _chapter_util as U
U.CHAPTER = "ch26"; U.CHAPTER_ZH = "世界设计史"; U.VERSION = "1.3.19"
from _chapter_util import card

ITEMS = [
    card("C4655", "landsforbundet-norsk-brukskunst", "institution", '此外普莱茨为挪威应用艺术协会', 'Landsforbundet Norsk Brukskunst', "L154",
         '此外普莱茨为挪威应用艺术协会（Landsforbundet Norsk Brukskunst）工作了约30年。',
         'Landsforbundet Norsk Brukskunst',
         [("description", "L154", '此外普莱茨为挪威应用艺术协会（Landsforbundet Norsk Brukskunst）工作了约30年。')],
         section='挪威', sub="organization"),
    card("C4656", "arkitekten", "publication", '建筑师', 'Arkitekten', "L301",
         '同年，在重新设计专业杂志《建筑师》（Arkitekten）时，',
         'Arkitekten',
         [("description", "L301", '同年，在重新设计专业杂志《建筑师》（Arkitekten）时，'), ("context", "L301", '然而建筑师却更倾向于采用20世纪30年代的新功能主义风格。')],
         section='斯堪的纳维亚平面设计：广告和书籍艺术', sub="book"),
]
