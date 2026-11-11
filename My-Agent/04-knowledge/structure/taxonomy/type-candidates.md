# 类型候选观察队列

> 本文件记录尚待晋升为正式 knowledge unit 类型的候选。候选类型先在此观察，积累足够证据后经 `evolve-hierarchy`、`sys-audit` 与状态诚实门槛审查晋升。候选类型不得直接写入正式 taxonomy，也不得用于正式 KU 写回。

## 候选类型

| type | 中文名 | 角色 | 触发来源 | 状态 |
|---|---|---|---|---|
| civilization | 文明 | 长期延续的文化/历史共同体，跨多个王朝或政体 | 早期文明材料中反复出现；埃及、苏美尔等实体超出 `place`（地理坐标点）的语义范围 | proposed |
| state | 国家/王朝 | 有政治组织与制度、具时限性的政治实体 | 同上；需与 `civilization` 区分「政治制度层面」 | proposed |

## 候选字段

候选类型的类型专有字段（晋升正式类型时纳入 `knowledge-unit-field-contract.md` 第五节）：

- **civilization（文明）**：`location`（地理范围）、`time_span`（起止）、`core_features`（核心特征）、`major_achievements`（主要贡献）、`contained_states`（包含的王朝/政体，指向 state）。
- **state（国家/王朝）**：`capital`（都城）、`ruling_period`（统治时期）、`rulers`（统治者）、`political_system`（制度）、`predecessor_state` / `successor_state`（前后继）、`belongs_to_civilization`（所属文明，指向 civilization）。

## 与现有类型的边界

- `civilization` / `state` 与 `place` 的区别：`place` 是地理坐标点/区域（尼罗河、克里特岛、美索不达米亚），而 `civilization` / `state` 是政治/文化共同体（埃及、中国、商朝）。
- `civilization` 与 `state` 的区别：`civilization` 是文化历史层面、跨多个政体的共同体（埃及文明可包含早王朝、古王朝、中王朝、新王朝）；`state` 是具体有政治制度的政体（商朝、周朝、波斯帝国、城邦）。
- `state` 与 `institution` 的区别：`institution` 是组织/机构（学校、政府、神庙），`state` 是国家/王朝级的政治共同体，跨度更大。

## 晋升条件（需同时满足）

1. 候选在摄入、查询、审查中反复出现，且现有 8 类无法清晰表达其语义角色。
2. 已形成稳定的类型边界与判定规则（不与其他类型重叠）。
3. 至少积累若干实际 KU 样例，证明独立成类的必要性。
4. 通过 `evolve-hierarchy` 的 evidence / boundary test / hierarchy impact 审查，并记录迁移映射。

## 观察记录

- 2026-11-04：从《早期文明》材料识别到 `place` 与「政治/文明实体」的语义错配，提出 `civilization` / `state` 两个候选类型。
