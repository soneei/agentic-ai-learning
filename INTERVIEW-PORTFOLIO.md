# Agentic AI Systems Portfolio

## A practical portfolio for building agents that can act, verify, and fail safely

> I do not treat an agent as a chatbot with a longer prompt.
> I treat it as a system that must make decisions, call tools, expose traces, survive failure, and prove improvement.

[GitHub repository](https://github.com/soneei/agentic-ai-learning) · [Course overview](./notes/course-overview.html) · [Module 1–8 checklist](./notes/module-capability-checklist.html) · [Engineering portfolio](./PORTFOLIO.md) · [Learning progress](./PROGRESS.md)

---

## 01. What I built

A compact, dependency-light laboratory for agentic workflows.

The portfolio turns the main Agentic AI design patterns into runnable artifacts:

```text
Reflection
→ Tool Use
→ Planning
→ Controlled Code Execution
→ Evaluation
→ Multi-agent Coordination
→ MCP and Component Optimization
```

Every major idea is paired with:

- a runnable implementation;
- a deterministic fixture or baseline;
- normal and failure cases;
- explicit metrics and denominators;
- a design decision;
- a known limitation.

## 02. The engineering problem

A fluent answer is not enough for a real agent system. The engineering questions are:

1. Who decides the next action?
2. Which tool is allowed to execute it?
3. What evidence shows that the result is correct?
4. What happens when a component fails?
5. Can the system stop without fabricating success?
6. Did the change improve the whole workflow or only one local metric?

This portfolio is organized around those questions.

## 03. System architecture

```text
┌────────────────────────────────────────────────────┐
│ User task                                           │
└──────────────────────┬─────────────────────────────┘
                       ↓
┌────────────────────────────────────────────────────┐
│ Model decision                                      │
│ plan · select tool · request reflection · delegate  │
└──────────────────────┬─────────────────────────────┘
                       ↓
┌────────────────────────────────────────────────────┐
│ Orchestration boundary                             │
│ registry · contracts · retry budget · safe stop    │
└───────────────┬──────────────────┬─────────────────┘
                ↓                  ↓
       ┌───────────────┐  ┌────────────────────────┐
       │ Tools / MCP    │  │ Controlled execution   │
       │ data boundary  │  │ AST + restricted env  │
       └───────┬───────┘  └────────────┬───────────┘
               └──────────────┬───────┘
                              ↓
┌────────────────────────────────────────────────────┐
│ Observation and trace                               │
│ result · error · attribution · stopping reason     │
└──────────────────────┬─────────────────────────────┘
                       ↓
┌────────────────────────────────────────────────────┐
│ Evaluation and improvement                         │
│ component eval · baseline · regression · report    │
└────────────────────────────────────────────────────┘
```

## 04. Selected case studies

### Case A — Reflection with external evidence

**Question:** Does asking the model to critique its own output improve the result?

**Implementation:** Direct generation is compared with reflection using explicit criteria. Intentionally flawed outputs are retained as negative cases.

**Engineering lesson:** Self-critique is a hypothesis. Execution results, tests, and external checks are stronger evidence.

**Evidence:** [`labs/01-direct-generation-vs-reflection/`](./labs/01-direct-generation-vs-reflection/)

---

### Case B — Tool Use Loop

**Question:** How does an agent move from a model decision to a real function call and then continue safely?

**Implementation:** A registry maps structured tool requests to functions. The orchestrator records tool selection, execution, observation, state updates, and stop conditions.

**Engineering lesson:** The model proposes an action; application code owns execution.

**Evidence:** [`labs/03-tool-use-loop/`](./labs/03-tool-use-loop/)

---

### Case C — Code as Action without pretending it is a sandbox

**Question:** Can generated code express a flexible multi-step action while remaining bounded?

**Implementation:** The learning executor performs tag extraction, AST checks, restricted namespace execution, and structured error reporting. File access, imports, and selected dunder access are rejected.

**Engineering lesson:** Flexibility increases the need for explicit execution boundaries. This prototype is educational, not a production sandbox.

**Evidence:** [`labs/05-code-as-action/`](./labs/05-code-as-action/)

---

### Case D — Multi-agent versus a baseline

**Question:** Does adding agents actually improve the system?

**Implementation:** A single-agent baseline is compared with a multi-agent design. The first version underperformed. Explicit handoff contracts and a Critic validation gate were then added and tested.

**Result on the synthetic fixture:**

```text
Baseline:       60% success, 50% unexpected-failure rate
Multi-agent v1: 40% success, 50% unexpected-failure rate
Multi-agent v2:  80% success,  0% unexpected-failure rate
```

The improvement came with longer traces and higher coordination overhead.

**Engineering lesson:** Multi-agent is a hypothesis, not a default upgrade.

**Evidence:** [`labs/06-multi-agent-evaluation/`](./labs/06-multi-agent-evaluation/)

---

### Case E — Sequential, Parallel, and Manager

**Question:** How should independent work, dependencies, and recovery be scheduled?

**Result on the same fixture:**

```text
Sequential: 66.7% quality, 14 equivalent wait units
Parallel:   66.7% quality,  7 equivalent wait units
Manager:    66.7% normal-path quality, 7 wait units
```

Manager adds coordination cost, but can retry only the failed or insufficient node and stop safely after a bounded retry budget.

**Engineering lesson:** Workflow choice depends on dependency structure, recovery needs, and coordination cost—not on the number of agents.

---

### Case F — WebSearch component optimization

**Question:** Does returning more search results improve the final workflow?

**Method:** Keep the task, Gold-standard, query, and downstream summary fixed. Change only `top_k`.

```text
Top-k  Precision  Recall  F1
4      100.0%     66.7%   80.0%
10     40.0%      66.7%   50.0%
20     30.0%      100.0%  46.2%
```

**Engineering lesson:** Higher recall can bring more noise and latency. Local component improvement must be checked with end-to-end regression.

**Evidence:** [`labs/07-mcp-and-component-optimization/`](./labs/07-mcp-and-component-optimization/)

## 05. Business decision layer

Architecture quality is necessary but not sufficient. I translate technical evidence into a decision model:

- per-item cost is split into inference, tool calls, human review, and rework/risk;
- the Case D failure is translated into rework cost, not only a 20-point success-rate gap;
- `top_k` is chosen from the relative cost of missed cases versus false positives, not F1 alone;
- break-even volume can justify not building the system.

The current business-layer page uses explicit placeholder parameters. It is a reusable calculation template, not a measured production benchmark. Several decisive denominators belong to operations, compliance, incident records, and finance rather than the model team.

**Evidence:** [`notes/agent-capability-proof.html`](./notes/agent-capability-proof.html) · [`notes/xhs/`](./notes/xhs/)

## 06. My engineering method

```text
1. Define the output
2. Identify the responsible component
3. State what “better” means
4. Change one variable
5. Test normal and failure cases
6. Record denominator and attribution
7. Compare with a baseline
8. Run end-to-end regression
9. Preserve the negative result
10. Stop safely when evidence is insufficient
```

## 07. What this portfolio proves

This portfolio demonstrates practical capability in:

- agent workflow decomposition;
- model-controlled tool selection;
- deterministic orchestration;
- branching plans and stopping conditions;
- controlled code execution;
- reflection with explicit criteria;
- component-level evaluation and error attribution;
- single-agent versus multi-agent comparison;
- sequential, parallel, and manager scheduling;
- MCP concepts and external capability boundaries;
- quality, latency, cost, and coordination trade-offs;
- communicating limitations without overselling results.

## 08. What it does not claim

- Synthetic fixtures are not production benchmarks.
- The learning executor is not a secure production sandbox.
- MCP examples do not certify real provider permissions.
- A multi-agent improvement on one test set is not a universal result.
- Passing tests does not eliminate the need for monitoring and real-world evaluation.

## 09. How to review it in an interview

A reviewer can start here:

1. Read this page for the engineering thesis.
2. Open the multi-agent comparison to see a negative result and a repair.
3. Open the Manager report to inspect bounded retry and safe stop.
4. Open the Code as Action tests to inspect security boundaries.
5. Open the WebSearch report to see component metrics and end-to-end limits.
6. Run the focused test commands in the lab READMEs.

## 10. Interview conversation starters

### Why not just use a larger model?

Because the first responsibility is to locate the failure. A larger model cannot retrieve data that the search component never returned, nor fix a broken parser or incorrect database query. I tune the responsible component first, then consider model selection when the evidence points to a model capability gap.

### Why use multiple agents?

Only when the task has meaningful role separation, independent quality criteria, or recovery needs that justify the coordination cost. I compare against a single-agent baseline rather than assuming multi-agent is better.

### What makes the system reliable?

Not the prompt alone. Reliability comes from bounded actions, traces, external evaluation, explicit failure attribution, regression tests, and a safe stop when the evidence is insufficient.

---

## Closing statement

> I am interested in agents not because they can sound autonomous, but because autonomy can be made observable, testable, and accountable.
