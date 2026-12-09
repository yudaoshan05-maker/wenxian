# -*- coding: utf-8 -*-
"""第 28 章 · 第 40 批：美术总监、现代艺术的采用与广告摄影（L741—L762）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

AD = "美国·广告与平面设计"

ITEMS = [
    card("C8594", "society-of-illustrators", "institution", "插画协会", "Society of Illustrators", "L741",
         "1901 年成立的专业团体，聚集插画界领袖；除社交活动与画廊展览外，一战期间与政府合作设计宣传海报，1920 年公司化并开始接纳女性为全职会员。",
         "The Society of Illustrators, founded 1901.",
         [("official_name", "L741", "宣传插画的插画协会成立于1901年"),
          ("collections", "L741", "协会成员在第一次世界大战期间与政府紧密合作，设计宣传海报")],
         section=AD),

    card("C8595", "art-directors-club", "institution", "美术总监俱乐部", "Art Directors Club", "L741",
         "1920 年由一小群美术总监发起、获卡尔金斯大力支持的组织；举办一系列年展以解释美术总监的工作，把商业产物组织成文化活动。",
         "The Art Directors Club, which explained the job through annual exhibitions.",
         [("official_name", "L741", "一小群美术总监成为了“美术总监俱乐部”的发起人"),
          ("collections", "L741", "俱乐部策划了一系列年展，试图解释美术总监所做的工作")],
         section=AD),

    card("C8596", "art-director-as-intermediary", "concept", "美术总监作为中间人", "the art director as intermediary", "L741",
         "年展把美术总监呈现为客户与制作美术、文案的创意人员之间的中间人：若广告人要采用现代艺术形式，须由美术总监去说服客户相信它符合商业规则。",
         "The art director standing between client and artist.",
         [("thesis", "L741", "这些展览将美术总监展现为客户和制作美术和文案的创意人员之间的中间人"),
          ("context", "L741", "如果一名广告人或艺术家想要在广告活动中运用现代艺术形式，应该由美术总监去说服客户相信它符合商业规则")],
         section=AD),

    card("C8597", "ayer-and-son", "institution", "艾耶父子广告公司", "N. W. Ayer & Son", "L743",
         "美国历史最悠久的广告公司，也是第一家聘请美术总监的广告公司；费城，积极采用现代艺术形式，科恩长期主持其美术部。",
         "N. W. Ayer & Son, the oldest agency and the first with an art director.",
         [("official_name", "L743", "艾耶父子广告公司"),
          ("institution_type", "L743", "它是美国历史最悠久的广告公司，也是第一家聘请美术总监的广告公司")],
         section=AD),

    card("C8598", "charles-t-coiner", "person", "查尔斯·T.科恩", "Charles T. Coiner", "L743",
         "广告美术总监（1898—1989），1924 年以版式设计师入艾耶父子，1929 年升美术总监，1936 年任副总裁；广告生涯逾 40 年，是美国最早系统引入欧洲现代艺术的广告人。",
         "Charles T. Coiner of N. W. Ayer & Son.",
         [("birth_death", "L743", "查尔斯·T.科恩（Charles T. Coiner, 1898—1989）"),
          ("contribution_scope", "L743", "1924年科恩作为一名版式设计师加入艾耶父子广告公司，1929年升为美术总监，1936年成为副总裁")],
         section=AD, rel=[("employed_by", "ayer-and-son", "L743 载其在艾耶父子由版式设计师升至副总裁。", "艾耶父子广告公司")]),

    card("C8599", "coiner-european-artists", "concept", "科恩直接向欧洲艺术家约稿", "Coiner commissioning European artists", "L747",
         "同代美术总监多以商业插画师模仿欧洲现代风格，科恩则直接从欧洲委托艺术家作画与绘制效果图，也雇美国艺术家；名单含毕加索、杜飞、洛朗桑、达利、曼·雷、莫霍利-纳吉、奥·吉弗，以及旅居或短期访美的布罗多维奇、玛特、凯普斯、卡桑德拉、拜耶。",
         "Coiner went straight to European artists.",
         [("thesis", "L747", "科恩直接从欧洲委托艺术家画画和绘制效果图，有时也雇佣美国艺术家，这些艺术家们的风格从保守到前卫各不相同"),
          ("constitutive_terms", "L747", "其中包括巴勃罗·毕加索、劳尔·杜飞、玛丽·洛朗桑、萨尔瓦多·达利、曼·雷、拉兹洛·莫霍利-纳吉和乔治娅·奥·吉弗")],
         section=AD),

    card("C8600", "cassandre-cca-ads", "work", "卡桑德拉为 CCA 作的报纸广告", "Cassandre's newspaper ads for CCA", "L749",
         "1937 年科恩委托法国海报艺术家卡桑德拉为美国集装箱公司设计的 12 张黑白报纸广告：图像与文字紧密组合、采用模棱两可的超现实主义图像，并删去说明性文案，只用单个词句。其中一张以三个人物头像封闭在环内凝视纸箱，环外绕以单词「Concentration」（专注）。",
         "Cassandre's twelve black-and-white ads for Container Corporation.",
         [("title_original", "L749", "1937年科恩委托法国海报艺术家A.M.卡桑德拉为美国集装箱公司设计的12张黑白报纸广告就是如此"),
          ("visual_features", "L749", "一张宣传CCA在纸板箱包装方面的研究的广告，使用了三个人物的头像，封闭在一个环形造型内，凝视着一个纸板箱"),
          ("what_it_encodes", "L749", "这个环被单词“Concentration”（专注）所环绕着，代表了CCA致力于研发的品质")],
         section=AD),

    card("C8601", "walter-paepcke", "person", "沃尔特·佩普基", "Walter Paepcke", "L745",
         "美国集装箱公司的创始人与主要负责人，懂得现代艺术如何为平凡商品增色，也高度认可好设计对公司的价值；1936 年聘雅各布森任设计总监。",
         "Walter Paepcke of Container Corporation.",
         [("occupation", "L745", "这家公司的创始人和主要负责人沃尔特·佩普基（Walter Paepcke）懂得现代艺术能如何为平凡的商品增加光彩"),
          ("contribution_scope", "L745", "他也高度认可好设计对公司的价值")],
         section=AD, rel=[("employed_by", "container-corporation", "L745 载其为该公司创始人与主要负责人。", "美国集装箱公司")]),

    card("C8602", "egbert-jacobson", "person", "埃格博特·雅各布森", "Egbert Jacobson", "L745",
         "1936 年由佩普基聘为美国集装箱公司设计总监，也许这是设计师第一次在美国公司获得这样的职位；他与艾耶父子配合设计公司广告，制定公司识别项目，并设计 CCA 的工厂与车间。",
         "Egbert Jacobson, perhaps the first corporate design director in America.",
         [("occupation", "L745", "佩普基聘用埃格博特·雅各布森担任CCA的设计总监，也许这是第一次设计师在一家美国公司得到这样的职位"),
          ("contribution_scope", "L745", "雅各布森与艾耶父子广告公司密切配合设计公司广告，同时也制定了公司识别项目，还设计了CCA公司的工厂和车间")],
         section=AD, rel=[("employed_by", "container-corporation", "L745 载其任该公司设计总监。", "美国集装箱公司")]),

    card("C8603", "clarence-h-white", "person", "克拉伦斯·H.怀特", "Clarence H. White", "L754",
         "摄影家（1871—1925），「摄影-分离派」创始人之一，为提升艺术摄影质量贡献甚大；也许是第一位认真参与广告制作的著名摄影家，1914 年在纽约开办摄影学校。",
         "Clarence H. White, the first photographer to take advertising seriously.",
         [("birth_death", "L754", "克拉伦斯·H.怀特（Clarence H. White, 1871—1925）"),
          ("contribution_scope", "L754", "他也许是第一位认真参与广告制作的著名摄影家")],
         section=AD),

    card("C8604", "clarence-white-school", "institution", "克拉伦斯·怀特摄影学校", "Clarence H. White School of Photography", "L754",
         "1914 年开办于纽约的摄影学校，发展出所谓「实验教学」：课程侧重正规设计理论作为摄影的必要组成，学生针对具体问题工作，解决方案依赖构成、灯光与印刷。",
         "White's school and its experimental teaching.",
         [("official_name", "L754", "他在纽约开办了克拉伦斯·怀特摄影学校"),
          ("collections", "L754", "学校的课程侧重正规的设计理论，将它们作为摄影的必要组成部分，学生针对问题开展工作，他们的解决方案依赖构成、灯光和印刷")],
         section=AD),

    card("C8605", "paul-outerbridge", "person", "保罗·奥特布里奇", "Paul Outerbridge", "L756",
         "怀特的学生、广告摄影师（1896—1958），以 1922 年为《名利场》所作的 Ide 衣领广告著称，对广告摄影的要求很高。",
         "Paul Outerbridge, whose Ide collar ad became a landmark.",
         [("occupation", "L756", "保罗·奥特布里奇（Paul Outerbridge, 1896—1958）"),
          ("contribution_scope", "L758", "奥特布里奇和布吕尔都对广告摄影要求很高")],
         section=AD),

    card("C8606", "anton-bruehl", "person", "安东·布吕尔", "Anton Bruehl", "L756",
         "怀特的学生、广告摄影师（1900—1983），与奥特布里奇同属对广告摄影要求很高的一代。",
         "Anton Bruehl, another White student turned advertising photographer.",
         [("occupation", "L756", "安东·布吕尔（Anton Bruehl, 1900—1983）")],
         section=AD),

    card("C8607", "margaret-bourke-white", "person", "玛格丽特·伯克-怀特", "Margaret Bourke-White", "L756",
         "怀特的学生（1904—1971），后成为摄影记者与工业摄影的代表人物。",
         "Margaret Bourke-White, White's student.",
         [("occupation", "L756", "玛格丽特·伯克-怀特（Margaret Bourke-White, 1904—1971）")],
         section=AD),

    card("C8608", "dorothea-lange", "person", "多萝西·兰格", "Dorothea Lange", "L756",
         "怀特的学生（1895—1965），后以纪实摄影闻名。",
         "Dorothea Lange, another of White's students.",
         [("occupation", "L756", "多萝西·兰格（Dorothea Lange, 1895—1965）")],
         section=AD),

    card("C8609", "ralph-steiner", "person", "拉尔夫·斯坦纳", "Ralph Steiner", "L756",
         "怀特的学生（1899—1986），兼作广告摄影与电影。",
         "Ralph Steiner, White's student in photography and film.",
         [("occupation", "L756", "拉尔夫·斯坦纳（Ralph Steiner, 1899—1986）")],
         section=AD),

    card("C8610", "ide-collar-ad", "work", "Ide 衣领广告", "the Ide collar advertisement", "L760",
         "奥特布里奇 1922 年为《名利场》所作的衣领广告（图 28.25），示范了广告摄影如何把一件或一组商品拍得异常精彩，是照片进入广告的先例之一。",
         "Outerbridge's Ide collar advertisement of 1922.",
         [("title_original", "L760", "就像1922年奥特布里奇为《名利场》设计的Ide衣领广告，广告摄影能使一件或一组商品异常精彩")],
         section=AD, rel=[("created_by", "paul-outerbridge", "L760 载该广告为奥特布里奇所作。", "保罗·奥特布里奇")]),

    card("C8611", "photography-overtakes-illustration", "concept", "摄影取代广告插画", "photography displacing illustration", "L762",
         "20 年代摄影尚难压过插画，到 30 年代初形势逆转：1927 年 7 月只有 5% 的杂志广告用照片，1935 年已跃至 90%，广告插图随之消亡。",
         "Photography's rapid takeover of magazine advertising.",
         [("thesis", "L762", "到了20世纪30年初，摄影开始超越插画"),
          ("constitutive_terms", "L762", "1927年7月只有5%的杂志广告使用照片，而到了1935年这个数字飞跃到了90%，因而导致了广告插图的消亡")],
         section=AD),
]
