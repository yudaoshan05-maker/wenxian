# 工作流

手册 8.1–8.5 + 第十一节。九个步骤，各有命令与检查点。

## 一、五个语义任务

| 任务 | 做什么 | 触发 | 谁 |
|---|---|---|---|
| **阅读提炼** | 切分 → 逐段读 → 消歧 → 判角色/类型/准入 → 建卡或补卡 | 新来源 | Agent |
| **补足** | 从来源外补缺口，逐行读后写入，标 `origin: external` | 有缺口 | Agent |
| **验证** | 核对事实、裁决冲突 | 要核对/有冲突 | Agent |
| **发现** | KU → Topic → Theme → Dimension → Domain | **攒够 20 个新 KU** | Agent |
| **呈现** | 查询、图谱、报告 | 按需 | 脚本 |

## 二、一次完整流程（命令按此顺序）

```bash
# 1 登记来源
#   02-sources/registry.yml：路径 / work_id / independence_group / status

# 2 转写检查
python 05-scripts/verify_fullmd.py

# 3 阅读提炼（Agent）——候选提案可借助脚本，判型与准入必须 Agent
python 05-scripts/adapt.py run --source <md> --domain <d> --workdir <批次>
python 05-scripts/adapt.py triage --workdir <批次>        # 人填 status/reason
python 05-scripts/adapt.py triage --workdir <批次> --check
python 05-scripts/adapt.py audit --workdir <批次>         # A 组非 0 不许进队列

# 3b 类型与字段适配（脚本；1.3.5 起为固定步骤）
python 05-scripts/adapt_types.py --check      # 只报告
python 05-scripts/adapt_types.py --apply      # 只做可复算归一：迁移表 / 空值回填 / 同义键

# 4 登记证据（Agent 建 9 列表，original_quote 逐字）

# 5 语义判读（Agent）
#   03-knowledge/evidence/_review.yml        证据行级
#   _claim_reviews.jsonl                     陈述句级
#   _support_bundles.yml                     组合级
#
#   1.3.11 起：逐行审读「字段陈述 ↔ 引文」对照表，裁定写在 05-scripts/_<批次>_reviews.py
#   （人工语义判读，含 stance / support_review / 实质 note），再由 apply_reviews.py 只做排版。
#   1.3.12 起排版器参数化：BATCHES 配置 + --batch 开关，默认 ch04-ch05 保持原行为：
#   python 05-scripts/apply_reviews.py --batch ch06 --dry-run       # 校验裁定 ID 与分布
#   python 05-scripts/apply_reviews.py --batch ch06                 # 追加写入 _review.yml + 出缺口报告
#   python 05-scripts/apply_reviews.py --batch ch06 --report-only   # 只重生成报告，不重复追加条目
#   新章节只需在 BATCHES 登记 + 写一份 _<批次>_reviews.py，不改排版逻辑。
#   铁律不变：脚本不判语义、不批量填 confirmed；错配行如实判 partial/pending，
#   字段无证据行只登记不伪造，见 04-processing/reports/<批次>-evidence-gaps.md。

# 6 状态派生（脚本）
python 05-scripts/status.py           # 先报告
python 05-scripts/status.py --fix     # 授权后回写

# 7 重建派生（脚本）
python 05-scripts/index.py
python 05-scripts/graph.py
python 05-scripts/structure_build.py

# 8 检查（手册顺序：unittest → check_pipeline）
python -m unittest discover -s 05-scripts -q
python 05-scripts/validate.py
python 05-scripts/check_pipeline.py            # 机械
python 05-scripts/check_pipeline.py --semantic # 语义也要求

# 9 知识发现（Agent，攒够 20 KU 后）
```

**顺序不可倒**。跳 4、5 直接跑 6，等于让脚本替语义判读——`status.py` 会如实算成
`unverified`，不会假装通过。

## 三、批次工作包

一个批次横跨两个目录（手册 3.1 把分类账与报告分开）：

| 文件 | 位置 | 内容 | 谁写 |
|---|---|---|---|
| `triage.yml` | `04-processing/catalog/<批次>/` | `proposal`（机器提案）/ `status`（裁定）/ `reason` / `merged_into` / `admission` / `card`（落到哪张卡） | 脚本生成，**人只改 status/reason/merged_into/admission/card** |
| `ledger.yml` | `04-processing/catalog/ledger.yml` | 跨批次账 | 脚本 |
| `candidates.json` | `04-processing/reports/<批次>/` | 抽取与提案全量 | 脚本 |
| `type-adaptation-auto.md` | 同上 | 类型适配报告 | 脚本 |
| `build-queue.md` | 同上 | 裁定建卡清单 | 脚本 |
| `boundary-audit.md` | 同上 | 六组边界审查 | 脚本 |

## 四、修改后必做（手册 8.4）

```bash
python 05-scripts/status.py
python 05-scripts/index.py
python 05-scripts/graph.py
python 05-scripts/structure_build.py
python -m unittest discover -s 05-scripts -q
python 05-scripts/check_pipeline.py
```

改规则时另加：同步 `README.md`、本文件、`08-quality.md` 与相关证据规则（手册 8.5）。

## 五、工作流怎么调整

| 情形 | 调整 |
|---|---|
| 新来源 | 先 `registry.yml` → 转写检查 → 阅读提炼 |
| 规则变化 | 同步 README / 07-pipeline / 08-quality + 相关证据规则 |
| 类型新增 | 先进 `pools/other/`，攒够同类再涌现（`06-emergence.md`） |
| 字段缺口 | 进 `pools/candidate-fields/`，≥5 个对象再转正 |
| 谓词缺口 | 进 `pools/candidate-relations/`，≥5 条或跨 3 来源再评估 |
| 卡片废弃 | `status: superseded`，替代关系进关系层，**不删除** |
| 结构失去支撑 | 进休眠，可复活，不删除（`06-dormancy.md`） |

## 七、类型与字段适配（1.3.5 新增）

`adapt_types.py` 补的是 `validate.py` 看不见的两类账实不符：

| 检查 | validate 是否覆盖 |
|---|---|
| 卡 type / sub_type 越界 | 覆盖（E003 / E018） |
| **台账** type / sub_type 越界 | **不覆盖** → E034 + `adapt_types` T3–T5 |
| 台账与所挂卡不同型、子类不一致 | 不覆盖 → T8/T9 |
| merge 条目 `merged_into` 空 / 指自身 / 指不到 | 不覆盖 → T10–T12 |
| 卡内字段键不在该类字段组（含通用字段） | 不覆盖 → F1 |
| 同类型同一属性两个键（date/year、maker/creator） | 不覆盖 → F3 |
| 证据 `field` 在卡里没有锚点 | 不覆盖 → F7 |

两步的分工：`--check` 只报告；`--apply` 只做三件可复算的事——按 `01-sub-types.md`
的迁移表归一子类、把「有卡但 type 空」的台账条目从卡回填、把同一属性的两个键
统一到受控名并同步证据表 `field` 列。**语义判断一律不动**（类型该怎么判、
provenance 与 collection 合不合、`title_original` 该不该进 aliases，都只进报告）。
