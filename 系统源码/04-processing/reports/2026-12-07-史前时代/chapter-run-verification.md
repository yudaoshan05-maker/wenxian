# 第一章端到端复核 · 与手册 8.3 逐条对照

> 目的：不写新结论，只验证"按手册跑一章"能不能跑通、跑出来的东西是不是手册要求的东西。
> 输入：`02-sources/margolin-world-design-history/ch01/original.md`（114 行 / 9,324 字）
> 口径：《知识蒸馏系统搭建手册》8.1–8.5、3.1、4.3、5.2、6.1、6.4、7.1、第十四节
> 执行：2026-12-07 · rules 1.3.0 → 1.3.1（跑完另做一遍自验证 → 1.3.2，见第六节）
> 纪律：本轮**不新建卡、不改判类型、不动证据引文**。只修规则、来源、台账与脚本。

## 一、九步实跑结果

| # | 手册步骤 | 应然 | 实然 | 判定 |
|---|---|---|---|---|
| 1 | 登记来源 | registry 有 work_id / independence_group / status；未登记不受理 | 3 章已登、口径可复算；但有 **16 条 doc_id 错指本书**、5 个来源未登记 | **修** |
| 2 | 检查转写 | 覆盖 + 收尾与登记一致 | `verify_fullmd.py` 3/3 通过，114 行 / 9,324 字与 registry 一致 | 过 |
| 3 | 阅读提炼 | 逐段读 → 消歧 → 角色/类型/准入 → 分类账记 admit/reject/pending | 10 张卡成立；但 **ch01 分类账不存在**，10 张卡无 admit 记录；脚本只召回 19 个对象中的 9 个 | **修** |
| 4 | 登记证据 | 9 列、逐字引文、span 格式 | 369 行全 9 列，ku_id / span / id 格式全合规 | 过 |
| 5 | 语义判读 | `_review.yml` 行级、`_claim_reviews.jsonl` 陈述级 | 只判读 12 / 369（3%），且集中在 2 张示范卡 | **未做**（人工） |
| 6 | 状态派生 | 陈述→证据→字段→整卡取最低；不手填 | 42 张全 `unverified`，与"支持未核准"完全一致 | 过 |
| 7 | 重建派生 | index → graph → structure | 跑通；此前 3 个派生物过期（已重建） | 过 |
| 8 | 检查 | unittest → check_pipeline | `validate` E0/W5；`check_pipeline` 机械通过；**unittest 此前为 0** | **修** |
| 9 | 知识发现 | 攒够 20 个新 KU 才触发 | 本书主库 **10** 张，未达线；Topic 0 是"未触发"而非"漏做" | 未触发 |

**结论**：机械链路（1、2、4、6、7、8）走通；语义链路（3 的裁定、5）没走。
第 3 步是**半通**——卡建出来了，但"怎么裁定的"没有留痕，这正是本轮最大的结构性缺口。

## 二、跑出来的九个问题

### P1 · 分类账断了两章（严重：高）

手册 619 行检查点要求"分类账记录 admit / pending / reject"。实际 `catalog/` 下只有
第 3 章一批台账，第 1、2 章的 36 张卡是"直接建的卡"。

根因不只是漏做：`build_triage()` 每次从 `candidates.json` 重建台账，**凡脚本没抽到的对象一律丢弃**。
第一章是散文体，脚本只抽到 9 个，人工读到并建卡的 10 个对象无处安放——写进台账也会被下一次
重跑抹掉。所以当年干脆没写。

处置：**本次只复核第 1 章，只补第 1 章台账（18 条）**；修 `build_triage`，人工补录条目与人工判定的
type 一律保留；`cards_from_source` 改用 doc_id + 章号对账，不再找已废除的 `evidence_ref`。
断言固化在 `test_triage.py`。

第 2 章台账**没补**。过程中一度对第 2 章跑了抽取并生成 125 条台账，属超范围动作，
已整批撤到 `04-processing/_withdrawn/`，不进 `catalog/`、不进 `ledger.yml`。
第 2 章 19 张卡仍在隔离区、仍无 admit 记录，欠账记在 `compliance-ledger.md` 第 6b 项。

### P2 · 受控子类是两套表（严重：高）

`01-sub-types.md` 声称"机器事实源是 `type-rules.yml`，两者必须一致，E018 会比对"。
实测两文件各是一套命名，且 `procedure` 段有重复条目；E018 只比"卡片 vs yml"，从没比过两表。

处置：以 md 为准重建 yml 的 sub_types（15 类 101 个值）；E018 补上 md↔yml 的一半；
11 张卡归一，其中 5 张**留空进池**（受控表确实没有对应值，不造新值）。
见 `01-evolution.md` §1.3.1 与 `pools/candidate-fields/`。

### P3 · 16 条来源声称出自一本它们没引过的书（严重：高）

