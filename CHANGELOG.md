# Changelog

## 2026-12-18

- 重做课程级作品集入口：新增 `notes/course-overview.html`，以 Module 1–7 的完整能力链路为主线，不再让 Module 6 的 Case D 代表整门课程。
- 新增 `notes/module-capability-checklist.html`，分别列出 Module 1–7 的能力、核心问题、工程证据、测试和边界；Module 8 明确标为 `Not started`。
- 作品集主页完成业务层补充：新增“场景、成本与收益”章节，把架构证据翻译成单条成本、返工成本、漏检/误报单价和盈亏平衡点；所有金额明确标注为示例占位值，不宣称生产收益。
- 新增 `notes/xhs-cards.html` 与 `notes/xhs/01.png`–`09.png`：面向小红书的 1080×1440 竖版轮播图；封面改为商业判断标题「多 agent 不是升级，先算清它值不值得」。
- 更新 `README.md`、`PROGRESS.md`、`PORTFOLIO.md`、`INTERVIEW-PORTFOLIO.md`：Module 1–8 的课程学习、复习和作品集收口均标记完成；明确课程完成不等于综合工具已经上线。
- 保留非声明：确定性合成实验不等于生产基准，学习版 executor 不等于生产 Sandbox，业务层参数不是实测账单；最终综合工具仍是课程复盘后的独立决策。

- 新增 `INTERVIEW-PORTFOLIO.md`：面试导向的 Agent 工程作品集，采用案例叙事、数据证据、失败修复和面试问答结构。
- README 增加 Interview Portfolio 与 Engineering Portfolio 双入口，区分面试阅读路径和详细工程证据。
- 八课课程主线已完成（Module 1–7 已有概念、实验、测试和复习记录；Module 8 尚未开始）。
- 新增 `PORTFOLIO.md`，把 Reflection、Planning、Tool Use、Code as Action、Evaluation、Multi-agent、MCP 和组件优化整理为 Agent 工程能力矩阵。
- README 新增作品集入口，明确项目主张、系统链路、可复现证据、失败与安全边界、限制条件和运行方式。
- 作品集坚持不夸大：确定性合成实验不等于生产基准，学习版 executor 不等于生产 Sandbox，多 Agent 结果不外推为普适结论。


## 2026-12-08

- 继续完成 Module 7。新增 `labs/07-mcp-and-component-optimization/` 的确定性 WebSearch 组件优化实验。
- 固定查询、搜索引擎、时间范围、Gold-standard 和后续摘要流程，只改变 `top_k`；5 个测试全部通过。
- 实验结果：`top_k=4` 的 Precision/Recall/F1 为 100.0%/66.7%/80.0%；`top_k=10` 为 40.0%/66.7%/50.0%；`top_k=20` 为 30.0%/100.0%/46.2%。
- 记录结论：更高 Recall 不自动代表更好的端到端结果；Top-k 增大同时带来噪声和延迟，必须继续做 end-to-end regression。
- 完善 Module 7 的 README 与 PROGRESS 收尾计划：继续记录 LLM 五种优化方法、模型选择评估、成本与延迟权衡；不提前开始 Module 8。

## 2026-12-02

- 开始 Module 7，按课程原文确认本模块范围：多智能体通信模式（已由 Module 6 覆盖）、MCP、非 LLM 组件优化、LLM 组件优化、模型选择直觉，以及成本与延迟优化。
- 今日完成 MCP 核心理解：MCP 通过统一标准降低应用与工具的重复集成；工作量从近似 `M × N` 降为 `M + N`。
- 明确 MCP Client、MCP Server、Resource、Tool 的职责边界，并用 GitHub README Resource、Pull Request/Issue Tool 走通示例。
- 记录关键安全边界：MCP 不会让模型本体变聪明；模型可以提出 Tool 调用，但 Client/Host 仍负责权限、参数校验、确认策略和执行控制。
- Module 7 暂保持 `In progress`。明日继续非 LLM 组件调优、LLM 五种优化方法、模型选择直觉、成本与延迟；今日内容未上传课程完整转写或私密对话。

