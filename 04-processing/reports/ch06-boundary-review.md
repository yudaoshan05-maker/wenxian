# 第 6 章边界审查与发现（1.3.12 · 四步工作流第 4 步）

> 审查对象：本轮 52 张新卡（C268–C319）、241 条证据行、3 条新关系边。
> 方法：`adapt_types.py --check` + 独立脚本复算 + `validate.py` + `graph.py`。
> 原则：**只报不改**。本文件不修改任何受控规则、卡片或证据表。

## 一、本章最重要的新边界：图版页 OCR 不是正文

ch06 的 760 行里有约 250 行是**插图页书影的 OCR 残文**（拉丁文《纽伦堡纪事》、
简森《福音护教论》、《寻爱绮梦》、托里《鲜花遍野》、《OPPIANI DE VENATIONE》、
卡克斯顿英译本、《ALPHABETVM ARABICVM》），另有多处图片链接、图注、版权行。
这些**不是马格林的叙述**，是印刷品被 OCR 出来的文字，语义不可判。

**处置（已落地）**：
- 照录在 `ch06/original.md`，不删、不补、不编造。
- 排除取证：不从中抽引文、不建卡、不据其辨认书名、年代或作者。
- 图注只作「图版指认」写入 `context`，不计入证据表。
- 跨图注断句（L101→L106、L176→L178、L318→L360、L425→L511、
  L651→L653、L693→L704、L746→L748）**一律不拼接复原**，只取行内连续片段。
- 三处 OCR 残句（L45、L72、L296）照录且排除取证。

**这是前五章没有的类型边界**：ch01–ch05 的分章文件经过 `optimize_md.py` 处理，
图版页文字已被清理；ch06 是原始 MinerU 输出。若不先划这条线，后续会话极易把
书影拉丁文误当作「本章引用的古籍」而建出一批假卡。

## 二、字段适配承诺的兑现情况

1.3.11 边界审查查出 23 个旧卡从未用过的**描述性扩展键**（`title` / `usage` /
`significance` 等），其中 10 个出现 ≥5 次，根因是 ch04/ch05 按内容拟键、未对齐
`type-rules.yml`。本轮第 1 步承诺「新卡一律只用受控字段」。

| 核查项 | 结果 |
|---|---|
| 本轮用到的字段键 | 57 个 |
| 越出 `type-rules.yml` 受控组的键 | **0**（零扩展，承诺兑现） |
| 旧卡从未用过、本轮首次出现的键 | 4 个：`building_type` / `built_when` / `material` / `scale` |
| 这 4 个键的性质 | **受控字段的首次启用**，不是扩展键。它们本来就在 `building` 类的 core 里，只是历史卡没有 `building` 类卡或没用这几个字段 |
| 整字段无证据行的卡 | **0**（1.3.11 为 9 处） |
| 每字段都有逐字证据行 | 52/52 张全满足 |
| `evidence_field_mismatch` | 0 |
| 新卡出现在 `_type-field-audit.md` 里 | **0 次** |

结论：本轮**没有扩大**历史欠账的分母。`field_extended` 仍是 110、
`evidence_quote_duplicate` 仍是 240，与 1.3.11 完全一致。

> 需修正一处旧口径：`08-quality.md` 里「层违规 52」是 ch03 时期的旧值，
> `adapt_types.py --check` 当前实测为 **74**（全为历史卡）。本轮据实改为 74，
> 并注明「本轮新卡 0 条」。

## 三、引文质量（独立复算，不依赖 adapt_types 汇总数）

| 核查项 | 结果 |
|---|---|
| 本轮证据行 | 241 |
| 逐字比对原文 | **241 匹配 / 0 不匹配**（7 批各自跑 `verify_quotes.py`） |
| 同卡内引文重复 | 0 |
| 跨卡同引文 | 0 |
| 与历史证据表同引文 | 0 |
| 跨句拼接 | 0（全部为同一行内连续片段） |

