#!/usr/bin/env python3
"""Tests del filtro de hebreo / Hebrew-filter tests.

El fallo que mas dano hace en este repo es un filtro ciego a las negaciones:
"Hebrew is not required" contiene "required", y un patron suelto lo da por
exigencia -- descartando justo los avisos que buscamos, y contaminando el
analisis de rechazos hacia "todo pide hebreo".

Uso: python3 tools/test_screen.py
"""
import importlib.util, json, os, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

_PROFILE = {
    "identity": {"name": "Test User", "email": "t@e.st", "phone": "0000",
                 "linkedin": "test", "city": "Tel Aviv"},
    "education": [["University", "BA", "2020"]],
    "rules": {"max_years_sales_role": 3, "max_years_other_role": 2,
              "max_per_company": 2, "reject_commission_only": True,
              "home_city": "Tel Aviv", "commute_ok": ["Tel Aviv"]},
}

# No exigen hebreo: TIENEN que pasar. / Hebrew not required: MUST pass.
MUST_PASS = [
    "Hebrew is not required for this role.",
    "No Hebrew required. English native speaker wanted.",
    "Hebrew not mandatory.",
    "Hebrew is not a must.",
    "You do not need Hebrew.",
    "Hebrew: not needed, we work in English.",
    "We work fully in English; Hebrew is not necessary.",
    "Hebrew - advantage but not required.",
    "Native English speaker required. Hebrew not needed.",
    "Hebrew is a plus.",
    "Conversational Hebrew is enough.",
]

# Exigen hebreo: TIENEN que descartarse. / Hebrew required: MUST be rejected.
MUST_BLOCK = [
    "Fluent Hebrew required.",
    "Hebrew - mother tongue level a must.",
    "Hebrew: native.",
    "High level Hebrew and English.",
    "Business-level Hebrew required.",
    "Hebrew mandatory for client calls.",
    "Native-level English and Hebrew.",
    "דרוש נציג מכירות דובר עברית",
]


def load():
    d = tempfile.mkdtemp()
    pp = os.path.join(d, "profile.json")
    with open(pp, "w", encoding="utf-8") as f:
        json.dump(_PROFILE, f)
    os.environ["JOBSEARCH_PROFILE"] = pp
    spec = importlib.util.spec_from_file_location(
        "screen_under_test", os.path.join(HERE, "screen.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def blocked(m, txt):
    return bool(m.HEB_BLOCK.search(txt)) and not (
        m.HEB_OK.search(txt) or m.HEB_NO_NEED.search(txt))


def main():
    m = load()
    fails = []
    for t in MUST_PASS:
        if blocked(m, t):
            fails.append(("descarto un aviso SIN exigencia de hebreo", t))
    for t in MUST_BLOCK:
        if not blocked(m, t):
            fails.append(("dejo pasar un aviso CON exigencia de hebreo", t))

    total = len(MUST_PASS) + len(MUST_BLOCK)
    if fails:
        print("FALLOS / FAILURES: %d de %d\n" % (len(fails), total))
        for why, t in fails:
            print("  %s\n    %s\n" % (why, t))
        return 1
    print("OK - %d/%d casos. El filtro no es ciego a las negaciones." % (total, total))
    return 0


if __name__ == "__main__":
    sys.exit(main())
