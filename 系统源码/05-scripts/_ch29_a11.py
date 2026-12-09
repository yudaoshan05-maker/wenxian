# -*- coding: utf-8 -*-
"""第 29 章 · 自动逐字抽取批次（仅取原文完整句，不扩写、不拼断行）。"""
import _chapter_util as U
U.CHAPTER = "ch29"; U.CHAPTER_ZH = "世界设计史"; U.VERSION = "1.3.19"
from _chapter_util import card

ITEMS = [
    card("C5621", "moma", "institution", '纽约现代艺术博物馆', 'MOMA', "L30",
         '1940年，为了配合同期进行的“家居装饰中的有机设计”（Organic Design in Home Furnishings）展览，纽约现代艺术博物馆（MOMA）举办了一次拉丁美洲工业设计竞赛，大赛收到来自17个国家的参赛作品。',
         'MOMA',
         [("description", "L30", '1940年，为了配合同期进行的“家居装饰中的有机设计”（Organic Design in Home Furnishings）展览，纽约现代艺术博物馆（MOMA）举办了一次拉丁美洲工业设计竞赛，大赛收到来自17个国家的参赛作品。')],
         section='简介', sub="organization"),
    card("C5622", "thonet", "institution", '而人们对索耐特', 'Thonet', "L76",
         '在所有的现代风格中，法式“装饰艺术”的现代风格是最受推崇的，而人们对索耐特（Thonet）和其他几家公司销售的欧洲功能主义家具却兴趣寥寥。',
         'Thonet',
         [("description", "L76", '在所有的现代风格中，法式“装饰艺术”的现代风格是最受推崇的，而人们对索耐特（Thonet）和其他几家公司销售的欧洲功能主义家具却兴趣寥寥。')],
         section='装饰艺术', sub="organization"),
    card("C5623", "n-w-ayer", "institution", '其中就有艾耶尔', 'N. W. Ayer', "L86",
         '在古巴实现独立后，美国广告公司如潮涌入，在哈瓦那开摊设点，其中就有艾耶尔（N. W. Ayer）、麦卡恩-埃里克森（McCann-Erikson）以及沃特·汤普森（J. Walter Thompson）等大牌公司。',
         'N. W. Ayer',
         [("description", "L86", '在古巴实现独立后，美国广告公司如潮涌入，在哈瓦那开摊设点，其中就有艾耶尔（N. W. Ayer）、麦卡恩-埃里克森（McCann-Erikson）以及沃特·汤普森（J. Walter Thompson）等大牌公司。')],
         section='广告和杂志', sub="organization"),
    card("C5624", "liceu-de-artes-e-oficios-de-sao-paulo", "institution", '经提及的圣保罗艺术与贸易学院', 'Liceu de Artes e Oficios de Sao Paulo', "L502",
         '大型印刷商中有一家是作为前文已经提及的圣保罗艺术与贸易学院（Liceu de Artes e Oficios de Sao Paulo）的一部分运营的。',
         'Liceu de Artes e Oficios de Sao Paulo',
         [("description", "L502", '大型印刷商中有一家是作为前文已经提及的圣保罗艺术与贸易学院（Liceu de Artes e Oficios de Sao Paulo）的一部分运营的。')],
         section='印刷商和排版商', sub="organization"),
]
