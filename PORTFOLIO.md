# Agentic AI Engineering Portfolio

## 1. Project summary

This repository is a hands-on portfolio of reliable agentic-system engineering. Start with the [course overview](./notes/course-overview.html) for the full Module 1–8 arc, then use the [Module 1–8 capability checklist](./notes/module-capability-checklist.html) to inspect each lesson. It turns the major design patterns from Andrew Ng's Agentic AI course into small, deterministic, testable experiments.

The project is not a collection of prompts. It demonstrates how to:

- decompose an agent workflow into components;
- let a model select tools or propose actions;
- execute actions inside explicit boundaries;
- use reflection and external feedback to improve outputs;
- compare single-agent and multi-agent designs;
- measure component quality and end-to-end behavior;
- preserve failure evidence and safe-stop behavior.

## 2. Portfolio thesis

> An agent is not proven by producing one impressive answer. It is proven by a workflow that can act, observe, evaluate, fail safely, and improve under a reproducible test boundary.

## 3. Engineering capability map

| Capability | Portfolio evidence | What it demonstrates |
|---|---|---|
| Reflection | `labs/01-direct-generation-vs-reflection/` | Generate → critique → revise, with object-specific criteria |
| Planning | `labs/02-json-planning/` | Branching plans, runtime decisions, and explicit stop conditions |
| Tool Use | `labs/03-tool-use-loop/` | Registry-based routing, execution, observation, trace, and safe stop |
| Research workflow | `labs/04-research-agent/` | Tool use + reflection + evaluation in one deterministic pipeline |
| Code as Action | `labs/05-code-as-action/` | AST checks, restricted namespace, structured errors, bounded execution |
| Component Evaluation | `evaluations/` | Failure attribution, denominators, failure rates, and priority ranking |
| Multi-agent collaboration | `labs/06-multi-agent-evaluation/` | Baseline comparison, handoff contracts, Critic gate, and regression |
| Communication patterns | `labs/06-multi-agent-evaluation/` | Sequential, Parallel, and Manager trade-offs |
| MCP and optimization | `labs/07-mcp-and-component-optimization/` | Standardized tool/data access and one-variable WebSearch tuning |

## 4. System view

```text
User task
   ↓
Model decision / plan
   ↓
Orchestrator
   ├── tool registry
   ├── controlled code executor
   └── MCP-style external capability boundary
   ↓
Observation and trace
   ↓
Reflection / validation / critic gate
   ↓
Component-level evaluation
   ↓
End-to-end regression
   ↓
Completed result or safe stop
```

## 5. Evidence highlights

### Reflection

The project compares direct generation with reflection and intentionally flawed outputs. The important boundary is that reflection is not magic: a model's self-critique is a hypothesis, while execution results and tests are stronger external evidence.

### Tool Use and Code as Action

Tool Use routes structured requests to registered functions. Code as Action allows a model to express a multi-step plan as code, but the learning executor rejects selected unsafe operations and returns structured errors. It is explicitly not a production sandbox.

### Multi-agent evaluation

The project keeps a single-agent baseline instead of assuming that multiple agents are better. A first multi-agent version underperformed; adding explicit handoff contracts and a Critic validation gate improved the synthetic result. The report preserves both outcomes and the added coordination cost.

### Sequential, Parallel, and Manager

On the same deterministic fixture:

- Sequential: 66.7% quality, 14 equivalent wait units;
- Parallel: 66.7% quality, 7 equivalent wait units, higher coordination overhead;
- Manager: 66.7% normal-path quality, 7 equivalent wait units, more coordination, and selective retry/recovery.

The conclusion is conditional: choose a workflow based on dependency structure, recovery requirements, and coordination cost.

### WebSearch component optimization

The experiment varies only `top_k`:

- `top_k=4`: Precision 100.0%, Recall 66.7%, F1 80.0%;
- `top_k=10`: Precision 40.0%, Recall 66.7%, F1 50.0%;
- `top_k=20`: Precision 30.0%, Recall 100.0%, F1 46.2%.

This demonstrates why local component improvement must still be checked through end-to-end regression.

## 6. Business decision layer

The portfolio does not stop at architecture quality. It translates technical results into a decision model:

- split per-item cost into inference, tool calls, human review, and rework/risk;
- translate the Case D failure into rework cost rather than reporting only a percentage-point gap;
- choose WebSearch `top_k` from the relative cost of missed cases versus false positives, not F1 alone;
- calculate break-even volume and preserve the option not to build when the volume is too low.

The current business-layer page uses explicit placeholder parameters. They are a reusable calculation template, not measured production economics. The open data gap is part of the evidence: most important denominators sit with operations, compliance, incident records, or finance rather than the model team.

**Evidence:** [`notes/agent-capability-proof.html`](./notes/agent-capability-proof.html) · [XHS image cards](./notes/xhs/)

## 7. Failure and safety boundaries

The portfolio records the following boundaries rather than hiding them:

- expected safety blocks are not counted as unexpected bugs;
- denominators are stated for every reported rate;
- import-path and test-environment failures are treated as engineering evidence;
- unknown tools and exceeded step limits trigger safe stop;
- failed or low-quality Manager tasks are retried selectively, not by rerunning everything;
- permanent failure is reported as unresolved rather than fabricated as success;
- unsafe file access, imports, and dunder access are rejected by the learning executor;
- synthetic results are not presented as production benchmarks;
- external project ideas remain references until a separate experiment proves their value.

## 8. Reproduction guide

Run a focused experiment:

```bash
PYTHONPATH="labs/07-mcp-and-component-optimization" \
python3 -m unittest discover \
  -s "labs/07-mcp-and-component-optimization" \
  -p "test_*.py"
```

Run the earlier labs using the commands in each lab README. The project intentionally minimizes external dependencies and uses deterministic fixtures so that the reasoning and boundaries are reproducible.

## 9. Limitations

- Most experiments use synthetic or deterministic fixtures.
- No claim is made that the measured values generalize to real providers or production traffic.
- The restricted executor is an educational prototype, not an isolation boundary for untrusted production code.
- MCP concepts are demonstrated at the protocol/design level; real connector permissions and provider reliability require separate validation.
- Multi-agent benefits depend on task structure and evaluation design.

## 10. Design principles

1. Identify the output before choosing evaluation criteria.
2. Change one variable at a time.
3. Use component evaluation for fast iteration and end-to-end evaluation for acceptance.
4. Let the model propose actions, but keep execution and permissions under explicit control.
5. Preserve failures, counterexamples, and negative results.
6. Compare against a baseline before claiming improvement.
7. Prefer a safe, observable stop over a confident fabricated answer.

## 11. Learning status

Modules 1–8 are represented by documented course notes, experiments, tests, and portfolio synthesis. The final integrated tool remains a separate next step; completing the course does not silently claim that the integrated tool is already built.
