# 领域配置总入口

本目录保存当前知识库的可替换领域配置。通用规则仍以 `AGENTS.md` 为权威；本目录定义的是「多主题通用个人知识库」这一实例的类型、维度、验证和输出偏好。

## 一、当前领域

- **领域形态**：多主题通用个人知识库（multi-topic personal knowledge base）
- **核心研究对象**：个人关注、阅读、研究的各类主题，不预设单一垂直领域
- **组织方式**：采用 8 类 knowledge unit + 4 类 structure node 的通用三层架构，通过多个 Domain 并存承载不同主题
- **当前知识规模**：以 `06-runtime/state/current-health.json` 的实时扫描为准
- **基础类型覆盖**：8/8（person / institution / place / work / publication / term / procedure / event）
- **当前 Domain**：无（初始为空，随摄入按 `domain-registry.md` 候选条件逐步建立）

## 二、配置文件

| 文件 | 职责 |
|---|---|
| `taxonomy-registry.md` | 知识元类型体系：基础类型、候选类型、晋升/合并/弃用规则 |
| `domain-registry.md` | Level 1 Domain：候选条件、演化边界与生命周期 |
| `dimension-registry.md` | Level 2 维度体系：候选条件、拆分/合并/弃用规则 |
| `workflow-overrides.md` | 对象、候选、层级演化与状态诚实的覆盖规则 |

## 三、候选观察队列

| 文件 | 职责 |
|---|---|
| `04-knowledge/structure/taxonomy/type-candidates.md` | 类型候选观察队列 |
| `04-knowledge/structure/dimension-candidates.md` | 维度候选观察队列 |

## 四、当前执行约束

1. 不直接新增正式类型。新类型先进入候选观察队列。
2. 不直接新增正式 Domain 或 Level 2 维度。先进入候选观察队列。
3. 能作为 `sub_type` 解决的问题，不晋升为新 `type`。
4. 能作为 Topic 或 Level 3 Theme 解决的问题，不晋升为新 Domain 或 Level 2 Dimension。
5. 类型、维度或 Domain 晋升必须通过 `evolve-hierarchy` 与状态诚实门槛；无人工工作流下由 Agent 写明 evidence、boundary test、hierarchy impact 与 unresolved items。
6. 若通用 Skill 与本领域配置出现可复现冲突，按 `AGENTS.md` 优先级解释并触发 `system-upgrade`，不得长期保留两套活跃规则。
7. 若确认某条领域经验需要升级为系统规则，应移交 `system-upgrade`，而不是只停留在对话中。

## 五、状态快照入口

本项目默认按 workflow-first 工作流执行。以下命令只用于生成辅助状态快照，不是领域配置、知识裁决或工作流完成标准：

```bash
python scripts/audit_repo.py
```

该辅助工具会实时统计：

- 知识元数量和类型覆盖
- 必需字段与推荐字段缺失
- `MIGRATION_TODO` 来源队列
- `UNVERIFIED` 队列
- Markdown 链接和 `local_file` 可达性
- 类型候选信号与维度候选信号
- intake → processing 数据流完整性

语义阅读、类型判断、层级演化和关系裁决仍由 Agent / Skill Contract 处理。
