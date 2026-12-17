import argparse, json, sys
from .core import RISKS, analyze, chart_svg, demo_gardens
from .server import serve

TITLES = {"en": "ARA 1098 — Urban Agriculture Guardian (demo, 2026-12-17)",
          "pt": "ARA 1098 — Guardião de Agricultura Urbana (demo, 2026-12-17)",
          "es": "ARA 1098 — Guardián de Agricultura Urbana (demo, 2026-12-17)"}
RISK_NAMES = {
    "en": {"pests": "pests", "soil": "soil", "drought": "drought", "theft": "theft"},
    "pt": {"pests": "pragas", "soil": "solo", "drought": "seca", "theft": "furto"},
    "es": {"pests": "plagas", "soil": "suelo", "drought": "sequía", "theft": "robo"},
}
LEVEL_NAMES = {
    "en": {"low": "low", "moderate": "moderate", "high": "high", "critical": "critical"},
    "pt": {"low": "baixo", "moderate": "moderado", "high": "alto", "critical": "crítico"},
    "es": {"low": "bajo", "moderate": "moderado", "high": "alto", "critical": "crítico"},
}
SUMMARY = {
    "en": "{count} gardens · average {avg} ({level}) · highest {highest} {hscore} · {urgent} urgent actions · {area} m²",
    "pt": "{count} hortas · média {avg} ({level}) · maior {highest} {hscore} · {urgent} ações urgentes · {area} m²",
    "es": "{count} huertos · media {avg} ({level}) · mayor {highest} {hscore} · {urgent} acciones urgentes · {area} m²",
}


def show(summary, lang="en"):
    lang = lang if lang in TITLES else "en"
    print(TITLES[lang])
    names = RISK_NAMES[lang]
    for g in summary["gardens"]:
        cells = " ".join(f"{names[r]} {g['risks'][r]:.1f}" for r in RISKS)
        print(f"- {g['name']:<20} {g['score']:>5.2f} {LEVEL_NAMES[lang][g['level']]:<9} "
              f"{cells}  dominant={names[g['dominant']]} urgent={g['urgent']}")
    print(SUMMARY[lang].format(
        count=summary["count"], avg=summary["average_score"],
        level=LEVEL_NAMES[lang][summary["average_level"]],
        highest=summary["highest"], hscore=summary["highest_score"],
        urgent=summary["urgent_actions"], area=summary["total_area_m2"]))


def load_gardens(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict):
        return data.get("gardens") or data.get("hortas") or []
    return data


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1098 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1098")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "guardiao", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_gardens()), a.lang); return 0
    if a.cmd == "guardiao":
        if not a.arg:
            print("usage: ara1098 guardiao exemplo/hortas.json", file=sys.stderr); return 2
        show(analyze(load_gardens(a.arg)), a.lang); return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_gardens()))
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
