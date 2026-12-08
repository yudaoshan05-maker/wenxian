# 第 6 章逐小节精读裁定（1.3.12）

> 章：〈欧洲文艺复兴与奥斯曼帝国（1200—1750）〉
> 原文：`02-sources/margolin-world-design-history/ch06/original.md`（760 行，原始 OCR 照录）
> 工作流：四步（类型/字段适配 → 具体知识元 → 工作流调整 → 边界审查与发现）
> 第 1 步提案见 `ch06-type-field-adaptation.md`。本文件是第 2 步的**人工裁定清单**，
> 脚本只排版，台账 `triage.yml` 才是裁定。

## 一、起点与本章特点

1. 本章是前六章里最长的一章（760 行 / 60841 字），主线是**印刷术与出版业**，
   次线是**宫廷/国家制造体系**与**奥斯曼工艺**。与 ch05 的中国印刷、ch04 的
   抄写工坊形成直接对照。
2. **图版页书影 OCR 不是正文**：L212–294、L318–358、L364–411、L429–509、
   L519–552、L567–571、L698–704 是拉丁文/法文/英文印刷品书影的 OCR 残文，
   另有多处 `![](images/...)`、图注、版权行。全部**排除取证**，不据其辨认书名、
   年代或作者。图注只在 `context` 里作「图版指认」，不计入证据表。
3. 三处 OCR 残句（L45、L72、L296）与三处断句跨行（L101→L106、L176→L178、
   L318→L360、L651→L653、L693→L704）照录不拼接；取证只取**同一行内的连续片段**。
4. ch06 未经过 `ch1-5/optimize_md.py` 处理，标题保留 `## 10) · 简介`、正文保留
   `元元` 类 OCR 原貌。不擅自规范化，避免引文与原文错位。
5. **字段口径本轮收紧**：每张卡只用 `type-rules.yml` 的受控字段，每个字段至少
   一条逐字证据行；细节写进 `desc`，不写未落行的论断。目标是本轮**零新增
   扩展字段键、零「整字段无证据行」**。历史 10 个 ≥5 次扩展键仍待裁定，本轮不动。

## 二、逐节裁定（新增对象）

### 简介（L7–L37）
- **建 4 张**：`renaissance-continuity-debate`（非断裂说，L7/L9/L15）、
  `bacon-mechanical-arts`（培根与机械艺术观，L21/L23）、
  `galileo-scaling-theory`（比例问题与木梁数学分析，L27/L29）、
  `petty-division-of-labor`（佩蒂与劳动分工早于工厂系统，L31/L33）。
- **不建卡**：L11 火药/加农炮/火枪清单（本章只列名，无器物形制，端点不成立）；
  L13 帝国主义与贸易机遇（论断宏观、无设计史端点，归 `context`）；
  L19 神学影响减弱（一句判断，无 ≥3 字段可落证）；
  L23《伟大的复兴》、L27 拉梅利与荣卡两本机械书（**只有一处书目句 + 一处评述**，
  按门槛不足 3 字段，登记为文献候选，不建卡）；
  L35 梅蒂奇家族、L37 农民自制器物与铁匠木匠（各一处，作 `context`）。
- 培根/伽利略/佩蒂三人**不单独建人物卡**：本章给的是他们的论断，不是生平与设计实践；
  归 `concept` 更贴 `endpoint`。这与 ch04 对加扎利的处理一致。

### 意大利 · 工坊与素描（L39–L87）
- **建 5 张**：`disegno-concept`（L41/L43/L47/L49）、
  `verrocchio-candlestick`（L53/L55，`sub_type` 留空进 work.lighting 池）、
  `leonardo-workshop-role`（L64/L66/L68/L70/L72）、
  `cassone-chest`（L74）、`venetian-arsenal-production`（L80/L82，
  `sub_type` 留空进 procedure.shipbuilding 池）。
