# -*- coding: utf-8 -*-
"""第 32 章 · 自动逐字抽取批次（仅取原文完整句，不扩写、不拼断行）。"""
import _chapter_util as U
U.CHAPTER = "ch32"; U.CHAPTER_ZH = "世界设计史"; U.VERSION = "1.3.19"
from _chapter_util import card

ITEMS = [
    card("C6412", "sumerbank", "institution", '苏美尔银行', 'Sumerbank', "L55",
         '苏美尔银行（Sumerbank）还开设了连锁百货公司，出售其工厂生产的鞋类和纺织类产品。',
         'Sumerbank',
         [("description", "L55", '苏美尔银行（Sumerbank）还开设了连锁百货公司，出售其工厂生产的鞋类和纺织类产品。')],
         section='20 世纪 30 年代的六支箭', sub="organization"),
    card("C6413", "levant-fair", "event", '巴勒斯坦的黎凡特展览会', 'Levant Fair', "L67",
         '在该地区，巴勒斯坦的黎凡特展览会（Levant Fair）与伊兹密尔国际博览会最为相似，前者展示了由犹太人建筑师设计的现代展览馆，后者展示了由土耳其建筑师设计的现代展览馆。',
         'Levant Fair',
         [("description", "L67", '在该地区，巴勒斯坦的黎凡特展览会（Levant Fair）与伊兹密尔国际博览会最为相似，前者展示了由犹太人建筑师设计的现代展览馆，后者展示了由土耳其建筑师设计的现代展览馆。')],
         section='20 世纪 30 年代的六支箭', sub="event"),
    card("C6414", "boris-schatz", "institution", '而这些是鲍里斯·斯科特兹', 'Boris Schatz', "L306",
         '联盟学校秉承实用主义，并不关心引进或者保持某种独特的理论观念或者美学观念，而这些是鲍里斯·斯科特兹（Boris Schatz）所提倡的。',
         'Boris Schatz',
         [("description", "L306", '联盟学校秉承实用主义，并不关心引进或者保持某种独特的理论观念或者美学观念，而这些是鲍里斯·斯科特兹（Boris Schatz）所提倡的。')],
         section='贝扎雷工艺美术学校的起源', sub="organization"),
    card("C6415", "ashbee", "institution", '阿什比', 'Ashbee', "L355",
         '在推进手工艺时，阿什比（Ashbee）已经对贝扎雷工艺美术学校有深入了解，他认同学校反对工业体系的目的，但是不喜欢它的宗教色彩和对犹太人的偏重。',
         'Ashbee',
         [("description", "L355", '在推进手工艺时，阿什比（Ashbee）已经对贝扎雷工艺美术学校有深入了解，他认同学校反对工业体系的目的，但是不喜欢它的宗教色彩和对犹太人的偏重。'), ("context", "L355", '尽管阿什比自己拥有犹太人血统，但是他和巴勒斯坦其他的英国殖民者一样，同情阿拉伯人，反对建立一个独立的犹太家园。')],
         section='英国的管理和阿拉伯的手工艺', sub="organization"),
    card("C6416", "l-imprimerie-catholique", "institution", '天主教出版社', "L'Imprimerie Catholique", "L713",
         "天主教出版社（L'Imprimerie Catholique）在1874年成立了自己的铸字厂，创造了一套排版字母表，被人们称为stambouli，它的字母拥有对应的发音。",
         "L'Imprimerie Catholique",
         [("description", "L713", "天主教出版社（L'Imprimerie Catholique）在1874年成立了自己的铸字厂，创造了一套排版字母表，被人们称为stambouli，它的字母拥有对应的发音。")],
         section='奥斯曼时期', sub="organization"),
]
