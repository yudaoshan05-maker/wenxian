# -*- coding: utf-8 -*-
"""第 28 章 · 第 29 批：美国航空工业与飞艇客舱（L568—L578）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·航空"

ITEMS = [
    card("C8403", "fokker", "institution", "福克公司", "Fokker", "L568",
         "欧洲主导飞机制造的厂商之一（挪威／荷兰背景），1923 年由安东尼·福克在美国设分公司，其加装两台发动机的三引擎机震动了美国业界。",
         "Fokker, whose American branch pushed Ford into aviation.",
         [("official_name", "L568", "挪威的福克（Fokker）"),
          ("active_period", "L568", "1923年，安东尼·福克创办美国分公司")],
         section=US, sub=""),

    card("C8404", "junkers", "institution", "容克斯", "Junkers", "L568",
         "德国飞机制造商，两战之间与福克同为欧洲主导力量，其全金属机构造影响美国同行。",
         "Junkers, the German pioneer of all-metal aircraft.",
         [("official_name", "L568", "德国的容克斯（Junkers）")],
         section=US, sub=""),

    card("C8405", "anthony-fokker", "person", "安东尼·福克", "Anthony Fokker", "L568",
         "飞机制造商，1923 年在美国创办福克分公司，其加装发动机的三引擎机促使福特与斯托特转向金属机身飞机。",
         "Anthony Fokker, who opened an American branch in 1923.",
         [("occupation", "L568", "安东尼·福克创办美国分公司")],
         section=US, sub=""),

    card("C8406", "sky-pullman", "work", "「空中普尔曼」", "Sky Pullman", "L568",
         "斯托特设计的美国第一架全金属机身载人飞机，采用「硬铝」铝合金，是福特与斯托特回应福克竞争的作品。",
         "The Sky Pullman, America's first all-metal airliner.",
         [("title_original", "L568", "设计了第一架全金属机身的载人飞机“空中普尔曼”"),
          ("medium", "L568", "所使用的是一种叫作“硬铝”的铝合金材料")],
         section=US, sub=""),

    card("C8407", "tin-goose", "work", "「锡鹅」", "Tin Goose", "L568",
         "福特汽车公司 1927 年推出的金属机身三引擎飞机，可载 12 名乘客，是美国第一架载人而非运邮的飞机；福特 1933 年退出飞机制造。",
         "The Tin Goose, Ford's all-metal trimotor.",
         [("title_original", "L568", "这架飞机绰号“锡鹅”"),
          ("what_it_encodes", "L568", "能承载12名乘客，是第一架载人而不是运送邮件的美国飞机")],
         section=US, sub=""),

    card("C8408", "glenn-curtiss", "person", "格伦·柯蒂斯", "Glenn Curtiss", "L570",
         "美国航空先驱与飞机设计师（1878—1930），柯蒂斯飞机和汽车公司主事者，擅长水上飞机——以此规避全球跑道匮乏的问题。",
         "Glenn Curtiss, who bet on flying boats.",
         [("birth_death", "L570", "格伦·柯蒂斯（Glenn Curtiss, 1878—1930）"),
          ("contribution_scope", "L570", "擅长制造水上飞机，这是柯蒂斯采用的一种策略，用来规避全世界都缺乏跑道的问题")],
         section=US, sub=""),

    card("C8409", "pan-am", "institution", "泛美航空", "Pan American Airways", "L570",
         "1927 年成立的美国航空公司，为美国第一家国际航空运营者；在特里普主导下并购中南美多家公司、开辟跨大西洋与太平洋航线，并委托设计师打造机舱与海报形象。",
         "Pan Am, America's first international airline.",
         [("official_name", "L570", "成立于1927年的泛美航空"),
          ("institution_type", "L570", "它成为了美国第一家国际飞机运营公司")],
         section=US, sub=""),

    card("C8410", "juan-trippe", "person", "胡安·特里普", "Juan Trippe", "L570",
         "泛美航空总裁，以并购中南美经营不善的航空公司建立垄断，并开发跨大西洋与太平洋航线。",
         "Juan Trippe, who made Pan Am a monopoly.",
         [("occupation", "L570", "泛美航空野心勃勃的总裁胡安·特里普（Juan Trippe）"),
          ("contribution_scope", "L570", "在美国中部和南部购买了大量景况不佳的航空公司，使泛美航空成为了这个领域当之无愧的垄断者")],
         section=US, sub=""),

    card("C8411", "igor-sikorsky", "person", "埃格·西科斯基", "Igor Sikorsky", "L572",
         "俄国飞机设计师（1889—1972），1919 年移民美国；其制造公司擅长水上飞机与飞艇，S-36、S-38 与 S-42 均售予泛美。",
         "Igor Sikorsky, builder of Pan Am's flying boats.",
         [("birth_death", "L572", "俄国飞机设计师埃格·西科斯基（Igor Sikorsky, 1889—1972）"),
          ("contribution_scope", "L572", "西科斯基制造公司擅长制造水上飞机或飞艇")],
         section=US, sub=""),

    card("C8412", "s-36", "work", "S-36 水陆两用机", "Sikorsky S-36", "L572",
         "第一架实际生产的水陆两用飞行器，8 座，1928 年售予泛美航空。",
         "The S-36, the first production amphibian.",
         [("title_original", "L572", "1928年将第一架实际生产的水陆两用飞行器——8座的S-36卖给了泛美航空")],
         section=US, sub=""),

    card("C8413", "s-42", "work", "S-42 飞艇", "Sikorsky S-42", "L572",
         "泛美 1934 年购入的大型高效飞艇，用于开发跨大西洋与太平洋航线。",
         "The S-42, used to open the Atlantic and Pacific routes.",
         [("title_original", "L572", "尽管泛美航空1934年购买了另一款大型高效的飞艇S-42")],
         section=US, sub=""),

    card("C8414", "china-clipper", "work", "「中国快艇」", "China Clipper", "L572",
         "格伦·L.马丁公司制造的 M-130 飞艇，意义比 S-42 更深远；1935 年首航穿越太平洋，自阿拉米达经火奴鲁鲁与多个太平洋岛屿抵达马尼拉，并引发公众狂热与好莱坞电影。",
         "The China Clipper, which flew the Pacific in 1935.",
         [("title_original", "L572", "意义更深远的更大型的飞艇是由格伦·L.马丁公司（Glenn L. Martin）制造的M-130，它也被称为“中国快艇”"),
          ("what_it_encodes", "L572", "1935年它的首航是穿越太平洋，从阿拉米达出发，经加利福尼亚，在火奴鲁鲁和多个太平洋岛屿停留后抵达马尼拉")],
         section=US, sub=""),

    card("C8415", "frances-geddes", "person", "弗朗西斯·怀特·盖迪斯", "Frances Waite Geddes", "L574",
         "贝尔·盖迪斯之妻（生卒不详），实际承担「中国快艇」内饰设计：把机舱分为带沙发座椅的隔间、夜间转为卧铺，另设可作更衣室的休息室。",
         "Frances Geddes, who designed the China Clipper's interior.",
         [("occupation", "L574", "而他将设计交给了他的妻子弗朗西斯·怀特·盖迪斯（Frances Waite Geddes，生卒不详）"),
          ("contribution_scope", "L574", "这使她能将机舱分成带沙发和座椅的隔间，沙发和座椅晚上可以变成床")],
         section=US, sub=""),

    card("C8416", "clipper-cabin", "concept", "飞艇客舱的旅馆化", "the airliner cabin as hotel", "L574",
         "太平洋航线对舒适的要求使泛美允许盖迪斯削减三分之一客容量，以换取厨房（含炉灶与冰箱）、男女分设洗手间、冷热水、锥形灯与可拆洗的拉链布套，把机舱做成空中旅馆。",
         "Comfort over capacity on the Pacific run.",
         [("thesis", "L574", "由于太平洋飞行的舒适非常重要，也许是当时航空产业中最昂贵的一笔开支"),
          ("context", "L574", "飞机包括一间带有炉灶和冰箱的厨房，为男士和女士设置了分开的洗手间，提供冷热水和锥形灯")],
         section=US, sub=""),

    card("C8417", "paul-george-lawler", "person", "保罗·乔治·劳勒", "Paul George Lawler", "L574",
         "美国插画家（生卒不详），为泛美跨洋航线海报绘制插图，把安第斯山、里约、夏威夷与帕果-帕果描绘为充满异国情调的目的地。",
         "Paul George Lawler, illustrator of Pan Am's exotic destinations.",
         [("occupation", "L574", "海报使用了艺术家保罗·乔治·劳勒（Paul George Lawler，生卒不详）绘制的生动的插图")],
         section=US, sub=""),

    card("C8418", "boeing-314", "work", "波音 314「洋基快艇」", "Boeing 314", "L576",
         "波音 1938 年推出的当时最大民用飞机，又称「洋基快艇」；日航载 90 人、夜航载 40 人，短期内飞遍世界各地。",
         "The Boeing 314, the largest airliner of its day.",
         [("title_original", "L576", "1938年，波音航空公司推出了波音314，这是当时最大的民用飞机"),
          ("what_it_encodes", "L576", "白天飞行能容纳90名乘客，夜航容纳40名乘客")],
         section=US, sub=""),

    card("C8419", "boeing-307", "work", "波音 307", "Boeing 307", "L578",
         "波音与 314 同年完成的客机，为世界上第一架有增压舱的飞机、第一架高空商业运输工具与第一架飞国内航线的四引擎飞机；如流线型火车般各有「彩虹」「彗星」「阿皮奇」等名字。",
         "The 307 Stratoliner, the first pressurised airliner.",
         [("title_original", "L578", "波音公司完成了307客机"),
          ("what_it_encodes", "L578", "这是世界上第一架有增压舱的飞机，也是第一架高空商业运输工具和第一架飞国内航线的四引擎飞机")],
         section=US, sub=""),

    card("C8420", "boeing", "institution", "波音公司", "Boeing", "L576",
         "美国飞机制造商，1930 年代末应泛美之需建造更大的跨洋飞艇，先后推出 314 与 307，后者首开增压舱商用先例。",
         "Boeing, builder of the ocean-crossing clippers.",
         [("official_name", "L576", "泛美航空与波音公司联系"),
          ("collections", "L576", "要建造更大的飞艇用于在跨洋航线上载客")],
         section=US, sub=""),
]
