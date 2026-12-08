# 第 7 章重读·类型边界审查与发现（1.3.17 第四步产出）

**依据**：`ch07/original.md` 全文 + 本轮 162 卡 / 243 证据行 + `_review.yml` 判读结果。

## 一、类型边界：本轮遇到的 7 处灰色地带

1. **civilization vs concept（玛雅）**。第 5 章已有 `maya-civilization`（civilization），本章 L43 只给「最古 + 900 年鼎盛」这一比较判断。本轮不重复立文明卡，改立 `maya-oldest-and-900-peak`（concept）。**边界规则**：文明本体（地理、文字、聚落、技术组合）归 civilization；单一年代或位次判断归 concept。
2. **polity vs concept（镰仓幕府）**。第 5 章已有 `kamakura-shogunate`（polity），本章 L410—L412 讲的是「皇室失权、封建制扩张」。本轮改立 `kamakura-imperial-eclipse`（concept）。**边界规则**：政权本体归 polity（含政体、时段、统治结构）；「权力结构如何变迁」的论断归 concept。
3. **event vs concept（佩里来航 / 锁国）**。锁国令有 1633—1639 的年份区间与明确法令后果，立 event；「二百年锁国致技术落后」是长时段判断，立 concept。**边界规则**：有起讫与直接后果的单次政策行为立 event；跨代后果归 concept。
4. **work vs term（Paccha / 朱印船）**。Paccha 是可制造可灌洒的器物，立 work；朱印船是「经幕府授印方可出海」的船类制度，立 term。**边界规则**：单件或单型器物归 work；以许可制度定义船/货类属者归 term。
5. **publication vs work（家纹书 / 泰米尔语《新约》）**。本章「15 世纪出版的一本家纹书籍」只有册数与年，未给书名，未立 publication，归入既有 `japanese-mon-crests` 的正文；泰米尔语《新约》有书名、语种、译者身份，立 publication。**边界规则**：有书名或可指称题名者立 publication；只有「某类书」的统称不立。
6. **institution vs event（秀吉夺朝鲜印具）**。抢夺印具是有主体、有动作、有交收对象的单次事件，立 event（`hideyoshi-seizure-korean-printing`）；被夺的朝鲜印刷处本身已由旧卡 `korean-metal-type` 覆盖，不另立 institution。**边界规则**：机构被夺、被迁、被毁等「遭遇」立 event，机构本体不重复立卡。
7. **person 与「并列提名」**。本章多处三人以上并列（北斋/广重/写乐、齐本德尔/谢拉顿），若逐人立卡则每人只 1 句且与同句重复。本轮改为观念卡（`ukiyo-e-artists`、`chippendale-sheraton-india`），人名登记 GAPS。**边界规则**：并列提名且无各自独立陈述者，不拆人卡。

## 二、原文疑误与 OCR 边界（照录不改，逐条登记）

| 位置 | 原文 | 问题 | 处理 |
|---|---|---|---|
| L29 | the Asenta kingdom | 通作 Asante / Ashanti | 照录；HINTS 标注 |
| L53 | Paccba、Chicba | 与前文 Urpu 段 Chicba 同指，拼写不一 | 照录；HINTS 标注 |
| L71 | Nahautl | 同章 L43 作 Nahuatl | 照录；HINTS 标注 |
| L137 | Rebbeca Stone Miller | 书目作 Rebecca | 照录；HINTS 标注 |
| L149 | Guatamala | 通作 Guatemala | 照录；HINTS 标注 |
| L490 | Reeser / 书目 Reese；Anant Kakbar / 书目 Kakba | 同人异拼 | 照录；HINTS 标注 |
| L414 | 「$^{2}$」代「座」 | TeX 残留 | 标题读作「座」，引文不含符号 |
| L424→L426 | 「刀剑制」／「165 作的水平」 | 图版页码插入句中断行 | 不拼接；该卡只取 L426 两句 |
| L75—L135 | 古阿曼·波马书影拉丁文 | 图版 OCR | 排除取证 |
| L161—L172 | 拉丁文造船记（Lintrium conficiendorum ratio） | 图版 OCR | 排除取证 |
| L216—L241 | 《海湾圣诗》标题页 | 图版 OCR | 排除取证 |
| L253—L327 | 《独立宣言》全文 | 图版 OCR | 排除取证 |
| L458—L469 | 《伊势物语》书影 | 图版 OCR | 排除取证 |

## 三、结构性发现（工作流第四步）

1. **旧版占句密度是本轮最大的约束**。396 条旧引文覆盖 83 行正文，导致 20 个可指称对象只能进 GAPS（阿克巴、沙贾汗、戴、哈里斯、坎贝尔、帕布洛、梅尔吉奥、莫利纳、世宗、佩里、后阳成、北斋/广重/写乐、朝次郎、加藤景正、谢拉顿等）。**建议**：对 ch07 旧卡做一次「实体析出」：把 `mughal-court-workshops`、`colonial-carpenter-tools` 一类兼记多实体的卡拆开，释放被占用的句子。
2. **旧卡存在「错挂」而非仅「兼记」**。至少三处：L141 的「新大陆第一家印刷企业 / 墨西哥城」句挂在出版社卡；L362 的乌木嵌象牙家具句挂在印欧风格卡；L372 的苏拉特造船句挂在「造船限制」观念卡。这不是粒度问题，而是字段错位，本轮只登记不改。
3. **单证据卡比例创新高（94/162，58%）**。原因是本章正文多「一句一实体」的清单式叙述（印刷商名单、报刊名单、书目名单）。本轮一律照收并判 partial，未硬凑字段。**建议**：为报刊、书目两类设「系列卡」（如「西属美洲报刊 1729—1790」），减少薄卡。
4. **书目节的字段挤压仍在**。19 张文献综述/著作卡中，15 张只有 `bibliographic_boundary` 一格。`validate` 的 W5 警告有 4 张零证据卡属旧账（Nightingale 等），本轮未新增；但书目卡「一格独撑」的结构问题依旧。**建议**：为 bibliographic_only 卡设独立字段剖面。
5. **跨章实体处理已形成固定做法**。玛雅（ch05）、镰仓（ch05）、佩拉尼与史密斯（ch05）、斯托克斯塔德（ch01）四处，本轮全部改挂观念卡或登记 GAPS，没有新建重复实体卡；两次因 slug 撞名（`maya-civilization`、`perani-smith-visual-arts-africa`）在预检中被拦下并改稿，说明预检有效。

## 四、本轮未处理、待裁定

- 旧卡 `inca-urpu-paccha` 是否拆为 Urpu 与 Paccha 两卡（本轮另立 Paccha 专卡，旧卡未动）。
- 旧卡 `mughal-court-workshops` 是否析出阿克巴、贾汉吉尔、沙贾汗三张人物卡。
- 旧卡 `colonial-carpenter-tools` 一类「工具集合卡」是否按斧、镰、挽具拆分。
- 报刊与书目两类是否合并为系列卡。
