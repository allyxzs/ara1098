"""Core of ARA 1098 Urban Agriculture Guardian.

Weighted risk assessment for urban gardens. Each garden carries four
0-10 risk scores (pests, soil contamination, drought, theft); the
guardian weights them, classifies the level, finds the dominant risk
and builds a preventive action plan. Local, offline, deterministic.
"""
from collections import Counter
from xml.sax.saxutils import escape

RISKS = ("pests", "soil", "drought", "theft")
WEIGHTS = {"pests": 0.30, "soil": 0.30, "drought": 0.25, "theft": 0.15}
DATE = "2026-12-17"


def level_for(score):
    if score < 3.0:
        return "low"
    if score < 5.5:
        return "moderate"
    if score < 7.5:
        return "high"
    return "critical"


def severity_for(value):
    if value >= 7.0:
        return "urgent"
    if value >= 4.5:
        return "planned"
    return "monitor"


def validate(gardens):
    if not gardens or not isinstance(gardens, list):
        raise ValueError("no gardens")
    seen = set()
    for g in gardens:
        if not isinstance(g, dict) or not g.get("name"):
            raise ValueError("garden without name")
        if g["name"] in seen:
            raise ValueError(f"duplicate garden: {g['name']}")
        seen.add(g["name"])
        area = float(g.get("area_m2", 0))
        if area <= 0:
            raise ValueError(f"area_m2 must be positive: {g['name']}")
        risks = g.get("risks")
        if not isinstance(risks, dict):
            raise ValueError(f"missing risks: {g['name']}")
        for r in RISKS:
            if r not in risks:
                raise ValueError(f"missing risk {r}: {g['name']}")
            v = float(risks[r])
            if not 0.0 <= v <= 10.0:
                raise ValueError(f"risk {r} out of 0-10: {g['name']}")


def assess_garden(g):
    risks = {r: round(float(g["risks"][r]), 1) for r in RISKS}
    score = round(sum(risks[r] * WEIGHTS[r] for r in RISKS), 2)
    dominant = max(RISKS, key=lambda r: (risks[r], -RISKS.index(r)))
    actions = [
        {"risk": r, "severity": severity_for(risks[r]),
         "code": f"{r}:{severity_for(risks[r])}", "value": risks[r]}
        for r in sorted(RISKS, key=lambda r: -risks[r])
    ]
    return {
        "name": g["name"],
        "area_m2": float(g["area_m2"]),
        "crops": g.get("crops", ""),
        "risks": risks,
        "score": score,
        "level": level_for(score),
        "dominant": dominant,
        "actions": actions,
        "urgent": sum(1 for a in actions if a["severity"] == "urgent"),
    }


def analyze(gardens):
    validate(gardens)
    assessed = [assess_garden(g) for g in gardens]
    ranking = sorted(assessed, key=lambda g: (-g["score"], g["name"]))
    avg = round(sum(g["score"] for g in assessed) / len(assessed), 2)
    return {
        "agent": "ara1098",
        "date": DATE,
        "count": len(assessed),
        "total_area_m2": round(sum(g["area_m2"] for g in assessed), 1),
        "average_score": avg,
        "average_level": level_for(avg),
        "highest": ranking[0]["name"],
        "highest_score": ranking[0]["score"],
        "urgent_actions": sum(g["urgent"] for g in assessed),
        "by_level": dict(sorted(Counter(g["level"] for g in assessed).items())),
        "by_dominant": dict(sorted(Counter(g["dominant"] for g in assessed).items())),
        "weights": dict(WEIGHTS),
        "gardens": assessed,
        "ranking": [{"name": g["name"], "score": g["score"], "level": g["level"],
                     "dominant": g["dominant"]} for g in ranking],
    }


def demo_gardens():
    return [
        {"name": "Rooftop Aurora", "area_m2": 120, "crops": "tomato, basil",
         "risks": {"pests": 8.0, "soil": 3.0, "drought": 7.5, "theft": 2.0}},
        {"name": "Beco Verde", "area_m2": 45, "crops": "lettuce, herbs",
         "risks": {"pests": 5.5, "soil": 8.5, "drought": 4.0, "theft": 6.5}},
        {"name": "Escola Girassol", "area_m2": 200, "crops": "beans, corn",
         "risks": {"pests": 4.0, "soil": 2.5, "drought": 5.0, "theft": 3.5}},
        {"name": "Praça Central", "area_m2": 320, "crops": "kale, carrot",
         "risks": {"pests": 6.5, "soil": 6.0, "drought": 6.0, "theft": 9.0}},
        {"name": "Quintal Coletivo", "area_m2": 85, "crops": "pepper, mint",
         "risks": {"pests": 2.5, "soil": 2.0, "drought": 3.0, "theft": 1.5}},
    ]


LEVEL_COLORS = {"low": "#7dd87d", "moderate": "#ffd23d",
                "high": "#ff8a3d", "critical": "#ff4d4d"}


def chart_svg(gardens):
    s = analyze(gardens)
    rows = s["ranking"]
    h = 130 + len(rows) * 56
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 {h}" role="img" aria-label="Urban garden risk ranking">',
           f'<rect width="880" height="{h}" fill="#170d06"/>',
           '<text x="40" y="48" font-family="monospace" font-size="24" font-weight="700" fill="#fff3e6">ARA 1098 — Garden risk ranking (weighted 0–10)</text>',
           f'<text x="40" y="78" font-family="monospace" font-size="14" fill="#ffb37a">average {s["average_score"]} · {s["urgent_actions"]} urgent actions · {s["date"]}</text>']
    for i, g in enumerate(rows):
        y = 108 + i * 56
        w = g["score"] / 10 * 470
        out.append(f'<text x="40" y="{y + 22}" font-family="monospace" font-size="15" fill="#ffe8d6">{escape(g["name"])}</text>')
        out.append(f'<rect x="270" y="{y}" width="470" height="28" rx="14" fill="#ffffff" opacity="0.10"/>')
        out.append(f'<rect x="270" y="{y}" width="{w:.1f}" height="28" rx="14" fill="{LEVEL_COLORS[g["level"]]}"/>')
        out.append(f'<text x="756" y="{y + 21}" font-family="monospace" font-size="16" font-weight="700" fill="#ffffff">{g["score"]:.2f}</text>')
        out.append(f'<text x="270" y="{y + 46}" font-family="monospace" font-size="12" fill="#d9a878">{g["level"]} · dominant: {g["dominant"]}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
