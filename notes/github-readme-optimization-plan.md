# GitHub README Optimization Plan

## Status

Draft prepared on 2026-11-25. The page-structure migration has been approved, but external architecture ideas remain parked. This document is a reference ledger, not a work queue.

**Course-first rule:** do not implement aisuite, MINT, DeepSeek Harness, OpenHands, or other external-inspired migrations before all eight course modules and the full-course review are complete. After that gate, propose one experiment at a time and ask for explicit approval.

## Public references reviewed

- Andrew Ng / `aisuite`: one-sentence positioning, capability layers, quickstart paths, Agents API, tool policies, state stores, artifacts, tracing, MCP, provider extension, and explicit license/contribution sections.
- Xingyao Wang / `code-act`: research claim and links first, then core idea, quantitative evidence, system components, local deployment paths, reproduction, evaluation, and limitations.
- DeepSeek Harness: concise project identity, developer-preview warning, safety notice, run commands, documentation links, contribution path, and agent-specific repository instructions.

## Proposed README information architecture

1. One-sentence project identity and current status.
2. What this repository produces: runnable artifacts, tests, failure records, and design decisions.
3. Architecture map: principles -> components -> experiments -> future lightweight harness.
4. Current verified results: module status, test totals, and the multi-agent comparison.
5. Five-minute learner path: read one note, run one lab, run one test, inspect one failure report.
6. Course artifact index grouped by pattern: Reflection, Planning, Tool Use, Evaluation, Code as Action, Multi-agent.
7. Harness principles: model/interface separation, tool registry, runtime loop, trace, evaluation, policy boundary.
8. Discovery track: Andrew Ng, Xingyao Wang, DeepSeek Harness; clearly label inspiration vs validated adoption.
9. Safety and scope: synthetic data, learning executor vs production sandbox, no private data.
10. Next step: Module 6, without presenting future work as completed.

## Proposed visual improvements

- Add a compact architecture diagram in plain Markdown code block so GitHub renders it without external assets.
- Add a small results table for baseline vs multi-agent v2.
- Add a clear "Verified / Experimental / Not started" status legend.
- Add a short navigation table near the top.
- Keep the public page in professional English; do not expose private learning routines or conversation style.

## Candidate migration ledger

| Inspiration | Candidate experiment | Acceptance evidence | Current status |
|---|---|---|---|
| aisuite provider abstraction | Fake provider adapter around one deterministic agent call | same evaluation results across providers; no agent-logic changes | Not tested |
| MINT feedback loop | Add feedback-recovery cases and recovery metrics | recovery rate, extra steps, component attribution, regression | Not tested |
| DeepSeek everything-is-a-plugin | Extract one tool behind a plugin contract | normal/failure tests and policy cannot be bypassed | Not tested |
| OpenHands layering | Separate control, execution, evidence, evaluation, and trace interfaces | trace ownership and stop conditions remain observable | Not tested |
| CodeAct | Existing learning executor boundary | AST checks, denied operations, structured errors | Partially validated in Lab 05 |

## Parked until after Module 8

The following remain inspiration only: provider abstraction, feedback-recovery metrics, plugin contracts, separated control/execution/evidence layers, and any external framework adoption. They will be reconsidered only after the course-wide synthesis.

## Teaching preparation

- Begin with the next course module, not a framework installation.
- Explain the distinction between principle, component, platform, and validated project decision.
- Use the question: "Which part of our current project is already a harness component?"
- Add a short English practice sentence: "We are learning the principles behind an agent harness before turning them into a reusable runtime."
- Add a statistics checkpoint only if a new experiment is run: denominator, baseline, success/failure label, and recovery rate.
- Do not implement any candidate migration until the owner confirms the selected experiment.
