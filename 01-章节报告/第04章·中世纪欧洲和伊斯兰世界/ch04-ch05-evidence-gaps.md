# 第 4、5 章证据判读：裁定与边界发现

> 2026-12-07 · 1.3.11 · 逐小节精读第 4、5 章后的行级语义判读。
> 判读对象：`_ch04-ch05-review-sheet.txt`（822 行 / 71 卡 / 344 证据行）。
> 引文真实性由 `verify_quotes.py` 在落盘时逐字比对原文（ch04 157 条、ch05 187 条，全绿）；
> 本轮判的是**语义对位**：引文是否真的支撑该字段那句陈述。

## 一、裁定分布

- 共 344 行；`supports / confirmed` **337** 行，`partial / pending` **7** 行。
- 有证面边界提示（引文复用、转述、译名、残句、归纳、缺口）的行：**37** 行。
- 落盘文件：`03-knowledge/evidence/_review.yml`（原有 402 条保留不动）。
- **不做的三件事**：不伪造证据行、不改卡片字段、不把 partial 抬成 confirmed 去凑绿。

## 二、7 条 partial / pending（真实错配，不是数量不足）

| 证据 ID | 问题类型 | 说明 |
|---|---|---|
| `evd-carolingian-minuscule-002` | 引文只截一句，字段另有两点未证 | 引文只到「约3世纪左右出现了两种新样式：一是希腊人发明的安色尔字体开始复兴」，证的是「3 世纪出现新样式、其一为安色尔字体复兴」。字段 historical_usage 另外还写了「安色尔是随性绘制的大写字母，比罗马方正字体和粗糙大写体更适合书写」以及「半安色尔字体在基准线上下有上升和下降的笔触」，… |
| `evd-islamic-aniconic-decoration-006` | 年代与罗马对比两句不在引文中 | 引文给的是「宣布阿拉伯语为伊斯兰教官方语言，同时颁布法令用阿拉伯语书写统治者的名字替换硬币上统治者的肖像」，证的是法令本身。字段 critique 另外断言「7世纪末期」以及「这个法令同罗马帝国对君主的膜拜形成强烈对比，后者硬币上都印有君主肖像」——年代与罗马对比两句都不在本行引文中，本卡也无其他行… |
| `evd-arabic-calligraphy-standardization-006` | 对象对、事实不对（证人物身份而非改良工具） | 对象对、事实不对。引文是「在创建阿拉伯书法现代风格的过程中，第三个重要人物便是雅古特·穆斯泰阿绥米（Yaqut al-Mustasimi，13世纪早期—1298年）」，只证人物身份、次序与生卒；字段 evolution 要证的是「雅古特对书写工具进行了改良，如缩短了盖兰的笔尖，从而可以写出更为精细且… |
| `evd-islamic-glazed-ceramics-006` | 只证药罐定义，不证 15 世纪传播 | 引文「其典型作品是药罐（albarello，译者注：阿尔巴雷洛罐），这最初是一种药店用来装药膏和草药的马略卡陶罐」只证药罐是什么、最初用途。字段 evolution 另断言「从15世纪上半叶开始，这种陶罐逐渐在佛罗伦萨、法恩扎及其他地区生产制造」，本行不含该传播路径与年代，本卡也无其他行覆盖。判 p… |
| `evd-islamic-automatic-control-004` | 不证「首个风力驱动喷泉」 | 引文证「其中一个喷水器可以交替喷出盾形或百合花形的水流」及双喷头改良型；字段 products 另外写「兄弟几人还预想了首个风力驱动的喷泉」，本行引文不含，本卡也无其他行覆盖。判 partial，风力喷泉一句暂不视为已证。… |
| `evd-lucas-industrial-milling-004` | 证研究问题意识，非「调查」这一概括 | 引文「并将其同工业革命何时兴起的问题联系起来」证的是作者的研究问题意识（把水磨材料接到工业革命起源之争上）。字段 significance 写「中世纪欧洲工业革命调查」，那是书名副标题的中译，两者同源但不是同一断言；单行不足以支撑该概括。判 partial，等补 L208 完整副标题或改字段措辞，不… |
| `evd-thule-culture-001` | 对象错配：period 实为多塞特文化时段 | 对象错配。本卡主题是图勒文化（thule-culture），但 period 字段与本行引文写的却是「在公元前 500 年至公元 1500 年期间……被称为多塞特（Dorset）文化」——证的是多塞特文化的时段，不是图勒文化。本卡 002 才给出图勒/原始因纽特人的公元 1000 年—13 世纪线索… |

