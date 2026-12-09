# -*- coding: utf-8 -*-
"""第 31 章 · 自动逐字抽取批次（仅取原文完整句，不扩写、不拼断行）。"""
import _chapter_util as U
U.CHAPTER = "ch31"; U.CHAPTER_ZH = "世界设计史"; U.VERSION = "1.3.19"
from _chapter_util import card

ITEMS = [
    card("C7747", "simpson-s-department-store", "institution", '位于多伦多辛普森百货公司', "Simpson's Department Store", "L25",
         "如今我们还可以在午餐柜台和咖啡馆里找到这样的镀铬钢凳，位于多伦多辛普森百货公司（Simpson's Department Store）地下室的那张金属凳子便是一例。",
         "Simpson's Department Store",
         [("description", "L25", "如今我们还可以在午餐柜台和咖啡馆里找到这样的镀铬钢凳，位于多伦多辛普森百货公司（Simpson's Department Store）地下室的那张金属凳子便是一例。")],
         section='家具和国内商品', sub="organization"),
    card("C7748", "michael-boggle", "institution", '历史学家迈克尔·波格尔', 'Michael Boggle', "L280",
         '历史学家迈克尔·波格尔（Michael Boggle）曾记载道，AWA是澳大利亚最早雇佣产品设计师的公司之一。',
         'Michael Boggle',
         [("description", "L280", '历史学家迈克尔·波格尔（Michael Boggle）曾记载道，AWA是澳大利亚最早雇佣产品设计师的公司之一。')],
         section='政府行业推广', sub="organization"),
    card("C7749", "julian-ashton", "institution", '她回到悉尼后在朱利安·阿什顿', 'Julian Ashton', "L357",
         '普罗克托曾在英国居住了近20年，她回到悉尼后在朱利安·阿什顿（Julian Ashton）艺术学校教授设计，其设计工作涉足多个领域，从室内装饰到平面设计，以及插画等。',
         'Julian Ashton',
         [("description", "L357", '普罗克托曾在英国居住了近20年，她回到悉尼后在朱利安·阿什顿（Julian Ashton）艺术学校教授设计，其设计工作涉足多个领域，从室内装饰到平面设计，以及插画等。')],
         section='家用设计', sub="organization"),
]
