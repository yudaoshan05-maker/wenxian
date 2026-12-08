# 类型与字段适配审查

- 卡片 1457 张（15 类）
- 台账 20 批 / 1636 条
- 迁移表 9 条可用 + 3 条留空 + 2 条两可（机器不选）

> 本审查只判「在不在受控表内」「同不同型」「键在不在这类字段组里」，不判「这个对象该是什么类型」。后者是语义裁定，见各批 `boundary-audit.md`。

## T1 卡 type 非法（0）

不在 15 类内，卡无法解析字段组。

- 无。

## T2 卡 sub_type 非法（0）

不在该类受控子类内（手册 4.3：未列出的一律非法）。

- 无。

## T3 台账 type 非法（0）

台账是准入记录，类型非法则该记录不可引用。

- 无。

## T4 台账 sub_type 为废除值（可迁移）（0）

`01-sub-types.md` 迁移表里有明确去向——这是 1.3.1 只迁了卡、没迁台账的残留。

- 无。

## T5 台账 sub_type 非法且无去向（0）

迁移表也没给去向，需人判或留空。

- 无。

## T6 台账 type 为空但有卡（0）

条目就是该卡的准入记录，类型可从卡机械回填，不是推断。

- 无。

## T7 台账 type 为空且无卡（2）

无卡可回填，只能人判。

- 2026-12-07-古典时期 C008「中世纪中期」
- 2026-12-07-古典时期 C009「中世纪后期」

## T8 台账与所挂卡不同型（0）

一条记录挂到别的类的卡上，账实不符。

- 无。

## T9 台账与所挂卡同型但子类不同（9）

子类决定字段模板，两边不一致会让字段审查对不上。

- 2026-12-07-中世纪欧洲和伊斯兰世界 C663「威廉·莫里斯」: 台账 '' ≠ 卡 'craftsman'
- 2026-12-07-博览会时代：英国 C565「朱尔斯·谢雷」: 台账 '' ≠ 卡 'artist'
- 2026-12-07-早期文明 C114「彩陶」: 台账 '' ≠ 卡 'technique_term'
- 2026-12-07-早期文明 C121「轮动车辆」: 台账 '' ≠ 卡 'machine'
- 2026-12-07-早期文明 C122「二轮战车」: 台账 '' ≠ 卡 'machine'
- 2026-12-07-早期文明 C125「双排桨快艇」: 台账 '' ≠ 卡 'vessel'
- 2026-12-07-早期文明 C126「三排桨座战船」: 台账 '' ≠ 卡 'vessel'
- 2026-12-07-欧洲文艺复兴与奥斯曼帝国 C860「阿尔都斯·马努蒂乌斯」: 台账 '' ≠ 卡 'craftsman'
- 2026-12-07-欧洲文艺复兴与奥斯曼帝国 C874「克劳德·加拉蒙蒂」: 台账 '' ≠ 卡 'craftsman'

## T10 merge 条目未指向任何去处（0）

合并了但没写并入哪里，下次会重提。

- 无。

## T11 merge 条目的 merged_into 指向自身（0）

等于没写去处，且能过表单校验。

- 无。

## T12 merge 条目的 merged_into 无法解析（4）

既非卡也非台账条目，链接断了。

- 2026-12-07-早期文明 C030「图 2.01: 奥贝德碗」: merged_into='奥贝德碗' 既非卡也非台账条目
- 2026-12-07-早期文明 C082「腓尼基字母雕刻」: merged_into='腓尼基' 既非卡也非台账条目
- 2026-12-07-早期文明 C106「音标字母」: merged_into='音标字母系统' 既非卡也非台账条目
- 2026-12-07-早期文明 C108「首个字母」: merged_into='音标字母系统' 既非卡也非台账条目

## F1 卡内字段超出该类核心字段组（按类汇总）

核心字段组来自 `type-rules.yml` 的 `fields`，是**下限**不是上限：
手册 5.4 第 1 条「字段跟着知识走」。超出的键按出现次数分三档——
≥5 次：扩展字段，应登记；2–4 次：观察；1 次：一次性，按 8.5 进候选池。

### work（15 张卡中 208 张）

