# 独立性分组

手册 6.3。回答「**两个来源算不算两个**」。

## 六个分组

| 分组 | 成员 | 说明 |
|---|---|---|
| `wikimedia` | Wikipedia、Wikidata | 互相派生，**不算独立** |
| `book_<doc_id>` | 某本原书 | **同书不同章节同组** |
| `authority_record` | GND、DBI、BnF 等权威规范档 | |
| `scholarly_independent` | 独立学术著作 | 须写明依据 |
| `archive_original` | 档案原件 | |
| `independent_web` | 独立非学术网页 | |

**同组不算独立第二来源。** 分组不同也不自动证明独立，须 `independence_reviewed` + 具体依据
（手册 6.3 末句）。

## 本库现状：只有一组

`02-sources/registry.yml` 里已登记的三个已导入章节，`independence_group` 全是
`book_margolin-world-design-history`。

后果是确定的：**42 张卡的 `evidence_status` 天花板是 `source_backed`**，
不可能到 `partially_verified`（要求 ≥2 个独立分组），更不可能到 `externally_verified`（仅人工）。

这不是"暂时做不到"，是"这本书的每条陈述都只被它自己支持"。要突破，唯一的办法是
**真的引入第二个独立来源**（另一本书、权威档案、独立论文），而不是把同一本书的两章
标成两个组。

## 三处最容易犯的错

| 错法 | 后果 | 纠正 |
|---|---|---|
| 同一本书的 ch01/ch02 记为两组 | 组数虚高，状态虚高 | `book_<书名>`，不是 `book_<章节>` |
| Wikipedia 与 Wikidata 记为两组 | 同上（它们是同一条数据链） | 都记 `wikimedia` |
| 中译本与其英文原版记为两组 | 同一条论证被数两遍 | 同 `book_<work_id>`，`registry.yml` 里用同一 `work_id` |

**第三条是本库的真实风险**：玛格林原书是英文，我们读的是中译本。
将来若导入英文原版，**不许**把它记为独立第二来源——它是同一著作，只是语言不同。
`registry.yml` 的 `work_id` 就是为这件事设的：同一著作的所有版本共用 `work_id`。

## 检查点

`validate.py` 对每条证据查：`independence_group` 是否等于该 `source_id` 在
registry 里登记的组（E029）。两处不一致时以 registry 为准，并报错。
