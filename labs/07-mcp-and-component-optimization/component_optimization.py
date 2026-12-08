"""Small deterministic WebSearch component-optimization experiment."""

GOLD_STANDARD = {"source_a", "source_b", "source_c", "source_d", "source_e", "source_f"}
FIXTURES = {
    4: ["source_a", "source_b", "source_c", "source_d"],
    10: ["source_a", "source_b", "source_c", "source_d", "noise_1", "noise_2", "noise_3", "noise_4", "noise_5", "noise_6"],
    20: ["source_a", "source_b", "source_c", "source_d", "source_e", "source_f"] + [f"noise_{i}" for i in range(1, 15)],
}


def metrics(results, gold=GOLD_STANDARD):
    result_set = set(results)
    true_positive = len(result_set & set(gold))
    precision = true_positive / len(results) if results else 0.0
    recall = true_positive / len(gold) if gold else 0.0
    f1 = (2 * precision * recall / (precision + recall)) if precision + recall else 0.0
    return {
        "tp": true_positive,
        "returned": len(results),
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }


def component_eval(top_k):
    if top_k not in FIXTURES:
        raise ValueError("top_k must be one of 4, 10, 20")
    return {"top_k": top_k, "results": FIXTURES[top_k], "metrics": metrics(FIXTURES[top_k])}


def end_to_end_eval(top_k):
    result = component_eval(top_k)
    useful = result["metrics"]["tp"]
    noise = result["metrics"]["returned"] - useful
    return {
        "top_k": top_k,
        "covered_facts": useful,
        "noise_items": noise,
        "answer_quality": useful / len(GOLD_STANDARD),
        "latency_units": 2 + top_k / 10,
        "status": "completed",
    }


if __name__ == "__main__":
    for k in (4, 10, 20):
        print(component_eval(k))
        print(end_to_end_eval(k))
