# Error analysis and autonomy: main-line study note

## Lesson objective

> Attribute failures to components and use quantitative evidence to prioritize improvements.

中文：把失败归因到具体组件，并用量化证据决定先改哪里。

## 1. Error analysis is not a postmortem paragraph

A weak review says:

> The agent gave a bad answer.

A useful error analysis says:

> 3 of 5 unexpected failures occurred at `read_dataset`, so the data-ingestion boundary is the first repair target.

The second statement is actionable because it identifies:

- the denominator: 5 unexpected failures;
- the component: `read_dataset`;
- the frequency: 3;
- the decision: fix the data-ingestion boundary first.

## 2. Current repository evidence

The intended analysis example contains 7 cases:

- 5 cases were expected to succeed but failed;
- 2 cases were expected to be blocked and were correctly stopped.

The executable fixture now labels the two abnormal-data cases as expected safety blocks. Its report therefore uses 5 as the expected-success denominator and prints `3/5` for unexpected failures, while component shares are calculated among those 3 failures. This keeps the metric definition aligned with the intended semantics.
- the 5 injected errors were detected;
- the 2 normal cases were not falsely flagged;
- attribution: `read_dataset` 3, `check_data_quality` 2.

Therefore:

- failure rate among all cases: `5 / 7 = 71.4%`;
- unexpected-failure rate among cases that should succeed: `5 / 5 = 100%`;
- component share among unexpected failures: `read_dataset = 3 / 5 = 60%`, `check_data_quality = 2 / 5 = 40%`.

These are different denominators. They answer different questions and must not be mixed.

## 3. Priority rule

A simple first rule is:

```text
priority = failure frequency × actionability
```

The current top priority is `read_dataset` because it accounts for 60% of unexpected failures and has a clear repair direction: improve the input/data-source boundary.

Frequency alone is not enough. A rare security failure may outrank a frequent formatting failure. Future versions should add severity, user impact, cost, and confidence.

## 4. Autonomy spectrum

More autonomy means the system can choose more of the workflow at runtime. It does not automatically mean better.

```text
fixed workflow → tool-selecting agent → planning agent → code-executing agent → multi-agent system
```

As autonomy increases, evaluation must also cover:

- flexibility: can it handle new cases?
- predictability: does it behave consistently?
- controllability: can we stop or constrain it?
- safety: can it access only approved resources?
- observability: can we reconstruct what happened?

## 5. Engineering failures count too

A test suite can pass after the test environment is corrected, while the original failure still teaches us something important.

In this project, several labs contain a file named `executor.py`. Putting every lab directory into one `PYTHONPATH` caused Python to import the wrong `executor` module. The business logic was not the only issue; the test environment had a namespace collision.

We record this as an engineering-component failure:

```text
symptom: import error in Code as Action tests
root cause: shared module name + ambiguous PYTHONPATH order
component: test environment / module boundary
repair: run each lab with an isolated PYTHONPATH
regression: run each module's tests separately; 50 tests pass
```

The lesson is not “ignore the failure because the final tests pass.” The lesson is:

> **A reliable agent system includes its test harness, import boundaries, fixtures, traces, and execution environment.**

## 6. Transfer to future labs

For every future experiment, record at least:

```text
case count
expected-success count
unexpected-failure count
failure rate
component frequency
component share
severity
repair action
regression result
```

This is the quantitative layer I will maintain while teaching: I will calculate the denominator, separate expected blocks from bugs, record component shares, and carry the highest-priority finding into the next experiment.

## Knowledge check

Answer in your own words:

1. Why is `3 / 5` not the same metric as `3 / 7` here?
2. Why should expected safety blocks not be counted as bugs?
3. If a future run has 20 cases, 12 expected successes, and 3 unexpected failures, what is the unexpected-failure rate among expected successes?
4. What evidence would make you choose a rare security failure over a frequent formatting failure?
