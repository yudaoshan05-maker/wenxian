# -*- coding: utf-8 -*-
"""第 34 章 · 自动逐字抽取批次（仅取原文完整句，不扩写、不拼断行）。"""
import _chapter_util as U
U.CHAPTER = "ch34"; U.CHAPTER_ZH = "世界设计史"; U.VERSION = "1.3.19"
from _chapter_util import card

ITEMS = [
    card("C6765", "the-economic-development-of-india", "publication", '印度的经济发展', 'The Economic Development of India', "L271",
         '薇拉·安丝蒂写于1929年的《印度的经济发展》（The Economic Development of India）一书提供了有用的信息，却是从殖民者的角度去看印度的经济历史。',
         'The Economic Development of India',
         [("description", "L271", '薇拉·安丝蒂写于1929年的《印度的经济发展》（The Economic Development of India）一书提供了有用的信息，却是从殖民者的角度去看印度的经济历史。')],
         section='文献综述', sub="book"),
    card("C6766", "industrial-evolution-in-india", "publication", '印度的工业变革', 'Industrial Evolution in India', "L271",
         '与之类似的是阿尔弗雷德·查特顿在《印度的工业变革》（Industrial Evolution in India）中对他的观点给出了广泛的解释；',
         'Industrial Evolution in India',
         [("description", "L271", '与之类似的是阿尔弗雷德·查特顿在《印度的工业变革》（Industrial Evolution in India）中对他的观点给出了广泛的解释；')],
         section='文献综述', sub="book"),
]
