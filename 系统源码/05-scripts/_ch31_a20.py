# -*- coding: utf-8 -*-
"""第 31 章 · 自动逐字抽取批次（仅取原文完整句，不扩写、不拼断行）。"""
import _chapter_util as U
U.CHAPTER = "ch31"; U.CHAPTER_ZH = "世界设计史"; U.VERSION = "1.3.19"
from _chapter_util import card

ITEMS = [
    card("C7750", "michael-boggle", "institution", '正如历史学家迈克尔·波格尔', 'Michael Boggle', "L304",
         '正如历史学家迈克尔·波格尔（Michael Boggle）所指出的那样，该节目效仿伦敦BBC广播在更早时候播出的一个系列节目，强调了建筑、服装、内饰、交通运输和城市规划中涉及的设计质量这一主题，并界定了一批澳大利亚特色的产品，其中包括皇冠水晶（Crown Crystal）炊具、哈顿·詹姆斯设计的AWA收音机和以维多利亚州政府铁路公司（Victorian State Railways）的一辆流线型机车为蓝本的产品。',
         'Michael Boggle',
         [("description", "L304", '正如历史学家迈克尔·波格尔（Michael Boggle）所指出的那样，该节目效仿伦敦BBC广播在更早时候播出的一个系列节目，强调了建筑、服装、内饰、交通运输和城市规划中涉及的设计质量这一主题，并界定了一批澳大利亚特色的产品，其中包括皇冠水晶（Crown Crystal）炊具、哈顿·詹姆斯设计的AWA收音机和以维多利亚州政府铁路公司（Victorian State Railways）的一辆流线型机车为蓝本的产品。')],
         section='政府行业推广', sub="organization"),
    card("C7751", "julian-ashton", "institution", '的艺术家兼教师朱利安·阿什顿', 'Julian Ashton', "L390",
         '两人都曾在杰出的艺术家兼教师朱利安·阿什顿（Julian Ashton）创办的艺术学校里学习过。',
         'Julian Ashton',
         [("description", "L390", '两人都曾在杰出的艺术家兼教师朱利安·阿什顿（Julian Ashton）创办的艺术学校里学习过。')],
         section='平面设计', sub="organization"),
    card("C7752", "simpson-s-department-store", "institution", '利·纳吉负责了辛普森百货公司', "Simpson's department store", "L511",
         "莫霍利·纳吉负责了辛普森百货公司（Simpson's department store）的整体形象设计，涉及从外部宣传到室内设计的各个方面。",
         "Simpson's department store",
         [("description", "L511", "莫霍利·纳吉负责了辛普森百货公司（Simpson's department store）的整体形象设计，涉及从外部宣传到室内设计的各个方面。")],
         section='平面设计的出现', sub="organization"),
]