## 2026-11-20

- 创建 Agentic AI 学习项目本地仓库骨架。
- 建立 README、PROGRESS 和 CHANGELOG。
- 规划 notes、labs、assignments、evaluations 四类内容目录。
- 确定下一步实验为 Direct Generation vs Reflection。
- 新增手写学习与回顾协议，明确手写本、实验和 GitHub 的分工。
- 新增对话输出压缩协议：一次一个重点，先结论后动作，默认短输出。
- 记录学习动机、工程师成长目标，并新增 Agentic AI 学习提问指南。
- 将第一个实验收敛为“表内可核验变化”，创建 Direct Generation prompt 初稿和合格判定清单。
- 完成首轮 Reflection：按同一检查清单复核 Direct Generation，发现一处措辞可更精确，但不需要大幅重写。
- 构造故意含计算错误和越界判断的输出，验证 Reflection 能识别错误、表外推断和投资结论。
- 比较 Direct Generation 与 Reflection 的收益、代价和适用场景，完成首个实验闭环。
- 将 Reflection 模块标记为完成，开始 Lab 02：JSON Planning。
- 根据用户提出的四步任务，修正为“口径确认 → 描述变化 → 异常检测 → 带边界解释 → 验证 → 输出”的七步计划。
- 纳入 Module 1 PDF 学习材料，补充 Planning 的运行时工具选择、澄清、分支、兜底和 trace 观察要点。
- 将用户提出的三个分支转换为 JSON Planning：缺失数据回原始数据补充、口径模糊先澄清、结果异常进入核查；新增“原始数据也缺失时不得猜测”的边界。
- 编写 `executor.py` 和 `test_executor.py`，用五个场景验证 JSON 分支选择；5 个单元测试全部通过。
- 记录关键认识：Agent 设计模式是业务能力的放大器，不是金融等领域专业判断的替代品；直觉负责发现问题，专业语言负责转化为可验证任务。
- 明确自检质量的前置条件：标准明确、数据可验证、结果可交叉验证；这些条件依赖业务实践，Agent 不能凭空创造可靠标准。
- 完成最小 JSON Planning 执行器逐行学习，整理从 Scenario 输入到 choose_path 分支判断、结构化输出和演示运行的完整链路。
- 分析执行器距离完整 Agent 的差距：自然语言理解、动态规划、真实工具调用、观察—行动循环、失败恢复、停止条件、记忆和质量评估。
- 启动 Lab 03：Tool Use Loop，沿用虚拟金融数据分析，先用本地确定性工具验证“选择工具 → 执行 → 观察 → 更新状态 → 继续或安全停止”。
- 今日学习收尾：暂停在 `read_dataset` 完成后的检查点；下次继续 `calculate_changes`、其余工具、完整循环，再进入 Evaluation / Error Analysis，最后进入 Research Agent。

## 2026-11-23

- 明确项目定位：按长期"工程学习档案"方式持续复盘并更新到 GitHub。
- 澄清课程进度：Andrew Ng Agentic AI 课程共 8 节，目前手上只有前 3 节材料，后 5 节尚未学习。
- 提交此前遗留的 3 个 Reflection 实验文件，工作区清空；完成全仓公开安全检查（无公司信息、PII、密钥、本地路径）。
- 实现 `calculate_changes` 工具：错误透传、逐年增长率计算、除零保护，4 个单元测试全部通过。
- 手写协议新增"代码要不要手记"判断标准：能查到的语法不记，能迁移的判断原则要记。

## 2026-11-25

