# 跳过清单（按用户指示：先读完 37 章，问题留到最后统一处理）

## ch12
- w12 `antoni-gaudi` 的 birth_death（L532）与 `eusebi-guell` 的 birth_death（L532）两条引文与原文破折号/空格不一致，未校验通过；已随批落盘。
- w8 `darmstadt-palace-redecoration` 的英文描述一度出现自问自答（Voysey's? no — ...），已改为通顺句。
- ch12 全章关系边与判读（apply_reviews）尚未跑；structure/index 未重建。

## ch13
- w1 五处引文未校验通过（已随批落盘，待最后统一修）：`philadelphia-centennial-1876` #4、`corliss-steam-engine` #3、`stickley` #1、`mission-furniture` #2、`the-craftsman-magazine` #1（原文书名被 OCR 误排作《手《工艺者》）。
- w2 至少八处引文未校验通过（同一原因：公司名/人名在原文中被跨行截断，如「（General」「Electric Company」「Thomas Alva」）：`h-r-towne` #2、`alexander-graham-bell` #2、`edison` #3、`george-eastman` #2、`general-electric` #2/#3/#4、`steinmetz` #1。

## ch15 其他各个地区的初步工业化
- 5 批共 238 卡（C2219–C2456）；引文 559 条全部逐字校验通过。
- 残留 [D] 同卡同行重叠 20 处（w1 4 / w2 6 / w3 2 / w4 4 / w5 4），未修；多为 title_original 与 publication_year 同句重复。
- 《面孔和面具》原文刊名在行末拆作「Carasy / Caretas」，未拼接，仅取断行前半。
- 巴西雪茄商标「拼合在一 / 起」跨行，字形描述未并入引文。
- 奥斯曼章节原文「穆罕默德二世」实指 Mahmud II、「默德二世」为脱字，均照录未改。

## ch16 亚非地区及前工业化国家
- 3 批共 120 卡（C2457–C2576）；引文 330 条全部通过逐字校验。
- 残留 [D] 同卡同行重叠 23 处（w1 11 / w2 8 / w3 4），未修。
- 印度罗耶尔句跨行（「印/度装饰美学…」）与《德里速写集》等图注邻近行未拼接；暹罗巧克力卡图注亦未入引文。

## ch17（欧美现代设计）
- 9 批全部落盘：w1 50 卡、w2 39 卡、w3/w4/w5/w6/w7/w8/w9 依次落盘，章内合计 356 卡（C2577—C2932），各批 verify_quotes 均 0 不匹配，dupcheck 均通过。
- 已知照录问题：w8 收银机段「德国的基兹扎纳公司在1990年引进并命名自动贩卖机」原文年份疑误（19 世纪应为 1890 年代），照录待考；w9 图 17.30 图注「中文字体，1895 年」与正文「1883年由克利夫兰字体铸造公司出版」年份不一，照录待考。
- w9 因与 w8 既有长引文重复，删去《广告理论》《广告心理学》两张独立 publication 卡（两书信息已在 w8 沃尔特·迪尔·斯科特卡中）。
- 图版字样行（L553—L562、L568—L604、L609—L623）与图注版权行未取证。

## ch18（先锋派的艺术与文学）
- 3 批全部落盘：C2933—C3108，共 176 卡；各批 verify_quotes 0 不匹配、dupcheck 通过。
- 照录疑误：桥社成立年原文作「1995年」（L33）；巴拉生卒年作「1895—1911年」（L374）；克鲁乔内赫诗《他们知道你》年份作「1994年」（L444）；中文字体正文 1883 年与图 17.30 图注 1895 年不一。均照录待考。
- 跨行断句未拼接：马拉美 1897 首刊句、L101/L179、L189/L372「胜利女神更美丽」、L384/L391「二十种不同字体」、L401/L408 索菲奇姓名、L408/L414 书名、L444/L451 十二篇跨国语言诗、L45/L51 福克建厂句、L51/L53 容克斯 J1 型号。
- 与既有卡同实体者另立带 -ch18 后缀卡（mir-iskusstva-ch18、sergei-diaghilev-ch18 等），避免覆盖。
- 图版法文字样行（L103—L168、L191—L403 中的报纸版式 OCR、L497 等）未取证。

