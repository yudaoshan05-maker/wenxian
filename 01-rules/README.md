# 01-rules · 规则（静态契约）

规则是约束，不执行。执行的是 `05-scripts/` 与 Agent 的语义任务。

## 26 份文件与手册对照

| 文件 | 内容 | 手册 3.1 |
|---|---|---|
| `00-principles.md` | 八条总原则 | ✅ |
| `01-taxonomy.md` | 15 类定义与判定测试 | ✅ |
| `01-boundary.md` | 边界判定树（五组最易混 + 本库误判实录） | ✅ |
| `01-sub-types.md` | 15 类受控子类 + 已废子类迁移 | ✅ |
| `01-evolution.md` | 类型体系演化（含对 COPYS 的改动） | ✅ |
| `roles.md` | 认识论角色 8 个，角色问一票否决 | ✅ |
| `admission.md` | 准入四问与台账记录格式 | ✅ |
| `02-fields.md` | 元数据 14 项 + 37→14 逐项处置表 | ✅ |
| `02-content-fields.md` | 15 类内容字段组 | ✅ |
| `03-content.md` | 正文五节写法、三分层标记 | ✅ |
| `04-relations.md` | 关系行格式、双向去重、门禁 | ✅ |
| `04-relation-evolution.md` | 80→44 收表实录 + 候选关系池 | ✅ |
| `predicates.yml` | 受控谓词表（44 正向 + 反向） | ✅ |
| `05-evidence.md` | 证据模型总纲（四个必须） | ✅ |
| `05-evidence-record.md` | 9 列逐列要求 + 逐字引文三规矩 | ✅ |
| `05-claim-scope.md` | 五级与单源封顶 | ✅ |
| `05-independence.md` | 六组独立性 + 本库只有一组 | ✅ |
| `05-status-derivation.md` | 派生链、四条件、整卡取最低 | ✅ |
| `06-discovery.md` | 五层、门槛、攒批 20、多对多 | ✅ `06-*.md` |
| `06-emergence.md` | 五类新增与转正门槛 | ✅ `06-*.md` |
| `06-dormancy.md` | superseded / dormant / revived，不删除 | ✅ `06-*.md` |
| `06-structure.md` | 领域—维度—主题—知识元（本库的分类轴说明） | ✅ |
| `07-pipeline.md` | 九步流程与命令 | ✅ |
| `08-quality.md` | 门禁、错误码、机械 vs 语义 | ✅ |
| `domain.yml` | 领域／维度／主题与受控枚举（本库自加） | — 本库扩展 |
| `type-rules.yml` | 判型执行版，机器读（本库自加） | — 本库扩展 |
| `templates/` | 卡片与结构节点模板（本库自加） | — 本库扩展 |

**手册列出的 25 个文件已全部有对应**，另加 3 个本库扩展。

## 三个扩展为什么存在

| 文件 | 为什么 |
|---|---|
| `domain.yml` | 手册的 15 类是通用表；本库两个领域（信息图表史、世界设计史）的维度与主题需要机器可读的一份源，否则主题校验只能靠人记 |
| `type-rules.yml` | 手册要求"脚本不判类型"，但 81 个候选纯人工判不可行。折中：脚本出**提案**（列名 `proposal`），人裁定。这张表就是提案器的配置 |
| `templates/` | 卡片骨架与结构节点骨架，避免每次手抄 frontmatter 顺序 |

## 读法建议

- **要建卡**：`01-taxonomy` → `01-boundary` → `01-sub-types` → `02-fields` → `03-content` → `admission`
- **要判证据**：`05-evidence` 为纲，四个子文件按需
- **要跑流程**：`07-pipeline`；卡住了看 `08-quality` 的错误码
- **要改规则**：先看 `01-evolution` 有没有先例，改完同步 README / 07 / 08（手册 8.5）
