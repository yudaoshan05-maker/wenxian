# 第 8 章〈欧洲与美国的工业革命〉边界审查与发现

> 2026-12-07 · 1.3.14 · 四步工作流第 4 步。
> 对象：`02-sources/margolin-world-design-history/ch08/original.md`（796 行 / 54783 字，原始 OCR 照录）。
> 本轮落盘 108 张卡（C388–C495）、479 条证据行、7 组双向镜像关系。
> 只报不改：历史欠账不做归并，子类不擅自转正，语义留给人判。

## 一、本轮新增对象的边界结论

| 检查项 | 结果 | 判据 |
|---|---|---|
| 越出 `type-rules.yml` 受控字段组的键 | **0** | 16 张 person 卡的 `critique` 已在落盘前改为受控 `contribution_scope`；重跑后 `field_extended` 保持 110 |
| 旧卡从未用过、本轮首次出现的描述性扩展键 | **0** | 沿用 ch06/ch07「零新增扩展键」承诺 |
| 整字段无证据行 | **0** | 108 卡逐卡核对，每字段至少 1 条逐字证据行 |
| 同卡内引文重复 / 跨卡同引文 / 与历史证据表同引文 | **0 / 0 / 0** | 8 处跨卡重复已改为行内不重叠片段；与历史 2392 行证据表比对 0 重叠 |
| 引文逐字核对 | **479 匹配 / 0 不匹配** | `verify_quotes.py` 十一批分跑，按 `source_span` 行号子串匹配 |
| 子类越界 | **0** | 9 张留空，其余全在 `01-sub-types.md` 受控表内 |
| 准入四问缺项 / 必填键缺项 | **0 / 0** | 108 卡逐卡核对，四问写入 `triage.yml` |
| 关系边缺镜像 / 悬空 | **0 / 0** | `graph.py` 重建后 82 边，缺镜像 0、悬空 0 |
| 新卡出现在 `_type-field-audit.md` 的扩展键清单 | **0 次** | 独立核算 |
| 新卡 `needs_review` | **0** | 41 张全为历史卡（见 §三） |

## 二、本轮新增的关系边（7 组双向镜像）

只在有明确逐字依据处立边；跨章候选只留痕不立边。

| 组 | 正向端 | 反向端 | 依据 |
|---|---|---|---|
| 布鲁内尔 ↔「大不列颠号」 | `isambard-brunel` `creator_of` | `great-britain-ship` `created_by` | L43「他设计的另一艘船只」 |
| 威治伍德 ↔ 王后御用陶器 | `josiah-wedgwood` `creator_of` | `queens-ware` `created_by` | L89「改进了他最成功的产品之一——纯米色陶器」 |
| 弗拉克斯曼 ↔《舞蹈时刻》 | `john-flaxman` `creator_of` | `dancing-hours` `created_by` | L95「《舞蹈时刻》…弗拉克斯曼的浮雕品」 |
| 普莱费尔 ↔《商业与政治图解》 | `william-playfair` `author_of` | `commercial-and-political-atlas` `authored_by` | L476「他在1786年出版的里程碑式作品」 |
| 惠特尼 ↔ 轧棉机 | `eli-whitney` `inventor_of` | `cotton-gin` `invented_by` | L625「惠特尼轧棉机发明于1793年」 |
| 麦克尔米克 ↔ 收割机 | `cyrus-mccormick` `inventor_of` | `mccormick-reaper` `invented_by` | L643「麦克尔米克于次年为自己的收割机型号申请了专利」 |
| 富尔顿 ↔「克莱蒙特号」 | `robert-fulton` `creator_of` | `clermont` `created_by` | L657「富尔顿的『克莱蒙特号』」 |

**证面边界（如实标注，不夸大）**：

- `creator_of` 用于「设计/制作」证面；本章若只说「某公司制造」而未点名设计者，
  不立 `created_by`（如鲍德温机车公司）。
- `inventor_of` 只在本章明言「某人发明/申请专利」处立；本章明言惠特尼
  「并不是第一位在制造业中推行零件标准化的人物」，故不把「美国制造系统」
  立到惠特尼名下。
- 博多尼罗马体虽由博多尼设计，但 `designed_by` 的 range 不含 `term`，
  按谓词域约束**不立边**，只在术语卡 `related_terms` 留痕。
