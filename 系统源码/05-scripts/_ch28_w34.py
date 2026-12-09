# -*- coding: utf-8 -*-
"""第 28 章 · 第 34 批：新包豪斯与芝加哥设计学校（L633—L643）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

EDU = "美国·设计教育"

ITEMS = [
    card("C8488", "chicago-school-of-design", "institution", "芝加哥设计学校", "School of Design in Chicago", "L633",
         "1937 年由「艺术与工业联合会」请莫霍利-纳吉到芝加哥创办的设计学校，初名「新包豪斯」；莫霍利任校长十年，学校以基础课为核心，1949 年并入伊利诺伊理工大学。",
         "The School of Design in Chicago, first called the New Bauhaus.",
         [("official_name", "L633", "芝加哥设计学校"),
          ("institution_type", "L633", "这家学校的负责人是前包豪斯教师拉兹洛·莫霍利-纳吉"),
          ("active_period", "L633", "1937年他受民间组织“艺术与工业联合会”的邀请来到芝加哥，负责一所最初叫作“新包豪斯”的设计学校")],
         section=EDU, rel=[("led_by", "laszlo-moholy-nagy", "L633 载该校由莫霍利-纳吉负责。", "拉兹洛·莫霍利-纳吉")]),

    card("C8489", "association-of-arts-and-industries", "institution", "艺术与工业联合会", "Association of Arts and Industries", "L633",
         "芝加哥的民间组织，1937 年邀请莫霍利-纳吉赴芝加哥办学，是「新包豪斯」得以建立的直接促成者。",
         "The civic body that brought Moholy-Nagy to Chicago.",
         [("official_name", "L633", "民间组织“艺术与工业联合会”")],
         section=EDU),

    card("C8490", "marli-ehrmann", "person", "玛丽·埃尔曼", "Marli Ehrmann", "L633",
         "在包豪斯学过纺织品设计的设计师（1904—1982），时任芝加哥设计学校纺织品设计专业负责人；1941 年「有机家居设计展」纺织品竞赛一等奖得主。",
         "Marli Ehrmann, head of textiles at the Chicago school.",
         [("birth_death", "L633", "玛丽·埃尔曼（Marli Ehrmann, 1904—1982）"),
          ("education", "L633", "她曾在包豪斯学习纺织品设计"),
          ("contribution_scope", "L633", "那时她在芝加哥设计学校负责纺织品设计专业")],
         section=EDU, rel=[("employed_by", "chicago-school-of-design", "L633 载其在该校负责纺织品专业。", "芝加哥设计学校")]),

    card("C8491", "hin-bredendieck", "person", "黑·布雷登迪克", "Hin Bredendieck", "L635",
         "前包豪斯学生，芝加哥设计学校的欧洲籍教师之一。",
         "Hin Bredendieck, a former Bauhaus student teaching in Chicago.",
         [("education", "L635", "玛丽·埃尔曼和黑·布雷登迪克（Hin Bredendieck）是前包豪斯学生")],
         section=EDU),

    card("C8492", "gyorgy-kepes", "person", "杰奥杰·凯普斯", "Gyorgy Kepes", "L635",
         "曾与莫霍利在柏林、伦敦共事的教师，主持芝加哥设计学校的特殊照明车间，把摄影、电影、字体与版式整合为一门以抽象元素为基础的教学，1944 年出版《视觉语言》。",
         "Gyorgy Kepes, who ran the light workshop in Chicago.",
         [("education", "L635", "杰奥杰·凯普斯（Gyorgy Kepes）曾和莫霍利一起在柏林和伦敦工作过"),
          ("contribution_scope", "L641", "杰奥杰·凯普斯领导的特殊照明车间，这个车间整合了摄影、电影、字体和版式设计"),
          ("representative_works", "L641", "凯普斯课程的基础是熟练运用各种抽象元素，如灯光、空间、线条、色彩以及蒙太奇等技术")],
         section=EDU, rel=[("employed_by", "chicago-school-of-design", "L635 载其在该校任教并主持车间。", "芝加哥设计学校")]),

    card("C8493", "alexander-archipenko", "person", "亚历山大·阿契本科", "Alexander Archipenko", "L635",
         "俄罗斯雕塑家（1887—1964），曾在巴黎参与立体派运动，后为芝加哥设计学校教师。",
         "Alexander Archipenko, the Cubist sculptor who taught in Chicago.",
         [("birth_death", "L635", "亚历山大·阿契本科（Alexander Archipenko, 1887—1964）"),
          ("nationality", "L635", "是一位俄罗斯雕塑家"),
          ("contribution_scope", "L635", "曾经在巴黎参与立体派运动")],
         section=EDU),

    card("C8494", "marianne-willisch", "person", "玛丽安·维利施", "Marianne Willisch", "L635",
         "艺术家（?—1984），曾在维也纳管理奥地利德意志制造联盟的商店；1930 年到芝加哥，参与组建「芝加哥工作坊」，合作制作家具与工艺品并在自家商店销售。",
         "Marianne Willisch, who ran the Werkbund shop in Vienna.",
         [("birth_death", "L635", "玛丽安·维利施（Marianne Willisch, ?—1984）"),
          ("occupation", "L635", "是一位艺术家"),
          ("contribution_scope", "L635", "曾在维也纳管理奥地利的德意志制造联盟的商店")],
         section=EDU, rel=[("founded_by", "chicago-workshop", "L635 载其参与组建该工作坊。", "芝加哥工作坊")]),

    card("C8495", "chicago-workshop", "institution", "芝加哥工作坊", "Chicago Workshop", "L635",
         "1930 年前后由到芝加哥的艺术家与建筑师团体组成，合作制作家具与工艺品并在自设商店销售；凯克是活跃分子，其名称在原文中亦作「芝加哥工坊」。",
         "The Chicago Workshop, a cooperative of artists and architects.",
         [("official_name", "L635", "芝加哥工作坊"),
          ("active_period", "L635", "1930年，她来到芝加哥，加入了一个艺术家和建筑师的团体"),
          ("collections", "L635", "合作制作家具和工艺品，并在自己的商店销售它们")],
         section=EDU),

    card("C8496", "george-fred-keck", "person", "乔治·弗瑞德·凯克", "George Fred Keck", "L635",
         "芝加哥设计学校的美国教师、「芝加哥工坊」活跃分子，主持建筑系约五年；1933 年为「世纪进程展」设计「明日住宅」与「水晶住宅」等实验性住宅。",
         "George Fred Keck, who headed architecture at the Chicago school.",
         [("occupation", "L635", "学校的一名美国教师"),
          ("contribution_scope", "L635", "凯克领导了建筑系大约5年时间"),
          ("associated_institutions", "L635", "也是“芝加哥工坊”的活跃分子")],
         section=EDU, rel=[("employed_by", "chicago-school-of-design", "L635 载其为该校美国教师并主持建筑系。", "芝加哥设计学校")]),

    card("C8497", "house-of-tomorrow", "work", "明日住宅", "House of Tomorrow", "L635",
         "凯克 1933 年为芝加哥「世纪进程展」设计的实验性住宅之一，与「水晶住宅」并列为其创新住宅方案。",
         "Keck's House of Tomorrow for the Century of Progress.",
         [("title_original", "L635", "“明日住宅”"),
          ("creator", "L635", "他为“世纪进程展”设计了几所创新的住宅")],
         section=EDU, rel=[("created_by", "george-fred-keck", "L635 载该住宅为凯克所设计。", "乔治·弗瑞德·凯克")]),

    card("C8498", "crystal-house", "work", "水晶住宅", "Crystal House", "L635",
         "凯克 1933 年为「世纪进程展」设计的另一所实验性住宅，与其「明日住宅」同属把新技术引入居住的实验。",
         "Keck's Crystal House of 1933.",
         [("title_original", "L635", "“水晶住宅”"),
          ("year", "L635", "1933年他为“世纪进程展”设计了几所创新的住宅")],
         section=EDU, rel=[("created_by", "george-fred-keck", "L635 载该住宅为凯克所设计。", "乔治·弗瑞德·凯克")]),

    card("C8499", "new-bauhaus-foundation-course", "concept", "芝加哥设计学校的基础课", "the foundation course in Chicago", "L639",
         "课程核心是一门源自包豪斯的基础课（1923 年莫霍利曾代伊顿在包豪斯教此课）：目的是打开学生思维、用各种材料去试验；30 年代美国别无他校有同类课程。",
         "The Bauhaus-derived foundation course at the Chicago school.",
         [("thesis", "L639", "芝加哥设计学校课程的核心是基础课"),
          ("context", "L639", "这些基础课某种程度上源自包豪斯的基础课"),
          ("evolution", "L639", "它的目的是打开学生的思维，尝试以各种材料创作")],
         section=EDU),

    card("C8500", "visual-language", "publication", "《视觉语言》", "Language of Vision", "L641",
         "凯普斯 1944 年经芝加哥移民出版商西奥博尔德印行的著作，系统表述其以灯光、空间、线条、色彩与蒙太奇等抽象元素为基础的教学法，影响很大。",
         "Kepes's Language of Vision, 1944.",
         [("title_original", "L641", "《视觉语言》"),
          ("publication_year", "L641", "这是1944年他在芝加哥移民出版商保罗·西奥博尔德（Paul Theobaldi）那里出版的一本非常有影响力的著作")],
         section=EDU, rel=[("authored_by", "gyorgy-kepes", "L641 载该书出自凯普斯的教学法。", "杰奥杰·凯普斯")]),

    card("C8501", "moholy-idealism", "concept", "莫霍利的理想主义设计教育", "Moholy's idealist pedagogy", "L637",
         "与克兰布鲁克强调传统手工艺不同，莫霍利不在课程中突出技艺，而以先锋艺术家的立场鼓励实验、打破艺术与设计的分界；他相信工业应受更创新的视野引导，因此学校不为产业中的传统设计工作培养学生。",
         "Moholy's idealist approach, against craft-based training.",
         [("thesis", "L637", "莫霍利是一位理想主义者，他相信工业应该受到更创新的视野的引导"),
          ("context", "L637", "作为一名前先锋艺术家，他对实验性的作品更感兴趣，试图突破不同艺术和设计实践之间的藩篱"),
          ("critique", "L637", "但学校并没有为产业中的传统设计工作培养学生")],
         section=EDU),

    card("C8502", "container-corporation", "institution", "美国集装箱公司", "Container Corporation of America", "L637",
         "芝加哥设计学校的主要企业资助者，是莫霍利办学经费的来源之一。",
         "Container Corporation of America, a main backer of the school.",
         [("official_name", "L637", "美国集装箱公司")],
         section=EDU),

    card("C8503", "chicago-school-name-changes", "concept", "芝加哥设计学校的校名三变", "three names of the Chicago school", "L633",
         "莫霍利任校长的十年间校名三易：1937 年开办时名「新包豪斯」，1942 年改为一所设计学校，1944 年后称设计学院；名称变化对应其从包豪斯分支到独立设计院校的定位转移。",
         "The school's three successive names.",
         [("thesis", "L633", "1937年开办时叫“新包豪斯”，1942年改建为一所设计学校，1944年后改为设计学院"),
          ("context", "L633", "莫霍利担任校长的十年中，学校也经历了一些变化")],
         section=EDU),

    card("C8504", "chicago-method-influence", "concept", "芝加哥体系的影响", "the Chicago method's influence", "L643",
         "与克兰布鲁克之影响家具与室内不同，莫霍利一系的影响集中在摄影与平面设计：凯普斯的教学法在美国别处没有，战后毕业生成绩卓著；许多莫霍利的学生成为设计教师，把实验与怀疑的精神传下去。",
         "Where the Chicago method left its mark.",
         [("thesis", "L643", "莫霍利的课程在摄影方面影响深远，他的学生和教师帮助改变了美国的摄影创作"),
          ("context", "L643", "在平面设计方面，凯普斯采用了一种美国其他任何地方并不知道的教学方法"),
          ("influence", "L643", "许多莫霍利的学生成为了设计教师，继续将芝加哥教学体系中的实验性和怀疑精神传递给他们的学生")],
         section=EDU),

    card("C8505", "chicago-school-finances", "concept", "芝加哥设计学校的财务困境", "the school's precarious finances", "L637",
         "私立身份使经费始终是问题，学校从未有稳定根基，直到 1949 年并入伊利诺伊理工大学才告一段落。",
         "The chronic underfunding of the Chicago school.",
         [("thesis", "L637", "由于学校是私立，财务支持总是个问题"),
          ("evolution", "L637", "这所学校从来没有稳定的根基，直到 1949 年并入伊利诺伊理工大学")],
         section=EDU),
]