## ch19（第一次世界大战）
- 2 批全部落盘：C3109—C3189，共 81 卡；verify_quotes 0 不匹配、dupcheck 通过。
- 同实体另立 -ch19 后缀卡（frank-brangwyn-ch19、charles-dana-gibson-ch19、james-montgomery-flagg-ch19、howard-chandler-christy-ch19），避免与 ch17/ch18 旧卡覆盖。
- 照录不一：L83 正文「鲁登道夫残疾人基金（Luddendorf Fund）」与图 19.06 图注「卢顿多夫基金」；L75 行末约瑟夫·彭内尔句断开未拼接。
- 工程：render_batch.py 的 CHAPTERS 扩展至 ch37；ch18—ch37 批次目录与 triage.yml 已建于 04-processing/catalog/2026-12-08-chNN-*。

## ch20（苏联）
- 3 批全部落盘：C3190—C3339，共 150 卡；各批 verify_quotes 0 不匹配、dupcheck 通过。
- 照录疑误／不一：奥尔加·罗扎诺瓦生卒年本章作「1886—1981」（ch18 作 1886—1918）；Vkhutemas 关闭段「莫斯科图形学院（Moscow Graphics Institute）和高等建筑学院（Moscow Graphics Institute）」两处英文名重复；《左派艺术》前身句跨行断开。
- 跨行断句未拼接：L61/L63 宣传列车「沿途可／以与人们直接交流」、L65/L73「皇家瓷／器工厂」、L140/L142「申请进入／某一个系」、L172/L174 拉玛诺娃姓名、L231/L233 古姆百货、L235/L237 多波勒特、L241/L248 售货亭广告、L277/L284《左派艺术》、L288/L295 蒙太奇照、L297/L303 森金姓名、L313/L317 儿童文学计划、L317 行首残片。
- 同实体另立 -ch20 后缀卡（simplicissimus-ch20、vladimir-mayakovsky-ch20、kazimir-malevich-ch20、el-lissitzky-ch20 等），避免与 ch18/ch19 旧卡覆盖。
- 图版俄文字样（L54 等）与图注版权行未取证。
- 全库 validate（ch20 收尾时）：错误 3（历史遗留）——ch17 w3 的 person 卡 `beggarstaff-brothers` 与 ch09 w5 的 institution 卡同名，导致 [E008] slug 重复 1 处、[E022] evidence_id 重复 2 处；按用户指示暂不修，待 37 章读完统一处理。警告仍为 5 条书目级空证据表（历史遗留）。ch18 w3 的 C3062 `concept.technique_term` 越界已当场改为 `theory`（卡片与 triage 同步）。

## 第 21 章〈魏玛德国〉（2026-12-08）

- 6 批全部落盘，合计 **296 卡 C3340—C3635**，证据行 309 条；各批 verify_quotes 0 不匹配、dupcheck 通过。
- 修复：落盘后 validate 报 `C3354 fagus-werk work.workshop_building` 越界（workshop_building 属 building），已改 type 为 building 并同步卡/证据/台账/数据文件。
- 同实体撞名另立后缀卡：wassily-kandinsky-ch21、dawes-plan-ch21、siemens-halske-ch21、hans-rudi-erdt-ch21、ernst-neumann-neander-ch21、edmund-rumpler-ch21、catherine-beecher-ch21、gebrauchsgraphik-ch21、ludwig-hohlwein-ch21、julius-klinger-ch21、fritz-hellmut-ehmcke-ch21、owh-hadank-ch21、akzidenz-grotesk-ch21、anna-simons-ch21、edward-johnston-ch21、paul-renner-ch21、kabel-ch21、rudolf-koch-ch21、neue-jugend-ch21、malik-verlag-ch21、wieland-herzfelde-ch21、george-grosz-ch21。
- OCR 疑误照录不改动：格罗皮乌斯 1883—1969；穆赫卒年 L131 作 1986、L160 作 1987；华根菲尔德 L141 作 1889—1949、L180 作 1900—1990；L295 原文作“马克思”（应即马克斯）；L344 原文作“赫内斯”（应即施内克）；L415 原文作“特普朗”（应即特朗普）；L460 原文作“独一无二二”；BMW 成立年本章作 1928；L413 字体取名“黑人”为蓄意种族歧视事件，照录。
- 跨页断行不拼接，仅取行内完整片段：L121/L127、L143、L257/L261、L299/L301、L309/L311、L315/L317、L329、L335/L342、L352/L354、L413/L415、L429/L431、L442/L444、L462/L472。
- 图版字样、版权信息行未取证（21.06—21.27、彩图07—09）。

