# -*- coding: utf-8 -*-
"""第 26 章 · 自动逐字抽取批次（仅取原文完整句，不扩写、不拼断行）。"""
import _chapter_util as U
U.CHAPTER = "ch26"; U.CHAPTER_ZH = "世界设计史"; U.VERSION = "1.3.19"
from _chapter_util import card

ITEMS = [
    card("C4649", "arkitekten", "publication", '建筑', 'Arkitekten', "L120",
         '1965），他作为1919到1927年出版的建筑类杂志《建筑》（Arkitekten）的作家，通过论战推动了现代设计的发展。',
         'Arkitekten',
         [("description", "L120", '1965），他作为1919到1927年出版的建筑类杂志《建筑》（Arkitekten）的作家，通过论战推动了现代设计的发展。')],
         section='家居用品及家具', sub="book"),
    card("C4650", "landsforbundet-norsk-brukskunst", "institution", '年挪威工艺和设计协会', 'Landsforbundet Norsk Brukskunst', "L152",
         '挪威在1918年挪威工艺和设计协会（Landsforbundet Norsk Brukskunst）成立之前都没有自己的设计组织。',
         'Landsforbundet Norsk Brukskunst',
         [("description", "L152", '挪威在1918年挪威工艺和设计协会（Landsforbundet Norsk Brukskunst）成立之前都没有自己的设计组织。')],
         section='挪威', sub="organization"),
]