这 7 张卡因「整卡取最低」仍判 `unverified`，是正确的拦截，不是脚本故障。

## 三、字段—证据缺口（只报不改）

字段里写有明确论断、但本卡没有证据行覆盖。这些**不是**可以靠再填一条判读补上的，
而是本章取证时就没有落行；按手册「不删只标」登记，供下一轮回到原文补证或收窄字段措辞。
### 3A 整字段无证据行（9 处，机械检出 + 逐卡自查）

这一类比「某字段里少半句」更硬：整个字段在证据表里没有任何同名行。
其中 4 处是本轮第二轮复查才补登记的（viking-longship / trebuchet /
cathedral-design-team / book-of-knowledge-mechanical-devices）。

| 章节 | 卡片 | 无证据行的字段 |
|---|---|---|
| ch04 | `viking-longship` | `design_significance` |
| ch04 | `medieval-urban-merchants` | `critique` |
| ch04 | `medieval-horse-gear` | `critique` |
| ch04 | `trebuchet` | `critique` |
| ch04 | `cathedral-design-team` | `critique` |
| ch04 | `arabic-calligraphy-standardization` | `context` |
| ch04 | `book-of-knowledge-mechanical-devices` | `context` |
| ch05 | `song-paddle-warships` | `evolution` |
| ch05 | `japan-chinese-technology-adoption` | `evolution` |

### 3B 全集：字段内未覆盖的论断（48 条，含 3A）

包含「整字段无行」与「有行但只证了一部分」两类；后者是逐行审读 822 行对照表时发现的，
判读 note 里已逐条写明证面边界。

