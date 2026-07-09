def summary_metrics(rows):
    if not rows:
        return {"count": 0, "avg": 0, "min": 0, "max": 0}
    values = [r.value for r in rows]
    return {
        "count": len(values),
        "avg": round(sum(values) / len(values), 2),
        "min": round(min(values), 2),
        "max": round(max(values), 2),
    }