- 建立每日同步规则：当天完成的新课程内容、实验、代码、测试和可复用工具，必须在当天同步到 README、PROGRESS 和 CHANGELOG；未完成内容不得提前标记为 Done。
- 校正课程工程进度同步：README、PROGRESS、CHANGELOG 必须与当天实际学习内容一致，不能提前把未来课程写成“明天开始”。
- 当前学习内容更新为 Reflection 图表工作流与 Planning with Code Execution；本课下半部分下午继续，目标是在 1–2 小时内完成并留下作品产出。
- 明确课程推进规则：每个小节完成一个小测试，但整体进度优先；讲解需照顾零计算机基础，同时避免把单个概念拆得过碎。
- 完成本课概念小测试：fixed-tool approach、Code as Action、safe sandbox、flexibility/control trade-off、multi-agent system。
- 新增 `labs/05-code-as-action/`：使用 `<execute_python>...</execute_python>` 标签提取代码，做 AST 安全检查，在受限命名空间执行多步计划；覆盖正常执行、缺少标签、文件访问拒绝和运行时错误 4 个测试，全部通过。
- 产出 `DEMO-RESULT.txt`，记录 Code as Action 的成功结果与安全拒绝结果。当前课程概念与最小实验已完成，17:00–18:30 继续复盘并补充最终学习记录。
- 根据课程深入程度全面更新项目档案：README 从“第 1–3 节/明天开始”改为当前课程收尾状态；补充对象感知 Reflection、Code as Action、安全边界、multi-agent 验证和反馈闭环五条升级线；更新学习原则、课程路线、Lab 05 入口和下一步。同步修正 PROGRESS 的当前阶段、课程状态与下一课交接规则；将 Evaluation 文档从“待做失败样本”改为“已完成并迁移到安全边界测试”。
- 用户确认当前只完成第 3 节课上半部分：生产级 Sandbox 暂不开发，RestrictedExecutor 仅作为学习版原型，用于验证“代码本身即计划、危险代码拒绝、错误结构化返回”；已将 README 和 PROGRESS 改回准确的“下半部分待继续”，避免把整节课提前标记完成。
- 重写公开首页为纯英文、专业的工程项目介绍：移除 14 天生活计划、趋势判断作品集和个人背景，只保留 Agentic AI 学习范围、当前课程状态、实验产物、工程原则、安全边界和期末方向；同时更新 GitHub repository description。
- 进一步明确仓库定位：不只是 learning log，而是 learn-by-building project。每个小实验和工具都应具备可运行、可测试、可复用、可学习四种价值；README 新增 Builders / Learners 两类使用者和 artifact 验收标准。
- 回到课程主线，新增 `notes/04-error-analysis-and-autonomy.md`：整理 component-level attribution、分母、错误率/错误占比、优先级和 autonomy spectrum；使用现有 7 个合成样本计算 `5/7`、`5/5`、`3/5`、`2/5`，并明确 GitHub 拓展信息只有在小实验和回归证据支持后才能迁移到课程项目。
- 全仓测试复核时首次将多个实验目录同时放入 `PYTHONPATH`，因多个目录都存在 `executor.py` 而发生错误模块导入；随后按实验模块隔离运行，50 个测试全部通过。该失败被记录为工程组件问题：测试环境的模块边界、导入路径和命名空间同样需要设计、观测和回归验证。
- 完成 Error Analysis 量化小实验：`error_analyzer.py` 新增 `expected_success_count`、`failure_rate`、`unexpected_failure_rate` 和 `component_share`；补充测试后 Evaluation 目录 11 个测试全部通过。修正 `failure_report.py` 的样本标签：2 个异常数据案例属于预期安全拦截，不再计为 bug。最终报告为 7 个样本、5 个预期成功、3 个意外失败，意外失败率 `3/5=60.0%`，`read_dataset` 占意外失败 `3/3=100.0%`，并列为优先修复组件。
- 根据实际学习进度重写 `PROGRESS.md`：明确 Module 1–4 已完成，Module 5 正在进行；将 Planning with Code Execution、Code as Action、Error Analysis、Research Agent、multi-agent 待学内容和 6–8 节未开始状态写入课程模块表；同步更新 README 当前状态，避免继续显示“前 3 节/当前课下半部分”。
- 启动 Module 5 multi-agent 对比实验：新增 `labs/06-multi-agent-evaluation/`，用同一组 5 个合成市场研究案例比较 single-agent baseline 与 Planner/Researcher/Critic/Synthesizer team。第一次测试发现团队对缺失问题和缺失证据的失败归因与预期不同，修正测试口径后 4 个测试全部通过；结果为 baseline 成功率 60%、multi-agent 40%，意外失败率均 50%，平均 trace steps 为 2.4 vs 2.8。初步决定暂不把 multi-agent 设为默认方案，但保留角色化实验以继续研究更细粒度归因。
- 继续学习 multi-agent communication patterns：为团队加入显式 handoff contracts（question/evidence）和 Critic validation gate；对缺失输入只允许使用声明过的 inferred question / verified fallback evidence，不允许静默猜测。使用同一测试集回归，5 个测试全部通过；multi-agent v2 成功率 80%、意外失败率 0%、平均 trace steps 6.6，超过 baseline 的 60%、50%、2.4。结论：在当前小型合成集上保留 multi-agent，但只有在可靠性收益值得协调开销时采用，仍需更大测试集验证。
- 今日主线收尾：Module 5 当前材料对应的 Planning with Code Execution、Code as Action、multi-agent collaboration、communication contracts、Critic validation gate 和 baseline 对比均已完成；README 与 PROGRESS 已更新为“Module 1–5 当前范围完成，Module 6–8 未开始”。整门 8 模块课程尚未结束，下一次从 Module 6 开始。
- 新增 `notes/github-discovery-track.md`：建立课程惊喜点的公开来源拓展轨道。核验课程材料中的 `Xin Yao Wang` 与公开 GitHub 作者 `Xingyao Wang`（`xingyaoww`）对应关系；记录 OpenHands、software-agent-sdk、harbor、principles、show-me、research-skill、context-infrastructure 等公开线索，并明确不推测私人点赞、收藏或浏览记录。
- 根据用户确认，开始把优秀公开项目的 README 与架构原则迁移为学习视角，而不是直接复制实现：README 新增 Harness map、Five-minute learner path、Verified results 和候选架构边界；PROGRESS 新增 Harness design perspective。新增 `notes/github-readme-optimization-plan.md` 作为 aisuite、CodeAct、MINT、OpenHands、DeepSeek Harness 的启发与验证台账。
- 重新明确课程优先级：公开项目研究正式定位为“惊喜彩蛋”辅助轨道；八节课程和全课程复盘完成前，不迁移外部启发、不提前平台化、不让彩蛋打断 Module 6–8。Module 8 之后，任何候选启发都必须经过用户确认、虚拟实验、失败边界、回归测试和证据比较后，才能进入正式项目。

