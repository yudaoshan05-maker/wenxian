# 第一章 · 第二章　类型适配 · 内容字段适配 · 工作流调整 · 边界审查

- 规则版本：rules 1.3.5（`type-rules.yml` v1.3.5、`domain.yml` v1.3.5）
- 材料：`02-sources/margolin-world-design-history/ch01`（114 行）、`ch02`（274 行）
- 审查工具：`05-scripts/adapt_types.py`（新增）、`adapt.py audit`、`validate.py`（新增 E034）
- 数据快照：2026-12-07

> 本文只记录**做了什么、改了什么、为什么能改、什么没改**。
> 凡需要人判的，一律留在「未动清单」里，不代判、不补写。

---

## 摘要：四步各自的产出

| 步骤 | 做了什么 | 关键数字 |
|---|---|---|
| ① 适配知识元**类型** | 台账与卡的类型/子类对齐受控表，补上检查入口 | 归一 **19** 条（子类 14＋空 type 回填 4＋越界 1）；新增 E034 |
| ② 适配**具体知识元（内容与字段）** | 字段键归一、层违规修正、证据锚点修复 | 字段改名 **22** 处、证据 `field` 同步 **11** 行、层违规 24→**20** |
| ③ **工作流调整** | 新脚本接进门禁、8.4 全序列、幂等复验 | 测试 59→**61** 绿；validate E0/W5；机械通过 |
| ④ **类型边界审查与发现** | 两章 A–F 六组重审 + 跨类字段矩阵 | 两章 A 组 0；6 类有判据无入口；30/40 卡跨类借字段 |

三个数字最能说明这次审查的性质：**受控子类 101 个，实际用到 20 个（19.8%）**；
**40 张本书卡里 30 张存在跨类型借用字段**；**ch01 的证据行 72% 与同表另一行共用同一句引文**。
这三件事都不是"数据脏"，而是**规则与实际用法之间缺了登记**。

---

## 一、自动化适配知识元类型

### 1.1 受控表本身先查出三处问题

| # | 问题 | 证据 | 处置 |
|---|---|---|---|
| 1 | `01-sub-types.md` 的迁移表被一个空行切成两截，第二截没有表头 | 第 45 行空行后直接接 `\| \`term.classification_system\` \|`，Markdown 渲染成正文 | 未改（属排版，改则动规则书正文）。但解析必须容错——已按"逐行取首列反引号"处理 |
| 2 | 迁移表的去向有三种形态，其中「→ `civilization` 类」是**换类**，不是子类别名 | `culture.urban_civilization → civilization`、`work.architecture → building`、`term.concept → concept` | 解析器改为：去向不带点＝换类型（子类清空），并加了 `.__type__` 标记，避免把换类写成 `culture.civilization` 这种不存在的值 |
| 3 | `type-rules.yml` 的 `fields` 与 `02-content-fields.md` 的字段数不同源 | work 声明 8 个键、文档写 20 个字段；term 声明 7、文档写 13 | 未强行对齐。以 `fields` 为**核心下限**，超出者按 8.5 进扩展/通用字段（见第二节） |

第 1 条不是笔误——它让 1.3.1 的迁移表在后半截失去可解析性，这正是台账残留一直没被发现的半个原因。

### 1.2 台账是检查盲区：E018 只查卡，不查台账

`validate.py` 原先只对 `03-knowledge/units/` 做子类校验。**台账 `triage.yml` 从来没被查过。**
于是 1.3.1 的子类迁移只迁了卡，台账里的废除值原样躺了一整天。实测残留：

| 类别 | 条数 | 例子 |
|---|---:|---|
| 台账子类为废除值（迁移表有去向） | 14 | `culture.archaeological_culture`×8、`procedure.metal_casting`×3、`procedure.glassblowing`×2、`procedure.ceramic_forming`×1 |
| 台账子类越界且迁移表无去向 | 1 | `polity.dynasty`（波斯萨珊王朝） |
| 台账 `type` 为空但挂了卡 | 4 | 美索不达米亚／埃及王朝／商朝／折叠家具 |
| 台账 `type` 为空且无卡 | 2 | 中世纪中期／后期（ch03） |
| `merge` 条目 `merged_into` 指向自身 | 6 | 希伯来字母、折叠床、罗马字母、快轮、印章、早期王朝 |
| `merge` 条目 `merged_into` 指不到任何对象 | 4 | 奥贝德碗、腓尼基、音标字母系统×2 |