| 字段键 | 出现 | 档 |
|---|---:|---|
| `title_original` | 191 | 扩展 |
| `what_it_encodes` | 130 | 扩展 |
| `visual_features` | 112 | 扩展 |
| `creator` | 86 | 扩展 |
| `year` | 75 | 扩展 |
| `format` | 66 | 扩展 |
| `medium` | 61 | 扩展 |
| `evidence_basis` | 29 | 扩展 |
| `collection` | 27 | 扩展 |
| `function` | 12 | 扩展 |
| `structure` | 12 | 扩展 |
| `context` | 9 | 扩展 |
| `dimensions` | 9 | 扩展 |
| `design_significance` | 7 | 扩展 |
| `typological_role` | 6 | 扩展 |
| `critique` | 5 | 扩展 |
| `evolution` | 5 | 扩展 |
| `provenance` | 4 | 观察 |
| `inscription` | 3 | 观察 |
| `imagery` | 2 | 观察 |
| `object_type` | 2 | 观察 |
| `scope_note` | 2 | 观察 |
| `typological_context` | 2 | 观察 |
| `associated_product` | 1 | 一次性 |
| `circulation` | 1 | 一次性 |
| `common_misreading` | 1 | 一次性 |
| `contents` | 1 | 一次性 |
| `decoration` | 1 | 一次性 |
| `design_claim` | 1 | 一次性 |
| `design_requirement` | 1 | 一次性 |
| `disputed_reading` | 1 | 一次性 |
| `efficiency_change` | 1 | 一次性 |
| `function_debate` | 1 | 一次性 |
| `human_interface` | 1 | 一次性 |
| `imagery_reading` | 1 | 一次性 |
| `issuer` | 1 | 一次性 |
| `location` | 1 | 一次性 |
| `mechanism` | 1 | 一次性 |
| `parameters` | 1 | 一次性 |
| `political_use` | 1 | 一次性 |
| `prerequisite` | 1 | 一次性 |
| `production_context` | 1 | 一次性 |
| `production_site` | 1 | 一次性 |
| `productivity_effect` | 1 | 一次性 |
| `related_technology` | 1 | 一次性 |
| `subject_matter` | 1 | 一次性 |
| `symbolic_reading` | 1 | 一次性 |
| `tools` | 1 | 一次性 |
| `why_it_counts_as_a_machine` | 1 | 一次性 |
| `working_principle` | 1 | 一次性 |

### concept（15 张卡中 306 张）

| 字段键 | 出现 | 档 |
|---|---:|---|
| `thesis` | 306 | 扩展 |
| `context` | 193 | 扩展 |
| `constitutive_terms` | 107 | 扩展 |
| `evolution` | 91 | 扩展 |
| `critique` | 83 | 扩展 |
| `influence` | 80 | 扩展 |
| `evidence_basis` | 6 | 扩展 |
| `products` | 4 | 观察 |
| `scope_note` | 1 | 一次性 |

### person（15 张卡中 283 张）

| 字段键 | 出现 | 档 |
|---|---:|---|
| `contribution_scope` | 246 | 扩展 |
| `birth_death` | 201 | 扩展 |
| `occupation` | 158 | 扩展 |
| `representative_works` | 122 | 扩展 |
| `associated_institutions` | 55 | 扩展 |
| `education` | 27 | 扩展 |
| `context` | 7 | 扩展 |
| `nationality` | 7 | 扩展 |
| `critique` | 6 | 扩展 |
| `contribution` | 5 | 扩展 |
| `identity` | 5 | 扩展 |
| `major_work` | 5 | 扩展 |
| `birthplace` | 4 | 观察 |
| `evidence_basis` | 4 | 观察 |
| `career` | 3 | 观察 |
| `active_period` | 2 | 观察 |
| `influence` | 2 | 观察 |
| `research_boundary` | 2 | 观察 |
| `historiographical_role` | 1 | 一次性 |
| `honours` | 1 | 一次性 |
| `institutional_context` | 1 | 一次性 |
| `later_work` | 1 | 一次性 |
| `major_contributions` | 1 | 一次性 |
| `method` | 1 | 一次性 |
| `period` | 1 | 一次性 |
| `rationale` | 1 | 一次性 |
| `statistical_work` | 1 | 一次性 |

### publication（15 张卡中 200 张）

