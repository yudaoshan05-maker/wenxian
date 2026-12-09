# -*- coding: utf-8 -*-
"""第 28 章 · 第 2 批：大萧条与新政、设计推广的政府与博物馆路径（L43—L63）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·新政与设计推广"

ITEMS = [
    card("C7996", "great-depression", "event", "大萧条", "the Great Depression", "L45",
         "1929 年 10 月股市崩盘引发的 1930 年代经济总危机，美国约四分之一劳动力失业、家庭收入下降约四成，成为新政与设计推广政策的总背景。",
         "The Depression that followed the crash of October 1929.",
         [("date", "L45", "1929年10月的股市崩盘"),
          ("result", "L45", "这导致了20世纪30年代的大萧条")],
         section=US, sub=""),

    card("C7997", "franklin-d-roosevelt", "person", "富兰克林·D.罗斯福", "Franklin D. Roosevelt", "L45",
         "1932 年当选的美国总统，就职百日内推出稳定银行系统的条例并创设田纳西河谷管理局；其政策统称「新政」，以创造就业刺激经济，至 1937 年把失业率压到 9%。",
         "FDR, whose New Deal put the federal government behind employment and design.",
         [("occupation", "L45", "富兰克林·D.罗斯福1932年当选总统时"),
          ("contribution_scope", "L45", "罗斯福在就职的前100天，就推出了一系列条例稳定银行系统，为政府提供了新的监管权力"),
          ("representative_works", "L47", "罗斯福政府建立的各种机构中，为达成这一目的设置了“平民保育团”")],
         section=US, sub=""),

    card("C7998", "new-deal", "concept", "新政", "the New Deal", "L47",
         "罗斯福一系列政策的总称，目标之一是以创造成千上万工作机会刺激经济；其机构同时成为艺术家、作家与设计师的雇主，把联邦资金引入壁画、戏剧与海报。",
         "The New Deal, Roosevelt's programme of work creation.",
         [("thesis", "L47", "罗斯福的政策统称为“新政”。它的目标之一是通过创造成千上万的工作机会刺激经济"),
          ("context", "L45", "尽管国会也成立了“国家重建委员会”，帮助企业领导人调节价格、工资和处理其他事务")],
         section=US, sub=""),

    card("C7999", "tennessee-valley-authority", "institution", "田纳西河谷管理局", "Tennessee Valley Authority", "L45",
         "新政初期设立的联邦工程机构，在农村贫困地区建造水坝与发电厂，是罗斯福百日立法中最具规模的公共工程。",
         "The TVA, the New Deal's largest regional public works scheme.",
         [("official_name", "L45", "建立了田纳西河谷管理局"),
          ("institution_type", "L45", "在农村的贫困地区建造水坝和发电厂")],
         section=US, sub=""),

    card("C8000", "national-recovery-administration", "institution", "国家重建委员会", "National Recovery Administration", "L45",
         "新政时期由国会设立、协助企业领导人调节价格与工资的机构，1935 年因管理问题被最高法院宣布无效，项目随之中止。",
         "The NRA, struck down by the Supreme Court in 1935.",
         [("official_name", "L45", "国会也成立了“国家重建委员会”"),
          ("institution_type", "L45", "帮助企业领导人调节价格、工资和处理其他事务"),
          ("active_period", "L45", "1935年由于管理问题，最高法院宣布其无效")],
         section=US, sub=""),

    card("C8001", "civilian-conservation-corps", "institution", "平民保育团", "Civilian Conservation Corps", "L47",
         "新政的救济机构，雇佣 250 万名年轻人植树并改造大片林地，以公共劳动吸收失业青年。",
         "The CCC, which employed 2.5 million young men.",
         [("official_name", "L47", "为达成这一目的设置了“平民保育团”"),
          ("institution_type", "L47", "它雇佣了250万名年轻人，通过植树和其他方式改造大片林地")],
         section=US, sub=""),

    card("C8002", "works-progress-administration", "institution", "公共事业振兴署", "Works Progress Administration", "L47",
         "新政最大的就业机构，每年雇佣 200 多万员工，其中大量为艺术家、作家、音乐家、演员与设计师，任务包括画壁画、写戏剧、创作海报并改善学校、医院与机场。",
         "The WPA, which put artists and designers on the federal payroll.",
         [("official_name", "L47", "还有“公共事业振兴署”"),
          ("institution_type", "L47", "每年雇佣包括许多艺术家、作家、音乐家、演员和设计师在内的200多万员工"),
          ("collections", "L47", "画壁画、写戏剧、创作海报")],
         section=US, sub=""),

    card("C8003", "social-security-board", "institution", "社会保障局", "Social Security Board", "L47",
         "新政创办的联邦机构，确保退休工人的收入，是就业项目之外的另一条社会保障路线。",
         "The Social Security Board, which secured retired workers' incomes.",
         [("official_name", "L47", "联邦政府还创办了一个新的机构“社会保障局”"),
          ("institution_type", "L47", "确保退休工人的收入")],
         section=US, sub=""),

    card("C8004", "design-promotion", "concept", "设计推广", "promotion of design", "L51",
         "以政府力量把产品外观当作刺激消费与出口的手段。胡佛 1921 年出任商务部长后启动相关项目，但他始终从效率角度理解工业，未曾预见到外观会成为从电炉到汽车的普遍卖点。",
         "Government-sponsored promotion of product appearance as a sales stimulus.",
         [("thesis", "L51", "产品外观被当作美国制造的从厨房电炉到汽车的任何商品的一个重要的刺激因素"),
          ("context", "L51", "1921年当赫伯特·胡佛担任商务部部长，并且开始启动项目和政策提升美国工业和它在国内外的影响力的时候")],
         section=US, sub=""),

    card("C8005", "us-participation-paris-1925", "event", "美国参加巴黎国际装饰艺术博览会", "US participation in the Paris 1925 exhibition", "L51",
         "巴黎博览会向美国发出参展邀请后，胡佛先征询制造商意见、采信「美国没有值得展出的东西」的判断而未提议建馆，后仍派代表团赴巴黎并提交长报告。",
         "How the United States ended up without a pavilion at Paris 1925.",
         [("location", "L51", "法国巴黎“国际装饰艺术博览会”"),
          ("participants", "L51", "他向被挑选出的一些制造商征求意见"),
          ("result", "L51", "他没能提议建立一个展厅，但他后来派了一支代表团去巴黎参展")],
         section=US, sub=""),

    card("C8006", "hoover-craft-view", "concept", "胡佛的工艺观", "Hoover's view of applied art", "L53",
         "胡佛把工业美术视为妇女的工作、其目的在建立「艺术和趣味的原则」，而把塑造物品与开发机械功能视为男人的工作、装饰留给妇女细腻的感觉；这种性别化分工使他难以认识巴黎博览会的经济价值。",
         "Hoover's gendered division between designing and decorating.",
         [("thesis", "L53", "工业美术是妇女的工作，而它的首要目的是建立“艺术和趣味的原则”"),
          ("critique", "L53", "作为一名工程师，他认为塑造物品和开发它的机械功能的艰难设计是男人的工作，而装饰则应该留给妇女细腻的感觉"),
          ("context", "L53", "在一个谈到1925年“第4届妇女艺术和工业展览会”的电话中，胡佛表明了他的理念")],
         section=US, sub=""),

    card("C8007", "charles-r-richards", "person", "查尔斯·R.理查兹", "Charles R. Richards", "L55",
         "美国应用艺术的主要倡导者（1865—1936），促成胡佛组织赴巴黎代表团；巴黎展后任美国博物馆协会理事，从博览会选取 400 件产品在多地博物馆巡展。",
         "Charles R. Richards, the leading American advocate of applied art.",
         [("birth_death", "L55", "查尔斯·R.理查兹（Charles R. Richards, 1865—1936）"),
          ("contribution_scope", "L55", "也是他促使胡佛组织这个代表团"),
          ("associated_institutions", "L57", "他成为了美国博物馆协会理事")],
         section=US, sub=""),

    card("C8008", "art-in-industry-survey", "publication", "「工业中的艺术」调查", "Art in Industry survey", "L55",
         "1920 年美国应用艺术调查，覆盖家具与灯具设计、印刷、时装、纺织品、壁纸与陶瓷，并讨论欧美应用艺术教育；文献丰富却未能说服联邦政府投资工业艺术教育。",
         "The 1920 survey of applied art in American industry.",
         [("title_original", "L55", "这个被称为“工业中的艺术”的调查"),
          ("contents", "L55", "覆盖了许多制造领域，从家具和灯具设计到印刷、时装、纺织品、壁纸和陶瓷"),
          ("publication_year", "L55", "一部分原因是他被1920年美国应用艺术大量调查所打动")],
         section=US, sub=""),

    card("C8009", "american-association-of-museums", "institution", "美国博物馆协会", "American Association of Museums", "L57",
         "理查兹在巴黎博览会结束后出任理事的博物馆行业组织，借助从博览会选取的 400 件产品，在东海岸至中西部的多家博物馆办展，把欧洲现代设计介绍给此前知之甚少的公众。",
         "The AAM, which toured 400 objects from the Paris exhibition.",
         [("official_name", "L57", "美国博物馆协会"),
          ("collections", "L57", "从这次博览会选取了400件产品，在从美国东海岸到中西部的多个博物馆举办了展览")],
         section=US, sub=""),

    card("C8010", "richard-bach", "person", "理查德·巴赫", "Richard Bach", "L59",
         "大都会博物馆「产业关系部」首任主任（1887—1968），1918 年起鼓励产业以馆藏为刺激开发新产品；二三十年代以一系列年展推动应用艺术，但其设计概念长期停留在把历史风格套用到当代商品造型。",
         "Richard Bach, who ran the Met's industrial relations department.",
         [("birth_death", "L59", "理查德·巴赫（Richard Bach, 1887—1968）"),
          ("occupation", "L59", "1918年，他被委任为大都会博物馆新设的“产业关系部”的领导"),
          ("contribution_scope", "L59", "负责鼓励产业利用博物馆收藏作为刺激，鼓励设计新产品"),
          ("representative_works", "L59", "巴赫通过组织一系列年展，在促进应用艺术发展中起到了重要作用")],
         section=US, sub=""),

    card("C8011", "met-industry-relations-dept", "institution", "大都会博物馆产业关系部", "Department of Industrial Relations, Metropolitan Museum", "L59",
         "1918 年在大都会博物馆新设的部门，以鼓励产业利用馆藏开发新产品为职责，是博物馆扩大其对日常生活美学影响的一种制度设计。",
         "The Met's department for linking collections to industry.",
         [("official_name", "L59", "大都会博物馆新设的“产业关系部”"),
          ("institution_type", "L59", "这是一种拓展博物馆在提升日常生活美学质量方面的影响力的方式")],
         section=US, sub=""),

    card("C8012", "john-cotton-dana", "person", "约翰·科顿·达纳", "John Cotton Dana", "L61",
         "纽瓦克博物馆馆长，大都会博物馆之前即以突破性展览展示应用艺术的先驱；1920 年代持续举办展出便宜日用产品的应用艺术展览，试图提升公众趣味。",
         "John Cotton Dana, who showed cheap household goods to raise public taste.",
         [("contribution_scope", "L61", "若干年前曾在纽瓦克博物馆举办的突破性的展览"),
          ("representative_works", "L61", "达纳不断举办应用艺术展览，展出便宜的日用产品，试图提升公众趣味")],
         section=US, sub=""),

    card("C8013", "newark-museum", "institution", "纽瓦克博物馆", "Newark Museum", "L61",
         "达纳主持的博物馆，以应用艺术展览先行于大都会博物馆；1920 年代继续展出便宜的日用产品以提升公众趣味。",
         "The Newark Museum, Dana's institution.",
         [("official_name", "L61", "纽瓦克博物馆"),
          ("collections", "L61", "展出便宜的日用产品，试图提升公众趣味")],
         section=US, sub=""),

    card("C8014", "herman-rosse", "person", "赫尔曼·罗斯", "Herman Rosse", "L61",
         "建筑与室内设计师（1887—1965），1920 年代初任芝加哥艺术学院装饰设计系主任，与大都会的巴赫做同样的推广工作；后转入电影业任美术总监与道具、服装设计师。",
         "Herman Rosse, who did in Chicago what Bach did in New York.",
         [("birth_death", "L61", "赫尔曼·罗斯（Herman Rosse, 1887—1965）"),
          ("occupation", "L61", "20世纪20年代初在领导艺术学院的装饰设计系担任系主任"),
          ("contribution_scope", "L61", "罗斯出身建筑和室内设计师，后来进入电影业担任美术总监和道具、服装设计师")],
         section=US, sub=""),

    card("C8015", "wendy-kaplan", "person", "温迪·卡普兰", "Wendy Kaplan", "L63",
         "设计史家，指出百货商场在刺激公众趣味上的作用甚至超过博物馆：商场不致力于过去的物品，而提倡新的现代风格，最初靠展示欧洲商品，后来转向推介美国设计师的现代家具与装饰品。",
         "Wendy Kaplan, historian of the department store's taste-making role.",
         [("occupation", "L63", "历史学家温迪·卡普兰（Wendy Kaplan）"),
          ("contribution_scope", "L63", "百货商场在刺激公众趣味的作用上甚至超过了博物馆")],
         section=US, sub=""),
]