6 张信息图表史旧卡的 `doc_id` 被 1.3.0 迁移统一改成 `margolin-world-design-history`，
而 citation 是 Wikipedia / Nightingale 1858 / Rendgen 2019 / Ministère 1884 / Cheysson / Gilks 1866。
E020 只查"doc_id 是否登记"，查不出"citation 与 doc_id 不是一回事"。

处置：16 条按 citation 归位；registry 补登 5 个来源（3 个 Wikipedia 页面共用
`independence_group: web_wikipedia`）；新增 **E033**：citation 与 doc_id 来源零重合即报错。

### P4 · 元数据清单有两份（严重：中）

`domain.yml` 的 required_fields 还是 1.3.0 前的 12 项（含 `consensus`/`source_count`/`version`），
与 `02-fields.md` 的 14 项冲突；`validate.py` 硬编码只查 6 项，两份清单都没真正生效。

处置：domain 改为 14 项表的 6 必填 + 8 可选；validate 改读 domain，不再硬编码。

### P5 · 脚本自身两处路径错（严重：中）

- `skeleton` 仍去 `reports/<批次>/triage.yml` 找台账，而 1.3.0 已挪到 `catalog/` → 命令必然失败；
- `cards_from_source` 找已废除的 `sources[].evidence_ref.source_file` → "已建卡：无"永远为空。

两处都修，后者改为 doc_id + 章号匹配。

### P6 · 书目级卡被当成缺陷（严重：低）

5 张卡的全部来源都是 `bibliographic_only`（正文未入机），证据表 0 行是**预期**。
W001 把它们报成"缺证据"，等于要求人给一本没到手的书编引文。

处置：W001 收窄为"有可引来源但没有证据"；书目级卡改报 **W006**（提示级）。

### P7 · unittest 为 0（严重：中）

手册 8.4 明确要求 `python -m unittest discover -s 05-scripts -q`，此前一个测试都没有。
"机械通过"因此没有任何回归保护——这次改子类表、改 doc_id，全靠肉眼核对。

处置：6 个测试文件、50 个用例，全绿。断言的是规则本身（派生、9 列、domain/range、
两表一致、来源口径、索引新鲜度），不是某张卡的值。

### P8 · 抽取召回在散文体章节骤降（严重：低 / 已知边界）

ch01 候选 9 条（采纳 2），ch02 111 条（采纳 74）。同一脚本、同一规则，差 12 倍。
原因是 ch01 是叙述体，缺少"××文化""××工坊"这类后缀锚点。19 个人工对象里脚本只覆盖 9 个。

不是故障，是"脚本不判语义"的正常表现。处置：台账 `meta.note` 记下召回数字，
让"脚本召回 9 / 人工补 10"可复核；不改抽取规则去硬凑（那会把噪声也放进来）。

### P9 · 主库 16 张里有 6 张不是本书（严重：中）

`index.py` 只分"主库/隔离"，不分作品。6 张信息图表史旧卡混在主库，使"20 张门槛"虚高。

处置：`index.py` 增 `by_work`，现在报 **本书 36（主库 10 + 隔离 26）、其他来源 6**。
不改任何卡的归属——去留要用户定，脚本不替人做这个决定。

## 三、本轮改动清单

| 文件 | 动作 |
|---|---|
| `01-rules/type-rules.yml` | 重建 sub_types（101 值）、去重复 version 键、版本 1.3.1 |
| `01-rules/domain.yml` | required/optional 改为 14 项口径 |
| `01-rules/01-sub-types.md` | 废除表补 7 类旧值；存量核对段改写 |
| `01-rules/02-fields.md` | sub_type 覆盖 42/42 → 37/42；status 改 42/42 |
| `01-rules/01-evolution.md` | 追加 §1.3.1（九项实录） |
| `01-rules/07-pipeline.md` | 第 8 步补 unittest（手册顺序） |
| `01-rules/08-quality.md` | 错误码补 E033/W006；命令表补 unittest |
| `05-scripts/validate.py` | E018 补 md↔yml；新增 E033；W001/W006 分流；E002/E005 读 domain |
| `05-scripts/adapt.py` | skeleton 路径；cards_from_source 口径；台账保留人工条目与人工类型；figures 类型 |
| `05-scripts/index.py` | 增 by_work（本书 / 其他来源） |
| `05-scripts/test_*.py` | 新增 6 个测试文件（50 用例） |
| `05-scripts/migrate_subtypes_1_3_1.py` | 新增一次性迁移（留痕可复核） |
| `05-scripts/fix_source_docids.py` | 新增一次性迁移（留痕可复核） |
| `02-sources/registry.yml` | 补登 5 个来源 |
| `04-processing/catalog/2026-12-07-史前时代/triage.yml` | 新建（18 条） |
| `04-processing/_withdrawn/` | 撤出的第 2 章批次（超范围产物，仅留痕） |
| `04-processing/catalog/_cardlink-debt.yml` | 新建：台账↔卡断链棘轮清单（第 3 章 7 条，本次不动） |
| `04-processing/catalog/2026-12-07-史前时代/triage.yml` | 10 条 build 回填 `card`；2 条 surface 改正（候姆皋弓 / 绳文陶制炊具） |
| `05-scripts/test_triage.py` | +2 断言（build→卡、卡→台账），用例 50 → 56 |
| `04-processing/pools/candidate-fields/*.md` | 新建 3 个缺口登记 |
| `03-knowledge/units/**` | 11 张卡 sub_type 归一；6 张卡 16 条 doc_id 归位 |

