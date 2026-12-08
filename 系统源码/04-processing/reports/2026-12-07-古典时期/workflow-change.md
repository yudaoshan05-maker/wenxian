# 自动化适配工作流调整

- 日期：2026-12-07
- 范围：`05-scripts/adapt.py`、`01-rules/type-rules.yml`（1.1.0 → 1.2.0）、`01-rules/07-pipeline.md` 的 S1
- 起因：第 3 章跑完后，工作流有四处断链，其中两处会**让判断丢失**

## 一、旧流程断在哪

```text
ch03.md ──► adapt.py run ──► candidates.json + type-adaptation-auto.md
                                      │
                              人读 md，手写 review.md（散文）
                                      │
                              skeleton 手抄候选名 ──► 编辑成卡
                                      │
                              发现机器错 ──► 改 yml ──► backtest
```

| # | 断点 | 后果 |
|---|---|---|
| 1 | `review.md` 是散文 | **规则吸收不了人工否决**。第 3 章 8 条否决锁在文字里，第 4 章会重新抽出同样的"两种简略字体" |
| 2 | `skeleton --slug <名字>` 一次一张 | 建卡要靠手抄候选名，抄错就建错卡 |
| 3 | 三套产物并存（`candidates.md` / `candidates.json` / `review.md`） | `_work/README` 要求的第一件产物在本库里从未存在过 |
| 4 | 回归是全样本 | 42 张卡被反复用于调参，100% 已经不代表准确率 |

## 二、新流程：五段，每段有机器可读产物

```text
run ──► triage（人填三列） ──► --check ──► skeleton ──► 建卡 ──► validate
  │          │                    │            │
candidates  triage.yml      build-queue.md   骨架 .md
.json       （人的裁定）      ledger.yml     （跳过已有卡）
```

| 段 | 谁做 | 产物 | 关键约束 |
|---|---|---|---|
| `run` | 脚本 | `candidates.json`、`type-adaptation-auto.md` | 只提案，不裁定 |
| `triage` | **人** | `triage.yml` | 只改 `status` / `reason` / `merged_into` |
| `--check` | 脚本 | `build-queue.md`、`ledger.yml` | 不改人的 `status`；`reject` 无 reason、`merge` 无目标即报错 |
| `skeleton` | 脚本 | `<id>.md` 骨架 | **库内已有同名卡直接跳过**，不重复建 |
| 建卡 | 人 | `units/<type>/<slug>.md` | 仍走 S2–S6，逻辑不变 |

### 台账的六个状态

`hold` 未裁定 · `build` 建卡 · `defer` 可建待排 · `reject` 不建（必写理由） · `insufficient` 证据不足 · `merge` 并入已有卡（必填目标）

`machine`（机器结论）与 `suggested`（机器建议）与 `status`（人的裁定）**三列分开**——这样事后能回答"机器在哪判错、人改了几次"。

## 三、实测：第 3 章迁移

用 `import-review.py` 把 `review.md` 的 30 条结论迁进台账：

| 处置 | 旧散文 | 新台账 | 一致性 |
|---|---|---|---|
| 建卡 | 7 | 7 | ✓ |
| 可建待排 | 11 | 11 | ✓ |
| 不建 | 8 | 5 reject + 2 merge + 1 已被闸门拦掉 | ✓ |
| 证据不足 | 4 | 4 | ✓ |
| 合计 | 30 | 30 | ✓ |

`--check` 自动反查库内卡片，得到 7 个 slug：
`hallstatt-culture / la-tene-culture / philon-of-byzantium / roman-empire / mechanics-syntaxis / kismos-chair / portland-vase`
——与 `build` 队列**一一对应，不多不少**。这是台账可信的直接证据。

## 四、顺带修的三处判定缺陷

三条都写在 `open-questions.md` 第 14–16 条，这里只记验证结果。

| 缺陷 | 改法 | 验证 |
|---|---|---|
| 图版证据串段 | 图号一对一分配；图注行的图号归本行第一个对象 | 《力学》《弹弩》《折光仪》失去图版证据，汽转球独占图 3.03 |
| 叙述段被判过薄 | `material_density`：出现次数 + 字符占比 + 定义句 | 拉坦诺（occ=3）回队；菲隆仍靠人工裁定 |
| 集合名漏网 | 方位/序数/性状词开头 → 不入候选 | 候选 87 → 81，"圆形文字""左书写文字""者轻便座椅"消失 |

**一次刻意的回退**：形状词（圆/方/斜/横/竖）一开始也收进闸门，候选掉到 78，把"方形大写字体"
（capitalis quadrata，真实术语）误杀了。回退后 81。记在这里是因为它说明一条边界：
**机器该拦的是"不能说出一件东西"的名字，不是"形容词开头"的名字。**

## 五、回归的性质变了

`backtest --holdout <workdir>` 把该批次裁定建卡的候选单独成组：

```text
调参组（更早批次）：35/35（100%）
留出组（最近批次）：7/7  （100%）
```

但输出里明写了一句：**留出组在建卡时已被人工修正过规则，不是盲测**。它检查的是"规则是否只对老卡有效"，
真正的盲测只能用未建卡的新材料。这一点必须写在工具里，不能只写在文档里——否则下次有人拿 100% 当证据。

## 六、仍没解决的

1. **图注与正文指向同一图号**（图 3.04：图注是门楣铭文，正文用它佐证"结构对称的字母"）。两处都算对，不修。
2. **中文专名的固有边界**："左书写文字"这类片段仍可能漏进候选，只靠闸门挡，不靠语义识别。台账的 `reject` 是最后一道。
3. **适配器不判层级**：`primary_dimension` / `primary_theme` 仍逐张人工。这是有意边界。
4. **`defer` 没有到期提醒**：11 条待排可能长期不排。`ledger.yml` 里有数，但没有"该清了"的信号。
   下一个该加的是 `--stale`：某条 `defer` 跨两个批次还没动，就报出来。
