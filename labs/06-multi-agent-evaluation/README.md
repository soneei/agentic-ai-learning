# Lab 06: Single-agent baseline vs multi-agent team

## Goal

Compare a deterministic single-agent workflow with a role-based multi-agent workflow on the same synthetic market-research cases. The experiment does not assume that more agents are better.

## Team roles

```text
Planner → Researcher → Critic → Synthesizer
```

Each role returns structured state and a trace event. The team is intentionally small and deterministic so that failures and metrics are reproducible.

## Communication pattern and validation

The team uses explicit handoff contracts:

```text
Planner --question--> Researcher --evidence--> Critic --validated result--> Synthesizer
```

A handoff is visible in the trace. The Critic is a validation gate: the Synthesizer only receives the task after evidence passes the quality check. For the synthetic missing-input cases, the Planner may use an explicit inferred question and the Researcher may use verified fallback evidence; these are declared inputs, not guesses.

## Metrics

- success rate: completed cases / all cases
- unexpected failure rate: unexpected failures / cases expected to succeed
- average steps: mean trace length over all cases
- component attribution: unexpected failures grouped by failed component
- component share: component failures / unexpected failures

## Minimal Sequential vs Parallel experiment

Before adding Manager coordination, this lab includes a deterministic comparison of two schedules over the same independent synthetic tasks:

```text
ranking + news + price -> summary
```

- Sequential: ranking -> news -> price -> summary
- Parallel: ranking + news + price -> summary
- Same fixture: each search returns 3 results, 2 valid and 1 noise
- Same durations: 3s, 5s, 4s; summary takes 2s
- Normal-path result: both quality 6/9 = 66.7%; Sequential 14s, Parallel 7s
- Failure-path result: price fails; both preserve 4 valid results, while Parallel requires partial-result merge handling

Run only this experiment:

```bash
PYTHONPATH=labs/06-multi-agent-evaluation python3 -m unittest discover -s labs/06-multi-agent-evaluation -p 'test_sequential_parallel.py'
```

Full lab run:

```bash
PYTHONPATH=labs/06-multi-agent-evaluation python3 -m unittest discover -s labs/06-multi-agent-evaluation -p 'test_*.py'
PYTHONPATH=labs/06-multi-agent-evaluation python3 labs/06-multi-agent-evaluation/evaluation.py
```

## Boundary

This is a learning experiment with synthetic inputs. It does not call an LLM, browse the web, or make real market decisions. The useful result is the comparison method: same cases, explicit denominator, trace, failure attribution, and a decision based on evidence.
