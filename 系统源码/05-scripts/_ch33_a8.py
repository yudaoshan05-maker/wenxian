# -*- coding: utf-8 -*-
"""第 33 章 · 自动逐字抽取批次（仅取原文完整句，不扩写、不拼断行）。"""
import _chapter_util as U
U.CHAPTER = "ch33"; U.CHAPTER_ZH = "世界设计史"; U.VERSION = "1.3.19"
from _chapter_util import card

ITEMS = [
    card("C6652", "achimota-college", "institution", '阿奇莫塔学院', 'Achimota College', "L98",
         '成立后不久，阿奇莫塔学院（Achimota College）的教学内容扩展到其他领域，1939年开设了艺术学校。',
         'Achimota College',
         [("description", "L98", '成立后不久，阿奇莫塔学院（Achimota College）的教学内容扩展到其他领域，1939年开设了艺术学校。')],
         section='手工艺学校', sub="organization"),
    card("C6653", "prosper-ricard", "institution", '在普洛斯珀·里卡德', 'Prosper Ricard', "L170",
         '在普洛斯珀·里卡德（Prosper Ricard）的指导下，在几个城市建立了博物馆，展示传统物品的复制品。',
         'Prosper Ricard',
         [("description", "L170", '在普洛斯珀·里卡德（Prosper Ricard）的指导下，在几个城市建立了博物馆，展示传统物品的复制品。')],
         section='法属北非：工艺品和商业', sub="organization"),
    card("C6654", "suq-al-mushir", "institution", '该学校为的黎波里苏克穆西尔', 'Suq al-Mushir', "L217",
         '在这些项目中，该学校为的黎波里苏克穆西尔(Suq al-Mushir)的手工区生产瓷砖，巴尔博设立该区的目的，是为了给利比亚旅游和酒店协会(Libyan Tourism and Hotel Association)从意大利争取来的大批游客创造一种“真实的”体验。',
         'Suq al-Mushir',
         [("description", "L217", '在这些项目中，该学校为的黎波里苏克穆西尔(Suq al-Mushir)的手工区生产瓷砖，巴尔博设立该区的目的，是为了给利比亚旅游和酒店协会(Libyan Tourism and Hotel Association)从意大利争取来的大批游客创造一种“真实的”体验。')],
         section='意大利属北非：殖民者和殖民化', sub="organization"),
]
