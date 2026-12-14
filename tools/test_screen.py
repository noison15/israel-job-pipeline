#!/usr/bin/env python3
"""Hebrew-filter tests.

The most damaging failure in this repo is a filter blind to negation:
"Hebrew is not required" contains "required", and a loose pattern reads it as a
requirement -- rejecting exactly the ads we are looking for, and contaminating
the rejection analysis toward "it is all Hebrew".

Usage: python3 tools/test_screen.py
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

# Hebrew not required: these MUST pass.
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

# Hebrew required: these MUST be rejected.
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
            fails.append(("rejected an ad with NO Hebrew requirement", t))
    for t in MUST_BLOCK:
        if not blocked(m, t):
            fails.append(("let through an ad that DOES require Hebrew", t))

    total = len(MUST_PASS) + len(MUST_BLOCK)
    if fails:
        print("FAILURES: %d of %d\n" % (len(fails), total))
        for why, t in fails:
            print("  %s\n    %s\n" % (why, t))
        return 1
    print("OK - %d/%d cases. The filter is not blind to negation." % (total, total))
    return 0


if __name__ == "__main__":
    sys.exit(main())
