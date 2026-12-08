# 变更记录 · 2026-12-07 早期文明批次

## 输入

`C:\Users\xue\Desktop\世界设计史\ch1-5\第02章_早期文明\第02章_早期文明.md`（273 行 / 54,840 字 / 图 11 幅）
已登记为 `02-sources/margolin-world-design-history/ch02/original.md`

## 配置层（4 个文件）

| 文件 | 改动 |
|---|---|
| `01-rules/domain.yml` | v0.2 → v0.3：`enums.type` 加 `polity`；`type_dirs` 加 `polity: polities`；W1.5 后加 **W1.6 金属冶炼与铸造**、W4.4 后加 **W4.5 文字系统与书写技术**、W5.5 后加 **W5.6 城邦、王朝与统治组织**；主题 55 → 58 |
| `01-rules/predicates.yml` | 新增 `bears_inscription` / `inscribed_on`（载有铭文 / 铭刻于）；`introduced_by`、`predecessor_of`、`successor_of`、`instantiates`、`exemplified_by`、`procedure_used_by` 的目标类型各扩 `culture` / `polity`；谓词 75 → 77 |
| `01-rules/01-taxonomy.md` | 9 类 → 10 类；补 polity 三要件；新增「culture 与 polity 边界」对照表；新增「明确拒绝新增的类型」三节（building / script / material） |
| `01-rules/02-fields.md` | 补 polity 专有字段行；E017 与 culture 并列为必填例外；新增常用 `sub_type` 词表（polity / culture / work / term / procedure） |
| `01-rules/06-structure.md` | 主题 55(35+20) → 58(35+23)；主题代码范围延至 `W5.6` |

## 工具层（1 个脚本）

| 脚本 | 改动 |
|---|---|
| `05-scripts/validate.py` | 新增 **E017**：`type=polity` 时正文必须含 `**polity_form**` 与 `**period**` |

`build_index.py` 无需改：多领域主题树与 `by_type` 已是动态统计，新增类型自动进入。

## 知识层

- 新增目录 `03-knowledge/units/polities/`
- 新增 19 张 KU：

| 卡 | type | 维度/主题 |
|---|---|---|
| `sumer` 苏美尔 | polity | W5/W5.6 |
| `egypt-dynastic-state` 埃及王朝国家 | polity | W5/W5.6 |
| `shang-dynasty` 商 | polity | W5/W5.6 |
| `zhou-dynasty` 周 | polity | W5/W5.6 |
| `uruk-culture` 乌鲁克文化 | culture | W3/W3.3 |
| `indus-valley-civilization` 印度河流域文明 | culture | W3/W3.3 |
| `potters-wheel` 陶轮与快轮 | work | W1/W1.4 |
| `sumerian-cylinder-seal` 苏美尔圆柱印章 | work | W5/W5.2 |
| `lydian-coin` 吕底亚金币 | work | W5/W5.2 |
| `indus-seal` 印度河印模 | work | W4/W4.5 |
| `tutankhamun-folding-chair` 图坦卡蒙折叠椅 | work | W2/W2.2 |
| `ahiram-sarcophagus` 阿希雷姆石棺 | work | W4/W4.5 |
| `cuneiform` 楔形文字 | term | W4/W4.5 |
| `phoenician-alphabet` 腓尼基字母 | term | W4/W4.5 |
| `oracle-bone-script` 甲骨文 | term | W4/W4.5 |
| `folding-furniture` 折叠家具 | term | W2/W2.1 |
| `piece-mold-casting` 范铸法 | procedure | W1/W1.6 |
| `papyrus-making` 纸莎草纸制作 | procedure | W4/W4.5 |
| `mesopotamia` 美索不达米亚 | place | W3/W3.3 |

- 新增 28 条关系（14 对双向），全库 20 → 48 条，未镜像 0、悬空 0
- 新增 2 条 claim：`CLM-0003`（埃及文字不抽象化的宗教解释，tentative）、`CLM-0004`（非洲冶铁起源，contested），各附证据 jsonl
- 新增工作记录：`type-adaptation.md`、`changes.md`、`open-questions.md`

## 校验结果

```
卡片 35 · 注册主题 58 · 谓词 77
全部通过。E 0 · W 0
48 条关系：未镜像 0 · 悬空 0 · 过期 0
```

修复过程中校验器实际拦下 3 次：YAML 引号冲突 1 次（苏美尔卡 evidence 字段用了半角引号套中文）、E017 缺件 0 次（四张 polity 卡首轮即通过）、W001 共识过高 1 次（美索不达米亚 `consensus: confirmed` 但仅 1 源，降为 tentative）。

## 对既有内容的影响

- 无删除、无改号。16 张旧卡零回归。
- `01-rules/migration-map.md` 未改：polity 不属于"旧类型迁移"，属新增；但 `01-taxonomy.md` 的"拒绝新增类型"三节相当于给未来的类型扩张留了转正条件。
