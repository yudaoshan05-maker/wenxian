# -*- coding: utf-8 -*-
"""第 28 章 · 第 16 批：提革的展示业务与第一代设计师群像（L309—L327）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·工业设计实践"

ITEMS = [
    card("C8226", "eastman-kodak", "institution", "伊士曼·柯达", "Eastman Kodak", "L313",
         "提革 1927 年的第一位制造商客户，经大都会博物馆巴赫处得知其名；除照相机外，还委托他重设标志、包装、展厅与展览。",
         "Kodak, Teague's first manufacturing client.",
         [("official_name", "L311", "伊士曼·柯达"),
          ("collections", "L313", "柯达公司还邀请提革重新设计标志、包装、展厅和展览")],
         section=US, sub=""),

    card("C8227", "kodak-camera", "work", "柯达照相机", "Kodak camera", "L313",
         "提革为柯达再设计的照相机，把朴素的黑色方盒变为时尚商品，是其从广告插画转入产品设计的起点。",
         "Teague's restyled Kodak camera.",
         [("title_original", "L313", "提革帮助柯达将他们的照相机从朴素的黑盒子转变为时尚的商品")],
         section=US, sub=""),

    card("C8228", "ford-exhibition-1933", "event", "福特展厅", "Ford pavilion", "L317",
         "提革为 1933 年芝加哥「世纪进程展」设计的福特展厅，是他进入展示领域并吸引德士古、美国钢铁、柯达与国家现金出纳机等客户的样板。",
         "Teague's Ford pavilion at the 1933 Century of Progress.",
         [("date", "L317", "1933年设计了芝加哥“世纪进程展”上的福特展厅"),
          ("result", "L317", "在福特展览的基础上，他们吸引了其他一些客户，包括德士古公司、美国钢铁公司、伊士曼·柯达和国家现金出纳机公司")],
         section=US, sub=""),

    card("C8229", "visual-drama", "term", "「视觉戏剧」", "visual drama", "L317",
         "提革事务所向客户描述其展览作品的说法，与「工业表演」并用，标示企业展览被当作可观赏的演出而非陈列。",
         "Visual drama: exhibitions sold as industrial performance.",
         [("term_original", "L317", "提革的公司向他们的客户描述他们的展览作品是“视觉戏剧”或“工业表演”")],
         section=US, sub=""),

    card("C8230", "new-york-worlds-fair-1939", "event", "1939 年纽约世界博览会", "New York World's Fair 1939", "L317",
         "提革作为设计委员会成员参与筹备，协助把博览会主题从庆祝「美国的过去」改为歌颂「明日的世界」。",
         "The 1939 fair, rethemed from the past to tomorrow.",
         [("date", "L317", "作为1939年纽约世博会设计委员会的成员"),
          ("result", "L317", "帮助将世博会的主题从庆祝“美国的过去”变为歌颂“明日的世界”")],
         section=US, sub=""),

    card("C8231", "lurelle-guild", "person", "卢瑞利·吉尔德", "Lurelle Guild", "L321",
         "美国设计师（1898—1985），学纯艺术出身、先为时尚杂志绘室内插图；转为工业设计师后为众多客户出图，自称一年重设 1000 件产品，并为蔡斯黄铜与美国铝业设计大量金属器皿。",
         "Lurelle Guild, who claimed a thousand redesigns a year.",
         [("birth_death", "L321", "卢瑞利·吉尔德（Lurelle Guild, 1898—1985）"),
          ("contribution_scope", "L321", "他一度声称一年重新设计了1000件产品"),
          ("representative_works", "L321", "为蔡斯黄铜和青铜公司设计了大量配件，还为美国铝业（Alcoa）设计了许多广泛销售的铝质锅、水壶、碗、水罐和花瓶")],
         section=US, sub=""),

    card("C8232", "alcoa", "institution", "美国铝业", "Alcoa", "L321",
         "铝业公司，吉尔德为其设计大量铝质锅、水壶、碗、水罐与花瓶，1936 年更以铝材建造纽约展厅本身，把材料宣传推到建筑尺度。",
         "Alcoa, which let Guild build a showroom out of aluminium.",
         [("official_name", "L321", "美国铝业（Alcoa）"),
          ("collections", "L321", "在1936年吉尔德为美国铝业设计的纽约展厅中，通过将铝用于展厅本身，制作为灯具、家具和展架等，他拓展了公司对铝的宣传")],
         section=US, sub=""),

    card("C8233", "chase-brass", "institution", "蔡斯黄铜和青铜公司", "Chase Brass and Copper", "L321",
         "金属制品企业，吉尔德为其设计大量配件；安·斯文森在入职蒙哥马利·沃德之前曾任该公司设计总监。",
         "Chase Brass, where both Guild and Swainson worked.",
         [("official_name", "L321", "为蔡斯黄铜和青铜公司设计了大量配件")],
         section=US, sub=""),

    card("C8234", "george-switzer", "person", "乔治·斯维茨", "George Switzer", "L323",
         "美国包装设计师（生卒不详），与阿伦斯同以包装设计见长。",
         "George Switzer, packaging designer.",
         [("occupation", "L323", "乔治·斯维茨（George Switzer, 生卒不详）"),
          ("contribution_scope", "L325", "擅长包装")],
         section=US, sub=""),

    card("C8235", "john-vassos", "person", "约翰·瓦索", "John Vassos", "L325",
         "美国设计师（1898—1985），游移于插画、包装、产品与室内设计之间；著有并自绘装饰艺术风格的书，1932 年为佩西公司设计的旋转栅门成为行业标准。",
         "John Vassos, illustrator, author and product designer.",
         [("birth_death", "L325", "约翰·瓦索（John Vassos, 1898—1985）游移在插画、包装、产品和室内设计等领域"),
          ("contribution_scope", "L325", "1932年，他为纽约的佩西公司（Perey Company）设计了一款旋转栅门")],
         section=US, sub=""),

    card("C8236", "perey-turnstile", "work", "佩西旋转栅门", "Perey turnstile", "L325",
         "瓦索 1932 年为佩西公司设计的旋转栅门，先在布鲁克林博物馆使用、后用于 1933 年芝加哥「世纪进程展」；成为该产品的标准样式，既降低制造成本又显著提升销售。",
         "Vassos's turnstile, which became the industry standard.",
         [("title_original", "L325", "他为纽约的佩西公司（Perey Company）设计了一款旋转栅门"),
          ("what_it_encodes", "L325", "这款产品成为了旋转栅门的标准模式，不仅降低了佩西公司的制造成本而且显著提升了销售业绩")],
         section=US, sub=""),
]
