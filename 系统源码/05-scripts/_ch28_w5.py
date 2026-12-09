# -*- coding: utf-8 -*-
"""第 28 章 · 第 5 批：铝器、银器、摩天大楼母题与美国本土现代主义者（L105—L119）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·移民设计师"

ITEMS = [
    card("C8049", "frederic-buehner-warner", "person", "弗雷德里克·比恩荷纳-华纳", "Frederic Buehner-Warner", "L105",
         "布鲁诺·保罗的学生（1908—1971），1929 年赴美，专攻铝质家居产品设计，并为其注册商标「比尼鲁姆」。",
         "Buehner-Warner, designer of aluminium household goods.",
         [("birth_death", "L105", "弗雷德里克·比恩荷纳-华纳（Frederic Buehner-Warner, 1908—1971）"),
          ("contribution_scope", "L105", "他擅长铝质家居产品设计，并为这些产品注册了商标比尼鲁姆（Buenilum）")],
         section=US, sub=""),

    card("C8050", "buenilum", "term", "比尼鲁姆", "Buenilum", "L105",
         "比恩荷纳-华纳为铝质家居产品注册的商标，是移民设计师以品牌化方式把新材料日用品推向市场的例证。",
         "Buenilum, the trademark for Buehner-Warner's aluminium wares.",
         [("term_original", "L105", "商标比尼鲁姆（Buenilum）"),
          ("definition", "L105", "他擅长铝质家居产品设计")],
         section=US, sub=""),

    card("C8051", "peter-muller-munk", "person", "彼特·穆勒-芒克", "Peter Müller-Munk", "L105",
         "银匠出身的德国移民设计师（1904—1967），1926 年赴美，在蒂凡尼任设计师一年后自开工作室钻研传统银器技艺；后转向工业设计，作家用电器、照相机与商用机器，并在卡耐基理工学院任教。",
         "Peter Müller-Munk, silversmith turned industrial designer.",
         [("birth_death", "L105", "银匠彼特·穆勒-芒克（Peter Müller-Munk, 1904—1967）"),
          ("occupation", "L111", "穆勒-芒克从手工艺为主的制作转向工业设计，设计家用电器、照相机和商用机器"),
          ("associated_institutions", "L105", "穆勒-芒克在蒂凡尼公司做了一年设计师后，开办了自己的工作室"),
          ("representative_works", "L105", "以一款造型酷似法国远洋轮船“诺曼底”号的轮廓的斜角镀铬黄铜水瓶广为人知")],
         section=US, sub=""),

    card("C8052", "normandie-pitcher", "work", "「诺曼底」水壶", "Normandie pitcher", "L111",
         "穆勒-芒克设计的斜角镀铬黄铜水瓶，造型酷似法国远洋轮船「诺曼底」号轮廓；1935 年由里维尔铜和黄铜公司生产，是其从手工艺转向工业设计的标志性作品。",
         "Müller-Munk's Normandie pitcher, made by Revere Copper and Brass in 1935.",
         [("title_original", "L105", "一款造型酷似法国远洋轮船“诺曼底”号的轮廓的斜角镀铬黄铜水瓶"),
          ("collection", "L111", "这款水瓶1935年由里维尔铜和黄铜有限公司（Revere Copper and Brass Co.）生产制造")],
         section=US, sub=""),

    card("C8053", "carnegie-institute-of-technology", "institution", "卡耐基理工学院", "Carnegie Institute of Technology", "L111",
         "匹兹堡工学院，设有美国最早的工业设计专业之一，穆勒-芒克曾在此任教。",
         "Carnegie Tech, home to one of the first industrial design courses in the US.",
         [("official_name", "L111", "匹兹堡的卡耐基理工学院"),
          ("institution_type", "L111", "美国最早的工业设计专业之一")],
         section=US, sub="school"),

    card("C8054", "erik-magnussen", "person", "埃里克·马格努森", "Erik Magnussen", "L113",
         "丹麦自学成才的银匠（1884—1960），1925 年赴纽约任戈勒姆银器公司美术总监，以立体主义倾向的现代主义风格设计银器，遭公司内其他设计师反对，1929 年自创事业，1939 年返丹麦，二战后以珠宝设计闻名。",
         "Erik Magnussen, the Danish silversmith who modernised Gorham.",
         [("birth_death", "L113", "埃里克·马格努森（Erik Magnussen, 1884—1960）"),
          ("occupation", "L113", "在戈勒姆银器公司（Gorham Silver Company）短暂担任美术总监"),
          ("contribution_scope", "L113", "他以现代主义风格设计产品"),
          ("representative_works", "L113", "他的一款抛光银质多面方形咖啡具，他称之为“曼哈顿的光影”")],
         section=US, sub=""),

    card("C8055", "gorham-silver", "institution", "戈勒姆银器公司", "Gorham Silver Company", "L113",
         "美国老牌银器企业，以传统殖民地风格的保守设计闻名；1925 年聘马格努森为美术总监，其现代主义路线在公司内部遭到抵制。",
         "Gorham, the conservative American silversmith.",
         [("official_name", "L113", "戈勒姆银器公司（Gorham Silver Company）"),
          ("institution_type", "L113", "这家公司以传统的美国殖民地风格的保守设计而闻名")],
         section=US, sub=""),

    card("C8056", "manhattan-lights", "work", "「曼哈顿的光影」咖啡具", "Manhattan Lights coffee service", "L113",
         "马格努森为戈勒姆公司设计的抛光银质多面方形咖啡具，受立体主义强烈影响，被部分美国批评家归为「曲折的现代主义」。",
         "Magnussen's faceted silver coffee service, called Manhattan Lights.",
         [("title_original", "L113", "一款抛光银质多面方形咖啡具，他称之为“曼哈顿的光影”"),
          ("visual_features", "L113", "受立体主义的强烈影响"),
          ("what_it_encodes", "L113", "这使一些美国批评家将其归为一种“曲折的现代主义”")],
         section=US, sub=""),

    card("C8057", "skyscraper-motif", "concept", "「摩天大楼」母题", "the skyscraper motif", "L115",
         "以摩天大楼轮廓为符号的美国现代风格代表之一，被批评家称为「现代主义设计」；见于瑞斯 1928 年茶具、芬迪 1927 年沙发、西奈尔 1929 年票务机与贝尔·盖迪斯 1937 年鸡尾酒具。",
         "The skyscraper as the emblem of a European-inspired American modernism.",
         [("thesis", "L115", "家具设计和装饰品的符号式的“摩天大楼”的设计是欧洲灵感下的美国现代风格的代表之一"),
          ("context", "L115", "批评家称之为“现代主义设计”"),
          ("constitutive_terms", "L115", "表现在路易斯·瑞斯（Louis Rice）1928年的“摩天大楼”茶具、阿贝尔·芬迪（Abel Faidy）1927年的靠背为摩天大楼形式的沙发")],
         section=US, sub=""),

    card("C8058", "donald-deskey", "person", "唐纳德·戴斯凯", "Donald Deskey", "L117",
         "美国本土现代主义设计师（1894—1989），看巴黎博览会后转向设计、并最倾心于德绍包豪斯；1926 年在纽约开事务所，首宗委托是萨克斯第五大道的橱窗，1927 年与沃尔曼合办工作室承接纺织、地毯与墙纸设计。",
         "Donald Deskey, the American modernist who looked to Dessau.",
         [("birth_death", "L117", "唐纳德·戴斯凯（Donald Deskey, 1894—1989）"),
          ("contribution_scope", "L117", "参观了巴黎博览会后对设计很感兴趣，并且可能最感兴趣的是德绍包豪斯"),
          ("associated_institutions", "L117", "第一个委托来自弗兰克·西蒙和萨克斯第五大道的第一家现代百货商场的橱窗设计"),
          ("representative_works", "L117", "1927年，戴斯凯与菲利普·沃尔曼（生卒不详）合作创办了戴斯凯-沃尔曼工作室完成这些委托设计")],
         section=US, sub=""),

    card("C8059", "deskey-vollmer", "institution", "戴斯凯-沃尔曼工作室", "Deskey-Vollmer", "L117",
         "戴斯凯与沃尔曼 1927 年在纽约合办的设计事务所，承接纺织品、织物、地毯与墙纸等委托。",
         "Deskey-Vollmer, the design office founded in 1927.",
         [("official_name", "L117", "戴斯凯-沃尔曼工作室"),
          ("institution_type", "L117", "收到了纺织品、织物、地毯以及墙纸等方面的设计委托")],
         section=US, sub=""),

    card("C8060", "saks-fifth-avenue", "institution", "萨克斯第五大道", "Saks Fifth Avenue", "L117",
         "纽约百货公司，开设美国第一家现代百货商场，其橱窗设计是戴斯凯在纽约的第一宗委托。",
         "Saks Fifth Avenue, the first modern department store in the US.",
         [("official_name", "L117", "萨克斯第五大道的第一家现代百货商场"),
          ("collections", "L117", "橱窗设计")],
         section=US, sub=""),

    card("C8061", "gilbert-rohde", "person", "吉尔伯特·罗德", "Gilbert Rohde", "L119",
         "橱柜制造商之子（1894—1944），受巴黎博览会影响的美国现代主义者，使用镀铬、胶木等新材料；1930 年已为私人与零售客户设计家具，为海伍德-韦克菲尔德设计的弯木椅十年内售出 25 万张，1933 年任赫尔曼·米勒设计总监。",
         "Gilbert Rohde, who brought modern design to Herman Miller.",
         [("birth_death", "L119", "吉尔伯特·罗德（Gilbert Rohde, 1894—1944）"),
          ("occupation", "L119", "到了1930年，他已经在为私人客户和零售商店设计家具"),
          ("associated_institutions", "L119", "1933年他被这家公司聘为设计总监"),
          ("representative_works", "L119", "为这家公司设计的一张弯木座椅")],
         section=US, sub=""),

    card("C8062", "heywood-wakefield", "institution", "海伍德-韦克菲尔德公司", "Heywood-Wakefield Company", "L119",
         "现代木质家具制造商，聘罗德设计室内外家具产品线，其弯木椅十年内售出 25 万张，是美国早期大批量制造的现代家具之一。",
         "Heywood-Wakefield, maker of Rohde's bentwood chair.",
         [("official_name", "L119", "海伍德-韦克菲尔德公司（Heywood-Wakefield Company）"),
          ("institution_type", "L119", "现代木质家具制造商")],
         section=US, sub=""),

    card("C8063", "abraham-and-strauss", "institution", "亚伯拉罕和斯特劳斯", "Abraham and Strauss", "L119",
         "纽约百货公司，销售罗德早期家具作品，是百货渠道把现代家具带入市场的环节。",
         "Abraham and Strauss, the Brooklyn store that sold Rohde's early furniture.",
         [("official_name", "L119", "亚伯拉罕和斯特劳斯（Abraham and Strauss）"),
          ("collections", "L119", "销售他早期的作品")],
         section=US, sub=""),

    card("C8064", "herman-miller", "institution", "赫尔曼·米勒公司", "Herman Miller", "L119",
         "美国家具制造商，1933 年聘罗德为设计总监，由此成为现代设计进入企业生产线的关键节点。",
         "Herman Miller, which hired Rohde as design director in 1933.",
         [("official_name", "L119", "赫尔曼·米勒公司"),
          ("institution_type", "L119", "将现代设计带到")],
         section=US, sub=""),
]
