# Agentic AI Learning

[![tests](https://github.com/soneei/agentic-ai-learning/actions/workflows/tests.yml/badge.svg)](https://github.com/soneei/agentic-ai-learning/actions/workflows/tests.yml)

A hands-on engineering project for studying agent design patterns and building reusable, reliable agentic systems.

This repository is more than a learning log: it is an Agentic AI engineering portfolio. Each lesson aims to produce a small artifact that can be run, inspected, reused, or extended by other learners and builders. It contains original notes, experiments, tests, failure analysis, reusable components, and design decisions. For an interview-ready narrative, start with the [Interview Portfolio](./INTERVIEW-PORTFOLIO.md); for the detailed capability map and evidence, see the [Engineering Portfolio](./PORTFOLIO.md). It does not publish private data or full course transcripts.

## What this project is about

The project follows a learn-by-building loop. Every lesson connects a concept to a runnable experiment, a testable boundary, and a reusable artifact.

The deeper goal is to learn the principles behind a lightweight **agent harness**: a runtime that connects models, tools, plans, execution boundaries, traces, evaluation, and safe stopping. The repository studies these principles first and only promotes an external design after a synthetic experiment, failure boundary, regression test, and explicit decision.

## Navigation

- [Current status](#current-status)
- [Course overview](./notes/course-overview.html)
- [Module 1–8 capability checklist](./notes/module-capability-checklist.html)
- [Interview portfolio](./INTERVIEW-PORTFOLIO.md)
- [Engineering portfolio](./PORTFOLIO.md)
- [Harness map](#harness-map)
- [Five-minute learner path](#five-minute-learner-path)
- [Verified results](#verified-results)
- [Course artifacts](#course-artifacts)
- [Course-first learning order](#course-first-learning-order)
- [Public project discovery](#public-project-discovery)
- [Safety and scope](#scope-and-safety)

The learning path moves from individual design patterns to a verifiable research workflow:

```text
Understand a pattern
→ build the smallest experiment
→ test normal and failure cases
→ inspect the evidence
→ record the root cause
→ improve the design
```

The project is updated as new lessons, experiments, reusable components, and test results are completed. The public repository contains the engineering artifacts and their boundaries, not private study conversations or personal routines.

## Course-first learning order

The course remains the primary track. We will complete and review all eight course modules before promoting ideas from public projects into the main design or building the final integrated tool.

```text
Course modules 1–8
→ full-course review and synthesis
→ choose one or two validated extension ideas
→ design a synthetic experiment
→ test normal and failure boundaries
→ run regression and compare evidence
→ explicitly approve migration
→ build original extensions
```

Public GitHub research is an **Easter-egg track**: it provides enjoyable context and optional inspiration, but it must not interrupt the course sequence or silently change the project architecture. Until Module 8 and the full-course review are complete, discovery items remain references or parked hypotheses.

The central question is not “Can the model generate an answer?” but:

> **Can the system plan, act, verify, fail safely, and improve?**

## New task startup

When opening a new course task, first read [`NEW-TASK-CONTEXT.md`](./NEW-TASK-CONTEXT.md). It defines the course boundary, bilingual learning workflow, experiment protocol, testing rules, GitHub safety rules, and current progress.

## Current status

The first seven course modules covered so far have produced these engineering artifacts:

- Direct Generation vs. Reflection
- JSON Planning with branching decisions
- Tool Use Loop with trace records
- Evaluation and error analysis
- Research Agent pipeline
- Reflection for chart generation
- Planning with Code Execution
- Code as Action with a restricted local executor

Modules 1–7 carry the runnable artifacts and tests for the current portfolio scope. Module 7's engineering closure includes MCP boundaries, deterministic WebSearch component optimization, LLM optimization notes, model-selection evaluation, cost/latency trade-offs, and corresponding tests and reports. The final review step is recorded as synthesis documents — [course overview](./notes/course-overview.html) and [capability checklist](./notes/module-capability-checklist.html) — rather than as another code module; an integrated tool that combines Modules 1–7 is a separate follow-up plan and is not claimed here.

## Harness map

The current experiments already implement several harness principles:

```text
model decision
    |
    v
plan or action representation
    |
    v
orchestrator -> tool registry / controlled executor
    |
    v
observation -> trace -> evaluation
    |                    |
    +--> safe stop        +--> component-level improvement
```

| Harness concern | Current project evidence | Status |
|---|---|---|
| Tool registration and routing | Lab 03 tool registry and orchestrator | Verified |
| Structured planning | Lab 02 JSON planning | Verified |
| Controlled execution | Lab 05 learning executor | Verified, not production sandbox |
| Reflection and validation | Lab 01 and multi-agent Critic gate | Verified in synthetic tests |
| Trace and stopping | Lab 03 trace and stop conditions | Verified |
| Component-level evaluation | `evaluations/error_analyzer.py` | Verified |
| Agent handoff contracts | Lab 06 Planner/Researcher/Critic/Synthesizer | Verified in current test set |
| Pluggable model/provider boundary | aisuite-inspired candidate design | Not tested |
| Everything-is-a-plugin architecture | DeepSeek Harness-inspired candidate design | Not tested |

## Five-minute learner path

1. Read [Module 5 notes](./notes/03-reflection-code-as-action-summary.md) for the Code as Action boundary.
2. Run one focused lab, for example:

   ```bash
   PYTHONPATH="labs/05-code-as-action" python3 -m unittest discover -s labs/05-code-as-action -p 'test_*.py'
   ```

3. Read the failure and safety cases in the lab test file.
4. Read [the multi-agent comparison](./labs/06-multi-agent-evaluation/COMPARISON-REPORT.txt).
5. Inspect [PROGRESS.md](./PROGRESS.md) to see what is verified, experimental, or not started.

This path is intentionally deterministic and dependency-light. It teaches the runtime principles before introducing external model APIs or a larger framework.

## Run the full suite

Standard library only, no installs. 75 tests across 7 runnable suites; `labs/01` is a documentation-only experiment and has no test suite.

```bash
for d in labs/0{2..7}-*; do
  PYTHONPATH="$d" python3 -m unittest discover -s "$d" -p 'test_*.py' || exit 1
done

# evaluations imports orchestrator from labs/03, so both paths are needed
PYTHONPATH="evaluations:labs/03-tool-use-loop" \
  python3 -m unittest discover -s evaluations -p 'test_*.py'
```

CI runs exactly these commands on every push and pull request ([workflow](./.github/workflows/tests.yml)), and the badge at the top reflects that run rather than a local claim.

## Verified results

| Experiment | Evidence | Result |
|---|---|---|
| Code as Action | `labs/05-code-as-action/` | 4 tests passed; unsafe file access refused; runtime errors structured |
| Error Analysis | `evaluations/` | 11 tests passed; expected blocks separated from unexpected failures |
| Multi-agent v1 | `labs/06-multi-agent-evaluation/` | 40% success; did not beat baseline |
| Multi-agent v2 | `labs/06-multi-agent-evaluation/COMPARISON-REPORT.txt` | 80% success, 0% unexpected failure, 6.6 average trace steps |

The multi-agent result is evidence for this synthetic test set, not a universal benchmark. The added reliability came with higher coordination overhead.

## Public project discovery

This is a supplementary Easter-egg section, not a second curriculum. It records public ideas from Andrew Ng, Xingyao Wang, DeepSeek Harness, and other relevant projects so we can return to them later with better context.

Current status of all external ideas:

- **Reference only:** read, explained, and mapped to course concepts.
- **Parked:** not part of the main implementation before the eight-module course review.
- **Not adopted:** no external framework or architecture has been accepted as our production design.

The discovery track may be discussed during a lesson when it helps understanding, but the next engineering action always follows the course material. See [the discovery track](./notes/github-discovery-track.md) and [the inspiration ledger](./notes/github-readme-optimization-plan.md).

## Current lesson: Module 7 MCP and component optimization

Module 7 is complete for the current materials. Its evidence is intentionally split across the protocol notes, deterministic component experiment, optimization review, and test reports below.

### MCP core

- MCP (Model Context Protocol) standardizes how applications access external tools and data sources.
- Without a shared standard, M applications integrating with N tools create repeated work close to `M × N`; with a shared protocol, the integration surface is approximately `M + N`.
- An MCP Client is the application that wants to access tools and data.
- An MCP Server wraps an external system and exposes standardized Resources and Tools.
- A Resource primarily provides read-oriented context; a Tool is a callable function that may query data or change external state.
- GitHub examples: fetch repository README content as a Resource; call a pull-request or issue function through a Tool.
- MCP does not make the model smarter by itself. It standardizes access to context and actions.
- The model may propose a Tool call, but the Client/Host must still govern permissions, parameter validation, confirmation, and execution.

### Module 7 completion scope

- MCP vocabulary and the Resource-versus-Tool boundary are complete.
- Non-LLM optimization is represented by a deterministic WebSearch experiment: vary one `top_k` parameter, compare Precision/Recall/F1, then run a bounded end-to-end regression.
- The five LLM optimization options are recorded in their practical order: improve prompts, add few-shot examples, choose a better-suited model, decompose the task or add Reflection, and consider fine-tuning only when the earlier options are insufficient.
- Model selection must use personal evals, traces, component-wise evals, and end-to-end evals rather than model reputation alone; the PII-redaction example illustrates instruction-following differences.
- Production optimization separates quality from operational efficiency: establish quality first, then reduce latency and cost without violating the quality gate.

Module 7 is marked Done for the current materials because the concepts, notes, deterministic experiments, tests, and documentation boundaries are recorded. The integrated tool that would combine Modules 1–7 into one system is a separate follow-up plan.

### Closure result and next step

- Manager checks intermediate results, retries only failed or insufficient tasks, and stops safely after a bounded retry.
- End-to-end regression puts Sequential, Parallel, and Manager back into the same full task flow.
- Normal-path quality is 66.7% for all three; Parallel reduces equivalent wait from 14s to 7s; Manager matches 7s but adds more coordination.
- Manager uniquely recovers a one-time failure without rerunning successful independent tasks.
- Module 6 is Done.
- Module 7 is Done: MCP core, component optimization, LLM optimization, model selection, and cost/latency trade-offs are documented and tested.
- Portfolio scope stops at Module 7; the integrated tool is a follow-up plan and is not part of these claims.
- Keep the long-term Agent Formation Research separate; do not start its experiment.

## Current lesson: Code as Action

The current experiment tests this principle:

> **The code itself is the plan.**

Instead of expanding a fixed tool list for every new question, the model can generate a multi-step program for a controlled interpreter.

The prototype supports:

- extracting code from `<execute_python>...</execute_python>` tags
- basic AST validation
- a restricted execution namespace
- structured success and error results
- refusal of selected unsafe operations

This is a **learning prototype**, not a production sandbox. Production execution would require process or container isolation, timeouts, resource limits, network and file permissions, data isolation, monitoring, audit logs, cleanup, and security testing.

See [Lab 05: Code as Action](./labs/05-code-as-action/).

## Engineering principles

1. **Identify the output before selecting evaluation criteria.**
2. **Define what “better” means before running Reflection or Evaluation.**
3. **Use the planning format that matches the task.** JSON is useful for fixed workflows; executable code can express richer dynamic plans.
4. **Treat tool growth as a design trade-off.** More tools can create brittle routing and more edge cases.
5. **Design capability and safety together.** A prototype executor must not be described as a production sandbox.
6. **Treat multi-agent collaboration as a hypothesis.** Compare it with a baseline using explicit metrics.
7. **Use traces, tests, and failure samples to locate root causes.**
8. **Change one variable at a time and run regression tests.**
9. **Turn each error into a test, rule, or boundary for the next iteration.**

## Built for reuse

The repository is designed for two audiences:

- **Builders** can run the small tools, inspect the implementation, and extend the tests.
- **Learners** can follow the concept → experiment → test → correction path and reproduce the reasoning process.

Each artifact should make four things clear:

1. What problem it solves
2. How to run or inspect it
3. What the tests prove
4. What the artifact does not guarantee

## Learning workflow

Each lesson follows the same engineering loop:

```text
Course concept
→ understand the concept
→ small knowledge check
→ visible artifact
→ normal-case test
→ failure-case test
→ error record
→ project update
```

The difficulty increases gradually:

```text
single tool
→ multiple tools
→ branching
→ missing or abnormal data
→ tool failure
→ controlled code execution
→ quality evaluation
```

## Course artifacts

| Area | Evidence |
|---|---|
| Reflection | [Direct Generation vs. Reflection](./labs/01-direct-generation-vs-reflection/) |
| Planning | [JSON Planning](./labs/02-json-planning/) |
| Tool use | [Tool Use Loop](./labs/03-tool-use-loop/) |
| Research | [Research Agent](./labs/04-research-agent/) |
| Code execution | [Code as Action](./labs/05-code-as-action/) |
| Evaluation | [Error Analysis](./evaluations/) |
| Error analysis study | [Component attribution and autonomy](./notes/04-error-analysis-and-autonomy.md) |
| Multi-agent evaluation | [Baseline and team comparison](./labs/06-multi-agent-evaluation/) |
| MCP and component optimization | [Module 7 lab](./labs/07-mcp-and-component-optimization/)；[LLM / model / cost notes](./notes/module-07-llm-model-cost-summary.md)；[Review QA](./notes/module-07-review-qa.md) |
| Business-layer portfolio note | [Scenario and unit economics source](./notes/agent-capability-proof.html)；示例参数，不是生产 benchmark |
| Harness / README plan | [Public project-inspired architecture plan](./notes/github-readme-optimization-plan.md) |
| Lesson notes | [Reflection and Code as Action](./notes/03-reflection-code-as-action-summary.md) |
| GitHub discovery | [Public-source research track](./notes/github-discovery-track.md) |

## Final project direction

After the course sections are complete, the validated patterns will be combined into a **Business Research and Decision Evidence Assistant** using synthetic data only.

The target workflow is:

```text
User question
→ clarify the goal and definitions
→ plan the work
→ call tools or controlled code
→ check data quality
→ reflect against task-specific criteria
→ evaluate failures
→ produce an evidence-based report
```

The system is intended to support analysis, not make unreviewed decisions. It should preserve evidence, boundaries, unresolved questions, and failure causes.

## Repository guide

- [Progress](./PROGRESS.md)
- [Changelog](./CHANGELOG.md)
- [Handwriting and review protocol](./HANDWRITING-REVIEW.md)
- [Question guide](./QUESTION-GUIDE.md)
- [Course notes](./notes/)
- [Labs](./labs/)
- [Evaluations](./evaluations/)

## Scope and safety

All experiments use synthetic inputs. This repository must not contain private company information, personal data, internal screenshots, credentials, tokens, databases, or sensitive local paths.

The course source remains the property of its original authors and platforms. This repository records personal understanding and original experiments rather than full course materials.