- **另建 1 张**：`murano-glass-industry`（L76/L78，`institution.workshop`）。
- **不建卡**：L41 瓦萨里、阿尔贝蒂、L43 汉兰达（理论家各一处，论点已并入 disegno）；
  L51 佛罗伦萨喷泉/火炬台/角灯清单（无具体器物端点）；
  L57 皮斯托亚主教陵墓、克里昂雕塑（本章只列委托名，无作品描述）；
  L64 波拉约洛、斯福尔扎、L68 宫廷庆典、L70 纺织机器与剪毛机（各一处、
  无 ≥2 独立可引句成对支撑）；L80 老/新军械厂的年份单列（并入军械厂卡字段）；
  L86 图 6.02 飞机螺旋桨草图（图版，排除）。

### 葡萄牙和西班牙（L89–L106）
- **建 3 张**：`caravel`（L95）、`carrack`（L97）、`vargueno-cabinet`（L101）。
  前两张 `sub_type` 留空进 work.transport 池。
- **降为 hold：`sillon-frailero-chair`（修士椅）**。核对原文后修正：L106 只有
  「折叠椅，即修士椅（sillón frailero）上，设计师采用了皮质靠背和坐垫。」
  这一句，且是跨图注的残句；L101 只补「西班牙家居设计师还深入探索了皮革的应用」。
  两处独立句凑不满 ≥3 个可落证字段，按建卡门槛**不建卡**，把皮革应用写入
  `vargueno-cabinet` 的 `context`。这是精读复核后的收窄，不是漏建。
- **不建卡**：L91 1291 年桨帆船沿非洲西海岸航行（单次事件、无结果，端点不成立）；
  L93 葡萄牙航海与果阿/锡兰/东非前哨站（地缘扩张叙述，无设计史端点）；
  L99 哥伦布 1492 登陆（事件但未涉及设计）；
  L101 穆迪哈尔人镶嵌工艺（风格描述一句，作 vargueño 的 `context`）。
- **注意**：L101 末尾「特别是在一种典型的木质」与 L106「折叠椅，即修士椅…」
  跨图注断句，取证各取行内连续片段，**不拼接复原**。

### 荷兰（L108–L112）
- **建 2 张**：`dutch-east-india-company`（L110）、`fluyt`（L110，留空进 work.transport 池）。
- **不建卡**：L112「从贸易到生产的转型」（宏观论断，作 `context`）；
  L110 维米尔室内油画（仅作风格旁证，不是本章对象）。

### 法国（L114–L136）
- **建 3 张**：`cellini-salt-cellar`（L118/L120）、
  `colbert-state-manufacturing`（L122/L126，`concept.ideology`）、
  `gobelins-manufactory`（L128/L130）、`boulle-style`（L134，`term.style_term`）。
- **不建卡**：L116 弗朗西斯一世与皇家工厂（一处，作 gobelins 的 `context`）；
  L118 塞里尼（人物事迹只一段，且重点是盐罐这一器物）；
  L122/L126 科博特**不建人物卡**（person 受控子类无「财政官僚」，
  见 `person.official.md` 池；改用 `concept` 记制度，人物写进 `context`）；
  L128 勒·布朗、L130 方丹《新研究》、L136 布勒图录（各一处，作 `context`）；
  L134 布勒本人（与风格卡重复指，不另建）。

### 英国（L138–L162）
- **建 4 张**：`english-wool-domestic-industry`（L144/L146）、
  `british-east-india-company`（L148）、`nonesuch-chest`（L154）、
  `drawer-chest-tallboys`（L158）。
- **不建卡**：L140 诺丁汉/布里斯托/伯明翰城市化（地名清单）；
  L152 议会权力与社会流动性（论断重要但本章无 ≥3 字段落证，作 `context`）；
  L156 百褶裙式椅/软垫扶手椅/伸缩桌、L160 卧椅与书写桌、L162 加瑞特·简森
  （各一处，合并进抽屉柜卡的 `context`，不逐件建卡）；
  **特别区分**：英国东印度公司（1600）与荷兰东印度公司（1602）是两个实体，
  分卡不合并，`distinction` 写清成立年份与授权方。

