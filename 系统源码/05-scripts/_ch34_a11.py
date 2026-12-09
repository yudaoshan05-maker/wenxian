# -*- coding: utf-8 -*-
"""第 34 章 · 自动逐字抽取批次（仅取原文完整句，不扩写、不拼断行）。"""
import _chapter_util as U
U.CHAPTER = "ch34"; U.CHAPTER_ZH = "世界设计史"; U.VERSION = "1.3.19"
from _chapter_util import card

ITEMS = [
    card("C6771", "industrial-evolution-in-india", "publication", '印度工业进化', 'Industrial Evolution in India', "L125",
         '1912年，他在马德拉斯出版了一本名为《印度工业进化》（Industrial Evolution in India）的论文集，其有关于手工技术乃工业化之基础的信仰源自哈弗尔及库马拉斯瓦米对个体手工业者的推崇，如他们一样，查特顿也认识到了欧洲工厂体系所造成的不良影响，并引导印度走向截然不同的发展方向。',
         'Industrial Evolution in India',
         [("description", "L125", '1912年，他在马德拉斯出版了一本名为《印度工业进化》（Industrial Evolution in India）的论文集，其有关于手工技术乃工业化之基础的信仰源自哈弗尔及库马拉斯瓦米对个体手工业者的推崇，如他们一样，查特顿也认识到了欧洲工厂体系所造成的不良影响，并引导印度走向截然不同的发展方向。')],
         section='工业化：英国政策', sub="book"),
    card("C6772", "the-economic-development-of-india", "publication", '印度经济发展状态', 'The Economic Development of India', "L133",
         '在一本1929年出版的著作《印度经济发展状态》（The Economic Development of India）中，英国经济学家维拉·安斯蒂（Vera Anstey）争论道，尽管有一些企业获得了成功，但印度并未完成任何可被称为工业化改革的事项，即便其中确实包含着发展新工业的潜力。',
         'The Economic Development of India',
         [("description", "L133", '在一本1929年出版的著作《印度经济发展状态》（The Economic Development of India）中，英国经济学家维拉·安斯蒂（Vera Anstey）争论道，尽管有一些企业获得了成功，但印度并未完成任何可被称为工业化改革的事项，即便其中确实包含着发展新工业的潜力。')],
         section='工业化：英国政策', sub="book"),
]
