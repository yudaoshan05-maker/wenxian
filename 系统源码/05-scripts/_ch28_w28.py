# -*- coding: utf-8 -*-
"""第 28 章 · 第 28 批：库勒的改造车、德雷夫斯与罗维的旗舰列车（L536—L564）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·铁路"

ITEMS = [
    card("C8392", "asa-packer", "work", "「阿沙·帕克尔」号", "Asa Packer", "L536",
         "库勒 1938 年为里埃山谷铁路设计的列车，由蒸汽机车牵引，以简单的向前倾斜面板与适度裙板构成速度感，裙板颜色喷涂成象征速度的色。",
         "The Asa Packer, a steam train restyled for speed.",
         [("title_original", "L536", "1938年他为里埃山谷铁路设计的“阿沙·帕克尔”（Asa Packer）列车也是如此"),
          ("visual_features", "L536", "库勒为它设计了简单的向前倾斜的面板和适度的裙板，裙板颜色被喷涂成象征速度的颜色")],
         section=US, sub=""),

    card("C8393", "john-wilkes", "work", "「约翰·威尔克斯」号", "John Wilkes", "L536",
         "里埃山谷铁路改造的蒸汽机车，具库勒最具代表性的子弹头造型：倾斜格栅、垂直红色面板与三条包裹发动机的镀铬条，黑底配与车长等齐的红色水平色带。",
         "The John Wilkes, Kuhler's bullet nose on an old locomotive.",
         [("title_original", "L536", "里埃山谷铁路推出了“约翰·威尔克斯”号火车"),
          ("visual_features", "L536", "库勒为它增加了倾斜的格栅，它带有垂直的红色面板和三条完全包裹了发动机的镀铬条")],
         section=US, sub=""),

    card("C8394", "black-diamond", "work", "「黑钻石」号", "Black Diamond", "L538",
         "库勒 1940 年的最后一个项目，为里埃山谷铁路重设往返纽约与布法罗的旗舰列车；沿用子弹头造型，改造内饰，并为乘务员设计红黑加白花边的新制服。",
         "The Black Diamond, Kuhler's last project.",
         [("title_original", "L538", "他的最后一个项目是1940年为里埃山谷铁路（Lehigh Valley）重新设计了旗舰列车，即往返纽约和布法罗之间的“黑钻石”号")],
         section=US, sub=""),

    card("C8395", "mercury-train", "work", "「墨丘利」号", "Mercury", "L540",
         "纽约中心铁路 1936 年委托德雷夫斯事务所设计的列车，往返克利夫兰与底特律；以重设现有车身而非造新车节省开支，并首次由同一设计师统一处理外观与内饰。",
         "The Mercury, the first train designed inside and out by one hand.",
         [("title_original", "L540", "他们1936年雇佣德雷夫斯事务所设计“墨丘利”号火车"),
          ("visual_features", "L542", "德雷夫斯用后掠的护套覆盖发动机"),
          ("what_it_encodes", "L540", "首次由同一设计师对外观和内饰进行统一设计")],
         section=US, sub=""),

    card("C8396", "norman-zapf", "person", "诺曼·扎普夫", "Norman Zapf", "L542",
         "美国设计师，两年前为纽约中心铁路重设「康门多尔·范德比尔特」机车，其处理与德雷夫斯「墨丘利」号的后掠护套形成对照。",
         "Norman Zapf, whose Commodore Vanderbilt preceded the Mercury.",
         [("occupation", "L542", "这与两年前诺曼·扎普夫（Norman Zapf）重新设计的同一铁路的“康门多尔·范德比尔特”（Commodore Vanderbilt）机车非常不同")],
         section=US, sub=""),

    card("C8397", "twentieth-century-limited", "work", "「20世纪特快列车」", "20th Century Limited", "L546",
         "纽约中心铁路自 1902 年起服务纽约—芝加哥富裕客层的旗舰列车；德雷夫斯重设时以顶部覆金属裙板的突出子弹头锅炉、暴露的圆盘车轮与大灯为特征，其雕塑感照片成为 1930 年代的重要符号。",
         "The 20th Century Limited, a symbol of the thirties.",
         [("title_original", "L546", "这次设计的是铁路最负盛名的“20世纪特快列车”列车"),
          ("visual_features", "L548", "具有顶部覆盖金属裙板的突出的子弹头形锅炉"),
          ("what_it_encodes", "L548", "“20世纪特快列车”经常从一个能突出其各个部件富有雕塑感的对比的角度拍摄成照片，成为了20世纪30年代意义深远的符号")],
         section=US, sub=""),

    card("C8398", "train-as-hotel", "concept", "列车内饰的品牌化", "branding the train like a hotel", "L553",
         "德雷夫斯把整列火车当作一家酒店来设计：餐具、文具乃至火柴盒反复使用同一字体、装饰条与色彩；车厢命名（世纪俱乐部、世纪客栈）与餐厅、夜总会的场景转换共同制造低调奢华。",
         "One typeface, one palette, from menu to matchbox.",
         [("thesis", "L553", "他赋予这辆火车一个视觉品牌，就像它是一家酒店"),
          ("context", "L553", "在餐具、文具甚至火柴盒上都反复使用同样的字体、装饰条、色彩方案")],
         section=US, sub=""),

    card("C8399", "gg1", "work", "GG-I 电动机车", "GG1", "L555",
         "罗维为宾夕法尼亚铁路所作的第一个重要项目：把原造型改为流线型，圆润轮廓配两侧曲线金色装饰条，并以降至机械结构的整体外壳取代焊接金属板。",
         "The GG1, Loewy's first locomotive.",
         [("title_original", "L555", "罗维为宾夕法尼亚铁路所做的第一个重要项目是20世纪30年代初重新设计GG-I系列电动机车的原型"),
          ("visual_features", "L555", "他将原来丑陋的造型改为“流线型”造型，具有圆润的轮廓，两侧有曲线的金色装饰条")],
         section=US, sub=""),

    card("C8400", "pennsylvania-railroad", "institution", "宾夕法尼亚铁路", "Pennsylvania Railroad", "L555",
         "美国铁路公司，罗维的长期客户：先重设 GG-I 电动机车，继而委托 S-I 机车与「百老汇特快列车」，并与纽约中心铁路在纽约—芝加哥线上正面竞争。",
         "The Pennsylvania Railroad, Loewy's railway client.",
         [("official_name", "L555", "罗维为宾夕法尼亚铁路所做的第一个重要项目"),
          ("collections", "L557", "罗维与铁路续签了合同，为从观景车厢、火车站到菜单封面和茶包标签的各种项目提供视觉设计咨询")],
         section=US, sub=""),

    card("C8401", "s1-locomotive", "work", "S-I 机车", "S1 locomotive", "L557",
         "罗维 1935 年为之绘制效果图的子弹头蒸汽机车，当时世界最大最快，但铁路只造了一辆；1938 年投入使用，1939—1940 年纽约世博会上成为宾夕法尼亚铁路展项。",
         "The S1, the biggest and fastest, built only once.",
         [("title_original", "L557", "1935年，罗维为子弹头蒸汽火车S-I绘制了一些表达他的设计基础的效果图")],
         section=US, sub=""),

    card("C8402", "broadway-limited", "work", "「百老汇特快列车」", "Broadway Limited", "L555",
         "罗维与建筑师克瑞特合作的宾夕法尼亚铁路旗舰列车，与德雷夫斯的「20世纪特快列车」同日投入运营；内饰以长墙、软木板或壁画把乘客与外界隔开，配置比照高档酒店。",
         "The Broadway Limited, Loewy and Cret's rival to the Century.",
         [("title_original", "L555", "雷蒙德·罗维为宾夕法尼亚铁路设计的“百老汇特快列车”"),
          ("visual_features", "L564", "罗维和克瑞特则设计了长长的墙壁，用软木板或壁画将乘客与外界隔开"),
          ("what_it_encodes", "L564", "罗维和克瑞特设计的内饰具有所有高档酒店的配置")],
         section=US, sub=""),
]
