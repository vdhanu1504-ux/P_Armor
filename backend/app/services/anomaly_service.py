def detect_anomaly(value: float, min_v: float, max_v: float):
    if value < min_v or value > max_v:
        return True, "high"
    if value < min_v + 5 or value > max_v - 5:
        return True, "medium"
    return False, "low"