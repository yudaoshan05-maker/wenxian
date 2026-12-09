# -*- coding: utf-8 -*-
"""第 27 章 · 自动逐字抽取批次（仅取原文完整句，不扩写、不拼断行）。"""
import _chapter_util as U
U.CHAPTER = "ch27"; U.CHAPTER_ZH = "世界设计史"; U.VERSION = "1.3.19"
from _chapter_util import card

ITEMS = [
    card("C4904", "richard-ginori", "institution", '庞蒂为理查德·吉诺瑞陶瓷公司', 'Richard-Ginori', "L86",
         '他试图以他的作品挑战更传统的塞夫尔和威尼斯陶瓷，以及更贴近家居生活的、由设计师吉奥·庞蒂为理查德·吉诺瑞陶瓷公司（Richard-Ginori）设计的基于古典理念的意大利陶瓷。',
         'Richard-Ginori',
         [("description", "L86", '他试图以他的作品挑战更传统的塞夫尔和威尼斯陶瓷，以及更贴近家居生活的、由设计师吉奥·庞蒂为理查德·吉诺瑞陶瓷公司（Richard-Ginori）设计的基于古典理念的意大利陶瓷。')],
         section='未来主义', sub="organization"),
]