| 字段键 | 出现 | 档 |
|---|---:|---|
| `title_original` | 156 | 扩展 |
| `contents` | 137 | 扩展 |
| `bibliographic_boundary` | 122 | 扩展 |
| `publication_year` | 86 | 扩展 |
| `author` | 81 | 扩展 |
| `publisher` | 31 | 扩展 |
| `edition` | 23 | 扩展 |
| `editor` | 13 | 扩展 |
| `title` | 12 | 扩展 |
| `evidence_basis` | 11 | 扩展 |
| `significance` | 8 | 扩展 |
| `usage` | 7 | 扩展 |
| `content` | 5 | 扩展 |
| `context` | 3 | 观察 |
| `structure` | 2 | 观察 |
| `chicago_citation` | 1 | 一次性 |
| `critique` | 1 | 一次性 |
| `evolution` | 1 | 一次性 |
| `influence` | 1 | 一次性 |
| `language` | 1 | 一次性 |
| `publication` | 1 | 一次性 |
| `publication_place` | 1 | 一次性 |
| `publication_type` | 1 | 一次性 |
| `reception_note` | 1 | 一次性 |
| `scope_note` | 1 | 一次性 |
| `visual_features` | 1 | 一次性 |
| `volume_issue` | 1 | 一次性 |

### term（15 张卡中 129 张）

| 字段键 | 出现 | 档 |
|---|---:|---|
| `term_original` | 113 | 扩展 |
| `definition` | 111 | 扩展 |
| `scope_note` | 97 | 扩展 |
| `related_terms` | 67 | 扩展 |
| `broader_terms` | 33 | 扩展 |
| `term_zh` | 29 | 扩展 |
| `evidence_basis` | 13 | 扩展 |
| `narrower_terms` | 11 | 扩展 |
| `context` | 5 | 扩展 |
| `evolution` | 5 | 扩展 |
| `historical_usage` | 4 | 观察 |
| `academic_translation_status` | 3 | 观察 |
| `distinction` | 3 | 观察 |
| `origin` | 3 | 观察 |
| `components` | 2 | 观察 |
| `critique` | 2 | 观察 |
| `function` | 2 | 观察 |
| `structure` | 2 | 观察 |
| `tool` | 2 | 观察 |
| `as_a_principle_not_a_script` | 1 | 一次性 |
| `carrier` | 1 | 一次性 |
| `carrier_context` | 1 | 一次性 |
| `content` | 1 | 一次性 |
| `contrast_term` | 1 | 一次性 |
| `cretan_path` | 1 | 一次性 |
| `dating` | 1 | 一次性 |
| `design_implication` | 1 | 一次性 |
| `development` | 1 | 一次性 |
| `diffusion` | 1 | 一次性 |
| `direction_of_derivation` | 1 | 一次性 |
| `document_genres` | 1 | 一次性 |
| `earliest_evidence` | 1 | 一次性 |
| `egyptian_path` | 1 | 一次性 |
| `etymology` | 1 | 一次性 |
| `examples_in_chapter` | 1 | 一次性 |
| `first_instances` | 1 | 一次性 |
| `historical_emergence` | 1 | 一次性 |
| `historical_significance` | 1 | 一次性 |
| `indus_path` | 1 | 一次性 |
| `influence` | 1 | 一次性 |
| `institutional_carriers` | 1 | 一次性 |
| `institutional_context` | 1 | 一次性 |
| `internal_division` | 1 | 一次性 |
| `later_evolution` | 1 | 一次性 |
| `later_languages` | 1 | 一次性 |
| `material_principle` | 1 | 一次性 |
| `operation` | 1 | 一次性 |
| `production_process` | 1 | 一次性 |
| `purpose` | 1 | 一次性 |
| `scribal_practice` | 1 | 一次性 |
| `shared_feature` | 1 | 一次性 |
| `social_function` | 1 | 一次性 |
| `structural_principle` | 1 | 一次性 |
| `sumerian_path` | 1 | 一次性 |
| `system_context` | 1 | 一次性 |
| `typological_boundary` | 1 | 一次性 |
| `writing_medium` | 1 | 一次性 |

### institution（15 张卡中 136 张）

| 字段键 | 出现 | 档 |
|---|---:|---|
| `official_name` | 126 | 扩展 |
| `institution_type` | 98 | 扩展 |
| `active_period` | 91 | 扩展 |
| `collections` | 62 | 扩展 |
| `publishing_roles` | 44 | 扩展 |
| `location` | 28 | 扩展 |
| `parent_institution` | 14 | 扩展 |
| `evidence_basis` | 8 | 扩展 |
| `context` | 3 | 观察 |
| `evolution` | 2 | 观察 |
| `function` | 2 | 观察 |
| `membership` | 2 | 观察 |
| `nature` | 2 | 观察 |
| `critique` | 1 | 一次性 |

