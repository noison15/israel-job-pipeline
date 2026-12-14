#!/usr/bin/env python3
"""Tests for the screening filter.

These call screen() itself. An earlier version of this file re-implemented the
decision locally and tested the regexes instead -- it printed 19/19 green while
the live filter passed an ad requiring native Hebrew, because the real decision
order (commission -> Hebrew-language ad -> Hebrew requirement) was never run.
A suite that cannot see the bug is worse than no suite.

Two failure modes this guards against:
  1. NEGATION BLINDNESS -- "Hebrew is not required" contains "required".
  2. DOCUMENT-WIDE OVERRIDE -- one soft or negated mention anywhere in the ad
     cancelling a hard requirement somewhere else.

Usage: python3 tools/test_screen.py
"""
import importlib.util, json, os, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

_PROFILE = {
    "identity": {"name": "Test User", "email": "t@e.st", "phone": "0000",
                 "linkedin": "test", "city": "Tel Aviv"},
    "education": [["University", "BA", "2020"]],
    "rules": {"max_years_sales_role": 3, "max_years_other_role": 2,
              "max_applications_per_company": 2, "reject_commission_only": True,
              "location_regex": "israel|tel aviv|ramat gan",
              "near_home_regex": "ramat gan|tel aviv"},
}

BODY = ("We are a B2B SaaS company in Tel Aviv looking for a Sales Development "
        "Representative to join our outbound team and book meetings. ")

# (name, ad text, expected) -- expected is "pass" or "reject"
CASES = [
    # --- Hebrew NOT required: these MUST pass ---------------------------------
    ("plain not required",        BODY + "Hebrew is not required for this role.", "pass"),
    ("no Hebrew required",        BODY + "No Hebrew required. English native speaker wanted.", "pass"),
    ("not mandatory",             BODY + "Hebrew not mandatory.", "pass"),
    ("not a must",                BODY + "Hebrew is not a must.", "pass"),
    ("do not need",               BODY + "You do not need Hebrew.", "pass"),
    ("not needed, English",       BODY + "Hebrew: not needed, we work in English.", "pass"),
    ("not necessary",             BODY + "We work fully in English; Hebrew is not necessary.", "pass"),
    ("advantage not required",    BODY + "Hebrew - advantage but not required.", "pass"),
    ("native English, no Hebrew", BODY + "Native English speaker required. Hebrew not needed.", "pass"),
    ("Hebrew a plus",             BODY + "Hebrew is a plus.", "pass"),
    ("conversational enough",     BODY + "Conversational Hebrew is enough.", "pass"),
    ("fluent ENGLISH only",       BODY + "Fluent English required. Hebrew is a plus.", "pass"),
    ("basic Hebrew",              BODY + "Basic Hebrew is fine for this team.", "pass"),

    # --- Hebrew required: these MUST be rejected -------------------------------
    ("fluent required",           BODY + "Fluent Hebrew required.", "reject"),
    ("mother tongue a must",      BODY + "Hebrew - mother tongue level a must.", "reject"),
    ("mother tongue bare",        BODY + "Hebrew - mother tongue.", "reject"),
    ("native bare",               BODY + "Hebrew: native.", "reject"),
    ("high level both",           BODY + "High level Hebrew and English.", "reject"),
    ("high level after",          BODY + "Hebrew - high level. English - high level.", "reject"),
    ("business level",            BODY + "Business-level Hebrew required.", "reject"),
    ("mandatory",                 BODY + "Hebrew mandatory for client calls.", "reject"),
    ("native-level both",         BODY + "Native-level English and Hebrew.", "reject"),
    ("must conduct calls in",     BODY + "Must be able to conduct sales calls in Hebrew.", "reject"),

    # --- The override bug: hard requirement AND a soft/negated mention ---------
    ("native req + 'no Hebrew lessons' perk",
     BODY + "Requirements: 2 years of B2B sales experience, Hebrew at a native "
            "level and excellent English. Benefits: no Hebrew lessons needed, "
            "gym membership.", "reject"),
    ("fluent req + advantage elsewhere",
     BODY + "Fluent Hebrew required. Hebrew is an advantage for this team.", "reject"),
    ("fluent req + 'no Hebrew course' perk",
     BODY + "Requirements: Fluent Hebrew and English. Perks: hybrid work, and "
            "no Hebrew course required.", "reject"),

    # --- Hebrew-script ads and markers ----------------------------------------
    ("Hebrew-script mandatory marker",
     BODY + "Requirements: Hebrew חובה, English good.", "reject"),
    ("ad written in Hebrew",
     "דרוש נציג מכירות "
     "דובר עברית לחברה "
     "בתל אביב. התפקיד "
     "כולל שיחות יוצאות "
     "ועבודה מול לקוחות.", "reject"),

    # --- Years: the floor of what is REQUIRED, not the smallest number present -
    ("6+ required, 2 nice to have",
     BODY + "Requirements: 6+ years of experience selling enterprise software. "
            "Nice to have: 2 years in fintech.", "reject"),
    ("2 years required",          BODY + "Requirements: 2 years of B2B sales experience.", "pass"),

    # --- Other hard filters ----------------------------------------------------
    ("commission only percent",   BODY + "100 percent commission, uncapped.", "reject"),
    ("commission only symbol",    BODY + "100% commission, no base salary.", "reject"),
    ("empty description",         "", "reject"),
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


def main():
    m = load()
    fails = []
    for name, text, expected in CASES:
        score, why = m.screen({"text": text, "title": "Sales Development Representative",
                               "location": "Tel Aviv, Israel", "company": "Example Ltd"})
        got = "reject" if score is None else "pass"
        if got != expected:
            fails.append((name, expected, got, why))

    if fails:
        print("FAILURES: %d of %d\n" % (len(fails), len(CASES)))
        for name, exp, got, why in fails:
            print("  %-42s expected %-6s got %-6s  (%s)" % (name, exp, got, why))
        return 1
    print("OK - %d/%d cases via screen() itself." % (len(CASES), len(CASES)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
