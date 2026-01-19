SEVERITY_WEIGHT = {
    "Low": 2,
    "Medium": 5,
    "High": 8,
    "Critical": 10
}

def score(row, critical=False):
    base = SEVERITY_WEIGHT.get(row["severity"], 1)
    confidence = row.get("confidence", 0.5)
    asset_factor = 1.5 if critical else 1
    return base * confidence * asset_factor * 10