### procedure（15 张卡中 44 张）

| 字段键 | 出现 | 档 |
|---|---:|---|
| `action_name` | 38 | 扩展 |
| `process_steps` | 34 | 扩展 |
| `outputs` | 31 | 扩展 |
| `constraints` | 18 | 扩展 |
| `quality_checks` | 18 | 扩展 |
| `inputs` | 17 | 扩展 |
| `materials_used` | 13 | 扩展 |
| `evidence_basis` | 6 | 扩展 |
| `steps` | 6 | 扩展 |
| `context` | 5 | 扩展 |
| `materials` | 4 | 观察 |
| `parameters` | 4 | 观察 |
| `tools` | 4 | 观察 |
| `products` | 3 | 观察 |
| `critique` | 2 | 观察 |
| `evolution` | 2 | 观察 |
| `historical_context` | 2 | 观察 |
| `purpose` | 2 | 观察 |
| `step_attribution` | 2 | 观察 |
| `associated_species` | 1 | 一次性 |
| `chronology` | 1 | 一次性 |
| `chronology_caution` | 1 | 一次性 |
| `dating` | 1 | 一次性 |
| `downstream_effect` | 1 | 一次性 |
| `example_works` | 1 | 一次性 |
| `findspots` | 1 | 一次性 |
| `interpretation` | 1 | 一次性 |
| `later_use` | 1 | 一次性 |
| `operating_mechanism` | 1 | 一次性 |
| `operational_meaning` | 1 | 一次性 |
| `product_form` | 1 | 一次性 |
| `related_procedures` | 1 | 一次性 |
| `role_division` | 1 | 一次性 |
| `roles` | 1 | 一次性 |
| `workshop` | 1 | 一次性 |

### culture（15 张卡中 27 张）

| 字段键 | 出现 | 档 |
|---|---:|---|
| `culture_name` | 21 | 扩展 |
| `diagnostic_assemblage` | 19 | 扩展 |
| `geographic_range` | 19 | 扩展 |
| `dating` | 18 | 扩展 |
| `production_technique` | 16 | 扩展 |
| `technology_modes` | 16 | 扩展 |
| `successor_cultures` | 13 | 扩展 |
| `research_controversy` | 11 | 扩展 |
| `type_site` | 10 | 扩展 |
| `predecessor_cultures` | 8 | 扩展 |
| `evidence_basis` | 7 | 扩展 |
| `artifact_assemblage` | 6 | 扩展 |
| `associated_species` | 6 | 扩展 |
| `period` | 6 | 扩展 |
| `naming_origin` | 5 | 扩展 |
| `raw_materials` | 5 | 扩展 |
| `products` | 3 | 观察 |
| `context` | 2 | 观察 |
| `scope_note` | 2 | 观察 |
| `settlement` | 2 | 观察 |
| `technology` | 2 | 观察 |
| `cognitive_implication` | 1 | 一次性 |
| `critique` | 1 | 一次性 |
| `evolution` | 1 | 一次性 |
| `function_debate` | 1 | 一次性 |
| `handaxe_typology` | 1 | 一次性 |
| `interpretive_issue` | 1 | 一次性 |
| `religion` | 1 | 一次性 |
| `subsistence` | 1 | 一次性 |
| `writing` | 1 | 一次性 |

### polity（15 张卡中 31 张）

| 字段键 | 出现 | 档 |
|---|---:|---|
| `period` | 24 | 扩展 |
| `polity_name` | 21 | 扩展 |
| `territory` | 15 | 扩展 |
| `polity_form` | 12 | 扩展 |
| `economic_basis` | 11 | 扩展 |
| `craft_organization` | 10 | 扩展 |
| `ruling_structure` | 8 | 扩展 |
| `capital_or_centers` | 7 | 扩展 |
| `historiographic_note` | 7 | 扩展 |
| `evidence_basis` | 5 | 扩展 |
| `social_stratification` | 5 | 扩展 |
| `technical_innovations` | 5 | 扩展 |
| `evolution` | 4 | 观察 |
| `writing` | 4 | 观察 |
| `critique` | 3 | 观察 |
| `end` | 3 | 观察 |
| `context` | 2 | 观察 |
| `sign_systems` | 2 | 观察 |
| `archaeological_context` | 1 | 一次性 |
| `attribution_gap` | 1 | 一次性 |
| `building_program` | 1 | 一次性 |
| `chronological_relation` | 1 | 一次性 |
| `governance` | 1 | 一次性 |
| `ruling_structure / territory / economy / writing` | 1 | 一次性 |
| `scope_note` | 1 | 一次性 |