三处刻意避开的坑（已写进各卡 `limits`）：
- L188 / L603 / L685 等长句拆成多个**不重叠**片段分给不同字段，避免同卡重复；
- L554 / L511 含 LaTeX 反斜杠的网格句不引，防止 Python 转义把 `\t` 变成制表符
  而破坏逐字匹配；
- L714 里「Anold Pacey」（L21）与「Arnold Pacey」（L714）两种拼写各自照录，
  不统一改写。

## 四、子类缺口状态（按手册 8.5，只登记不转正）

| 缺口 | 对象数 | 状态 | 本轮处置 |
|---|---|---|---|
| `work.transport` | **14**（本轮 +4：caravel / carrack / fluyt，另池内登记 ottoman-light-galley 为候选对象但未落卡） | **已过 ≥5 门槛，可提请转正** | 未擅自转正；待用户裁定 |
| `work.lighting` | 1（verrocchio-candlestick） | 未达标 | 新建池，`sub_type` 留空 |
| `procedure.shipbuilding` | 2 | 未达标 | 新建池，`sub_type` 留空 |
| `person.official` | 1（科博特） | 未达标 | 新建池；**本轮不建人物卡**，改用 `concept` 记制度，池只登记现象 |

`test_subtypes.py` 的「留空必须进池」检查已通过（61 单测全绿）。

## 五、关系边

新增 **3 条边**，全部有本章明确文本依据，且两端都写了镜像：

| 边 | 依据 | 状态 |
|---|---|---|
| `carrack` — derived_from → `caravel` | L97「融合了已知船只类型的各方面设计」 | pending |
| `nuremberg-chronicle` — published_by → `koberger-firm` | L202「其出版商是…安东·克伯格公司」 | pending |
| `hypnerotomachia-poliphili` — published_by → `aldine-press` | L371「阿尔都斯出版的唯一一本插图丰富的图书」 | pending |

**一处裁定修正**：最初用了 `predecessor_of / successor_of`（L97 的「取代」），
`validate.py` 报 E031 —— 该谓词的 domain/range 不含 `work`。改为
`derived_from / source_of`（L97 同段的「融合已知船只类型」正好支撑），E031 归零。
这不是为了过检查而换词，是谓词选错后的纠正，依据仍在同一行原文。

单源封顶仍成立：全书共用 `book_margolin-world-design-history` 一个
`independence_group`，新边一律 pending，不升 supported。缺镜像 0、悬空 0。

## 六、仍未解决的历史欠账（本轮 0 新增）

| 项 | 数量 | 归属 |
|---|---|---|
| `role=needs_review` 未裁定 | 41 | **全为历史卡，本轮新卡 0** |
| 历史证据未判读 | 874 行 | ch01–ch03 为主 |
| `field_extended` | 110 | 历史卡 |
| `field_layer_violation` | 74 | 历史卡 |
| `evidence_quote_duplicate` | 240 | 历史卡（判读质量项） |
| 一手文献 | **0** | 靠继续读章节无法补 |
| `check_pipeline --semantic` | 未通过 | 上述两项拦下 |

本轮不代判历史章节、不删陈述变绿、不批量迁移 1.3.11 那 10 个 ≥5 次扩展键。

## 七、待用户裁定（三项）

1. **`work.transport` 是否转正**：池内 14 个对象，早已过 ≥5 门槛；转正需同步改
   `01-sub-types.md` 与 `type-rules.yml` 的 `sub_types`，并回溯 14 张卡的 `sub_type`。
2. **1.3.11 那 10 个 ≥5 次扩展键是否并入 `type-rules.yml`**，以及
   `publication / person / procedure` 三类同义键是否做一次性归并
   （归并需同步改证据表 field 列与 402 条判读 note，本轮不动）。
3. **是否继续读第 7 章**：ch07〈文化的交汇〉在全书 MD 中有独立分章文件。

> 本文件与 `ch06-close-reading.md`（第 2 步）、`ch06-type-field-adaptation.md`（第 1 步）
> 互相挂链。证据判读结果见 `ch06-evidence-gaps.md` 与 `03-knowledge/evidence/_review.yml`。
