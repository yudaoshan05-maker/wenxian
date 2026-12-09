# -*- coding: utf-8 -*-
"""第 27 章 · 自动逐字抽取批次（仅取原文完整句，不扩写、不拼断行）。"""
import _chapter_util as U
U.CHAPTER = "ch27"; U.CHAPTER_ZH = "世界设计史"; U.VERSION = "1.3.19"
from _chapter_util import card

ITEMS = [
    card("C4905", "richard-ginori", "institution", '吉诺里', 'Richard-Ginori', "L125",
         '庞蒂最初在米兰理工攻读建筑专业，吸收了新古典主义的精华，1923年进入托斯卡纳陶瓷制造商理查德-吉诺里（Richard-Ginori）公司担任艺术总监。',
         'Richard-Ginori',
         [("description", "L125", '庞蒂最初在米兰理工攻读建筑专业，吸收了新古典主义的精华，1923年进入托斯卡纳陶瓷制造商理查德-吉诺里（Richard-Ginori）公司担任艺术总监。'), ("context", "L125", '理查德-吉诺里公司是一家雇员人数超过1000人的意大利顶级陶瓷制造商。')],
         section='20 世纪艺术运动与手工艺论战', sub="organization"),
]