### 印刷业与文艺复兴理念的传播 · 德国（L164–L210）
- **建 6 张**：`gutenberg-movable-type`（L168/L176/L180，`procedure.printing`）、
  `gutenberg-bible`（L188/L190）、`intaglio-printmaking`（L194/L196）、
  `nuremberg-chronicle`（L202）、`koberger-firm`（L202）、
  `luther-ninety-five-theses`（L206，`event.reform`）。
  另在「字体与出版」节建 `roman-type-sweynheym-pannartz`（L312/L314）。
- **降为 hold：`fust-schoeffer-partnership`**。复核后修正：L188 只有两句、
  L192 是书目清单，用 `institution` 受控字段凑不满 4 个不重复的锚点；
  若硬建会与 `gutenberg-bible` 大量复用同一引文。改为把「第一家合伙公司」
  与福斯特/舍弗的出版书目写入 `gutenberg-bible` 的 `publisher` 与 `desc`。
- **不建卡**：L170 扑克牌/祷告画/木刻书籍（并入活字印刷卡的 `context`）；
  L172 行会分工与市场需求三点（一句群，作 `context`）；
  L174 瓦尔德福格尔、科斯特（活字印刷前史人物，各一处）；
  L182 赎罪券、L184–L186 古腾堡借款与诉讼（事件链但无设计端点，
  并入古腾堡圣经卡的 `context`）；L190 红字印刷 rubrication（术语一处，
  作 `context`）；L200 皮菲斯特木版印刷（一处）；
  L204「样本/模型如美术编辑」**本轮建 `concept` 卡**？——裁定 **不建**：
  这是本章的比喻性论断，只有一处，且无独立术语端点；
  L208/L210 克拉纳赫工坊（一处群，作路德事件卡 `context`）。
- **跨章接口**：L168「活字印刷术起源于大约1045年的中国」与 ch05 中国印刷卡
  构成 `derived_from` 候选，但同书同 `independence_group`，只能记 pending 边，
  不升 `supported`。

### 意大利 / 法国 / 英国 / 低地 · 字体与出版（L296–L604）
- **建 8 张**：`roman-type-sweynheym-pannartz`（L312/L314）、
  `jenson-roman-type`（L360）、`aldine-press`（L362）、
  `italic-type-griffo`（L369）、`hypnerotomachia-poliphili`（L371/L415）、
  `tory-champ-fleury`（L425/L511）、`romain-du-roi`（L554）、
  `printing-entrepreneur`（L595/L597）、`london-gazette`（L603）。
- **不建卡**：L298 丢勒、L300《度量的艺术》（人物与书各一处，且重点是造字体系
  一句，归 `context`）；L306 弗罗本、欧普瑞纳斯、L308 霍尔拜因标题页装饰与
  《死亡之舞》（各一处）；L316 佛罗伦萨书法学校与辛尼巴蒂（一处）；
  L318 简森身世（其字模成就已由 jenson-roman-type 承载，不另建人物卡）；
  L413 海豚与锚徽章、L417 拉特多特标题页/字体样表/欧几里得图解（一项一段，
  端点分散）；L421 亨利·艾斯提艾尼、L513 加拉蒙蒂与 Grec du Roi、
  L558 卡克斯顿、L573 卡克斯顿出版目录、L577 普拉丁多语种《圣经》、
  L579 塞邦/乐贝/格兰荣、L581 艾尔塞维尔家族与万·迪克、L587 嘉顿、
  L589 松奇诺/鲍姆博格、L591 Vaybertayts、L601 菲尔字体、
  L603《通告》《新闻周报》（**人名/书名/字体名密集但每处仅一两句**，
  按门槛不单独建卡，全部登记为「待后续章节复现再建」）。
- **理由写明**：本章后半是**编年式名录**，不是论证式叙述。把每个名字都建卡
  会造出一批只有 1 条证据的空壳卡，违背建卡门槛。宁可少建、留痕。

### 后续进展（L593–L605）
- 建 `printing-entrepreneur`、`london-gazette` 两张（见上）。
- L599 梅格思「17 世纪相对平静」、L605 公共辩论与中产阶级（各一句，作 `context`）。