### event（15 张卡中 40 张）

| 字段键 | 出现 | 档 |
|---|---:|---|
| `date` | 36 | 扩展 |
| `result` | 35 | 扩展 |
| `participants` | 19 | 扩展 |
| `cause` | 15 | 扩展 |
| `location` | 8 | 扩展 |
| `associated_works` | 4 | 观察 |
| `source_basis` | 4 | 观察 |
| `critique` | 3 | 观察 |
| `evolution` | 1 | 一次性 |
| `historiographical_note` | 1 | 一次性 |
| `process` | 1 | 一次性 |

### building（15 张卡中 22 张）

| 字段键 | 出现 | 档 |
|---|---:|---|
| `building_type` | 15 | 扩展 |
| `structure` | 14 | 扩展 |
| `built_when` | 11 | 扩展 |
| `commissioner` | 8 | 扩展 |
| `current_state` | 6 | 扩展 |
| `scale` | 5 | 扩展 |
| `material` | 4 | 观察 |
| `plan` | 3 | 观察 |
| `context` | 2 | 观察 |
| `type` | 2 | 观察 |
| `evidence_basis` | 1 | 一次性 |
| `evolution` | 1 | 一次性 |

### place（15 张卡中 19 张）

| 字段键 | 出现 | 档 |
|---|---:|---|
| `historical_names` | 12 | 扩展 |
| `related_events` | 12 | 扩展 |
| `modern_name` | 11 | 扩展 |
| `spatial_scope` | 10 | 扩展 |
| `administrative_context` | 8 | 扩展 |
| `coordinates` | 5 | 扩展 |
| `evidence_basis` | 2 | 观察 |
| `associated_material` | 1 | 一次性 |
| `country` | 1 | 一次性 |
| `discovery_history` | 1 | 一次性 |
| `extent` | 1 | 一次性 |
| `geographic_features` | 1 | 一次性 |
| `place_type` | 1 | 一次性 |
| `political_sequence` | 1 | 一次性 |
| `research_significance` | 1 | 一次性 |
| `resource_endowment` | 1 | 一次性 |
| `settlement_history` | 1 | 一次性 |
| `significance_for_design` | 1 | 一次性 |
| `site_role` | 1 | 一次性 |

### civilization（15 张卡中 8 张）

| 字段键 | 出现 | 档 |
|---|---:|---|
| `period` | 8 | 扩展 |
| `writing` | 7 | 扩展 |
| `settlement_system` | 5 | 扩展 |
| `state_form` | 5 | 扩展 |
| `end` | 4 | 观察 |
| `geography` | 4 | 观察 |
| `technology_set` | 4 | 观察 |
| `context` | 2 | 观察 |
| `critique` | 2 | 观察 |
| `evidence_basis` | 2 | 观察 |
| `technology` | 2 | 观察 |
| `capital_or_centers` | 1 | 一次性 |
| `craft_organization` | 1 | 一次性 |
| `culture_name` | 1 | 一次性 |
| `decline` | 1 | 一次性 |
| `diagnostic_assemblage` | 1 | 一次性 |
| `economic_basis` | 1 | 一次性 |
| `geographic_range` | 1 | 一次性 |
| `polity_form` | 1 | 一次性 |
| `production_technique` | 1 | 一次性 |
| `products` | 1 | 一次性 |
| `ruling_structure` | 1 | 一次性 |
| `sign_systems` | 1 | 一次性 |
| `social_stratification` | 1 | 一次性 |
| `technical_innovations` | 1 | 一次性 |
| `territory` | 1 | 一次性 |
| `type_site` | 1 | 一次性 |
| `urban_form` | 1 | 一次性 |

### family（15 张卡中 3 张）

| 字段键 | 出现 | 档 |
|---|---:|---|
| `members` | 4 | 观察 |
| `duration` | 3 | 观察 |
| `lineage_origin` | 3 | 观察 |

### archive（15 张卡中 1 张）

| 字段键 | 出现 | 档 |
|---|---:|---|
| `archival_unit` | 1 | 一次性 |
| `document_type` | 1 | 一次性 |
| `evidence_basis` | 1 | 一次性 |
| `publication_state` | 1 | 一次性 |
| `support` | 1 | 一次性 |

