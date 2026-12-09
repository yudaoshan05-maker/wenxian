# -*- coding: utf-8 -*-
"""ch30 第 13 批：哥伦比亚广告与设计先锋（L333—L343）。"""
import _chapter_util as U
U.CHAPTER = "ch30"
U.CHAPTER_ZH = "拉丁美洲：智利、阿根廷、哥伦比亚、委内瑞拉和乌拉圭"
U.VERSION = "1.4.0"
from _chapter_util import card

COG = "拉丁美洲·哥伦比亚广告"

ITEMS = [
    card("C9098", "colombia-advertising-agency-1920s", "concept", "哥伦比亚第一家广告公司", "Colombia's first advertising agency", "L333",
         "20 世纪 20 年代广告更艺术化，企业标志包装亦如此，哥伦比亚出现第一家广告公司。",
         "Colombia's first advertising agency appeared in the 1920s.",
         [("thesis", "L333", "20世纪20年代，广告变得更加艺术化，哥伦比亚企业的标志和包装也是如此"),
          ("context", "L333", "这一时期，哥伦比亚出现了第一家广告公司")],
         section=COG),

    card("C9099", "coltabaco-advertising-department", "institution", "柯塔巴科广告部", "Coltabaco advertising department", "L333",
         "1924 年麦德林烟草公司柯塔巴科创建广告部，画家插画师漫画家波萨达·埃切维里任艺术总监。",
         "Coltabaco created an advertising department in 1924.",
         [("official_name", "L333", "之前那家被称为哥伦比亚烟草公司的麦德林烟草公司柯塔巴科（Coltabaco）"),
          ("active_period", "L333", "1924年"),
          ("publishing_roles", "L333", "创建了一个广告部，画家、插画师兼漫画家何塞·波萨达·埃切维里被委任为艺术总监")],
         section=COG),

    card("C9100", "jose-posada-echeverri", "person", "何塞·波萨达·埃切维里", "José Posada Echeverri", "L333",
         "柯塔巴科艺术总监任职 40 余年，为多份刊物画插画，风格近吉尔特、莱皮佩等法国时尚插画家，偶添神秘象征元素。",
         "José Posada Echeverri led Coltabaco's art direction for over 40 years.",
         [("contribution_scope", "L333", "波萨达·埃切维里在职的40多年期间，也为许多出版物如《图形》《明晰》《科洛莫斯》《静物》（El Bodegón）和《潘》（Pan）制作插画"),
          ("influence", "L333", "波萨达·埃切维里的风格类似于吉尔特、乔治·莱皮佩（Georges Lepape）和其他为法国时尚杂志绘画的艺术家，尽管他有时会在自己的绘画中添加一些神秘元素，让人联想起象征主义和新艺术风格")],
         section=COG),

    card("C9101", "pielroja-cigarette-packaging", "work", "“北美印第安人”卷烟包装", "Pielroja cigarette packaging", "L335",
         "1925 年柯塔巴科请伦多为新卷烟品牌设计包装，绘戴羽毛头饰的美国印第安人形象。",
         "Rendón designed the Pielroja cigarette package in 1925.",
         [("creator", "L335", "1925年，柯塔巴科聘请里卡多·伦多为一个全新的卷烟品牌“北美印第安人”（Pielroja）设计包装"),
          ("visual_features", "L335", "伦多绘制了一名戴着羽毛头饰的美国印第安人的形象，这个形象也被广泛应用于其他产品品牌，特别是在美国")],
         section=COG),

    card("C9102", "ricardo-rendon", "person", "里卡多·伦多", "Ricardo Rendón", "L335",
         "麦德林美术学院出身、“洛斯·潘尼达斯”创始人，设计 Pielroja 包装，更是 20 年代哥伦比亚最具争议的政治漫画家。",
         "Ricardo Rendón was a leading political cartoonist and designer.",
         [("contribution_scope", "L335", "比作为广告艺术家更为重要是，伦多也是20世纪20年代哥伦比亚最具争议的政治漫画家"),
          ("contribution_scope", "L335", "他的作品翔实记录了那个时代该国的政治和社会生活"),
          ("active_period", "L333", "广告艺术家中的领军人物包括里卡多·伦多和佩佩·墨西亚，这时两人已经从麦德林搬到了波哥大")],
         section=COG),

    card("C9103", "postobon-freskola-ad", "work", "珀斯托博恩弗里斯克拉广告", "Postobón Freskola advertisement", "L337",
         "1925 年麦德林软饮料公司雇墨西亚为新产品弗里斯克拉制作广告，绘两名男子与漫画台词宣传醒酒功效。",
         "Mexía's Freskola ad was a landmark of Colombian advertising.",
         [("creator", "L337", "另一家制造软饮料的麦德林公司珀斯托博恩（Postobón），雇佣了佩佩·墨西亚为其新产品弗里斯克拉(Freskola)制作广告"),
          ("visual_features", "L337", "墨西亚创造了一个怪诞的广告，以线条勾勒出的两名男子各自坐在一张咖啡桌旁，其中一人桌上放着四瓶这种新饮料"),
          ("what_it_encodes", "L337", "该广告中还加入了一条漫画风格的台词，来鼓吹弗里斯克拉是一种在过量饮酒后能起醒酒作用的饮料")],
         section=COG),

    card("C9104", "pepe-mexia-modern-style", "person", "佩佩·墨西亚", "Pepe Mexía", "L339",
         "据梅迪纳研究，墨西亚作品呈现新的现代风格，其弗里斯克拉广告是哥伦比亚早期广告里程碑。",
         "Pepe Mexía's work showed a new modern style.",
         [("contribution_scope", "L339", "据艺术史学家阿尔瓦罗·梅迪纳（Álvaro Medina）的研究，墨西亚的作品呈现出一种新的现代风格，而里卡多·伦多延续了的则是传统的插画技法"),
          ("contribution_scope", "L339", "墨西亚的弗里斯克拉广告是哥伦比亚早期广告的里程碑，甚至20世纪30年代的广告，包括采用装饰艺术字体和偶尔抽象装饰的广告，也不能与之相比"),
          ("context", "L339", "上述许多此类广告主要刊登在一本于1935年开始出版的文化杂志《潘》上")],
         section=COG),

    card("C9105", "colombia-1930s-corporate-art", "concept", "1930 年代哥伦比亚企业艺术委托", "1930s corporate art commissions in Colombia", "L341",
         "柯特耶尔、巴伐利亚啤酒、国际巧克力等雇艺术家设计标识与企业广告，部分设艺术部门，维科与查韦斯等加入。",
         "Colombian companies hired artists to design logos and advertising.",
         [("thesis", "L341", "20世纪30年代，其他公司，如纺织公司柯特耶尔、啤酒公司巴伐利亚和国际巧克力公司均追随柯塔巴科的脚步，开始雇用艺术家设计标识和其他企业广告"),
          ("context", "L341", "一些还公司设立了自己的艺术部门"),
          ("constitutive_terms", "L341", "得到公司委任的艺术家除了何塞·波萨达·埃切维里、里卡多·伦多和佩佩·墨西亚之外，还有麦德林画家路易斯·爱德华多·维科（Luis Eduardo Vieco, 1882—1955）和亨伯托·查韦斯（Humberto Chávez, 1891—1971）等")],
         section=COG),

    card("C9106", "colombia-poster-scarcity", "concept", "哥伦比亚海报不发达", "Underdeveloped poster culture in Colombia", "L343",
         "千日战争至二战期间海报作为广告媒体在哥伦比亚并不发达。",
         "Posters were not a developed advertising medium in Colombia.",
         [("thesis", "L343", "在千日战争和第二次世界大战期间，作为广告媒体的海报在哥伦比亚并不发达")],
         section=COG),

    card("C9107", "bolivarian-games-1938", "event", "1938 年玻利瓦尔运动会", "1938 Bolivarian Games", "L343",
         "1938 年哥伦比亚主办第一届玻利瓦尔运动会，恰逢波哥大成立 400 周年。",
         "Colombia hosted the first Bolivarian Games in 1938.",
         [("date", "L343", "1938年，哥伦比亚主办了第1届玻利瓦尔运动会（Juegos Deportivos Bolivarianos）"),
          ("context", "L343", "这是南美洲北部国家，包括巴拿马在内的地区性体育赛事"),
          ("context", "L343", "这场比赛也恰逢波哥大成立400周年")],
         section=COG),
]