## 2026-11-24

- 项目状态核对：校正 PROGRESS.md 与代码不一致处——Next actions 删除已完成的 calculate_changes、Completion 表述改为 Modules done 3/7、Last updated 更新为 11-24；实测 4 个测试仍全部通过。
- 实现 `check_data_quality` 工具：异常标记（除零、涨幅>100%、跌幅>50%）+ 正常/核查分流，8 个测试全部通过。写测试时发现"跌幅下限 -100%，abs 阈值抓不到暴跌"的缺陷并修正为涨跌分开判断。
- 实现 `generate_summary` 工具：把质检通过的数据整理为结构化小结（确认变化/待核实/数据边界），上游报错则透传；10 个测试全部通过。
- 提交根目录 README 的 14 天总计划说明（`2c36b24`）。
- 回顾 check_data_quality：正式/白话双语讲解、4 个测试用例复盘、涨跌阈值分开判断的 bug 来源。
- 实现调度器 `orchestrator.py`：注册表把 next_step 字符串映射为真实函数，while 循环自动执行；四种停止条件（done / 上游报错 / 步数超限 / 未注册步骤）安全停下，`trace` 记录每步。
- 新增 `test_orchestrator.py` 5 个用例；全部 15 个测试通过，Tool Use Loop 完整闭环。
- 启动 Evaluation / Error Analysis：建 `evaluations/error_analyzer.py`，按 outcome_label 归因到组件、统计频次、输出 top_priority；区分“真失败”与“预期拦截”（should_succeed）；5 个测试通过。
- 完成失败样本分析报告：`failure_report.py` 构造 7 样本（注入 5 错），`FAILURE-REPORT.txt` 真实输出显示 5 错全抓到、2 正常无误判、归因分布 read_dataset 3 / check_data_quality 2；新增 5 个测试，共 10 个通过。
- 启动 Lab 04 Research Agent：设计任务边界 `labs/04-research-agent/README.md`——四模式整合定位、IN/OUT 硬边界、Reflection criteria 复用 Lab01、完整链路与目标形态。
- 跑通 Research Agent 基线：`baseline.py` 复用 Lab03 调度器+四工具，产出 `BASELINE-SUMMARY.txt`（3 指标 6 条变化，带数据边界）；修复 `format_summary` 少拆一层 result 的 KeyError；5 个测试通过。
- Research Agent 加 Reflection：`reflection.py` 把 Lab01 五条 criteria 变成规则版检查（需传原始 dataset 做对照基准）；注入 4 种错全抓到，5 个测试通过。明确规则版 ≠ LLM 自审的能力边界。
- Research Agent 全链路完成：`research_agent.py` 把 Tool Use 基线 + Reflection + Evaluation 拼成一条流水线，产出综合报告 `COMPREHENSIVE-REPORT.txt`（三部分：基线小结/Reflection 全 PASS/Evaluation 优先修 read_dataset）；6 个测试通过，全仓库 Lab02/03/04+evaluations 测试全部 OK。四块零件齐备。

