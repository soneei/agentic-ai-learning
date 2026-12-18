# GitHub Discovery Track

## Purpose

A supplementary **Easter-egg track** for the Agentic AI course. When Andrew Ng or DeepLearning.AI mentions a person, repository, paper, prompt, tool, or engineering practice, record the public source and explain why it is interesting.

This track is deliberately secondary: the eight-module course comes first. Before Module 8 and the full-course review are complete, discovery items are references and parked hypotheses only. They must not silently alter the main project, introduce a new architecture, or replace the next course lesson.

This track studies public technical artifacts only. It does not claim access to private likes, bookmarks, browsing history, or personal recommendations.

## First confirmed lead: Xingyao Wang

- Course material spelling: `Xin Yao Wang`.
- Public GitHub spelling: **Xingyao Wang** (`xingyaoww`).
- Public profile: <https://github.com/xingyaoww>
- Public profile identifies him as co-founder and CAIO at All Hands AI and links to OpenHands.
- Related public work includes OpenHands, `software-agent-sdk`, `harbor`, `principles`, `show-me`, `research-skill`, and `context-infrastructure`.
- The course material discusses his paper *Executable Code Actions Elicit Better LLM Agents*. The course spelling and the public author spelling should be treated as two spellings of the same author, not as two different people, unless primary evidence proves otherwise.

## How to investigate each lead

1. Locate the exact public source: course transcript, official course page, paper, author profile, or repository.
2. Separate **confirmed source** from **our interpretation**.
3. Read the README, tests, examples, and failure handling before copying any design idea.
4. Connect the idea to the current lesson and build a small synthetic experiment.
5. Record the limitation: popularity, stars, forks, or author association is not evidence that a pattern is better.

## First reusable questions

- What problem does the artifact solve?
- What is its control boundary: prompt, tool, code execution, evaluator, or orchestration?
- What evidence does it preserve?
- How does it fail safely?
- What could be reproduced in this learning repository without copying course or private material?

## Application ledger

The discovery track is informational until the full course is complete. After Module 8, an idea may enter a review queue, but it still requires explicit user confirmation before any implementation work.

I will only promote an idea into the course project when it passes this filter:

- it maps to a current lesson concept;
- it can be tested with synthetic data;
- it has a clear failure boundary;
- it improves an existing artifact rather than adding complexity for its own sake.

| Public idea | Where it may apply | Evidence to collect |
|---|---|---|
| Component-level evaluation | Current Error Analysis and future Research Agent | failure count, denominator, component attribution, regression result |
| Code execution with explicit execution boundaries | Current Code as Action lab | allowed operations, rejected operations, timeout/resource behavior |
| Separate control, execution, and scheduling layers | Future integrated assistant | trace ownership, state transitions, stop conditions |
| Persistent context and operating principles | Future multi-session project | rule retrieval, conflict handling, stale-context failures |
| Agent observability and trajectory records | All future labs | per-step trace, latency/cost fields, failure labels |

No idea is treated as validated merely because it appears in a popular repository. The next action must be a small experiment or a documented reason not to adopt it.

## Privacy and access boundary

Public repositories and public profile information can be studied. Private browsing history, private likes, private bookmarks, and non-public activity cannot be inferred or accessed. If Andrew Ng explicitly names a public artifact in a lesson, that artifact gets priority in this track.