**为什么这四类能自动改、不构成"编造"**：

- **子类 14 条**：去向逐条抄自 `01-sub-types.md` 的迁移表，脚本从 md 里读，不写死；
- **空 type 4 条**：条目本身 `card` 指向某张卡，说明它就是该卡的准入记录，**类型即卡的受控类型**，回填是抄，不是判；
- **merge 自指 6 条**：同一批里 `card` 相同、且状态不是 merge 的条目**唯一**，它就是归并去处；不唯一的一律跳过；
- **`polity.dynasty` 1 条**：本章称"波斯萨珊王朝"，受控表里对应 `dynasty_state`；已在 `reason` 里写明归一依据与"若日后判为帝国改 empire"。

### 1.3 补上检查入口：E034

```
E034  台账 triage.yml 的 type/sub_type 越界（非空时须在 15 类与受控子类内）
```

只查**非空**值。空 `type` 不报错——ch03 那两条（中世纪中期／后期）确实无法机械判定，报错会把"待判"变成"坏数据"。
配套两个测试固化了这条：`test_triage_uses_only_controlled_values`、`test_migration_table_has_no_leftover_in_triage`。

### 1.4 第一步的结果

- 台账归一 **19** 条（14 子类 + 4 空 type 回填 + 1 越界）；
- `validate.py` E034 归零；
- 仍有 **4** 条 `merge` 去处指不到对象——**未动**：目标条目在台账里不存在（如"奥贝德碗"已被改名为"奥贝德文明"），改名属人的决定。

---

## 二、自动化适配具体知识元（内容与字段）

### 2.1 字段键的三档分布

40 张本书卡共 **441** 个字段块：

| 档 | 块数 | 占比 | 处置 |
|---|---:|---:|---|
| 核心字段（`type-rules.yml` 该类 `fields`） | 263 | 59.6% | — |
| 通用字段（`evidence_basis`，21 卡 6 类共用） | 21 | 4.8% | **新登记**为 `generic_fields` |
| 类型内扩展字段 | 157 | 35.6% | 按 8.5 分档：≥5 进登记、2–4 观察、1 进候选池 |

**这一步最重要的发现不是"有多少越界"，而是"越界里有一半是登记缺失"**：
`evidence_basis` 出现在 work 11、culture 3、civilization 2、place 2、procedure 2、term 1 共 21 张卡里，
却只在 `polity` 的字段组中声明。于是另外 20 张卡每次审查都被算成违规——**规则错，不是卡错**。

处置：`type-rules.yml` 新增顶层 `generic_fields: [evidence_basis]`，
`02-content-fields.md` 新增 §五写明判据（**≥5 张卡且 ≥3 个类型**才可进通用字段）。
审查脚本据此不再重复报同一件事。

### 2.2 跨类型借字段：30/40 张卡

| 借用形态 | 卡数 | 判断 |
|---|---:|---|
| `evidence_basis`（6 类） | 21 | **真问题＝登记缺失**，已登记为通用字段 |
| `structure`（work 借 building） | 3 | **词形撞车**：work 的"结构"指器物构件，building 指建造结构。同名不同义，不合并、不互相借用，已在文档写明 |
| `scope_note`（4 类借 term） | 6 | `scope_note` 本属 `## 来源语境`，term 把它列进字段组才是错的（见 2.3） |
| `period` / `purpose` 等零星 | 6 | 单点，进观察档，不登记 |

`sumer` 一张卡写了 9 个 polity 专有字段（`polity_form`、`territory`、`ruling_structure`、
`social_stratification`、`economic_basis`、`craft_organization`、`technical_innovations`、
`sign_systems`、`capital_or_centers`），**这是第四节要说的类型边界问题**，不是字段问题。

### 2.3 同义键统一：22 处

同一类型里，同一个属性被写成两个键，读数会重复、证据会对不上。统一到受控名，并**同步证据表 `field` 列**：

| 类型 | 旧键 → 受控键 | 涉及卡 |
|---|---|---|
| work | `date` → `year` | 8 |
| work | `maker`、`maker / inventor` → `creator` | 7 |
| procedure | `procedure_name` → `action_name` | 2 |
| procedure | `steps` → `process_steps` | 2 |
| procedure | `products` → `outputs` | 1 |
| procedure | `materials` → `materials_used` | 2 |

