# -*- coding: utf-8 -*-
"""第 33 章 · 自动逐字抽取批次（仅取原文完整句，不扩写、不拼断行）。"""
import _chapter_util as U
U.CHAPTER = "ch33"; U.CHAPTER_ZH = "世界设计史"; U.VERSION = "1.3.19"
from _chapter_util import card

ITEMS = [
    card("C6647", "achimota-college", "institution", '的阿奇莫塔学院', 'Achimota College', "L96",
         '另一个是位于黄金海岸（阿克拉附近）的阿奇莫塔学院（Achimota College），该学院在殖民地总督将军弗雷德里克·戈登·格吉斯伯格（Frederick Gordon Guggisberg）先生的支持下，由瓦格依·阿格雷（Kwegyir Aggrey）博士和Rev. A. G. 弗雷泽（Rev. A. G. Fraser）于1924年共同创办。',
         'Achimota College',
         [("description", "L96", '另一个是位于黄金海岸（阿克拉附近）的阿奇莫塔学院（Achimota College），该学院在殖民地总督将军弗雷德里克·戈登·格吉斯伯格（Frederick Gordon Guggisberg）先生的支持下，由瓦格依·阿格雷（Kwegyir Aggrey）博士和Rev. A. G. 弗雷泽（Rev. A. G. Fraser）于1924年共同创办。')],
         section='手工艺学校', sub="organization"),
    card("C6648", "prosper-ricard", "institution", '普洛斯珀·里卡德', 'Prosper Ricard', "L164",
         '正如阿尔及利亚以及之后的摩洛哥，普洛斯珀·里卡德（Prosper Ricard）担任政府的顾问。',
         'Prosper Ricard',
         [("description", "L164", '正如阿尔及利亚以及之后的摩洛哥，普洛斯珀·里卡德（Prosper Ricard）担任政府的顾问。')],
         section='法属北非：工艺品和商业', sub="organization"),
    card("C6649", "suq-al-mushir", "institution", '并在诸如苏格穆希尔', 'Suq al-Mushir', "L219",
         '为此，政府支持“穆斯林土著工艺美术学校”，赞助贸易展览会上的展览和展馆，并在诸如苏格穆希尔（Suq al-Mushir）这样的旅游场馆以及利比亚旅游和酒店协会（(Tourism and Hotel Association)）在整个殖民地建立的酒店网络中创建商店。',
         'Suq al-Mushir',
         [("description", "L219", '为此，政府支持“穆斯林土著工艺美术学校”，赞助贸易展览会上的展览和展馆，并在诸如苏格穆希尔（Suq al-Mushir）这样的旅游场馆以及利比亚旅游和酒店协会（(Tourism and Hotel Association)）在整个殖民地建立的酒店网络中创建商店。')],
         section='意大利属北非：殖民者和殖民化', sub="organization"),
    card("C6650", "broders-ch33-l395", "concept", '布罗代尔', 'Broders', "L395",
         "布罗代尔（Broders）尤其为人称道的是描绘里维埃拉（Côte d'Azur）多姿多彩的度假胜地的海报。",
         'Broders',
         [("description", "L395", "布罗代尔（Broders）尤其为人称道的是描绘里维埃拉（Côte d'Azur）多姿多彩的度假胜地的海报。"), ("context", "L395", '不同于 A. M. 卡桑德（A. M. Cassandre）、保罗·柯林（Paul Colin）、让·卡路（Jean Carlu）更注重观念化的设计，布罗代尔特别强调的是对场景的叙事描绘。')],
         section='旅游图形', sub="concept"),
    card("C6651", "dana-s-hale-ch33-l412", "person", '如丹纳·希尔', 'Dana S. Hale', "L412",
         '如丹纳·希尔（Dana S. Hale）所述，1886年至1913年间的法国，黑人头像是广告的普遍标志。',
         'Dana S. Hale',
         [("description", "L412", '如丹纳·希尔（Dana S. Hale）所述，1886年至1913年间的法国，黑人头像是广告的普遍标志。')],
         section='欧洲广告中的非洲人形象', sub="person"),
]
