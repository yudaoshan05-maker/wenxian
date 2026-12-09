# -*- coding: utf-8 -*-
"""第 37 章 · 自动逐字抽取批次（仅取原文完整句，不扩写、不拼断行）。"""
import _chapter_util as U
U.CHAPTER = "ch37"; U.CHAPTER_ZH = "世界设计史"; U.VERSION = "1.3.19"
from _chapter_util import card

ITEMS = [
    card("C7436", "tizard", "institution", '蒂泽德集团', 'Tizard', "L189",
         '1940年，蒂泽德集团（Tizard）开始了鲍德西研究站的工作，并搬迁至沃斯麦特勒佛（Worth Matravers）的一个村庄中，将名字变更为电信研究所（TRE）。',
         'Tizard',
         [("description", "L189", '1940年，蒂泽德集团（Tizard）开始了鲍德西研究站的工作，并搬迁至沃斯麦特勒佛（Worth Matravers）的一个村庄中，将名字变更为电信研究所（TRE）。')],
         section='英国', sub="organization"),
    card("C7437", "walter-dorwin-teague", "institution", '温·蒂格', 'Walter Dorwin Teague', "L470",
         '温·蒂格（Walter Dorwin Teague）的工作室为军火局开展了多个项目，包括海军火炮控制器的设计，而在克利夫兰艺术学院教授工业设计的维克多·斯里肯（Viktor Shreckengost）则成了海军研究中心主任，在那里他解决了截肢与假肢安装的问题，还开发了一个可以指导肌肉运动过程的系统。',
         'Walter Dorwin Teague',
         [("description", "L470", '温·蒂格（Walter Dorwin Teague）的工作室为军火局开展了多个项目，包括海军火炮控制器的设计，而在克利夫兰艺术学院教授工业设计的维克多·斯里肯（Viktor Shreckengost）则成了海军研究中心主任，在那里他解决了截肢与假肢安装的问题，还开发了一个可以指导肌肉运动过程的系统。')],
         section='设计师的角色', sub="organization"),
]
