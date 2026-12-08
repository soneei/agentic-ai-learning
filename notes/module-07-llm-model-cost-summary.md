# Module 7: LLM Optimization, Model Selection, Cost and Latency

## Five LLM optimization methods

Use the least expensive and most reversible intervention first:

1. **Prompt improvement**: clarify the task, constraints, output schema, and failure behavior.
2. **Few-shot prompting**: add representative examples when the task has a stable pattern.
3. **Model selection**: choose a model that better fits the task, instruction-following requirement, quality target, latency, and price.
4. **Task decomposition or Reflection**: split a difficult task into smaller stages or add a verification pass when one-shot generation is unreliable.
5. **Fine-tuning**: consider only after the task, dataset, evaluation, and failure pattern are stable and earlier interventions are insufficient.

This is a practical order, not a universal law. Evaluation decides whether an intervention helps.

## Model selection

Model choice is an engineering decision, not a popularity contest. Compare models on a fixed personal evaluation set and inspect traces, component-level results, end-to-end results, latency, and cost.

The PII-redaction example illustrates that a model can fail through incomplete instruction following or formatting even when its general language ability appears strong. A larger model is not automatically the right model; the task-specific evaluation is the evidence.

## Cost and latency

A production workflow should first establish an acceptable quality floor, then optimize operations without violating that floor. Common levers include:

- fewer unnecessary model calls;
- shorter prompts and outputs;
- caching stable results;
- parallelizing independent work;
- routing simple tasks to smaller models;
- batching where supported;
- bounded retries and early stopping.

Every optimization must be checked against quality regression, failure rate, and safety boundaries.

## Module 7 principle

> Optimize the component that is responsible for the failure, validate the change locally, then verify the complete workflow. Quality is the gate; cost and latency are constrained optimization objectives.
