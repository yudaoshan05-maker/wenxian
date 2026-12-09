# -*- coding: utf-8 -*-
"""ch30 第 3 批：智利广告、标识与商标（L130—L138）。"""
import _chapter_util as U
U.CHAPTER = "ch30"
U.CHAPTER_ZH = "拉丁美洲：智利、阿根廷、哥伦比亚、委内瑞拉和乌拉圭"
U.VERSION = "1.4.0"
from _chapter_util import card

CL = "拉丁美洲·智利广告"
CLP = "拉丁美洲·智利海报"

ITEMS = [
    card("C8972", "advertising-culture-chile-1900", "concept", "智利广告文化形成", "Advertising culture in Chile by 1900", "L132",
         "到 1900 年，国内消费市场蓬勃发展使智利形成发达的广告文化。",
         "Chile developed a mature advertising culture by 1900.",
         [("thesis", "L132", "到1900年，由于国内消费市场的蓬勃发展，智利已经形成了发达的广告文化")],
         section=CL),

    card("C8973", "la-sudamerica", "institution", "南美洲广告公司", "La Sudamérica", "L132",
         "1906 年开业的智利第一家广告公司，提供报刊广告投放、大型字母标志绘制与公共场所小告示分发。",
         "La Sudamérica was Chile's first advertising agency, opened in 1906.",
         [("official_name", "L132", "1906年，第一家广告公司南美洲（La Sudamérica）开业"),
          ("publishing_roles", "L132", "它提供多种服务类型，其中包括在报纸和杂志上投放广告、绘制大型字母标志以及在公共场所分发小告示")],
         section=CL),

    card("C8974", "carlos-bofill", "person", "卡洛斯·博菲尔", "Carlos Bofill", "L132",
         "1928 年开设类似现代宣传机构的广告工作室，主攻日历与户外广告，苦于缺乏原创商业艺术家与专业排版。",
         "Carlos Bofill opened a modern-style advertising studio in 1928.",
         [("birth_death", "L132", "卡洛斯·博菲尔（Carlos Bofill，1887—？）"),
          ("occupation", "L132", "开设了一家类似现代宣传机构的广告工作室"),
          ("contribution_scope", "L132", "起初，尽管也尝试为客户提供综合服务，但他主要还是专注于日历和户外广告制作"),
          ("contribution_scope", "L132", "当时他面临的困难之一，是期待找到一些能够创作原创绘画，而不是一味复制外国杂志广告的商业艺术家")],
         section=CL),

    card("C8975", "bofill-edwards", "institution", "博菲尔-爱德华兹公司", "Bofill, Edwards y Cía", "L132",
         "1935 年博菲尔与爱德华兹工作室合并成立，爱德华兹此前与阿根廷商业艺术家合作推动绘画成为产品关注核心。",
         "Bofill, Edwards y Cía was formed in 1935 by merging two advertising studios.",
         [("official_name", "L132", "博菲尔-爱德华兹公司（Bofill, Edwards y Cía）"),
          ("active_period", "L132", "1935年，博菲尔将自己的工作室与阿图罗·爱德华兹（Arturo Edwards）的工作室合并"),
          ("publishing_roles", "L132", "合并之前，爱德华兹曾与阿根廷商业艺术家广泛合作，掀起了将绘画作为提升产品关注度的核心的系列活动")],
         section=CL),

    card("C8976", "propaganda-fonck", "institution", "芬克宣传公司", "Propaganda Fonck", "L132",
         "德国移民奥斯卡·芬克 1931 年创办，是博菲尔-爱德华兹公司的竞争对手。",
         "Propaganda Fonck was founded by German immigrant Oscar Fonck in 1931.",
         [("official_name", "L132", "芬克宣传公司（Propaganda Fonck）"),
          ("active_period", "L132", "由德国移民奥斯卡·芬克（Oscar Fonck）创办于1931年")],
         section=CL),

    card("C8977", "petrowitsch-publicidad", "institution", "帕布罗·彼得罗维奇广告公司", "Pablo Petrowitsch advertising agency", "L134",
         "1936 年成立的广告公司，与阿根廷专业人士有合作。",
         "Pablo Petrowitsch's agency was founded in 1936 with Argentine collaborators.",
         [("official_name", "L134", "帕布罗·彼得罗维奇（Pablo Petrowitsch）广告公司"),
          ("publishing_roles", "L134", "与阿根廷专业人士也有合作")],
         section=CL),

    card("C8978", "lucho-aron-publicidad", "institution", "鲁克·阿隆广告公司", "Lucho Arón Publicidad", "L134",
         "1936 年成立的广告公司，博菲尔-爱德华兹的竞争对手之一。",
         "Lucho Arón Publicidad was one of the agencies founded in 1936.",
         [("official_name", "L134", "鲁克·阿隆广告公司（Lucho Arón Publicidad）")],
         section=CL),

    card("C8979", "early-advertising-format", "concept", "早期广告形态", "Early advertising format in Chile", "L134",
         "早期广告多为插入报刊的小张黑白绘画，并常带大量拷贝版本。",
         "Early Chilean ads were small black-and-white drawings inserted in periodicals.",
         [("thesis", "L134", "早期广告通常是插入报纸或杂志中的一小张黑白绘画，往往还带着大量拷贝版本")],
         section=CL),

    card("C8980", "moustache-tisphorine-ad", "work", "提斯福瑞倪补品广告", "Tisphorine advertising campaign", "L136",
         "漫画家“胡子”为抑制食欲补品提斯福瑞倪所做的著名广告活动。",
         "The cartoonist Moustache created a noted campaign for the appetite suppressant Tisphorine.",
         [("creator", "L136", "其中便包括“胡子”"),
          ("what_it_encodes", "L136", "他曾负责了许多广告活动，其中比较有名的是为提斯福瑞倪（Tisphorine）——一种抑制食欲的补品进行的广告设计"),
          ("context", "L136", "较为突出的艺术家大多是那些为大众杂志服务的著名插画家和漫画家")],
         section=CL),

    card("C8981", "prewar-magazine-ads-chile", "concept", "战前杂志广告风格", "Pre-war magazine advertising style in Chile", "L136",
         "一战前杂志广告常彩印并饰以精美刻字插图，偶加新艺术装饰；摄影兴起后插图被取代但手写字体与装饰边框留存。",
         "Pre-war Chilean magazine ads were colorful with fine lettering; photography later replaced illustration.",
         [("thesis", "L136", "第一次世界大战之前的杂志广告经常是彩色的，并多饰以精美的刻字和插图，偶尔添加新艺术风格的装饰"),
          ("evolution", "L136", "随着摄影越来越受欢迎，插图被取而代之，但是手写字体和装饰边框还是经常与摄影图像相结合")],
         section=CL),

    card("C8982", "us-advertising-influence-chile", "concept", "美国广告对智利的影响", "US advertising influence on Chile", "L136",
         "1920 年后美国成为主要经济伙伴，流行杂志涌入致本地盲目复制；但法国意大利海报同样是灵感源泉，智利有悠久的向法国学习传统。",
         "US magazines flooded Chile after 1920, but French and Italian posters remained key inspirations.",
         [("context", "L136", "1920年以后，美国成为智利的主要经济合作伙伴，美国流行杂志大量涌入，当地的艺术家和广告商可以看到复杂的彩色广告，并盲目复制"),
          ("context", "L136", "然而战后几年，美国广告只是其中一种影响力"),
          ("influence", "L136", "法国和意大利的海报及文字也成为了智利设计重要的灵感源泉"),
          ("influence", "L136", "在寻求现代性形象的历程中，智利插画家和商业艺术家在向法国学习上有着悠久的传统，而非向美国学习")],
         section=CL),

    card("C8983", "trademarks-chile-1920s", "concept", "智利商标流行", "Trademarks in 1920s-30s Chile", "L138",
         "20 世纪 20—30 年代商标开始流行，许多沿用多年。",
         "Trademarks became popular in Chile in the 1920s and 1930s.",
         [("thesis", "L138", "商标在20世纪20年代和30年代也开始流行，当时所创造的许多商标，还曾沿用多年")],
         section=CL),

    card("C8984", "st-raphael-quinine-trademark", "work", "圣拉斐尔奎因商标", "St. Raphael Quinine trademark", "L138",
         "法国设计师查尔斯·洛波特为圣拉斐尔奎因创作的带有两名侍者的商标。",
         "Charles Loupot's trademark for St. Raphael Quinine featured two waiters.",
         [("title_original", "L138", "圣拉斐尔·奎因（St. Raphael Quinine）"),
          ("creator", "L138", "法国设计师查尔斯·洛波特（Charles Loupot）"),
          ("visual_features", "L138", "带有两名侍者的商标")],
         section=CL),

    card("C8985", "santa-carolina-trademark", "work", "圣卡洛琳娜葡萄园商标", "Viña Santa Carolina trademark", "L138",
         "埃德蒙·塞尔设计，一名服务员大步向前，双手各托酒瓶与三只玻璃杯托盘。",
         "Edmundo Searle's Viña Santa Carolina trademark showed a waiter with wine and glasses.",
         [("title_original", "L138", "圣·卡洛琳娜葡萄园（Viña Santa Carolina）的商标"),
          ("creator", "L138", "漫画家埃德蒙·塞尔（Edmundo Searle）"),
          ("visual_features", "L138", "一名服务员大步向前，一手托着盛着一瓶葡萄酒的托盘，而另一只手则托着盛有三只玻璃杯的托盘")],
         section=CL),

    card("C8986", "klenzodetergent-dutch-girl", "work", "克洛赞洗涤剂荷兰女孩商标", "Klenzo detergent Dutch girl trademark", "L138",
         "拟人化荷兰女孩商标，让人联想到美国荷兰女佣商标。",
         "The Klenzo detergent trademark used a personified Dutch girl.",
         [("title_original", "L138", "克洛赞洗涤剂（Klenzodetergent）的那个拟人化的荷兰女孩（Dutch girl）商标"),
          ("what_it_encodes", "L138", "让人联想起美国荷兰女佣（American Dutch Maid）商标")],
         section=CL),

    card("C8987", "los-andes-matches", "work", "洛斯安第斯火柴商标", "Los Andes matches", "L138",
         "沿用多年的洛斯·安第斯火柴标志。",
         "Los Andes matches were among Chile's long-lived trademarks.",
         [("title_original", "L138", "洛斯·安第斯（Los Andes）火柴")],
         section=CL),

    card("C8988", "gathy-chaves-lettering", "work", "迦特与查韦斯字体设计", "Gathy Chaves lettering", "L138",
         "为拥有大量广告预算的高级百货公司迦特与查韦斯所作的字体设计。",
         "Gathy Chaves commissioned distinctive lettering for its advertising.",
         [("title_original", "L138", "为一家拥有大量广告预算的高级百货公司迦特与查韦斯（Gathy Chaves）所进行的字体设计")],
         section=CL),
]
