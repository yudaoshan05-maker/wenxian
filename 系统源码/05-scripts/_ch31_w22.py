# -*- coding: utf-8 -*-
"""ch31 第 22 批：澳大利亚广告公司、战时海报与商业艺术教育（L406—L421）。"""
import _chapter_util as U
U.CHAPTER = "ch31"
U.CHAPTER_ZH = "英联邦国家：加拿大、澳大利亚和新西兰"
U.VERSION = "1.4.0"
from _chapter_util import card

AU = "英联邦·澳大利亚广告与海报"

ITEMS = [
    card("C9429", "jones-and-jardine", "institution", "琼斯和贾丁公司", "Jones & Jardine", "L406",
         "1905 年在悉尼成立，插画师瓦尔特·贾丁负责，拥有 20 名艺术家和学徒团队。",
         "Jones & Jardine was a Sydney advertising rival.",
         [("official_name", "L406", "琼斯和贾丁公司（Jones & Jardine）"),
          ("active_period", "L406", "该公司于1905年成立"),
          ("publishing_roles", "L406", "已经建立了一个由20名艺术家和学徒组成的员工团队")],
         section=AU),

    card("C9430", "walter-jardine", "person", "瓦尔特·贾丁", "Walter Jardine", "L406",
         "以线描和单色水彩画出名，后赴纽约发展，1928 年返悉尼开设工作室。",
         "Walter Jardine was a talented line and wash illustrator.",
         [("occupation", "L406", "插画师瓦尔特·贾丁（Walter Jardine）"),
          ("contribution_scope", "L406", "贾丁是一位有才华的艺术家，以线描和单色水彩画出名"),
          ("contribution_scope", "L406", "他曾在《澳大利亚之星》（Australian Star）工作过几年，在那里他的黑白插画获得了广泛的认可"),
          ("active_period", "L406", "1928年回到悉尼后，贾丁开设了一间工作室，承接一些客户的任务，包括东方蒸汽航运公司（Orient Steam Navigation Company）、耐力服装公司（Stamina Clothing Company）、国防部门（Department of Defense）和新南威尔士农业协会(Agricultural Society of New South Wales)等")],
         section=AU),

    card("C9431", "wartime-poster-medium", "concept", "战时海报媒介", "Wartime poster medium", "L408",
         "一战前海报使用有限，但推动参战的成功证明海报是强大广告媒介。",
         "War posters proved the medium's advertising power.",
         [("thesis", "L408", "虽然诸如哈里·温斯顿（Harry Winston）和布莱迈尔·扬这样的艺术家在第一次世界大战之前只创作了数量有限的广告海报，但是成功地运用海报推动澳大利亚参战，证明了海报是一个强大的广告媒介"),
          ("constitutive_terms", "L408", "战争期间，具有代表性的海报设计师是詹姆斯·诺斯菲尔德（James Northfield, 1887—1973），他创作的海报用于推动招兵、购买和平债券（Peace Bonds）及其他的目的")],
         section=AU),

    card("C9432", "james-northfield-career", "person", "詹姆斯·诺斯菲尔德", "James Northfield", "L408",
         "曾在印刷公司做学徒掌握彩色平版印刷，战后创办工作室并为铁路和旅游协会创作海报。",
         "James Northfield mastered colour lithography and tourism posters.",
         [("education", "L408", "战前，诺斯菲尔德最初曾在几家印刷公司当学徒工，这使他成为了彩色平版印刷技术的高手"),
          ("associated_institutions", "L408", "战争结束以后，他在墨尔本创办了自己的公司"),
          ("associated_institutions", "L408", "其客户包括许多公司，例如维多利亚铁路公司和澳大利亚国家旅游协会（Australian National Travel Association，简称 ANTA）等"),
          ("contribution_scope", "L408", "他为这两家客户制作了大量海报，以推动澳大利亚旅游业的发展")],
         section=AU),

    card("C9433", "northfield-advertising-rhetoric", "concept", "诺斯菲尔德的广告修辞", "Northfield's advertising rhetoric", "L410",
         "海报和广告牌具说明性与叙事性，通过商标强调和简洁叙事场景传达企业信息。",
         "Northfield combined explanation, narrative and trademarks.",
         [("thesis", "L410", "诺斯菲尔德设计的海报和广告牌是具有说明性和叙事性的，采用了广告的修辞策略"),
          ("context", "L410", "例如他在为杰克鞋油（Jacko Boot Polish）和罗克西婴儿粉（Roxy Baby Powder）设计的海报中强调了企业的商标"),
          ("context", "L410", "在为格兰谷茶（Glen Valley Tea）和金羊毛内衣（Golden Fleece Underwear）设计的海报中运用了简洁的叙事场景"),
          ("visual_features", "L410", "在内衣海报中描绘了一家人都穿着公司的长内衣裤，只有妈妈穿着更加精致但不暴露的服装")],
         section=AU),

    card("C9434", "pelaco-bill", "concept", "佩拉科·比尔商标形象", "Pelaco Bill", "L412",
         "诺斯菲尔德为佩拉科设计以穆尔格·弗雷德为商标的海报，用正式衬衫与洋泾浜英语塑造形象。",
         "Pelaco Bill recast Mulga Fred as a shirt-wearing trademark.",
         [("thesis", "L412", "在诺斯菲尔德的广告海报中，值得注意的是他为一家衬衫制造商佩拉科（Pelaco）设计的海报"),
          ("context", "L412", "这家公司采用了一个地道的土著人穆尔格·弗雷德（Mulga Fred）的形象作为商标"),
          ("visual_features", "L412", "不过，设计师并没有将弗雷德画成一个近乎裸露的原始人，而是让他穿着正式衬衫，并用装饰线连接着一段故意写错的洋泾浜英语"),
          ("visual_features", "L412", "上面用标准演说字体（standard speech）写着，诸如“我想，他们适合”（Mine tink it, they fit）")],
         section=AU),

    card("C9435", "pelaco-bill-imagery", "concept", "佩拉科·比尔的矛盾形象", "Contradictory images of Pelaco Bill", "L414",
         "商标人物时而穿戴整齐融入白人世界，时而保持凶狠姿势并投掷飞镖。",
         "Pelaco Bill shifted between assimilation and menace.",
         [("thesis", "L412", "在佩拉科的某些广告中，穆尔格·弗雷德仅穿衬衫，戴着一顶草帽，没有穿裤子，而在其他广告中他都穿戴整齐"),
          ("context", "L412", "其中有个广告牌，弗雷德穿着全套的板球装，融入白人的世界"),
          ("context", "L412", "而在另一幅诺斯菲尔德的海报中，他怒目圆睁，保持着凶狠的姿势，从工厂建筑上出现，一只手准备投掷飞镖，另一只手握着几个飞镖"),
          ("critique", "L414", "佩拉科选择穆尔格·弗雷德化身为广告中的佩拉科·比尔（Pelaco Bill），非常类似于美国指代黑人社会的标志，例如耶米玛阿姨（Aunt Jemimah）和本叔叔（Uncle Ben）")],
         section=AU),

    card("C9436", "pelaco-bill-replacement", "concept", "佩拉科·比尔的替换", "Replacement of Pelaco Bill", "L414",
         "穆尔格·弗雷德经多种媒介广泛宣传后，被白人女模特斑比·史密斯取代。",
         "A white model replaced Pelaco Bill in later advertising.",
         [("thesis", "L414", "几年中，穆尔格·弗雷德的形象通过海报、广告牌、购物点陈列和新闻广告等进行了广泛的宣传"),
          ("evolution", "L414", "后来一个名为帕特里夏·塔克韦尔（Patricia Tuckwell）的著名白人女模特取代了他，她被称作“斑比·史密斯”（Bambi Shmith）"),
          ("evolution", "L414", "并且洋泾浜英语也替换成了升级版的复制线与标准散文字体（standard prose）的结合")],
         section=AU),

    card("C9437", "sydney-art-school", "institution", "悉尼艺术学校", "Sydney Art School", "L416",
         "商业艺术家进修机构，西娅·普罗克托教授的设计课程是一大特色。",
         "The Sydney Art School offered design instruction.",
         [("official_name", "L416", "悉尼艺术学校（SydneyArt School）"),
          ("publishing_roles", "L416", "西娅·普罗克托教授的设计课程是该校的一大特色")],
         section=AU),

    card("C9438", "art-training-institute-melbourne", "institution", "墨尔本艺术培训学院", "Art Training Institute", "L416",
         "詹姆斯·诺斯菲尔德曾在此任教数年并担任研究部主任。",
         "Northfield taught and led research at the Art Training Institute.",
         [("official_name", "L416", "墨尔本的艺术培训学院"),
          ("publishing_roles", "L421", "詹姆斯·诺斯菲尔德曾在那里教过几年书，并成为了研究部主任")],
         section=AU),

    card("C9439", "leyshon-white-commercial-art-school", "institution", "莱申·怀特商业艺术学校", "Leyshon White Commercial Art School", "L421",
         "1925—1935 年间由商业艺术家兼画家莱申·怀特运营。",
         "The school was run by Leyshon White from 1925 to 1935.",
         [("official_name", "L421", "莱申·怀特商业艺术学校（Leyshon White Commercial Art School）"),
          ("active_period", "L421", "1925—1935年间"),
          ("publishing_roles", "L421", "由商业艺术家兼画家莱申·怀特（Leyshon White, 1894—1962）运营")],
         section=AU),

    card("C9440", "australian-advertising-studio-organization", "concept", "澳大利亚广告工作室组织方式", "Australian advertising studio organisation", "L421",
         "早期工作室多由一两个全才包揽，后期则形成多专长协作的现代化综合广告服务公司。",
         "Studios moved from all-rounders to specialized teams.",
         [("thesis", "L421", "正如吉奥·查班（Geo Caban）指出的那样，澳大利亚早期的广告工作室中，像詹姆斯·诺斯菲尔德这样的工作室通常由一两个全才包揽一切事务"),
          ("context", "L421", "但其他一些工作室例如韦斯顿公司、帕顿广告服务、琼斯和贾丁，特别是史密斯和朱利叶斯工作室则通常由多方面的人才组成"),
          ("influence", "L421", "他们各有所长，各尽其才，并一起努力，塑造一个差异化、更为现代化的综合型广告服务公司")],
         section=AU),
]
