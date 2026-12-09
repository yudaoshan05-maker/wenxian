# -*- coding: utf-8 -*-
"""ch32 第 7 批：埃及家政、交通与航空视觉（L159—L179）。"""
import _chapter_util as U
U.CHAPTER = "ch32"
U.CHAPTER_ZH = "近东及中东地区"
U.VERSION = "1.4.0"
from _chapter_util import card

EG = "近东中东·埃及交通与家政"

ITEMS = [
    card("C9653", "domestic-science-books-egypt", "concept", "埃及家政教科书", "Domestic science books in Egypt", "L159",
         "家政书向中上层女性提供室内家具与品位建议，替代缺失的现代室内设计运动。",
         "Household manuals mediated domestic modernity for elite women.",
         [("thesis", "L159", "对于中上层阶级的女性来说，形成对国内家具本土审美趣味的渠道之一来自家政教科书"),
          ("context", "L159", "如莫纳·拉塞尔（Mona Russell）所指出的，此类书籍如弗朗西斯·米哈伊尔（Francis Mikhail）的《家庭组织》（Household Organization）和安通·阿尔-葛马依（Antun al-Gamayyil）的《女孩》（The Girl）和《家》（the Home），其内容提供了包括室内家具建议等多种话题"),
          ("context", "L159", "米哈伊尔（Mikhail）的书籍以广大年轻女性为读者群，而阿尔-葛马依（al-Gamayyil）则针对拥有仆从的富有女孩"),
          ("constitutive_terms", "L159", "米哈伊尔（Mikhail）建议使用东方的工艺品、古董甚至动物的角来装饰房间"),
          ("context", "L159", "他相当具体地针对每间房屋所需的家具以及其他商品提供详尽的细节；阿尔-葛马依（al-Gamayyil）则认为房主不会购买超出他们承受能力的家具，而会在好的品位上投资，不过他也没能说明这样的品位究竟是什么")],
         section=EG),

    card("C9654", "egypt-no-modern-interior-movement", "concept", "埃及缺乏现代室内设计运动", "Absence of a modern interior movement in Egypt", "L159",
         "埃及家具沿袭传统，家电依赖进口，本土审美更多由家政书刊塑造。",
         "Egypt lacked a modern interior movement and appliance production.",
         [("thesis", "L159", "与土耳其不同，埃及没有推进现代室内设计的运动，其家具风格很大程度上仍沿袭传统风格"),
          ("context", "L159", "由于没有生产收音机、电冰箱、烤箱等家用电器的工厂，埃及和土耳其一样，这些产品主要依赖进口")],
         section=EG),

    card("C9655", "cars-in-egypt", "concept", "埃及汽车进口与使用", "Cars in Egypt", "L161",
         "1904 年起埃及进口汽车，法国厂商为主，汽车使用推动公共空间现代化。",
         "Car imports from 1904 expanded modern public space.",
         [("thesis", "L161", "现代生活不仅局限在家庭生活，还存在于公共空间，随着汽车的购买和使用，这一现象更加明显"),
          ("context", "L161", "埃及自1904年起进口汽车，最初主要来自法国，制造商主要有迪昂-博通（Dion-Bouton）、标致（Peugeot）、雷诺（Renault）、庞瓦尔-勒瓦索尔（Panhard-Levassor）、克拉蒙特-巴亚德（Clement-Bayard）和德亚（Darraq）")],
         section=EG),

    card("C9656", "ford-egypt", "institution", "埃及福特公司", "Ford Egypt", "L163",
         "1932 年组建，负责销售与售后，并以亚历山大港为中心向中东和北非扩张。",
         "Ford Egypt expanded from Alexandria across the region.",
         [("official_name", "L163", "福特公司"),
          ("active_period", "L163", "于1932年在埃及组建公司，进行汽车销售并提供售后服务"),
          ("location", "L163", "以亚历山大港为中心向中东以及北非扩张自己的业务")],
         section=EG),

    card("C9657", "egypt-road-planning-1920s", "event", "埃及 1920 年代道路规划", "Egyptian road planning in the 1920s", "L163",
         "开罗与亚历山大港规划主干道，政府修筑大城市间公路以服务旅游。",
         "New roads linked cities and tourism sites.",
         [("date", "L163", "20世纪20年代，埃及和亚历山大港都开始着手规划新的主干道，政府开始在大城市之间的修筑公路"),
          ("cause", "L163", "修筑这些道路的动力之一是方便乘坐大巴前来旅游的人们去往旅游景点")],
         section=EG),

    card("C9658", "egyptian-railway-tourism", "concept", "埃及铁路与旅游", "Egyptian railways and tourism", "L165",
         "铁路扩建受旅游推动，豪华卧铺车厢引入电灯、空调和自动冷饮机。",
         "Tourism drove railway expansion and luxury carriages.",
         [("thesis", "L165", "旅游业也成为了扩建铁路线的动力之一"),
          ("context", "L173", "到20世纪末期时，继任的埃及总督们陆续完成了不同线路的修筑"),
          ("context", "L173", "埃及国家铁路局逐步将一些小型线路吸收并纳入至国家铁路网"),
          ("context", "L173", "火车机车及车辆在国外制造（图32.09）"),
          ("result", "L173", "自20世纪30年代开始，用于旅游以及富有阶层和皇室人员专用的豪华卧铺车厢安装了电子照明、空调、自动冷饮机")],
         section=EG),

    card("C9659", "egyptian-state-railways", "institution", "埃及国家铁路局", "Egyptian State Railways", "L173",
         "逐步吸收小型线路形成国家铁路网，车辆依赖法国、匈牙利和美国制造商。",
         "State railways absorbed smaller lines and bought foreign rolling stock.",
         [("official_name", "L173", "埃及国家铁路局"),
          ("collections", "L173", "轨道车辆来自法国的国际卧车公司生产（International Sleeping Car Company），还有来自匈牙利的甘茨(Ganz)公司，以及美国的卧车公司（the Pullman Company）")],
         section=EG),

    card("C9660", "misr-airlines", "institution", "埃及航空公司", "Misr Airlines / Egypt Air", "L179",
         "1932 年成立的 Misr Airwork 后更名，是 1930 年代埃及民族主义精神体现。",
         "Misr Airwork became Misr Airlines and later Egypt Air.",
         [("official_name", "L179", "成立于1932年的国家航空公司，初期命名为Misr Airwork，之后更名为Misr Airlines，最终定名为Misr Egyptian Airlines，即后来的埃及航空公司（Egypt Air）"),
          ("active_period", "L179", "最初主要是埃及国内航线以及少数的国际航线，但到20世纪30年代末期时，埃及航空公司（Misr Airlines）的国际航线可以到达许多国家，并且成为叙利亚、伊拉克、巴勒斯坦和塞浦路斯等中东及地中海国家的中转站")],
         section=EG),

    card("C9661", "egypt-air-orientalist-imagery", "concept", "埃及航空的东方主义图像", "Egypt Air's orientalist imagery", "L179",
         "航空公司以翅膀与阿拉伯字母为标志，用金字塔、棕榈树和古迹吸引欧美游客。",
         "Airline imagery packaged Egypt for European and North American tourists.",
         [("thesis", "L179", "航空公司的建立是20世纪30年代的埃及民族主义精神的一种体现"),
          ("visual_features", "L179", "航空公司的标志是由阿拉伯字母构成的封闭的椭圆形以及两侧的一对翅膀构成"),
          ("visual_features", "L179", "公司时刻表、说明图册、行李标签和海报上的图像，都出现了该公司的飞机飞跃金字塔、棕榈树以及古代遗迹的画面"),
          ("influence", "L179", "这些是为人们所熟知的东方图标，不只埃及的旅游业广告，其他的广告与海报上也有，旨在吸引来自欧洲以及北美洲的游客（图32.10）")],
         section=EG),
]
