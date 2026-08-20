from __future__ import annotations
from collections import Counter
from statistics import mean, pstdev
from typing import Any

def analyze(data: dict[str, Any]) -> dict[str, Any]:
    values = [float(v) for v in data.get("values", []) if isinstance(v, (int, float))]
    if not values:
        return {"status": "ok", "count": 0, "mean": 0.0, "alerts": []}
    avg = mean(values)
    sigma = pstdev(values) or 1.0
    alerts = [v for v in values if abs(v - avg) > 2 * sigma]
    return {"status": "ok", "count": len(values), "mean": round(avg, 4), "alerts": alerts}
