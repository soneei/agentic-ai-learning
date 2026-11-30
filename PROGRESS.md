# Learning progress

## Overall

- Current stage: Module 6 已完成今天的课程内容、知识检查和小型指标演示；明天进入 Module 7，不提前混入 Module 8
- Course progress: Module 1–6 已完成当前材料对应的主要概念、实验和测试；Module 7–8 尚未开始
- Modules done: Module 1 Introduction and agentic workflows；Module 2 Reflection；Module 3 Tool use；Module 4 Practical tips for building agents / Evaluation；Module 5 Patterns for highly autonomous agents；Module 6 Component-level evaluation、Multi-agent communication patterns、Benefits of Agentic Workflows
- Small-test rule: 每个课程小节完成一个小测试；每次实验覆盖正常场景和失败场景；全部课程完成后再进入综合大工具项目
- Final project direction: 业务研究与决策证据助手（暂定，使用虚拟数据）
- Learning upgrade: 从单次生成、固定工具和 JSON 计划，升级到对象感知 Reflection、Tool Use Loop、component-level Evaluation、Research Agent、Code as Action、安全执行边界、multi-agent 评估和轻量 Agent Harness 原理
- GitHub practice: 研究优秀开源工程中的 README、架构、工具注册、测试和错误处理结构，不复制课程原文或私有数据；公开 GitHub 惊喜先登记为候选输入，必须经用户确认、合成实验和回归测试后才能迁移
- Discovery track: 已确认课程中的 Xin Yao Wang 对应公开作者 Xingyao Wang（GitHub: `xingyaoww`）；建立 `notes/github-discovery-track.md`
- Current focus: 下一次从 Module 6 开始，严格按课程主线完成 Module 6–8；Harness 只作为跨课程的理解框架，不提前做平台化迁移。当前改进版 multi-agent 在小型合成集上超过 baseline，但暂不把它视为普适默认方案，也不推进生产级 Sandbox
- Course-first boundary: 八节课程和整体复盘完成前，Andrew Ng、Xingyao Wang、DeepSeek Harness 等公开项目只作为“惊喜彩蛋”和参考资料，不改变主项目架构、不新增迁移实验
- Post-course gate: Module 8 完成后，先做全课程总结，再由用户确认候选启发；只有通过虚拟数据、失败边界、回归测试和证据比较，才允许纳入正式项目

- Project goal: learn by building reliable, reusable agentic systems through small, testable experiments
- Project promise: every lesson should leave a runnable artifact, a test boundary, a failure record, and a reusable learning path
- Learning scope: agent design patterns, planning, tool use, reflection, evaluation, controlled execution, and multi-agent systems
- Last updated: 2026-11-30 18:30

## Course modules

| Module | Status | Evidence |
|---|---|---|
| 1. Introduction to agentic workflows | Done | `notes/00-two-day-learning-summary.md`；Agent vs hardcoded tool、workflow、task decomposition、evals、design patterns |
| 2. Reflection design pattern | Done | `labs/01-direct-generation-vs-reflection/`；Direct Generation vs Reflection、object identification、criteria、chart workflow |
| 3. Tool use | Done | `labs/03-tool-use-loop/`；四个工具、工具注册表、orchestrator、trace、15 个测试 |
| 4. Practical tips for building agents | Done | `evaluations/`、`labs/04-research-agent/`；Evaluation、Error Analysis、component attribution、Research Agent、量化指标 |
| 5. Patterns for highly autonomous agents | Done | `labs/02-json-planning/`、`labs/05-code-as-action/`、`labs/06-multi-agent-evaluation/`；Planning with Code Execution、Code as Action、Critic validation gate、single-agent baseline 与 multi-agent 回归对比 |
| 6. Component-level evaluation and agentic workflow benefits | Done (today) | Component-level Evaluation、gold-standard、Precision/Recall/F1、sequential/parallel/manager communication patterns、performance/parallelism/modularity；完成虚拟搜索结果指标演示与英文知识检查 |
| 7. Next course section | Next session | 明天开始；先读取对应原文，按“理解→知识检查→最小实验→正常/失败测试”推进 |
| 8. Final course section | Not started | Module 7 完成后再进入，不提前展开 |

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

### Module 6: component-level evaluation and workflow benefits

- 已完成 Component-level Evaluation 的概念理解：整体评估成本高且噪声大，组件评估只测单个组件是否完成职责。
- 已用虚拟搜索结果计算 Precision=66.7%、Recall=50.0%、F1=57.1%。
- 已理解 gold-standard 是组件质量评估的参考集合；组件变好仍需端到端回归确认。
- 已完成 Multi-agent communication patterns：sequential、parallel、manager-coordinated workflow。
- 已完成 Agentic Workflow Benefits：better performance、parallelism、modularity，并讨论成本、延迟和协调风险。
- 已完成英文知识检查：能解释线性流程、动态分派、并行任务与角色分工。

### Tomorrow's learning plan

1. 进入 Module 7，不提前展开 Module 8。
2. 先读取 Module 7 对应课程原文，确认该模块的具体主题和边界。
3. 按固定顺序完成：中英理解 → 知识检查 → 最小实验 → 正常/失败测试 → 记录结果。
4. 更新 Module 7 专属进度，不把新内容继续归入 Module 6。
5. 课程主线仍优先，Agent Formation 长期研究暂不启动。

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

1. 下一次开始 Module 6；先读取对应课程材料，再确定概念、测试集和实验边界。
2. 按顺序完成 Module 6、7、8，不因 GitHub 彩蛋提前切换到外部启发迁移。
3. 保留 Module 5 的 multi-agent 结果：当前小型合成集上可靠性超过 baseline，但协调开销更高，不能作为普适默认方案。
3. 每个后续实验继续记录：case count、denominator、failure rate、component attribution、severity、repair、regression result。
4. 继续保持 RestrictedExecutor 学习版边界，不扩展成生产级 Sandbox。
5. Module 6–8 逐一学习并留下可运行 artifact；未学习的模块不提前标记 Done。
6. 全部课程完成后，再启动“业务研究与决策证据助手”综合大工具项目。
