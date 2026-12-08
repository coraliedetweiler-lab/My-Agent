# 《设计史论》课程专题知识库

## 制作技术如何改变设计？——以马格林《世界设计史》为中心

从青花瓷的颜料来源到布鲁尔的座椅框架，追踪材料、制作工序和生产分工怎样改变设计。两卷教材共 37 章，选取 83 个案例，整理为 284 个知识元和 287 条书内关系。

**[阅读建设报告 PDF](world-design-history/report.pdf)**　·　[下载 Word 版](world-design-history/report.docx?raw=1)　·　**[下载可离线使用的知识库 ZIP](world-design-history.zip?raw=1)**

### 怎样查看交互图谱

下载上方 ZIP，完整解压后在浏览器中打开 `world-design-history/graph.html`。图谱无需安装软件。直接在 GitHub 点开 HTML 文件会看到源代码。

- 搜索“布劳耶”，查看两种中文译名怎样汇入同一张人物卡。
- 点选连线，核对方向、关系词和教材出处。右侧的“专题选读”对应报告第 6 页的三张局部图。
- 打开 `index.html` 按章阅读。原书与论文全文未随库分发，馆藏和文献外链需要联网。

![全书知识图谱预览](world-design-preview.png)

### 不下载也可以查阅

[专题目录](world-design-history/README.md)　·　[教材案例](world-design-history/cases.md)　·　[知识卡](world-design-history/nodes.md)　·　[关系表](world-design-history/relations.md)　·　[专题文献](world-design-history/readings.md)　·　[原文核对与修订记录](world-design-history/review.pdf)

[结构化数据](world-design-history/data.json)与[重建脚本](world-design-history/build.py)可用于复算。另列 8 项正文选读、2 篇仅查摘要的论文线索、7 条馆藏著录。书内关系数只统计能回查教材的条目。12 项文献对照中，个人抽检了圆柱印章、红蓝椅和青花瓷三项。

---

## 原有工作流资料

[知识蒸馏工作流目录](knowledge-distillation-workflow/)　·　[My-Agent 项目](My-Agent/)　·　[复用说明](reuse-guide.md)

<details>
<summary>展开原项目说明（与课程作业分开）</summary>

原说明中的工作流导出包请参见上方工作流目录。课程作业请使用本页顶部的下载入口。

# 工作流系统完整复刻

已将当前项目的完整工作流导出为 **knowledge-distillation-workflow.zip**。先将压缩包解压到原仓库之外的独立目录，再阅读包内 `REUSE.md`。

采用 ZIP 隔离，是因为原仓库的 Skill 检查器会发现嵌套目录中的第二套 `SKILL.md`。压缩包不会成为当前项目的第二套活跃规则。

## 交付内容

- [工作流源目录](knowledge-distillation-workflow/)：约 2.92 MiB，235 个文件；保留原目录结构和隐藏配置目录。
- [复用说明](reuse-guide.md)：系统工作流、目录说明、领域适配、Python、Claude 链接、Hook 和 Git 门禁说明。
- [文件来源与哈希清单](workflow-copy-manifest.json)：187 个原文件与 47 个新增模板/辅助文件逐项区分；清单自身另计 1 个文件。
- [归档校验值](SHA256SUMS.txt)：ZIP 的 SHA-256。
- [验证报告](validation-report.md)、[机器可读报告](validation-report.json)：复制完整性、隔离测试及未验证项。
- `verify_copy.py`：不解压也可检查 ZIP 内每个文件的完整性。
- `build_workflow_copy.py`：从当前源仓库重新导出的可复现工具；默认拒绝覆盖已有 ZIP，明确传入 `--replace` 才更新本导出包。
- `validate_export.py`：在系统临时目录中解压并验证整个交付包。
- `run_portable_tests.py`：包内 `portable/run_tests.py` 的源文件；以包内版本作为使用入口。

## 复刻范围

完整保留 `AGENTS.md`、`CLAUDE.md`、`.agents/pipeline.md`、18 个 Skills、全部参考契约与 guards、Codex/Claude 适配、41 个 Python 执行脚本、39 个 Python 测试文件、领域配置、依赖声明、CI，以及图谱展示代码与本地静态依赖。

18 个 Skills：`system-upgrade`、`ingest`、`verify`、`audit-confidence`、`lint`、`reconcile`、`build-hierarchy`、`enrich`、`evolve-hierarchy`、`synthesize`、`compose`、`query`、`retrospect`、`encoding-check`、`inspector`、`read-full`、`system-review`、`knowledge-graph`。

本次保持源系统完整，没有采用此前对话中已撤回的功能取舍，也没有把当前讨论写成新规则。研究资料、知识单元、实际关系、旧工作包与历史验收状态未随系统迁移；只提供空的数据目录和明确标记的新项目模板。

## 验证结果

- 187 个原文件均与当前源文件匹配，复制差异为 0。
- 包内 234 个被清单覆盖的文件均通过哈希检查，ZIP CRC 正常。
- 18 个 Skills 的唯一性、脚本依赖、参考契约和注册表检查通过。
- 隔离测试：**250 项通过，16 个子测试通过**。5 个依赖原领域数据的用例使用临时合成 fixture，原执行脚本、测试和断言均未修改。
- 测试后重新核对包内文件，哈希仍一致。

这证明复制完整和测试行为可复现，不表示新领域已适配、客户端 Hook 已启用或新知识库已通过发布门禁。源领域配置、页面文案和环境命令需要按 `reuse-guide.md` 适配。

## 快速检查

在本目录运行：

```powershell
python -X utf8 -B verify_copy.py knowledge-distillation-workflow.zip
```

在解压后的新目录运行：

```powershell
python -m pip install PyYAML pytest
python -X utf8 -B portable/verify_copy.py .
python -X utf8 -B scripts/skill_registry.py
python -X utf8 -B portable/run_tests.py
```

只向当前项目新增了 `COPYS/`，未修改原工作流、知识或来源，未提交或推送。

</details>
