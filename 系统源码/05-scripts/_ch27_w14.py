# -*- coding: utf-8 -*-
"""第 27 章 · 第 14 批：德国·重整军备、国民车、飞艇、收音机与家具（L452—L493）。"""
import _chapter_util as U

U.CHAPTER = "ch27"
U.CHAPTER_ZH = "意大利、德国、苏联和葡萄牙"
U.VERSION = "1.4.0"
from _chapter_util import card

ND = "德国·工业与消费品"

ITEMS = [
    card("C7841", "krupp", "institution", "克虏伯公司", "Krupp", "L454",
         "德国最大的武器公司，在一战后协约国禁令下以制造机械工具为借口暗中设计火炮并开发坦克原型，成为纳粹主要军备供应商。",
         "Krupp, the arms firm that evaded post-war disarmament.",
         [("official_name", "L454", "德国最大的武器公司克虏伯（Krupp）公司"),
          ("institution_type", "L454", "非法地绕过限制，首先借口制造机械工具，开始在德国工厂设计大炮"),
          ("collections", "L454", "他的公司成为了纳粹的主要武器制造商")],
         section=ND, sub=""),

    card("C7842", "gustav-krupp", "person", "古斯塔夫·克虏伯", "Gustav Krupp", "L454",
         "克虏伯公司掌控者，纳粹早期的资助者。",
         "Gustav Krupp, early Nazi financier.",
         [("occupation", "L454", "古斯塔夫·克虏伯（Gustav Krupp）是纳粹早期的资助者"),
          ("contribution_scope", "L454", "并且他的公司成为了纳粹的主要武器制造商")],
         section=ND, sub=""),

    card("C7843", "autobahn", "concept", "帝国高速公路系统", "Autobahn", "L456",
         "纳粹最重要的国内工程之一，被宣传为政权成就：便利城际往来与大型集会、吸引外国游客自驾、亦便于向东方运送军备；但学者指出军事并非选线的首要考量。",
         "The Autobahn, the regime's showcase infrastructure project.",
         [("thesis", "L456", "国家高速公路系统的创立促进了汽车和公路运输工具的设计的振兴"),
          ("context", "L456", "德国高速公路常被宣传为纳粹政府最重要的国内成就之一"),
          ("critique", "L460", "然而，学者们指出，道路的选择并不最优先考虑军事战略的需要")],
         section=ND, sub=""),

    card("C7844", "robert-zinner", "person", "罗伯特·兹纳", "Robert Zinner", "L460",
         "海报艺术家，以学院派绘画风格绘制帝国高速公路海报，向外国游客展示公路自森林山脉直驶向无限远方。",
         "Robert Zinner, painter of the Autobahn tourist poster.",
         [("occupation", "L460", "罗伯特·兹纳（Robert Zinner）的海报，采用了一种学院派的绘画风格"),
          ("representative_works", "L460", "向外国游客展现连绵不断的高速公路可以让汽车从广袤的森林和山脉直接驶向无限的远方")],
         section=ND, sub=""),

    card("C7845", "volkswagen", "institution", "大众汽车", "Volkswagen", "L462",
         "为生产「德国人民车」而建的国家工厂，厂址所在建成城市沃尔夫堡；战时转产军用车，工厂被炸毁后于战后重建。",
         "Volkswagen, the state-backed works built for the 'people's car'.",
         [("official_name", "L462", "建造了一家工厂生产这些汽车"),
          ("location", "L462", "这家工厂所在地也建成了一座城市，称作沃尔夫堡"),
          ("collections", "L464", "大众工厂开始从生产KdF轿车改为生产军用车")],
         section=ND, sub=""),

    card("C7846", "ferdinand-porsche", "person", "费迪南·保时捷", "Ferdinand Porsche", "L462",
         "奥地利汽车工程师（1875—1951），长期有志于小型汽车，受希特勒委托据早期设计造出三款原型，1936 年 VW3 通过严格检测。",
         "Ferdinand Porsche, engineer of the Volkswagen prototypes.",
         [("birth_death", "L462", "奥地利汽车工程师费迪南·保时捷（Ferdinand Porsche, 1875—1951）"),
          ("contribution_scope", "L462", "他会见了一直有兴趣制造小型汽车的"),
          ("representative_works", "L462", "1936年，VW3型原型车通过了严格的检测程序")],
         section=ND, sub=""),

    card("C7847", "kdf-wagen", "work", "KdF 轿车", "KdF-Wagen", "L464",
         "大众原型车定型后被希特勒改名，与莱伊「通过快乐的力量」运动挂钩；以每周 5 马克储购约 1000 马克的车，战争爆发后转产军用车。",
         "The KdF-Wagen, the 'people's car' renamed for the Strength through Joy campaign.",
         [("title_original", "L464", "希特勒突然将车的名字改为KdF轿车"),
          ("what_it_encodes", "L464", "邀请德国公众每星期投资5马克，最终购买一辆大约1000马克，等值于250美元的汽车"),
          ("creator", "L464", "将它与罗伯特·莱伊的“通过快乐的力量”运动联系起来")],
         section=ND, sub=""),

    card("C7848", "wolfsburg", "place", "沃尔夫堡", "Wolfsburg", "L462",
         "因大众工厂而建的新城，其规划是 1920 年代社会主义者德国城镇规划的纳粹版，又混合霍华德英国花园城市原型；显著差异是所有住宅改用斜屋顶。",
         "Wolfsburg, the new town built around the Volkswagen works.",
         [("modern_name", "L462", "沃尔夫堡"),
          ("administrative_context", "L462", "这座城市的规划是20世纪20年代社会主义者的德国城镇规划的纳粹版"),
          ("spatial_scope", "L462", "所有住宅采用了斜屋顶而不是早期社会主义者设计的平屋顶")],
         section=ND, sub=""),

    card("C7849", "hindenburg-airship", "work", "LZ 129 兴登堡号", "LZ 129 Hindenburg", "L471",
         "1936 年完工的巨型商用飞艇，专为北大西洋航线设计，长度几与玛丽皇后号相当；客舱由布罗豪斯·德·格鲁特设计，家具为减重以铝材甚至钢管制作。",
         "The LZ 129 Hindenburg, the giant North Atlantic airship.",
         [("title_original", "L471", "接着是更大的“LZ 129兴登堡号”"),
          ("creator", "L471", "飞艇室内由建筑师弗里茨·奥古斯特·布罗豪斯·德·格鲁特（Fritz August Breuhaus de Groot, 1883—1960）设计"),
          ("visual_features", "L471", "因为飞艇需要减轻重量，家具主要采用铝材制作，包括钢琴")],
         section=ND, sub=""),

    card("C7850", "breuhaus-de-groot", "person", "布罗豪斯·德·格鲁特", "Fritz August Breuhaus de Groot", "L471",
         "建筑师（1883—1960），以豪华别墅与客轮、火车、飞机内饰著称，设计兴登堡号客舱与家具；曾为托内特设计钢管家具。",
         "Breuhaus de Groot, interior architect of the Hindenburg.",
         [("birth_death", "L471", "建筑师弗里茨·奥古斯特·布罗豪斯·德·格鲁特（Fritz August Breuhaus de Groot, 1883—1960）"),
          ("contribution_scope", "L471", "他以设计豪华别墅和客轮、火车、飞机内饰闻名")],
         section=ND, sub=""),

    card("C7851", "volksempfaenger", "work", "国民收音机", "Volksempfänger VE301", "L485",
         "1933 年后被定为「国民收音机」的 VE301：多家公司按标准零件廉价制造，胶木外壳取简约现代造型，扬声器格布上暗织纳粹标志，确保人人可听元首演讲。",
         "The Volksempfänger VE301, the cheap radio that carried Nazi broadcasts.",
         [("title_original", "L485", "纳粹将这款VE301收音机定为“国民收音机”"),
          ("visual_features", "L485", "收音机外壳采用简约的现代主义造型，胶木材质"),
          ("what_it_encodes", "L485", "这款收音机由几家公司分别制造标准零件，便宜地卖给公众，以确保每个人能听到元首的演讲")],
         section=ND, sub=""),

    card("C7852", "walter-maria-kersting", "person", "沃尔特·玛丽亚·科斯汀", "Walter Maria Kersting", "L485",
         "德意志制造联盟活跃分子（1889—1970），1928 年起设计廉价大众收音机原型，成为国民收音机的前身。",
         "Walter Maria Kersting, designer of the cheap radio prototype.",
         [("birth_death", "L485", "沃尔特·玛丽亚·科斯汀（Walter Maria Kersting, 1889—1970）"),
          ("contribution_scope", "L485", "1928年就开始设计便宜的大众收音机的原型")],
         section=ND, sub=""),

    card("C7853", "fritz-spannagel", "person", "弗里茨·斯派耐格尔", "Fritz Spannagel", "L487",
         "传统手工艺倡导者，1937 年著《我们的国产家具》，主张唯有能造出舒适、合于居家的精良产品时机器制造方可接受。",
         "Fritz Spannagel, advocate of traditional craftsmanship.",
         [("occupation", "L487", "传统手工艺的倡导者弗里茨·斯派耐格尔（Fritz Spannagel）"),
          ("contribution_scope", "L487", "只有能够生产出舒适的、适合居家的制造精良的产品时，机器制造才是可接受的")],
         section=ND, sub=""),

    card("C7854", "our-native-furniture", "publication", "《我们的国产家具》", "Our Native Furniture", "L487",
         "斯派耐格尔 1937 年的著作，为纳粹时期家具的机器与手工之争提供理论依据。",
         "Spannagel's 1937 book on German furniture.",
         [("title_original", "L487", "在1937年出版的著作《我们的国产家具》中提出"),
          ("author", "L487", "传统手工艺的倡导者弗里茨·斯派耐格尔（Fritz Spannagel）在1937年出版的著作")],
         section=ND, sub=""),

    card("C7855", "karl-nothelfer", "person", "卡尔·诺瑟夫", "Karl Nothelfer", "L489",
         "「工作之美」办公室主设计师（生卒不详），主持设计与制作家具及工作、家庭环境中的标准产品。",
         "Karl Nothelfer, chief designer of the Office of Beauty of Labour.",
         [("occupation", "L489", "在其主设计师卡尔·诺瑟夫（Karl Nothelfer，生卒不详）的指导下"),
          ("contribution_scope", "L489", "这个办公室设计和制作了家具以及工作环境和家庭项目中的其他标准产品")],
         section=ND, sub=""),

    card("C7856", "beauty-of-labour", "institution", "工作之美办公室", "Amt Schönheit der Arbeit", "L489",
         "德国劳工总会下属机构，为工厂与家庭设计标准家具与工作环境；其家具多为简单木质，体现现代主义「消除装饰」的遗产。",
         "The Office of Beauty of Labour, producing standard furniture and workplaces.",
         [("official_name", "L489", "德国劳工总会的“工作之美”办公室"),
          ("institution_type", "L489", "为“德国劳工总会”之类的纳粹组织制造的家具，尽管通常采用木材质，但一般比较简单"),
          ("collections", "L489", "现代主义运动为德国家具设计做出的贡献在于消除了装饰的需要")],
         section=ND, sub=""),

    card("C7857", "munich-combined-workshops", "institution", "慕尼黑联合工作室", "Munich Combined Workshops", "L491",
         "生产希特勒住所与元首府家具的工坊，许多作品在戈地·图斯特指导下完成；史家指出希特勒本人偏好简单款式而非草图中繁复装饰。",
         "The Munich workshops that furnished Hitler's residences.",
         [("official_name", "L491", "希特勒的住所和元首府的家具由“慕尼黑联合工作室”生产"),
          ("collections", "L491", "希特勒喜欢简单的款式")],
         section=ND, sub=""),

    card("C7858", "gerdy-troost", "person", "戈地·图斯特", "Gerdy Troost", "L491",
         "建筑师（1904—2003），指导慕尼黑联合工作室为希特勒居所制作家具；她是设计纳粹党部大楼的鲍尔·路德维格·图斯特之妻。",
         "Gerdy Troost, architect supervising the Führer's furniture.",
         [("contribution_scope", "L491", "其中许多家具都在建筑师戈地·图斯特（Gerdy Troost, 1904—2003）的指导下完成"),
          ("associated_institutions", "L491", "她是设计了纳粹党部大楼的建筑师鲍尔·路德维格·图斯特（Paul Ludwig Troost）的妻子")],
         section=ND, sub=""),

    card("C7859", "hugo-boss", "person", "雨果·波士", "Hugo Boss", "L493",
         "服装商（1885—1948），1924 年创办公司、1931 年重建并同年入党；成为冲锋队、党卫军、希特勒青年团等组织的制服官方供应商，战时使用战犯与强征劳工。",
         "Hugo Boss, official supplier of Nazi uniforms.",
         [("birth_death", "L493", "雨果·波士（Hugo Boss, 1885—1948）"),
          ("contribution_scope", "L493", "他成为了许多纳粹组织制服的官方供应商"),
          ("representative_works", "L493", "波士使用战犯和强征的劳工工作")],
         section=ND, sub=""),
]