## 2026-12-01

- 用户确认 Sequential vs Parallel 最小实验设计后，实现 `labs/06-multi-agent-evaluation/sequential_parallel.py`：固定榜单、新闻、客单价三项独立任务、固定模拟结果和耗时，不接真实网络或 LLM。
- 新增 `test_sequential_parallel.py`，覆盖正常路径、客单价任务失败、未知模式拒绝、质量/步骤数/等待时间/协调开销；专项 5 个测试通过，Module 6 实验目录全部 10 个测试通过。
- 新增 `SEQUENTIAL-PARALLEL-REPORT.txt`：正常路径两种模式质量均为 `6/9=66.7%`，Sequential 等效等待 `14s`，Parallel `7s`，Parallel 增加 1 个合成协调开销单位；失败路径两者均保留 4 个有效结果。
- 结论仅适用于当前确定性合成 fixture；Manager 实验和真正 end-to-end regression 尚未完成，Module 6 仍保持进行中。
- 实现 `manager_workflow.py`：Manager 根据中间结果检查、只重试失败或质量不足任务，并在 `max_retries=1` 后安全停止；新增 5 个 Manager 测试，覆盖正常、可恢复失败、质量不足和永久失败。
- 实现 `end_to_end_regression.py`：把 Sequential、Parallel、Manager 放回同一完整任务流程，比较正常、可恢复失败和永久失败三种场景；新增 4 个回归测试。
- 新增 `MANAGER-REPORT.txt` 与 `END-TO-END-REGRESSION.txt`。Module 6 实验目录总计 19 个测试通过；正常路径三种模式质量均 66.7%，Parallel 等效等待 7s，Manager 同样 7s 但协调开销更高；Manager 能恢复一次性失败且不重跑成功任务。
- Module 6 工程闭环现已完成，用户已确认标记 Done；随后进入 Module 7。
