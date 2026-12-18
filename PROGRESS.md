# Learning progress

## 最新状态：Module 1–8 已完成，进入作品集收束（2026-12-18）

> **Module 1–8 已完成当前课程材料对应的概念、实验、复习和作品集文档闭环；今天完成课程级总览与能力清单。这里的“完成”指课程学习与总结完成，不等于综合工具已经上线。**

### 今日学习内容

1. 完成 Module 6 → Module 7 的短衔接：Module 6 关注 workflow 如何评估和调度，Module 7 进一步讨论工具与数据如何标准化接入。
2. 理解 MCP（Model Context Protocol）解决的核心痛点：没有统一标准时，M 个应用分别对接 N 个工具，重复工作量近似 `M × N`；采用统一协议后，工作量近似 `M + N`。
3. 区分 MCP Client 与 MCP Server：Client 是想使用工具和数据的应用；Server 是把外部系统包装成 MCP 接口、暴露资源和工具的服务。
4. 区分 MCP Resource 与 MCP Tool：Resource 主要提供上下文，通常由 Client 按资源标识读取；Tool 是可调用的函数接口，由模型提出调用请求，并由 Client 做权限与执行边界控制。
5. 用 GitHub 例子走通两条路径：读取仓库 README 作为 Resource 并放入 LLM context；查询最新 Pull Request 作为 Tool 调用并生成摘要。
6. 明确安全边界：MCP 不会让模型本体变聪明；模型可以提出 Tool 调用，但不应绕过 Client 的权限、参数校验和用户确认策略。

### Module 7 已完成内容

- 非 LLM 组件优化：固定查询、Gold-standard、时间范围和下游摘要流程，只改变 `top_k`。
- LLM 五种优化方法：Prompt、Few-shot、模型选择、任务拆解/Reflection、Fine-tuning。
- 模型选择：用 personal evals、traces、component-wise eval 和 end-to-end eval 判断，不以模型声誉替代证据。
- 成本与延迟：先守质量门槛，再优化调用次数、token、并行度、缓存和模型路由。
- 作品集业务层：把技术失败翻译成返工成本、漏检/误报单价和盈亏平衡点；示例参数明确标注为占位值。

以上内容均已记录到对应笔记、实验报告和作品集页面；全课程回看与作品集收束已产出 `notes/course-overview.html` 与 `notes/module-capability-checklist.html` 两份综述文档。

### 后续计划：进入作品集整理，把 1–7 拼成综合工具属于独立计划

1. 作品集入口与主页叙事保持一致：先 non-claims，再展示 Case D 失败→归因→修正与业务成本。
2. 将业务层章节的示例参数替换为实测值前，保留“待测”状态，不把占位数字当作真实收益。
3. 运行 Module 1–7 的逐目录测试，并保存测试分母、失败归因和网络推送结果。
4. Module 8 单独学习；在 Module 8 和全课程复盘完成前，不迁移外部框架或启动综合大工具。

## Overall

- Current stage: 八课课程内容与课程级作品集总结已完成，当前进入作品集收束与后续综合工具决策阶段
- Course progress: Module 1–8 已完成当前材料对应的主要概念、实验、复习和总结
- Portfolio stage: 已建立 `PORTFOLIO.md`，正在把各实验按 Agent 工程能力重新组织展示
- Modules done: Module 1 Introduction and agentic workflows；Module 2 Reflection；Module 3 Tool use；Module 4 Practical tips for building agents / Evaluation；Module 5 Patterns for highly autonomous agents；Module 6 Component-level evaluation and agentic workflow benefits
- Small-test rule: 每个课程小节完成一个小测试；每次实验覆盖正常场景和失败场景；全部课程完成后再进入综合大工具项目
- Final project direction: 业务研究与决策证据助手（暂定，使用虚拟数据）
- Learning upgrade: 从单次生成、固定工具和 JSON 计划，升级到对象感知 Reflection、Tool Use Loop、component-level Evaluation、Research Agent、Code as Action、安全执行边界、multi-agent 评估和轻量 Agent Harness 原理
- GitHub practice: 研究优秀开源工程中的 README、架构、工具注册、测试和错误处理结构，不复制课程原文或私有数据；公开 GitHub 惊喜先登记为候选输入，必须经用户确认、合成实验和回归测试后才能迁移
- Discovery track: 已确认课程中的 Xin Yao Wang 对应公开作者 Xingyao Wang（GitHub: `xingyaoww`）；建立 `notes/github-discovery-track.md`
- Current focus: Module 1–7 已有可运行 artifact 与测试，当前进行作品集整理与证据收口；全课程回看已收成两份综述文档，把 1–7 拼成综合工具属于后续独立计划。Harness 只作为跨课程的理解框架，不提前做平台化迁移。当前改进版 multi-agent 在小型合成集上超过 baseline，但暂不把它视为普适默认方案，也不推进生产级 Sandbox
- Course-first boundary: 八节课程和整体复盘完成前，Andrew Ng、Xingyao Wang、DeepSeek Harness 等公开项目只作为“惊喜彩蛋”和参考资料，不改变主项目架构、不新增迁移实验
- Post-course gate: Module 8 完成后，先做全课程总结，再由用户确认候选启发；只有通过虚拟数据、失败边界、回归测试和证据比较，才允许纳入正式项目