- 全书同属 `independence_group=book_margolin-world-design-history`，
  以上边均为 `pending`，不外推为多源 supported。

## 三、历史欠账（本轮不代裁、不归并，只据实登记）

| 项 | ch07 基线 | 当前实测 | 增量归因 |
|---|---:|---:|---|
| `field_extended` | 110 | **110** | +0，全为历史卡 |
| `evidence_quote_duplicate` | 240 | **240** | +0，全为历史卡 |
| `field_layer_violation` | 107 | **142** | **+35，全部来自 ch08 新卡的 `title_original`** |
| `evidence_field_mismatch` | 0 | **0** | 持平 |
| `needs_review`（`card-admission.yml`） | 41 | **41** | +0，全为历史卡 |
| `merge_target_unknown` / `triage_card_subtype_mismatch` / `triage_type_empty` | 4 / 5 / 2 | 4 / 5 / 2 | 持平 |

### 3.1 `field_layer_violation` 107 → 142 的独立核算

142 条 = 历史卡 74 条 + ch07 新卡 33 条 + ch08 新卡 **35 条**。
ch08 的 35 条全部是 `title_original`（work/publication 卡），
另有 `scope_note` 19 次落在 `SECTION_FIELDS_EXEMPT` 豁免表内、不计入。

**这是口径冲突，不是字段越界**：`title_original` 是 `type-rules.yml` 中
`work` / `publication` 的受控 core 字段（§一已确认零扩展键），触发计数的是
`adapt_types.py` 的旧表 `LAYER_VIOLATIONS`（按手册 5.5「题名原文→aliases」），
与现行受控字段表口径冲突。按手册 8.5「只报不改」，本轮不改脚本表、不改卡片、
不改证据表 field 列；是否统一两者口径（连带要动 600+ 条判读 note）留给用户裁定。

### 3.2 未判读证据行与状态

全库证据行 1913 → **2392**（+479）；`_review.yml` 已判读 1518 行（63%），
其中 1490 行 confirmed；未判读 874 行仍为历史章节欠账，本轮未代判。
ch08 新卡按「整卡取最低」派生：**102 张 `source_backed`、6 张 `unverified`**
（后者对应 6 条 partial：沃伦广告、索恩、费金斯、蓬巴杜、俄式茶壶、统计图形论文），
是正确的拦截，不是脚本故障。

### 3.3 全局门禁

`validate.py`：错误 **0**、警告 5（全为书目级卡的空证据表，既有预期）；
`check_pipeline.py` 机械通过；`--semantic` 仍红，驱动项是 41 张历史
`needs_review`，不是本章问题。

## 四、受控子类缺口：按手册 8.5 只登记不转正

本轮 9 张留空 `sub_type`，受控 person/term/work 等类无对应值，全部进候选池留痕，
`test_subtypes.py` 的「留空但未进池」保持绿：

| 卡 | 类型 | 留空原因 |
|---|---|---|
| `society-of-arts` | institution | 协会既非行会/学院/公司，受控表无对应值 |
| `john-houghton` | person | 药剂师兼宣传员，无对应职业子类 |
| `pompadour` | person | 本章只记赞助与引荐角色，无对应子类 |
| `robert-thorne` | person | 字体发明归属为「一般观点认为」，不强行判 inventor |
| `wedgwood-showroom-catalogue` | procedure | 销售/分销流程不属 8 个材料工艺子类 |
| `quantitative-graphics-statistics` | publication | 期刊论文不属 monograph/periodical 等 |
| `bar-chart` | term | 图形种类不属 6 个受控子类 |
| `priestley-timeline` | work | 图版不是受控 work 子类（ch07 已有 `work.diagram` 池） |
| `warren-shoe-polish-ad` | work | 广告图版同上 |

## 五、待用户裁定（本轮一律未动）

1. `work.transport`（15 张已落盘卡 + 1 个仅登记对象，已过 ≥5）是否转正为受控子类；
2. 1.3.11 发现的 10 个 ≥5 次扩展键是否并入 `type-rules.yml`；
3. publication/person/procedure 同义键是否一次性归并；
4. `adapt_types.py` 的 `LAYER_VIOLATIONS` 旧表与受控字段表是否统一口径
   （统一后 `field_layer_violation` 142 应回落）；
5. 是否继续读第 9 章，或先处理上述裁定项。