| 卡片 | 字段 | 缺证据行覆盖的论断 | 原文位置 |
|---|---|---|---|
| `medieval-urban-merchants` | `critique` | 城镇扩张使城乡劳动分工问题更加尖锐 | S1 L23 |
| `medieval-horse-gear` | `parameters` | 马匹颈圈最早起源于中国；8 世纪引入欧洲 | S1 L25 |
| `medieval-horse-gear` | `critique` | 马镫和马具可能从中国传入；怀特论马镫 | S1 L27 |
| `bellifortis-standardization` | `influence` | 1540 年的一套系统补充完善标准化概念 | S1 L31 |
| `guild-system` | `membership` | 行会大师在自己住宅工坊工作；雇佣工按日取酬 | S1 L39 |
| `guild-system` | `critique` | 规则限制创新空间 / 行会导致中世纪经济停滞 | S1 L37 |
| `medieval-folding-chair` | `function` | 罗马克尔利斯椅与埃及王座的类比细节 | S1 L53 |
| `oak-chest` | `context` | 多数不加装饰；圆形或复杂环形雕刻纹饰 | S1 L61 |
| `trebuchet` | `typological_role` | 弩炮碗形容器可一次投掷许多小弹丸 | S1 L70 |
| `medieval-water-mill-debate` | `critique` | 西欧水磨用于生产 17 种不同产品的清单 | S1 L76 |
| `heraldry-public-signs` | `critique` | 客栈取名红色狮子 / 绿色的龙 / 国王的力量 | S1 L135 |
| `islamic-aniconic-decoration` | `constitutive_terms` | 书法家是神圣职业、含部分女性、社会地位崇高 | S1 L145 |
| `islamic-aniconic-decoration` | `critique` | 7 世纪末期；与罗马帝国君主膜拜的对比 | S1 L143 |
| `arabic-calligraphy-standardization` | `evolution` | 雅古特缩短盖兰笔尖、写出更精细多变的线条 | S1 L153 |
| `arabic-calligraphy-standardization` | `context` | 建筑物铭文设计与硬质材料工匠的配合 | S1 L162 |
| `islamic-metal-inlay` | `evolution` | 一些匠人在庇护人手下工作、另一些是自由匠人 | S1 L168 |
| `islamic-glazed-ceramics` | `parameters` | 9—11 世纪「铭文器」（epigraphic ware） | S1 L172 |
| `islamic-glazed-ceramics` | `evolution` | 15 世纪上半叶起在佛罗伦萨、法恩扎生产药罐 | S1 L176 |
| `islamic-automatic-control` | `products` | 兄弟几人预想首个风力驱动的喷泉 | S1 L186 |
| `islamic-automatic-control` | `products` | 《精巧装置之书》描述了许多自动喷水器 | S1 L186 |
| `terracotta-army-modular` | `context` | 陶瓷模块与团队组织标志中国对批量生产的思考 | S1 L25 |
| `chinese-ceramic-sequence` | `constitutive_terms` | 青花制品为欧洲人梦寐以求 | S1 L29 |
| `chinese-ceramic-sequence` | `products` | 磁州窑黑白花瓷、青白窑有色釉料 | S1 L57 |
| `song-agriculture-steel` | `constitutive_terms` | 改良唐朝的曲辕犁 | S1 L59 |
| `song-paddle-warships` | `evolution` | 灯塔、港口仓库建设；泉州、广州、厦门海港兴起 | S1 L67 |
| `tang-cursive-calligraphy` | `evolution` | 《古诗四帖》与其笔法韵律 | S1 L81 |
| `wang-zhen-type-disc` | `career` | 两张表：押韵类型表与最常用字符表 | S1 L87 |
| `huang-tingjian-calligraphy` | `critique` | 由此导致黄庭坚被贬谪到南方城市 | S1 L92 |
| `japan-chinese-technology-adoption` | `constitutive_terms` | 中国织布工和铁匠移民日本 | S1 L96 |
| `japan-chinese-technology-adoption` | `evolution` | 794 年在平安京（今京都）建立朝廷 | S1 L100 |
| `japanese-sword` | `critique` | 木材金属加工、陶瓷、漆器、纺织与朝廷的关联 | S1 L104 |
| `tale-of-genji` | `context` | 清少纳言《枕草子》为宫廷生活回忆录代表 | S1 L118 |
| `japanese-calligraphy-three-traces` | `evolution` | 受 4 世纪王羲之行书影响 | S1 L120 |
| `caste-and-indian-craft` | `thesis` | 印度为亚洲第二大地理区域；生产印刷文化发展缓慢 | S1 L124 |
| `delhi-sultanate` | `evolution` | 朱罗王朝以精心雕刻人像的寺庙闻名 | S1 L128 |
| `vishwakarma-craftsmen` | `constitutive_terms` | 工作地为寺庙建筑周围形成的村庄和城镇 | S1 L136 |
| `brahmi-script` | `evolution` | 佉卢文受婆罗米文影响并逐渐衰落 | S1 L140 |
| `tifinagh-script` | `evolution` | 吉兹语与伊索闪米特铭文（前 9 世纪） | S1 L157 |
| `umayyad-north-africa` | `evolution` | 伊斯兰教沿撒哈拉贸易路线传播到西非 | S1 L163 |
| `ghana-empire-trade` | `period` | 干旱与其他金矿的发现等衰落因素 | S1 L171 |
| `zapotec-culture` | `artifact_assemblage` | 有金匠和陶工，但属农耕定居文明 | S1 L179 |
| `zapotec-culture` | `religion` | 人形瓮棺描绘的是祖先而非神 | S1 L179 |
| `maya-civilization` | `critique` | 多色花瓶复杂场景描绘历史事件或神话 | S1 L191 |
| `thule-culture` | `period` | 本卡 period 实为多塞特文化时段，对象错配 | S1 L205 |
| `viking-longship` | `design_significance` | 帆船的设计、建造及装饰可能是维京手工艺人的首要任务 | S1 L15 |
| `trebuchet` | `critique` | 阿米蒂奇论工程师即手工匠人、火药前建造大型围攻机器 | S1 L68 |
| `cathedral-design-team` | `critique` | 匠人在教堂建筑中的强烈使命感 | S1 L96 |
| `book-of-knowledge-mechanical-devices` | `context` | 相较同类型的另一本较晚出的书于 1206 年出版（残句） | S1 L198 |

## 四、判读后的状态口径

- `status.py` 只消费 `_review.yml`；`_claim_reviews.jsonl` 当前为空、不参与派生。
- 派生规则：一张卡**所有**证据行都 `reviewed + confirmed + supports` 才升 `source_backed`；
  任一行 pending 即整卡 `unverified`（`low`）。
- 全库 Margolin 中译本属同一 `independence_group`，上限为 `source_backed`，不外推独立多源。
- 历史章节约 900 行证据仍未判读，属既有欠账，本轮未代判；`--semantic` 门禁因此仍会红。