改动前快照：`知识库/my-agent-backup-20261207-0218`。

## 四、仍然红的（脚本替不了，必须人读）

| 项 | 数量 | 卡在哪 |
|---|---|---|
| 语义判读 | 357 行未判（已判 12） | `03-knowledge/evidence/_review.yml` |
| 准入四问 | 42 张全 `needs_review` | `04-processing/catalog/card-admission.yml` |
| 关系门禁 | 26 条边全 pending | `03-knowledge/evidence/_relation_reviews.jsonl`（空） |
| 第 2 章批次 | 未生成 | 超出本次范围；已撤 `_withdrawn/`，不代裁 |
| 主库达标 | 10 / 20 | 差 10 张才触发知识发现 |

## 五、一句话

**目录对上了不等于规则对上了。** 这次跑第一章，机械层从"看起来对"变成"可复算、可回归"；
语义层仍是空的——但现在是**清楚地空着**，而不是被手填的 `source_backed` 盖住。

---

## 六、跑完之后的自验证（独立一遍，1.3.2）

1.3.1 是"边跑边修"。本节是跑完后**另起一遍**，只查第一章这批产物本身对不对，
不查那些已经自证通过的部分。

### 1 引文是否真的逐字出处原文

97 条 `original_quote` 逐条在 `ch01/original.md`（114 行）里做整段字符串匹配：

```
ch01 证据行 97 · 逐字命中 97 · 未命中 0 · span 越界 0
```

之前这条只是"看上去对"，现在有数了。**问题不在引文，在引文之外的账。**

### 2 台账 18 条是否全裁定

```
台账 18 条 · hold 0 · build 10 · defer 2 · reject 5 · insufficient 1 · merge 0
已裁定 18，未裁定 0
```

5 条 reject 全有 reason，2 条 defer / 1 条 insufficient 全有说明。无空账。

### 3 台账与卡片是否真的对得上

**对不上，三处**：

| 台账 surface | 卡 title | 性质 |
|---|---|---|
| 克里斯蒂安斯泰恩森·托姆森 | 托姆森（Jurgensen Thomsen, 1788—1865） | 原文全名音译 vs 卡用简称，**都对**，但名字对不上 |
| 霍尔姆高弓 | 候姆皋弓（Holmgaard Bow） | **台账写错**：原文作"候姆皋弓"，已改 |
| 绳文炊具 | 绳文陶制炊具（图 1.05） | 台账截短，已补齐 |

结论不是"把名字改一致"，而是**名字本来就不会一致**——所以给台账加 `card`（卡片 slug），
把"这条落在哪张卡"写死。10 条 build 已逐条回填。

反向也验过：把 `jurgensen-thomsen` 的 `card` 清空，名字比对必然把它误报成
"建了卡但台账无记录"。这个字段不是装饰。

### 4 卡是否都在台账里有记录

第 1 章 10 张卡，10 张都在台账有 build 条目，`card` 全指向真实存在的卡，证据覆盖
6—16 行不等，**无 0 证据的卡**。手册 619 行检查点在这一章成立。

第 3 章 7 张卡只有名字能对上、没有 `card` 字段（1.3.2 前建的账）。本次不动，
记进 `04-processing/catalog/_cardlink-debt.yml` 当棘轮清单。

### 5 撤回超范围动作

过程中对第 2 章跑过抽取、生成 125 条台账。用户只要求复核第一章，已整批移到
`04-processing/_withdrawn/`，退出 `catalog/`、`reports/`、`ledger.yml`；卡片一张未动。

### 6 自验证之后的门禁

```
unittest                 6 文件 / 56 用例   全绿
validate                 E 0 · W 5（W006 书目级卡，提示级）
check_pipeline           机械通过
check_pipeline --semantic 未通过（准入 42 张未裁定——设计如此，不是故障）
```

## 七、结论

按手册跑第一章，**能跑通，且跑出来的东西在机械层全部可复算**。但这轮跑下来最值钱的
不是"通过了"，而是三件原本没人对过的账：

1. 引文对（97/97），但台账对不上卡——已用 `card` 字段固定；
2. 台账有记录，但第 2 章根本没跑——超范围生成的那批已撤回，欠账留在账上；
3. 门槛统计一直在用错的分母——现在按作品分组。

**没修的还是那三件人读的活**：357 行判读、42 张准入、26 条关系门禁。脚本替不了。