- Project goal: learn by building reliable, reusable agentic systems through small, testable experiments
- Project promise: every lesson should leave a runnable artifact, a test boundary, a failure record, and a reusable learning path
- Learning scope: agent design patterns, planning, tool use, reflection, evaluation, controlled execution, and multi-agent systems
- Last updated: 2026-12-18 16:55

## Course modules

| Module | Status | Evidence |
|---|---|---|
| 1. Introduction to agentic workflows | Done | `notes/00-two-day-learning-summary.md`；Agent vs hardcoded tool、workflow、task decomposition、evals、design patterns |
| 2. Reflection design pattern | Done | `labs/01-direct-generation-vs-reflection/`；Direct Generation vs Reflection、object identification、criteria、chart workflow |
| 3. Tool use | Done | `labs/03-tool-use-loop/`；四个工具、工具注册表、orchestrator、trace、15 个测试 |
| 4. Practical tips for building agents | Done | `evaluations/`、`labs/04-research-agent/`；Evaluation、Error Analysis、component attribution、Research Agent、量化指标 |
| 5. Patterns for highly autonomous agents | Done | `labs/02-json-planning/`、`labs/05-code-as-action/`、`labs/06-multi-agent-evaluation/`；Planning with Code Execution、Code as Action、Critic validation gate、single-agent baseline 与 multi-agent 回归对比 |
| 6. Component-level evaluation and agentic workflow benefits | Done | Component-level Evaluation、gold-standard、Precision/Recall/F1、Sequential/Parallel/Manager、正常/失败/边界测试、Manager Workflow、end-to-end regression；19 个 Module 6 测试通过 |
| 7. MCP and component optimization | Done | MCP、Resource/Tool、WebSearch `top_k` 组件优化、LLM 五种优化方法、模型选择评估、成本/延迟取舍；复习笔记与 5 个实验测试通过 |
| 8. Final course section | Not started | 尚未学习；作品集收口完成后再单独开始 |

### Module 5 first comparison result

- Same synthetic test set: 5 cases, 4 expected successes, 1 expected safety block
- Single-agent baseline: success rate 60.0%, unexpected failure rate 50.0%, average trace length 2.4
- Multi-agent team: success rate 40.0%, unexpected failure rate 50.0%, average trace length 2.8
- Initial decision: first team version did not beat baseline; it had 40% success, 50% unexpected-failure rate, and 2.8 average trace steps
- Improved team: added explicit handoff contracts and Critic validation gate; Planner uses declared inferred questions and Researcher uses declared verified fallback evidence
- Regression result: multi-agent v2 reached 80% success, 0% unexpected-failure rate, and 6.6 average trace steps; baseline remained 60%, 50%, and 2.4
- Decision: retain multi-agent for tasks where reliability gain justifies coordination overhead; do not treat it as a universal default until a larger test set confirms the result
- Evidence: `labs/06-multi-agent-evaluation/COMPARISON-REPORT.txt`

## Completed artifacts and evidence

### Module 1: foundations

- 区分 Agent 与 hardcoded tool
- 理解 agentic workflow、task decomposition、runtime decision 和 evals
- 明确 Agent 设计模式是业务能力的放大器，不是专业判断的替代品

### Module 2: Reflection

- 完成 Direct Generation vs Reflection 闭环
- 识别输出对象，再理解用途，再选择匹配 criteria
- 研究图表关注 readability、clarity、completeness、单位、时间范围和来源
- 日程卡、研究报告等对象不能机械套用同一套检查标准

### Module 3: Tool use

- 完成 `read_dataset`、`calculate_changes`、`check_data_quality`、`generate_summary`
- 用注册表把 `next_step` 映射到真实函数
- 用循环实现选择工具 → 执行 → 观察 → 更新状态 → 继续或安全停止
- 记录 done、upstream error、max steps、unknown tool 等停止条件
- Lab 03 共 15 个测试通过

