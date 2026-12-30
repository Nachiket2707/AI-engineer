models = [
    {"name": "Model A", "accuracy": 92, "latency": 120},
    {"name": "Model B", "accuracy": 78, "latency": 90},
    {"name": "Model C", "accuracy": 95, "latency": 150},
    {"name": "Model D", "accuracy": 85, "latency": 100},
    {"name": "Model E", "accuracy": 80, "latency": 110}
]

settings = {"threshold": 80, "sort_by": "accuracy", "descending": True}


# Q1: average
def calculate_average(*scores):
    return sum(scores) / len(scores) if scores else 0.0


# Q2: filter
def filter_models(models, threshold=80):
    return list(filter(lambda m: m["accuracy"] >= threshold, models))


# Q3: sort
def sort_models(models, sort_by="accuracy", descending=True):
    return sorted(models, key=lambda m: m[sort_by], reverse=descending)


# Q4: names
def get_names(models):
    return list(map(lambda m: m["name"], models))


# Q5: configurable analysis
def analyse_models(models, **kwargs):
    qualified = filter_models(models, kwargs.get("threshold", 80))
    return sort_models(
        qualified,
        kwargs.get("sort_by", "accuracy"),
        kwargs.get("descending", True)
    )


# Q6: final report
def generate_report(models, **kwargs):
    qualified = analyse_models(models, **kwargs)
    scores = map(lambda m: m["accuracy"], models)     # all models
    best = max(qualified, key=lambda m: m["accuracy"], default=None)

    return {
        "total_models": len(models),
        "qualified_models": len(qualified),
        "average_accuracy": calculate_average(*scores),
        "best_model": best["name"] if best else None,
        "highest_accuracy": best["accuracy"] if best else None,
        "qualified_model_names": get_names(qualified)
    }


print(generate_report(models, **settings))
