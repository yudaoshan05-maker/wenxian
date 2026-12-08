# 变更记录 · 2026-12-07 史前时代批次

## 输入

`C:\Users\xue\Desktop\世界设计史\ch1-5\第01章_史前时代\第01章_史前时代.md`（113 行 / 24,722 字）

## 配置层（3 个文件）

| 文件 | 改动 |
|---|---|
| `01-rules/domain.yml` | v0.1 → v0.2：`domains` 列表化（2 个领域）；新增 `world-design-history` 的 5 维度 20 主题；`enums.type` 加 `culture`；`type_dirs` 加 `culture: cultures` |
| `01-rules/predicates.yml` | 新增 `named_from` / `name_source_for`（文化以地得名）；谓词 73 → 75 |
| `01-rules/01-taxonomy.md` | 8 类 → 9 类；补 culture 三要件与 sub_type |
| `01-rules/02-fields.md` | 补 culture 专有字段；注明 type_site/dating 为必填（E016） |
| `01-rules/06-structure.md` | 领域 1→2、主题 35→55；补跨领域挂载禁则 |

## 工具层（2 个脚本）

| 脚本 | 改动 |
|---|---|
| `05-scripts/validate.py` | 支持多领域（theme 带 domain）；新增 E015（领域不匹配）、E016（culture 缺要件）；W004 改按正文字符数判薄 |
| `05-scripts/index.py` | 主题树改为「领域 › 维度 › 主题」三级；卡片清单增加领域列；stats 增加 by_domain |

## 知识层

- 新增来源 `02-sources/margolin-world-design-history/`（`_meta.yml` + `ch01/original.md`）
- 新增 10 张 KU：

| 卡 | type | 维度/主题 |
|---|---|---|
| oldowan | culture | W1/W1.1 |
| acheulean | culture | W1/W1.1 |
| levallois-technique | procedure | W1/W1.1 |
| acheulean-handaxe | work | W2/W2.1 |
| jomon-cooking-vessel | work | W1/W1.4 |
| holmgaard-bow | work | W1/W1.3 |
| three-age-system | term | W5/W5.3 |
| composite-tool | term | W1/W1.3 |
| jurgensen-thomsen | person | W5/W5.3 |
| olduvai-gorge | place | W1/W1.1 |

- 新增 12 条关系（6 对双向），全部闭合
- 新增 2 条 claim（CLM-0001 手斧象征假说 / CLM-0002 走出非洲）及 6 条证据

## 校验

`validate.py`：16 卡 · E 0 · W 0
`build_index.py`：20 关系 · 未镜像 0 · 悬空 0

## 口径声明

本批 10 张卡全部 `evidence_status: source_backed`、`verification_level: L3`（读的是本机原文正文）。
凡本章未写的信息（尺寸、馆藏号、测年方法、制作者）一律留空并写入"范围限制"，**未作任何补写或推测性填充**。
章内 OCR 缺字 4 处（L11、L25、L93、L99）引用时照录，不补字。