## F2 违反手册 5.5「四类移出内容」（0）

这些键属别的层（元数据 aliases／来源语境／评价与争议），留在知识主体即一条信息两个位置。

- 无。

## F3 同卡同时使用同义两键（0）

一字段一属性被拆成两行，读数会重复。

- 无。

## F4 占位词（整段值）（0）

手册 5.4 第 3 条：无内容整段不出现，不写「待补」「None」。

- 无。

## F5 「（待补）」括注（0）

「未载」是来源沉默，「（待补）」是按我们的计划留空——前者可写，后者不可。

- 无。

## F6 五节缺必备节（0）

手册 5.3：描述／知识主体／关系不可省。

- 无。

## F7 证据表 field 列在卡里找不到锚点

`status.py` 用「卡内字段 − 证据 field − 来源沉默」算缺口；名字对不上，
就会把有证据的字段报成无证据，同时把不存在的字段算成已证。

- 无。

## F8 同一张证据表内引文复用

不是错，但决定「一行一陈述」能否成立：一句话被 N 个字段共用，
说明这一行是照**行**填的，不是照**陈述**填的。复用率高的表，判读时必被拆。

| 证据表 | 行数 | 复用行 | 不同引文 |
|---|---:|---:|---:|
| `acheulean.md` | 16 | 11 | 5 |
| `la-tene-culture.md` | 12 | 11 | 1 |
| `hallstatt-culture.md` | 12 | 10 | 2 |
| `oldowan.md` | 13 | 10 | 3 |
| `roman-empire.md` | 18 | 9 | 9 |
| `uruk-culture.md` | 11 | 8 | 3 |
| `jurgensen-thomsen.md` | 9 | 8 | 1 |
| `oracle-bone-script.md` | 12 | 8 | 4 |
| `philon-of-byzantium.md` | 10 | 7 | 3 |
| `olduvai-gorge.md` | 9 | 7 | 2 |
| `composite-tool.md` | 10 | 7 | 3 |
| `cuneiform.md` | 13 | 7 | 6 |
| `ahiram-sarcophagus.md` | 9 | 7 | 2 |
| `holmgaard-bow.md` | 8 | 7 | 1 |
| `indus-seal.md` | 11 | 7 | 4 |
| `jomon-cooking-vessel.md` | 10 | 7 | 3 |
| `indus-valley-civilization.md` | 12 | 6 | 6 |
| `piece-mold-casting.md` | 9 | 6 | 3 |
| `folding-furniture.md` | 8 | 6 | 2 |
| `phoenician-alphabet.md` | 9 | 6 | 3 |
| `lydian-coin.md` | 10 | 6 | 4 |
| `potters-wheel.md` | 9 | 6 | 3 |
| `sumerian-cylinder-seal.md` | 12 | 6 | 6 |
| `sumer.md` | 12 | 5 | 7 |
| `zhou-dynasty.md` | 11 | 5 | 6 |
| `papyrus-making.md` | 7 | 5 | 2 |
| `three-age-system.md` | 9 | 5 | 4 |
| `portland-vase.md` | 8 | 5 | 3 |
| `tutankhamun-folding-chair.md` | 10 | 5 | 5 |
| `mesopotamia.md` | 8 | 4 | 4 |
| `shang-dynasty.md` | 12 | 4 | 8 |
| `levallois-technique.md` | 6 | 4 | 2 |
| `mechanics-syntaxis.md` | 5 | 4 | 1 |
| `acheulean-handaxe.md` | 7 | 4 | 3 |
| `kismos-chair.md` | 8 | 4 | 4 |
| `egypt-dynastic-state.md` | 11 | 3 | 8 |
| `taotie-motif.md` | 8 | 1 | 7 |
| `dawenkou-culture.md` | 5 | 1 | 4 |
| `longshan-culture.md` | 7 | 1 | 6 |
| `qin-script-unification.md` | 4 | 1 | 3 |
| `nile-valley.md` | 4 | 1 | 3 |
| `xia-dynasty.md` | 7 | 1 | 6 |
| `albums-statistique-graphique.md` | 3 | 1 | 2 |
| `hieroglyphic-writing.md` | 12 | 1 | 11 |
| `jinwen.md` | 7 | 1 | 6 |
| `plow.md` | 9 | 1 | 8 |