## 第 22 章〈法国〉（2026-12-08）

- 6 批全部落盘，合计 **199 卡 C3636—C3834**，证据行 199 条；各批 verify_quotes 0 不匹配、dupcheck 通过。
- 修复：w5 落盘后 validate 报 `C3792 / C3801 concept.technique_term` 越界（technique_term 属 term），已改为 `concept.theory` 并同步卡/台账/数据文件。
- 同实体撞名另立后缀卡：andre-mare-ch22、francis-jourdain-ch22、jacques-doucet-ch22、guillaume-apollinaire-ch22、francis-picabia-ch22、tristan-tzara-ch22、adolf-loos-ch22、armand-peugeot-ch22、ettore-bugatti-ch22、louis-charles-breguet-ch22、paul-iribe-ch22、gazette-du-bon-ton-ch22、georges-lepape-ch22、man-ray-ch22、michelin-man-ch22、georges-peignot-ch22。
- OCR 疑误照录不改动：L295 原文作“马克思”（应即马克斯）；L344 原文作“赫内斯”（应即施内克）；L415 原文作“特普朗”（应即特朗普）；L460 原文作“独一无二二”；L269 原文作“毕弗”（Bifur 音译）、L315 原文作“特普朗”；L259 行首残片；L228 原文作 “GeorgeLepape”（缺空格）、“Andre Lurçat 1894—1970”属第 21 章；L91、L106 等人名生卒年不一。
- 跨页断行不拼接，仅取行内完整片段：L23／L24、L84／L90、L257／L259、L299／L301、L313／L315、L319／L321、L442 属第 21 章不适用。
- 图版字样、版权信息行未取证（22.01—22.19、彩图10—15）。

## 第 23 章〈英国 1918—1939〉（2026-12-08）

- 5 批全部落盘，合计 **270 卡 C3835—C4104**，证据行 602 条；各批 verify_quotes 0 不匹配、dupcheck 通过。落盘后全库 validate 仍为错误 3（历史遗留 beggarstaff-brothers）、警告 5（书目级空证据表）。
- 同实体撞名另立后缀卡：design-and-industries-association-ch23、ambrose-heal-ch23、duncan-grant-ch23、vanessa-bell-ch23、william-lethaby-ch23、christine-frederick-ch23、paul-greenhalgh-ch23、francis-bacon-ch23、austin-seven-ch23、frank-brangwyn-ch23、rolls-royce-ch23、bentley-ch23、aston-martin-ch23、william-morris-ch23、omega-workshops-ch23、susie-cooper（无冲突沿用）、eric-gill-ch23、mcknight-kauffer-ch23。
- OCR 疑误照录不改动：L173 “银魅”原文作“喷上银色或采用镀银配件”；L183 “奥斯丁20/奥斯丁7”原文用“奥斯丁”非“奥斯汀”；L219、L175 “生卒不详”原文用全角逗号；L322/L332 桑斯特句跨行；L249 “1924 年”原文带空格；L265/L273 考福尔鸟形跨行；L279 标题行与正文行分离，正文实为 L281。
- 跨页断行不拼接，仅取行内完整片段：L115/L117、L139/L147（Ecko Radio Company 跨行）、L173、L177、L181、L183、L185、L208/L217、L221/L223、L229、L231、L235、L241、L243、L245、L249、L251、L253、L255、L261、L263、L273、L275、L279/L281、L283、L285、L287、L300、L302、L304/L312、L314、L316、L320、L322/L332、L334、L336、L338、L344、L346、L348、L351/L356、L358/L363/L365、L367。
- 图版字样、版权信息行未取证（23.01—23.21、彩图18—19）；L287—L311 字体样张字符块（GILL SANS / TIMES NEW ROMAN 字符集）未逐字取证。