### 奥斯曼帝国（L607–L712）
- **建 8 张**：`ottoman-empire`（L609/L611/L619，`polity.empire`）、
  `topkapi-palace`（L615，`building.palace`）、`ehl-i-hiref`（L621/L623）、
  `saz-style`（L625，`term.style_term`）、`iznik-tiles`（L629，`procedure.ceramic`）、
  `tughra`（L669/L675，`term.script`）、`muteferrika-press`（L683/L687）、
  `utility-of-printing`（L685）。
- **不建卡**：L611 穆罕默德二世、L617 巴耶济德二世/塞利姆一世/L619 苏莱曼
  （人物归并进政体与机构卡的 `context`）；L615 泰姬陵/凡尔赛宫类比
  （跨章比较，作 `context`）；L625 沙阿·库鲁与卡拉·梅米（各一处）；
  L635 土耳其洛可可、L639 murassa 宝石镶嵌、L641 苏雷曼尼亚火盆、
  L645 亚塔安弯刀、L651 大土耳其射石炮、L653 托普哈内铸造厂、
  L655 地中海轻帆船、L661 奥斯曼海军军械厂、L663 皇家海军工程学校、
  L667 迪瓦尼/Riq'a Diwani/Jeli Diwani、L677 rumi 图案、L679 那卡斯·奥斯曼、
  L691 Kitab salat al-sawa'i、L693 梅蒂奇出版社与格兰荣、L704《阿拉伯语字母表》、
  L712 扎克希尔（**每项仅一处独立可引句**，登记 hold，不建卡）。
- **注意**：`ottoman-light-galley` 已进 work.transport 池，但**本轮不建卡**，
  池中该条记为「候选对象」而非「已落盘卡」。

### 文献综述 / 著作 / 论文 / 网络资料（L708–L760）
- **建 6 张文献卡**（`publication.monograph`，`role=reference`）：
  梅格斯《平面设计史》、斯坦伯格《印刷业五百年》、厄普代克《印刷字体历史…》、
  佩西《世界文明中的科技》、卢西·史密斯《家具简史》、亚德尼《希伯来手稿》。
- 其余十余种书目（科尔、威廉姆斯、加卢齐、黑德里克、斯托克斯塔德、霍尔、
  克兰兹伯格、珀塞尔、查普尔、韦尔奇、塞里尼自传、兰恩论文、伊斯兰科技史网站）
  **不建卡**：本章书目行只有一条，按前五章同一尺度登记为文献边界候选，
  待后续章节复现或用户裁定再补。

## 三、不建卡的 hold 处置

| 类别 | 数量级 | 判据 | 处置 |
|---|---|---|---|
| 图版页书影 OCR | 约 250 行 | 不是马格林叙述，语义不可判 | 照录原文，排除取证，不建卡 |
| 编年式名录人名/书名/字体名 | 约 40 处 | 每处 ≤1 独立可引句，<3 字段 | 登记 hold，写进相关卡的 `context` |
| 宏观论断（帝国主义、转型、神学影响） | 约 8 处 | 无设计史端点 | 作 `context`，不建卡 |
| OCR 残句 / 跨图注断句 | 约 7 处 | 原文缺失，不可复原 | 照录，不取证、不拼接 |

所有 hold 都是**不删只标**：候选对象留在判断清单与池文件里，可复活。

## 四、引文核对

每批数据文件写完后跑 `python 05-scripts/verify_quotes.py <file>`，
逐条按 `source_span` 的行号在 `ch06/original.md` 做子串匹配；不匹配即回原文修数据，
**不改原文**。全批次汇总见 `ch06-boundary-review.md`（第 4 步）。
本轮引文一律取**同一行内的连续片段**，杜绝 ch02/ch03 出现过的跨句拼接。

## 五、字段适配与证据判读（本轮后续补记）

- 字段适配提案见 `ch06-type-field-adaptation.md`；实际落盘后由 `adapt_types.py --check`
  复核「零新增扩展键」是否兑现。
- 证据判读：生成「字段陈述 ↔ 引文」对照表 → 人工逐行裁定 → `_review.yml` →
  `status.py --fix` 派生。不批量填 confirmed，错配留 partial。
- 边界审查发现见 `ch06-boundary-review.md`。