**故意不合并的一对**：`provenance`（出土地／流传）与 `collection`（馆藏）。
两者在 `ahiram-sarcophagus`、`indus-seal` 等同卡内并列存在：

> `**provenance**`: 比布鲁斯（Byblos，今黎巴嫩）。　`**collection**`: 本章未载馆藏；图注版权行为 The Art Archive / Alamy。

合并会造出一条"比布鲁斯＝馆藏"的假事实。这正是手册 5.4 第 2 条「一字段一属性」的适用点，也是
这次审查里**机器唯一主动停手**的地方。

### 2.4 手册 5.5「四类移出内容」：违规 24 项，实改 4 项

| 键 | 卡数 | 处置 |
|---|---:|---|
| `name_original` / `name_zh`（person） | 1 卡 2 项 | **已改**：内容与 `aliases` 完全重复（四种写法已在别名里），删块并在 `来源语境` 注明"中译照录、未改写" |
| `source_conflict`（person） | 1 卡 | **已改**：整块移入 `## 评价与争议`，同时修正了它原来引用的 `consensus`（已废字段） |
| `scope_note`（culture/polity/work/publication） | 7 卡 | **未改（ch03 的 6 张）**：内容是"三条边界"，与其 `## 来源语境` 的范围限制部分重叠但不全等，须逐卡合并，属人工细活 |
| `title_original`（work 12、publication 2） | 14 卡 | **未改**，理由见下 |

`title_original` 为什么不能批量迁进 `aliases`——同名字段装着两种东西：

| 卡 | 该字段原文 | 性质 |
|---|---|---|
| `portland-vase` | `Portland Vase。本章同句另称"紫罗兰双耳瓶"。` | **是名称**，该进 aliases |
| `acheulean-handaxe` | `本章无专名，图注作"阿舍利手斧"。` | **是"没有名字"这一陈述**，进 aliases 就变成给对象造了个名字 |

一条规则遇到两种相反的内容，批量迁移必然造错一半。故只报告，交人逐卡判。
（顺带记录一处规则冲突：`type-rules.yml` 把 `title_original`、`creator`、`collection` 列为 work 字段，
而手册 5.5 与 `02-fields.md` §三把它们归为"移出内容"。两份规则书需要一次统一，这不是脚本能定的。）

### 2.5 证据行与字段对不上：3 处

`status.py` 用「卡内字段 − 证据 `field` − 来源沉默」算缺口。名字一歪，就会把**有证据的字段报成无证据**，
同时把**不存在的字段算成已证**。实测 3 处：

| 证据表 | 原 field | 问题 | 处置 |
|---|---|---|---|
| `indus-valley-civilization` | `dating` | 卡里只有 `period` | 改 `period` |
| `indus-valley-civilization` | `polity_note` | 卡里无此字段；引文与 009 是同一句 L158 | **删行**并留注（重复行，不替换） |
| `plow` | `maker` | 卡内已统一为 `creator`，证据只写了前半截 | 改 `creator` |

证据行 409 → **408**。删掉的这 1 行是唯一一次减数，原因写在表尾 `row_removed`。

### 2.6 引文复用：这是内容适配里最大的一笔债

同一张证据表内，"同一句引文被多行共用"的行数：

| 章 | 证据表 | 行数 | 复用行 | 不同引文 | 复用率 |
|---|---:|---:|---:|---:|---:|
| ch01 | 10 | 97 | 70 | — | **72%** |
| ch02 | 23 | 235 | 113 | — | **48%** |
| ch03 | 7 | 73 | 50 | — | 68% |

极端例子：`la-tene-culture` 12 行只有 **1 句**引文；`holmgaard-bow` 8 行只有 1 句；
`hallstatt-culture` 12 行只有 2 句。这说明这些表是**按原文"行"填的，不是按"陈述"填的**——
一句原文覆盖一整行，就把该行的所有字段都登记成"已证"。

这不是格式错，是**证据强度虚高**：它让 408 行看起来齐备，实际能支撑单字段判断的远少于此数。
1.3.4 的五卡试点已经用判读证明过一次（40 行里 4 行"一行背两句"→ 3 张卡停在 unverified），
此处是同一件事的规模化版本。

**处置：只登记，不改写。** 逐行重切引文要回原文读每一句，属语义判读，不是脚本能做的。
已把这笔债写进审查报告 F8 组，作为后续判读的排序依据。

