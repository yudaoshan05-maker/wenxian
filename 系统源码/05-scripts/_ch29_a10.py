# -*- coding: utf-8 -*-
"""第 29 章 · 自动逐字抽取批次（仅取原文完整句，不扩写、不拼断行）。"""
import _chapter_util as U
U.CHAPTER = "ch29"; U.CHAPTER_ZH = "世界设计史"; U.VERSION = "1.3.19"
from _chapter_util import card

ITEMS = [
    card("C5617", "liceu-de-artes-e-oficios-de-sao-paulo", "institution", '训学校是圣保罗艺术与贸易学院', 'Liceu de Artes e Oficios de Sao Paulo', "L410",
         '在装饰艺术领域为熟练工人设立的巴西第一所培训学校是圣保罗艺术与贸易学院（Liceu de Artes e Oficios de Sao Paulo），其前身是1873年成立的大众教学传播协会（Society for the Propagation of Popular Instruction），1882年课程改革后随之改名。',
         'Liceu de Artes e Oficios de Sao Paulo',
         [("description", "L410", '在装饰艺术领域为熟练工人设立的巴西第一所培训学校是圣保罗艺术与贸易学院（Liceu de Artes e Oficios de Sao Paulo），其前身是1873年成立的大众教学传播协会（Society for the Propagation of Popular Instruction），1882年课程改革后随之改名。')],
         section='装饰艺术与家具', sub="organization"),
    card("C5618", "thonet", "institution", '因此巴西缺乏如欧洲的索耐特', 'Thonet', "L434",
         '然而，大众家具市场相当保守，因此巴西缺乏如欧洲的索耐特（Thonet）或美国的海伍德·韦克菲尔德（Heywood-Wakefield）这样准备投资现代设计的家具公司。',
         'Thonet',
         [("description", "L434", '然而，大众家具市场相当保守，因此巴西缺乏如欧洲的索耐特（Thonet）或美国的海伍德·韦克菲尔德（Heywood-Wakefield）这样准备投资现代设计的家具公司。')],
         section='装饰艺术与家具', sub="organization"),
    card("C5619", "moma", "institution", '中尤为重要的是现代艺术博物馆', 'MOMA', "L475",
         '其中尤为重要的是现代艺术博物馆（MOMA）于1943年举办的巴西建筑展（Brazil Builds exhibition）。',
         'MOMA',
         [("description", "L475", '其中尤为重要的是现代艺术博物馆（MOMA）于1943年举办的巴西建筑展（Brazil Builds exhibition）。')],
         section='20 世纪 30 年代的各类展览', sub="organization"),
    card("C5620", "n-w-ayer", "institution", '艾尔', 'N.W.Ayer', "L571",
         '1931年，来自费城的N.W.艾尔（N.W.Ayer）在巴西开设了工作室。',
         'N.W.Ayer',
         [("description", "L571", '1931年，来自费城的N.W.艾尔（N.W.Ayer）在巴西开设了工作室。')],
         section='广告、包装与宣传', sub="organization"),
]
