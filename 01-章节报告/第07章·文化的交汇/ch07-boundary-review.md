# 第 7 章〈文化的交汇〉边界审查与发现

> 2026-12-07 · 1.3.13 · 四步工作流第 4 步。
> 对象：`02-sources/margolin-world-design-history/ch07/original.md`（571 行 / 38708 字，原始 OCR 照录）。
> 本轮落盘 68 张卡（C320–C387）、396 条证据行、4 条关系边（2 组双向镜像）。
> 只报不改：历史欠账不做归并，子类不擅自转正，语义留给人判。

## 一、本轮新增对象的边界结论

| 检查项 | 结果 | 判据 |
|---|---|---|
| 越出 `type-rules.yml` 受控字段组的键 | **0** | 10 批逐键比对，10 类字段全在 core + `evidence_basis` 内 |
| 旧卡从未用过、本轮首次出现的描述性扩展键 | **0** | 延续 ch06「零新增扩展键」承诺 |
| 整字段无证据行 | **0** | 68 卡逐卡核对，每个字段至少 1 条逐字证据行 |
| 同卡内引文重复 / 跨卡同引文 / 与历史证据表同引文 | **0 / 0 / 0** | 396 条引文按全文去重 + 与 1517 条历史行比对 |
| 引文逐字核对 | **396 匹配 / 0 不匹配** | `verify_quotes.py` 十批分跑，按 `source_span` 行号子串匹配 |
| 子类越界 | **0** | 6 张留空，其余全在 `01-sub-types.md` 受控表内 |
| 准入四问缺项 / 必填键缺项 | **0 / 0** | 68 卡逐卡核对 |
| 关系边缺镜像 / 悬空 | **0 / 0** | `graph.py` 重建后 75 边，缺镜像 0、悬空 0 |
| 新卡出现在 `_type-field-audit.md` | **0 次** | 独立核算 |
| 新卡 `needs_review` | **0** | 41 张全为历史卡（见 §三） |

## 二、本轮新增的关系边（2 组双向镜像）

只在有明确逐字依据处立边，其余跨章候选只留痕不立边。

| 组 | 正向端 | 反向端 | 依据 |
|---|---|---|---|
| 富兰克林 ↔《宾夕法尼亚公报》 | `benjamin-franklin-printer` `publisher_of` → C354 | C354 `published_by` → C353 | L335「他收购了一家费城报纸，将其改名为《宾夕法尼亚公报》」 |
| 富兰克林 ↔《加入或灭亡》 | `benjamin-franklin-printer` `creator_of` → C355 | C355 `created_by` → C353 | L335「他在1754年创作了此漫画」 |

**证面边界（如实标注，不夸大）**：`publisher_of` 一条，原文只说「收购改名」与本章以其为印刷厂主持者、版式革新者，**未出现「出版商」字样**；此边据收购经营事实立，注记已写明，判读时按证面边界标注。不把 `publisher` 字段（值为「他收购了一家费城报纸，将其改名为」）当成机构名。

谓词方向复核：`predecessor_of/successor_of` 的 domain/range 不含本组对象，故未误用（ch06 教训）；改用受控 inverse 谓词对，`validate.py` 的 E031 结果为 0。

## 三、历史欠账（本轮不代裁、不归并，只据实登记）

| 项 | ch06 基线 | 当前实测 | 增量归因 |
|---|---|---|---|
| `field_extended` | 110 | **110** | +0，全为历史卡 |
| `evidence_quote_duplicate` | 240 | **240** | +0，全为历史卡 |
| `field_layer_violation` | 74 | **107** | **+33，全部来自 ch07 新卡，但不是新卡越界** |
| `evidence_field_mismatch` | 0 | **0** | 持平 |
| `needs_review`（`card-admission.yml`） | 41 | **41** | +0，全为历史卡 |
| `merge_target_unknown` / `triage_card_subtype_mismatch` / `triage_type_empty` | 4 / 5 / 2 | 4 / 5 / 2 | 持平 |

### 3.1 `field_layer_violation` 74 → 107 的独立核算

107 条 = 历史卡 74 条（71 张）+ ch07 新卡 33 条（33 张）。新卡 33 条按键分布：

- `title_original` ×32（publication / work 卡）
- `historiographic_note` ×1（polity 卡 `benin-kingdom`）

**这两个键都是 `type-rules.yml` 的受控 core 字段**：`publication` / `work` 的 `fields` 含 `title_original`，`polity` 的 `fields` 含 `historiographic_note`。触发计数的是 `adapt_types.py` 的 `LAYER_VIOLATIONS` 旧表（按手册 5.5「题名原文→aliases、来源判断→评价与争议」），它与现行受控字段表口径冲突。

这是**口径冲突，不是字段越界**：§一已确认 ch07 新卡零扩展键。按手册 8.5「只报不改」，本轮不改脚本表、不改卡片、不改证据表 field 列；是否统一两者口径（连带要动 643+ 条判读 note）留给用户裁定。ch06 基线里 74 这个数同样由此冲突驱动，并非 52 的旧口径。

### 3.2 未判读证据行

全库证据行 1517 → **1913**（+396）；`_review.yml` 当前 643 条（42%→ 待本轮判读后更新）。历史章节未判行仍缺省 pending，本轮不代判。`check_pipeline --semantic` 仍会红，驱动项是 41 张历史 `needs_review`，与未判读行数分属两条口径（1.3.12 已更正）。

## 四、受控子类缺口：按手册 8.5 只登记不转正

本轮 6 张留空 `sub_type`，全部进候选池，`test_subtypes.py` 的「留空但未进池」已转绿。

| 卡 | 类型 | 归池 | 池状态 |
|---|---|---|---|
| `birchbark-canoe` 桦树皮独木舟 | work | `work.transport`（追加） | **已过 ≥5 门槛**，13→15 张已落盘卡 + 1 仅登记对象；转正待裁定 |
| `atakebune-ironclad` 安宅船与铁甲战船 | work | `work.transport`（追加） | 同上 |
| `join-or-die-cartoon`《加入或灭亡》 | work | `work.diagram`（追加） | 1→2 个对象，未达 ≥5 |
| `asante-brass-weights` 阿桑特黄铜砝码 | work | `work.weight`（**新建**） | 1 个对象，未达 ≥5 |
| `plains-tipi` 平原圆锥形帐篷 | work | `work.shelter`（**新建**） | 1 个对象，未达 ≥5 |
| `japanese-mon-crests` 家纹 mon | term | `term.emblem`（**新建**） | 1 个对象，未达 ≥5 |

新建 3 只池：`work.weight.md`、`work.shelter.md`、`term.emblem.md`；追加 2 只既有池：`work.transport.md`、`work.diagram.md`。所有新池都写明「为什么不转正」与证面边界（如砝码不外推黄金称量制度、帐篷「可能受…启发」不作传承定论、家纹「与欧洲纹章盾类似」不作符号学同源）。

## 五、待用户裁定（本轮一律未动）

1. `work.transport`（现 15 张已落盘卡 + 1 仅登记对象，早已过 ≥5）是否转正为受控子类，并是否回溯改这 15 张卡的 `sub_type`；
2. 1.3.11 发现的 10 个 ≥5 次扩展键是否并入 `type-rules.yml`；
3. `publication / person / procedure` 三类同义键是否一次性归并（需同步改证据表 field 列与判读 note）；
4. **`adapt_types.py` 的 `LAYER_VIOLATIONS` 旧表与受控字段表是否统一口径**（§3.1）；
5. 是否继续读第 8 章。

设计史论任务一报告继续暂缓，未动工；本轮未做任何图。