---

## 三、自动化适配工作流调整

### 3.1 新增一个固定步骤（手册 8.4 序列插入）

`adapt.py audit` 之后、登记证据之前，插入 3b：

```bash
python 05-scripts/adapt_types.py --check    # 只报告
python 05-scripts/adapt_types.py --apply    # 只做可复算归一
```

`check_pipeline.py` 已把它接成第 2 步机械检查，硬错即非零：

```
· 格式校验：通过
· 类型与字段适配：无硬错
```

**为什么要单独一个脚本而不是塞进 validate**：两边关注点不同。
validate 判"格式是否合法"（枚举、列数、谓词域），adapt_types 判"账实是否相符"（台账与卡同不同型、
证据字段在卡里有没有锚点）。后者每一条都要跨两个文件比对，塞进 validate 会让错误码爆炸。

### 3.2 `--apply` 的边界：只做三件事

1. 按 `01-sub-types.md` 迁移表归一子类（去向从 md 读）；
2. 台账 `type` 空且挂卡 → 从卡回填；
3. 同一属性的两个键统一到受控名，并同步证据表 `field`。

**不做**：判类型、合并近义字段、跨节搬内容、改 `title_original`、删台账条目。
`--apply` 第二次运行的动作数 = **0**（幂等已验）。

### 3.3 8.4 全序列实跑

| 步骤 | 结果 |
|---|---|
| `status.py` | unverified 44 / source_backed 2；与卡上现值不一致 **0**；正文字段无证据 32 处 |
| `index.py` | 本书 40 / 非本书 6 |
| `graph.py` | 边 30（supported 3 / pending 27）· 缺镜像 0 · 悬空 0 · 节点 46 |
| `structure_build.py` | Topic 0（未达 20 KU 门槛）· axes 17 |
| `unittest` | **61 绿**（原 59，加 2 条台账子类测试） |
| `validate.py` | **E 0 / W 5**（5 张书目级卡，W006 提示级） |
| `check_pipeline.py` | 机械通过 |

### 3.4 台账刷新幂等复验（这是工作流调整最容易出事的一步）

`adapt.py triage --workdir` 会重建台账。重建若抹掉人工裁定，前面所有归一都白做。
两章各刷一次，逐字段比对：

| 批次 | 条数 | id 集合 | `type`/`sub_type`/`status`/`reason`/`merged_into`/`card`/`role`/`admission` 差异 |
|---|---:|---|---:|
| ch01 | 18 → 18 | 同 | **0** |
| ch02 | 169 → 169 | 同 | **0** |
| ch03 | 81 → 81 | 同 | 0（含 C047 归一后不回退） |

---

## 四、类型边界审查与发现

### 4.1 两章 A–F 六组重审

| 组 | 查什么 | ch01 | ch02 | 说明 |
|---|---|---:|---:|---|
| A 台账结构 | id 撞号、缺号、reject 无 reason | 0 | 0 | 结构干净 |
| B 判型边界 | 分数离门槛多近 | 0 | **6** | 见 4.3 |
| C 抽取边界 | 后缀在复合词内部命中 | 1 | 0 | 托姆森 13 字无括注 |
| D 证据边界 | 图号是否真指名 | 2 | 8 | 图注缺行 |
| E 同指边界 | 同词族是否同物 | 0 | **32** | 见 4.4 |
| F 类型可达性 | 0 采纳是判错还是抽不到 | **11** | **9** | 见 4.2 |

### 4.2 六类有判据、无抽取入口

`family`、`civilization`、`building`、`archive`、`concept`、`event` —— 这六类在 `EXTRACT_RULES`
里没有入口，**候选池里永远不会出现它们，采纳数必然为 0**。这不是判错，是抽不到。

后果是可量化的：**15 类里本书只用了 9 类**（work 13、term 7、polity 5、culture 5、civilization 2、person 2、place 2、procedure 3、publication 1）。
`event` 尤其可惜——ch02 有现成样本（秦始皇统一文字、波斯征服巴比伦），却因为无入口一条都没进池。

### 4.3 六条判型贴门槛（ch02）