### Module 4: Evaluation / Error Analysis / Research Agent

- 错误分析不只问结果好不好，而是定位具体组件
- 区分“本来就该拦截”和“本来应该成功却失败”
- 复用 trace 和 failure samples 统计错误频次并选择 top priority
- Research Agent 已完成 Tool Use 基线 + Reflection + Evaluation 的组合
- `error_analyzer.py` 已输出：`expected_success_count`、`failure_rate`、`unexpected_failure_rate`、`component_share`
- 当前量化报告：7 个样本、5 个预期成功、3 个意外失败；`3/5=60.0%`；`read_dataset` 占意外失败 `3/3=100.0%`
- Evaluation 目录 11 个测试通过
- 测试过程中发现多个 `executor.py` 导致的模块导入冲突；修复后仍保留为工程失败记录，说明测试环境、导入路径、模块边界和命名空间也属于系统组件

### Module 5: autonomous-agent patterns, completed

- 已理解 fixed-tool approach 的 brittle / inefficient 问题
- 已理解 Planning with Code Execution：代码可以组合函数并直接表达多步计划
- 已完成 Code as Action 最小实验：标签提取、AST 基础检查、受限 namespace、结构化错误返回
- 已测试正常计算、缺少标签、文件访问拒绝、运行时错误；4 个自动化测试通过
- 今日额外边界测试覆盖：导入模块、dunder 属性、标签缺失；均被结构化拒绝
- 演示了执行错误反馈后的修复重试：第一次成功、第二次 NameError、第三次修复后成功
- 已明确 RestrictedExecutor 是学习版原型，不是生产级 Sandbox
- 已理解 autonomy 越高，flexibility 越强，但 predictability、controllability、safety、observability 要求也越高
- multi-agent system 的收益仍需与 single-agent baseline 比较，不能默认更好
- Component-level Evaluation：用 gold-standard、Precision、Recall、F1 单独测量组件职责，降低端到端评估的成本和噪声
- Communication patterns：区分 sequential、parallel、manager-coordinated workflow；模式选择应匹配任务依赖结构
- Agentic workflow benefits：better performance、parallelism、modularity；收益必须和成本、延迟、协调开销一起评估
- 今天的英文知识检查已完成：能够解释组件评估边界，以及多 Agent 的角色分工、动态调度和风险

### Module 6: component-level evaluation and workflow benefits（Done）

- 已完成 Component-level Evaluation 的概念理解：整体评估成本高且噪声大，组件评估只测单个组件是否完成职责。
- 已用虚拟搜索结果计算 Precision=66.7%、Recall=50.0%、F1=57.1%。
- 已理解 gold-standard 是组件质量评估的参考集合；组件变好仍需端到端回归确认。
- 已完成 Multi-agent communication patterns 的概念学习：sequential、parallel、manager-coordinated workflow；**尚未完成对应的最小实验闭环**。
- 已完成 Agentic Workflow Benefits 的概念学习：better performance、parallelism、modularity，以及成本、延迟和协调风险；**尚未完成可运行验证和对照测试**。
- 已完成英文知识检查：能解释线性流程、动态分派、并行任务与角色分工。
- 已实现并测试 Sequential vs Parallel 最小实验：相同三项独立任务、相同模拟数据和耗时；正常路径两者质量均为 6/9=66.7%，Sequential 等效等待 14s、Parallel 7s；Parallel 增加 1 个合成协调开销单位。
- 已覆盖失败路径：客单价任务失败时，两种模式均保留榜单和新闻的 4 个有效结果；Parallel 需要额外处理 partial-result merge。未知 Manager 模式会被拒绝。
- 已完成 Manager Workflow 实验：Manager 会检查中间结果，只重试失败或质量不足的任务，并在 `max_retries=1` 后安全停止；覆盖正常、可恢复失败、质量不足和永久失败边界。
- 已完成真正的 end-to-end regression：同一任务、同一合成 fixture 下比较 Sequential、Parallel、Manager；正常路径质量均 66.7%，Parallel 等效等待 7s，Manager 保持 7s 但协调开销更高；Manager 能恢复一次性失败并避免重跑成功任务。
- Module 6 工程实验闭环完成，用户已确认标记 Done；随后完成 Module 7。
- Module 6 结论：局部通信模式改进没有改变当前合成 fixture 的正常路径质量；Parallel 将等效等待从 14s 降至 7s；Manager 在增加协调开销的前提下，能只重试失败节点并对永久失败安全停止。

