# -*- coding: utf-8 -*-
"""ch32 第 15 批：英国托管与阿拉伯手工艺（L336—L381）。"""
import _chapter_util as U
U.CHAPTER = "ch32"
U.CHAPTER_ZH = "近东及中东地区"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "近东中东·英国托管耶路撒冷"

ITEMS = [
    card("C9732", "british-mandate-administration", "event", "英国托管行政建立", "British Mandate administration", "L336",
         "1917 年军事管理转民事管理，英语、阿拉伯语和希伯来语成为官方语言。",
         "Britain established civil administration in Palestine.",
         [("date", "L336", "1917年，英国在巴勒斯坦建立了一个军事管理机构"),
          ("cause", "L336", "没有征求大多数阿拉伯居民的意见，列强在圣莫雷会议上授予英国对巴勒斯坦的托管权，紧接着，英国在此建立了一个民事管理机构"),
          ("result", "L336", "他们建立邮政系统、修筑道路和建设电信基础设施，并设立学校"),
          ("result", "L336", "英语、阿拉伯语和希伯来语成为这里的三种官方语言")],
         section=PS),

    card("C9733", "balfour-declaration", "event", "贝尔福宣言", "Balfour Declaration", "L338",
         "支持犹太人在巴勒斯坦建国，但声明不损害现存阿拉伯社会利益，冲突持续。",
         "The declaration backed a Jewish homeland without protecting Arab interests.",
         [("date", "L338", "1917年出台了一个政治文件——《贝尔福宣言》"),
          ("cause", "L338", "该宣言指定英国支持犹太人在不损害现存阿拉伯社会利益的前提下，建立自己的国家"),
          ("result", "L338", "但是这项任务几乎无法完成，同时导致了冲突的持续上演"),
          ("context", "L338", "随着犹太移民在1920年至1930年间的极速增加，尤其是希特勒在德国执政后，该地区的紧张局势开始升级")],
         section=PS),

    card("C9734", "mandate-stamps-1927", "work", "1927 年托管邮票", "Mandate stamps of 1927", "L340",
         "四枚邮票使用三种语言，描绘拉结墓、圆顶清真寺和城堡，传达共居共享图像。",
         "Stamps projected a shared civic image system.",
         [("creator", "L340", "英国试图通过多种渠道保持公平公正的形象，如20世纪20年代委托发行的邮票"),
          ("context", "L340", "邮票方案通过设计竞赛确定，大多数参与者是英国艺术家"),
          ("visual_features", "L340", "一组四幅邮票在1927年发行，使用了英语、阿拉伯语和希伯来语三种语言，描绘着诸如拉结墓、圆顶清真寺和城堡（the Citadel）（图32.21）等地点"),
          ("what_it_encodes", "L340", "这些都意在传达一种可能性，即不同族群共居在巴勒斯坦，以及共享公共图像系统")],
         section=PS),

    card("C9735", "ashbee-jerusalem-adviser", "person", "查尔斯·罗伯特·阿什比", "Charles Robert Ashbee", "L346",
         "1863—1942 年，英国工艺美术运动领袖，1918 年受邀任耶路撒冷民事顾问。",
         "Ashbee brought Arts and Crafts ideals to Jerusalem.",
         [("contribution_scope", "L346", "1918年，罗纳德·斯托尔斯（Ronald Storrs）时任英国在巴勒斯坦的军事长官，他邀请英国工艺美术运动的领袖查尔斯·罗伯特·阿什比（Chares Robert Ashbee, 1863—1942）到耶路撒冷担任他的民事顾问")],
         section=PS),

    card("C9736", "storrs-orientalist-conservatism", "person", "罗纳德·斯托尔斯", "Ronald Storrs", "L351",
         "英国东方主义官员，限制现代建筑材料、电车、汽车和户外广告。",
         "Storrs imposed a conservative visual order on Jerusalem.",
         [("contribution_scope", "L351", "Storrs 被 T. E. 劳伦斯（T. E. Laurence）认为是英国主要的东方主义者，对中东心怀浪漫主义憧憬"),
          ("nationality", "L351", "他为中东丰富的历史而着迷，希望进行保留，从没设想过让中东变成富有活力的现代市区"),
          ("contribution_scope", "L353", "罗纳德·斯托尔斯（Ronald Storrs）禁止在耶路撒冷使用现代建筑材料，要求使用耶路撒冷石头；禁止在耶路撒冷和伯利恒之间建设电车轨道；禁止向约旦省引进汽车；耶路撒冷的户外广告仅限于某些地区的布告栏")],
         section=PS),

    card("C9737", "pro-jerusalem-society", "institution", "耶路撒冷支持社团", "Pro-Jerusalem Society", "L353",
         "斯托尔斯建立，阿什比任秘书长，负责耶路撒冷扩建与保存计划。",
         "The society promoted a conservationist city plan.",
         [("institution_type", "L353", "为了实行自己对耶路撒冷设定的计划，他建立了耶路撒冷支持社团，并任命阿什比为秘书长"),
          ("collections", "L353", "阿什比的一揽子计划中包括耶路撒冷市的扩建和保存计划，其目的是将耶路撒冷的建设与传统保持一致，从而维护这座城市在视觉上呈现出来的永恒与静谧")],
         section=PS),

    card("C9738", "dome-of-the-rock-potteries", "institution", "圆顶清真寺陶瓷", "Dome of the Rock Potteries", "L357",
         "阿什比创建以修复圆顶清真寺瓷砖，后由亚美尼亚工匠建立两家巴勒斯坦陶器厂。",
         "The potteries grew from a Dome of the Rock restoration scheme.",
         [("active_period", "L357", "阿什比（Ashbee）复兴传统手工艺最雄心勃勃的行为，是创建圆顶清真寺陶瓷（Dome of the Rock Potteries）来为圣殿山的圆顶清真寺修补瓷砖"),
          ("context", "L357", "由于技术和资金问题，这项工程并没有如期进行，最后，这些亚美尼亚人建立了两个自己的手工作坊，并均称为巴勒斯坦陶器厂")],
         section=PS),

    card("C9739", "david-ohannessian", "person", "戴维·欧迪安", "David Ohannessian", "L357",
         "1884—1963 年，亚美尼亚工匠，参与圆顶清真寺瓷砖修复并在耶路撒冷制作瓷砖路标。",
         "Ohannessian adapted Ottoman ceramic traditions in Jerusalem.",
         [("contribution_scope", "L357", "戴维·欧迪安（David Ohannessian, 1884—1963）、陶瓷家尼沙恩·贝利昂（Neshan Balian, 1882—1964）和他的妻子塔库希（Takuhi, 1885—1961）以及画家马格蒂斯·卡拉卡施安（Megerdish Karakashian, 1895—1963）开始尝试修复圆顶清真寺的瓷砖"),
          ("representative_works", "L361", "艺术史学家努瑞斯·迦南-凯达尔（Nurith Kenaan-Kedar）曾指出，欧迪安（Ohannessian）在耶路撒冷的产品结合了他个人对土耳其的穆斯林工艺传统的认知、英国官员阿什比（Ashbee）和斯托尔斯（Storrs）等引进的艺术观念，以及耶路撒冷的独特本质所造就的思想")],
         section=PS),

    card("C9740", "government-house-interiors", "work", "政府大厦室内装修", "Government House interiors", "L369",
         "1920 年阿什比指导装修，融合伊斯兰、拜占庭与西方风格，由本地工匠制作。",
         "Government House staged interfaith craft collaboration.",
         [("creator", "L369", "1920年，他指导了对政府大厦（Government House）的重新装修，这是托管期高级专员（High Commissioner）的府邸"),
          ("visual_features", "L369", "在将不同工艺手段统一在工艺美术运动的理念的基础上，阿什比对四间房屋进行了内部设计，在西方风格中融入了伊斯兰文化与拜占庭元素"),
          ("visual_features", "L369", "阿什比设计了家具的样式，但由当地工匠完成制作"),
          ("context", "L369", "当地织工用羊毛编织壁挂"),
          ("what_it_encodes", "L369", "阿什比（Ashbee）通过这些委任工程展示了来自耶路撒冷三大教派的工匠之间相互合作的可能性")],
         section=PS),

    card("C9741", "wembley-palestine-pavilion", "building", "温布利巴勒斯坦展馆", "Palestine Pavilion at Wembley", "L373",
         "1924 年大英帝国展览会展馆，展现永恒世外桃源与分置的犹太、阿拉伯工艺。",
         "The pavilion displayed Palestine as an eternal idyll.",
         [("building_type", "L373", "1924年，在温布利（Wembley）举办的大英帝国展览会（the British Empire Exhibition）中，英国委托设计的巴勒斯坦展馆呈现出一种永恒的世外桃源的形象"),
          ("commissioner", "L373", "展馆由英国建筑家奥斯丁·哈里森（Austen St. Barbe Harrison, 1891—1976）设计"),
          ("plan", "L373", "巴勒斯坦馆的展览空间被分为两个部分：一部分陈列着犹太人的农业产品和比撒列（Bezalel）的手工艺品；另一部分陈列着阿拉伯手工艺品，包括希伯伦的各种各样的玻璃制品")],
         section=PS),

    card("C9742", "jamal-badran", "person", "贾马尔·巴德朗", "Jamal Badran", "L377",
         "1909—1999 年，阿拉伯手工业者领袖，研究皮革与表面装饰，修复清真寺并在伦敦学习。",
         "Badran combined Islamic tradition with new craft techniques.",
         [("birth_death", "L377", "贾马尔·巴德朗（Jamal Badran, 1909—1999）"),
          ("education", "L377", "年轻时来到开罗，并在工艺美术学校学习技术，开罗是中东地区工艺美术的培训中心"),
          ("contribution_scope", "L377", "1920年至1927年间，他仍待在埃及，主要从事皮革制品和不同媒介的表面装饰工艺"),
          ("associated_institutions", "L377", "回到耶路撒冷以后，他开始了对阿克萨清真寺和圆顶清真寺的修复工作"),
          ("education", "L379", "1934年，托管政府向巴德朗提供奖学金，资助其在伦敦的工艺美术中心学校学习，他主修了多种工艺美术科目，包括皮革制作、装订术、纺织绘画、制陶术和雕刻技术")],
         section=PS),

    card("C9743", "islamic-orphanage-craft-training", "institution", "伊斯兰孤儿院技术学校", "Islamic Orphanage technical school", "L381",
         "穆斯林最高委员会主办，向孤儿教授装订、编织、家具、金属、制陶和伊斯兰书法。",
         "The orphanage school formalized craft apprenticeship.",
         [("official_name", "L381", "伊斯兰孤儿院"),
          ("institution_type", "L381", "这所孤儿院经营了一家技术学校，向穆斯林孤儿们教授传统的手工技艺"),
          ("collections", "L381", "其主旨在于提供正式的方法来指导之前父子相传的技术，这些技术包括装订术、编织、家具制造、剪裁、制鞋、金属加工、制陶、雕刻、装饰以及伊斯兰书法"),
          ("context", "L381", "尤里·库珀福斯彻米德（Uri Kupferschmidt）在书中写到，到1940年，孤儿院各专业的200多名毕业生在各自领域取得成功，一部分甚至移居海外")],
         section=PS),
]