| 对象 | 判型 | 分数 | 风险 |
|---|---|---:|---|
| 皂石雕刻 | work | 4 | **正好等于门槛**，再少一个信号就翻 reject |
| 印度河流域 | place | 7 | 与次优差距不足 |
| 第一艘战船 | work | 7 | 同上 |
| 腓尼基三排桨座战船 | work | 7 | 同上 |
| 证明印度河流域 | place | 7 | 同上（且是抽取碎片） |
| 镂空雕刻 | person | 6 | **判型明显错**（工艺被当成人物） |

最后一条是唯一确凿的判型错误；前五条是"分数不够稳"，属于词表问题而非裁定问题。

### 4.4 同指边界：32 条，29 条已处置，3 条未处置

32 条里，26 条已由人合并、3 条已分建两卡（1.3.5 新增这条判据——此前只认 merge，
把已建成的成对卡当未处置，E 组虚高）。真正未处置的只剩 3 条：

1. 「楔形文字」↔「埃及象形文字」——已分建两卡，但台账层面无处置记录；
2. 「象形文字」↔「埃及象形文字」——`埃及象形文字`（C129）仍 `defer`；
3. 「丰收者陶罐」↔「卡马瑞斯陶罐」——两条都 `defer`，无卡。

第 2 条其实是 1.3.4 已经判过的：象形文字卡正文写明"本卡按书写原理建，不并埃及实例"。
**卡判了，台账没跟上**——这是同一种病的又一例：结论写在一个地方，账目记在另一个地方。

### 4.5 本次最值得报告的一条发现：civilization 与 polity 的字段组是同一套

`sumer` 一张文明卡，写了 9 个政治体专有字段；`indus-valley-civilization` 借了 culture 的 5 个
（`culture_name`、`type_site`、`geographic_range`、`diagnostic_assemblage`、`production_technique`）。

这说明：**"文明"在写作实践中被当成"有国家形态的政治体 + 考古学文化遗产"的合体**。
手册 4.1 给 civlization 的判据是「已进入国家阶段的最大社会文化单位」——这个判据
在字段层没有独立表达，于是写卡的人只能二选一：要么按 polity 填（丢文化面），要么按 culture 填（丢制度面）。

这条发现无法靠"补子类"解决，它要求 `02-content-fields.md` 给 civilization 一套
**自己的复合字段组**（时段／地理／国家形态／文字／聚落体系／技术组合／终结方式），
而现在的 `type-rules.yml` 只声明了 7 个，其中 3 个是 polity 的老名字。
**这是需要你裁定的一条规则改动，我没有动。**

---

## 五、没有做的事（以及为什么）

| # | 事项 | 为什么不动 |
|---|---|---|
| 1 | `title_original` 14 卡迁入 aliases | 同名字段装两种内容（名称／"无名称"的陈述），批量迁必错一半 |
| 2 | `scope_note` 6 卡（ch03）迁入来源语境 | 与已有"范围限制"部分重叠，须逐卡合并，属人工细活 |
| 3 | 4 条 `merge` 去处指不到对象 | 目标已改名，改名是人的决定 |
| 4 | `work.transport`（7 对象，已过 ≥5 门槛）转正 | 转正即改受控表，须一句明确指令 |
| 5 | 235 行"一句引文背多字段"重切 | 需回原文逐句读，属语义判读 |
| 6 | civilization 字段组重建 | 见 4.5，规则改动 |
| 7 | `埃及象形文字` / `丰收者陶罐` / `卡马瑞斯陶罐` 三条同指裁定 | 建卡或合并，属准入裁定 |
| 8 | ch03 的 C008/C009（中世纪中期/后期，`type` 空） | 无卡可回填，须人判类型 |

---

## 六、复现

```bash
cd C:/Users/xue/Desktop/知识库/my-agent

# 类型与字段适配（只报告 / 归一）
python 05-scripts/adapt_types.py --check
python 05-scripts/adapt_types.py --apply        # 幂等：第二次为 0 动作

# 两章边界审查
python 05-scripts/adapt.py audit --workdir 2026-12-07-史前时代
python 05-scripts/adapt.py audit --workdir 2026-12-07-早期文明

# 派生与门禁
python 05-scripts/status.py && python 05-scripts/index.py && python 05-scripts/graph.py
python 05-scripts/structure_build.py
python -m unittest discover -s 05-scripts -q
python 05-scripts/validate.py
python 05-scripts/check_pipeline.py
```

产物：`04-processing/reports/_type-field-audit.md`（审查全文）、
两章 `boundary-audit.md`（已重生成）。