### Module 7 完成记录

- MCP 核心：`M × N → M + N`、Client / Server、Resource / Tool、`Model proposes → Client governs → Server executes`。
- 非 LLM 组件：固定查询、Gold-standard、时间范围和摘要流程，只改变 `top_k`；5 个测试通过。
- 实验结果：`top_k=4` 为 P/R/F1 `100.0%/66.7%/80.0%`；`top_k=10` 为 `40.0%/66.7%/50.0%`；`top_k=20` 为 `30.0%/100.0%/46.2%`。
- LLM 优化：Prompt、Few-shot、模型选择、任务拆解/Reflection、Fine-tuning；模型选择需 personal evals、traces、component-wise eval 和 end-to-end eval。
- 成本与延迟：质量门槛优先，再优化 token、调用次数、并行度、缓存和路由。
- 作品集业务层：单条成本四池、Case D 返工成本、Case F 漏检/误报单价、828 单盈亏平衡；占位参数已明确标注，不宣称真实业务收益。
- Module 7 已完成当前材料对应的工程闭环并标记 Done；Module 8 完成课程回看与作品集收束。

### 作品集整理计划

1. 维护作品集主页、README 与业务层图片版的内容一致性。
2. 将参数台账中的占位值替换为实测值前，先补齐业务侧数据来源与分母。
3. 运行全量测试并记录通过数、失败归因和推送状态。
4. 课程主体已完成；下一步是否启动综合工具，需另行设计和确认。Agent Formation 继续保持独立。

## Quantitative learning record

- `failure rate = failures / all cases`
- `unexpected failure rate = unexpected failures / expected-success cases`
- `component share = component failures / unexpected failures`
- 用户练习：20 个样本、12 个应成功、3 个意外失败 → `3/12 = 25%`
- 当前 fixture：7 个样本、5 个应成功、3 个意外失败 → `3/5 = 60%`
- 组件优先级初步依据错误频次，但严重程度、用户影响、修复成本和安全性可能改变最终排序

## What I understand

- Agent 不只是多调用几次模型，关键是由谁决定下一步行动。
- Reflection 需要明确 criteria，且 criteria 必须匹配被检查的输出对象。
- Tool use 中，LLM 输出工具调用请求，真正执行函数的是开发者侧代码。
- Evaluation 应先看失败样本和 trace，再决定改哪个组件。
- Code as Action：代码本身可以承载多步计划；灵活性增加时，执行边界和安全要求也增加。
- 正确安全拦截不算 bug；本来应该成功却失败才进入错误修复统计。
- 测试最终通过不等于中间失败没有价值，测试环境本身也要做 component-level analysis。
- Multi-agent 是否优于 single-agent 必须通过 baseline、指标、成本和失败率验证。

## Harness design perspective

The project is not yet a full platform. It is progressively learning and testing the principles behind a lightweight agent harness:

```text
model boundary
→ plan or action representation
→ orchestrator
→ tools / controlled execution
→ observation and trace
→ validation and evaluation
→ safe stop and improvement
```

- Verified: tool registry, planning, controlled execution prototype, trace, stopping conditions, error analysis, and multi-agent handoff contracts.
- Experimental: feedback-recovery metrics, provider abstraction, plugin contracts, and separated control/execution/evidence layers.
- Not adopted: any external framework or public repository architecture as a production design.

## Current questions

- 如何把 autonomous planning 的灵活性限制在可观察、可停止的边界内？
- multi-agent 相比 single-agent 的收益，应该用什么 baseline 和指标验证？
- 不同 Agent 之间如何通信，如何避免状态丢失、重复执行和责任不清？
- Code as Action 与 Tool Use Loop 在什么任务边界下各自更合适？
- 如何将错误率、组件占比、严重程度和修复成本合并成更稳健的 priority score？

## Next actions

1. 维护作品集主页、README、PROGRESS、CHANGELOG 与图片版内容一致性。
2. 每个后续实验继续记录：case count、denominator、failure rate、component attribution、severity、repair、regression result。
3. 将业务层参数台账中的占位值替换为实测值前，先补齐业务侧数据来源与分母。
4. 保留 Module 5 的 multi-agent 结果：当前小型合成集上可靠性超过 baseline，但协调开销更高，不能作为普适默认方案。
5. 继续保持 RestrictedExecutor 学习版边界，不扩展成生产级 Sandbox。
6. Module 8 单独学习并留下可运行 artifact；未学习的模块不提前标记 Done。
7. 全部课程和复盘完成后，再启动“业务研究与决策证据助手”综合大工具项目。
