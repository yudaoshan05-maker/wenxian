# -*- coding: utf-8 -*-
"""第 32 章 · 自动逐字抽取批次（仅取原文完整句，不扩写、不拼断行）。"""
import _chapter_util as U
U.CHAPTER = "ch32"; U.CHAPTER_ZH = "世界设计史"; U.VERSION = "1.3.19"
from _chapter_util import card

ITEMS = [
    card("C6417", "sumerbank", "institution", '政府建立了苏美尔银行', 'Sumerbank', "L55",
         '在国家主义成为国家经济方针后，政府建立了苏美尔银行（Sumerbank），其职责是监管现有国营工厂和企业，建立新的国营工厂和企业，并参与与个体工商业的合营事务。',
         'Sumerbank',
         [("description", "L55", '在国家主义成为国家经济方针后，政府建立了苏美尔银行（Sumerbank），其职责是监管现有国营工厂和企业，建立新的国营工厂和企业，并参与与个体工商业的合营事务。'), ("context", "L55", '随着时间的推移，苏美尔银行（Sumerbank）逐渐参与到整个工业生产领域，包括重工业和日用品行业。')],
         section='20 世纪 30 年代的六支箭', sub="organization"),
    card("C6418", "levant-fair", "event", '在巴勒斯坦举办的列万特展览会', 'Levant Fair', "L61",
         '土耳其也参加了1936年在巴勒斯坦举办的列万特展览会（Levant Fair），是该地区的极少数参会国之一。',
         'Levant Fair',
         [("description", "L61", '土耳其也参加了1936年在巴勒斯坦举办的列万特展览会（Levant Fair），是该地区的极少数参会国之一。')],
         section='20 世纪 30 年代的六支箭', sub="event"),
    card("C6419", "boris-schatz", "institution", '在斯科特兹', 'Boris Schatz', "L324",
         '这些工作室以贝扎雷学校的分支机构或者子公司的形式运作，在斯科特兹（Boris Schatz）的管辖之下。',
         'Boris Schatz',
         [("description", "L324", '这些工作室以贝扎雷学校的分支机构或者子公司的形式运作，在斯科特兹（Boris Schatz）的管辖之下。')],
         section='贝扎雷工艺美术学校的起源', sub="organization"),
    card("C6420", "ashbee", "institution", '这距离阿什比', 'Ashbee', "L377",
         '委员会发起了对阿克萨清真寺的修复工作，并重新对圆顶清真寺进行修复，这距离阿什比（Ashbee）和斯托尔斯（Storrs）对圆顶清真寺的修复工作失败已经有几年的时间。',
         'Ashbee',
         [("description", "L377", '委员会发起了对阿克萨清真寺的修复工作，并重新对圆顶清真寺进行修复，这距离阿什比（Ashbee）和斯托尔斯（Storrs）对圆顶清真寺的修复工作失败已经有几年的时间。')],
         section='英国的管理和阿拉伯的手工艺', sub="organization"),
    card("C6421", "l-imprimerie-catholique", "institution", '如天主教出版社', "L'Imprimerie Catholique", "L711",
         "被称为Americani的字体生产于贝鲁特，并出售至黎巴嫩其他印刷厂，如天主教出版社（L'Imprimerie Catholique）（图32.41）。",
         "L'Imprimerie Catholique",
         [("description", "L711", "被称为Americani的字体生产于贝鲁特，并出售至黎巴嫩其他印刷厂，如天主教出版社（L'Imprimerie Catholique）（图32.41）。")],
         section='奥斯曼时期', sub="organization"),
]
