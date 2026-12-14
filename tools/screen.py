#!/usr/bin/env python3
"""Filter and score Israeli job postings against your hard rules.

Usage: python3 tools/screen.py jobs.json
jobs.json = [{"company","title","location","posted","url","text"}, ...]
(tools/extract_linkedin.js produces exactly that format)

The real wall in the Israeli market for an English-speaking candidate is not
experience, it is Hebrew. This script detects it in the ad text and rejects
before you waste time opening the form.
"""
import json, re, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
_PP = os.environ.get("JOBSEARCH_PROFILE", os.path.join(ROOT, "profile.json"))
if not os.path.exists(_PP):
    sys.exit("Missing profile.json. Copy profile.example.json and fill it in, "
             "or set JOBSEARCH_PROFILE.")
PROFILE = json.load(open(_PP, encoding="utf-8"))
R = PROFILE["rules"]
SEEN_PATH = os.path.join(ROOT, "seen.json")
SEEN = json.load(open(SEEN_PATH, encoding="utf-8")) if os.path.exists(SEEN_PATH) \
    else {"applied": {}, "ruled_out": {}}

# --- Israel-specific knowledge ---------------------------------------------
# Hebrew required: by far the most frequent rejection.
#
# CAREFUL: this pattern must not be blind to negation, or it rejects exactly
# what we are looking for. "Hebrew is not required" contains "required"; a bare
# [^.]{0,40} spans the "is not" and reads it as a requirement. Hence:
#   1. HEB_NO_NEED short-circuits first, and
#   2. the hebrew->requirement branch refuses a negator in between.
NEG = r"not|non|no|isn'?t|aren'?t|without|dont|don'?t|doesn'?t"

# "no Hebrew needed here": this is exactly what we want to find.
HEB_NO_NEED = re.compile(
    r"hebrew[^.]{0,25}\b(?:" + NEG + r")\b[^.]{0,25}"
    r"(required|needed|necessary|mandatory|must|essential)"
    r"|\b(?:" + NEG + r")\b[^.]{0,25}hebrew[^.]{0,25}"
    r"(required|needed|necessary|mandatory|must|essential)"
    r"|\bno hebrew\b"
    r"|(?:without|do(?:es)?\s*n[o']?t\s*(?:need|require))[^.]{0,20}hebrew"
    r"|hebrew[^.]{0,15}(not needed|not required|not necessary|not mandatory)",
    re.I)

HEB_BLOCK = re.compile(
    r"(fluent|native|full professional|business[- ]level|mother tongue|high level|excellent)"
    r"[^.]{0,40}hebrew"
    # hebrew->requirement branch, tempered: no negator in between
    r"|hebrew(?:(?!\b(?:" + NEG + r")\b)[^.]){0,40}"
    r"(fluent|native|mandatory|must|a must|required|business level)"
    r"|native[- ]level english and hebrew"
    r"|דרוש|עברית רמה גבוהה", re.I)
# Hebrew mentioned but not required: this one is good.
HEB_OK = re.compile(r"hebrew[^.]{0,30}(basic|advantage|plus|nice to have|conversational)", re.I)
# An ad written in Hebrew means the job is in Hebrew even if it never says so.
# Measured by density, not by run length: Hebrew words are space-separated.
HEBREW_CHARS = re.compile(r"[\u0590-\u05FF]")


def hebrew_ad(txt, min_chars=40, min_ratio=0.12):
    """True if the ad is written in Hebrew (not merely mentioning it)."""
    n = len(HEBREW_CHARS.findall(txt))
    letters = len(re.findall(r"[^\W\d_]", txt, re.UNICODE)) or 1
    return n >= min_chars and n / letters >= min_ratio

YEARS = re.compile(r"(\d+)\s*(?:\+|-\s*\d+)?\s*(?:years|yrs)", re.I)
COMM_ONLY = re.compile(r"(commission[- ]only|100%\s*commission|no base salary)", re.I)
SALES = re.compile(r"\b(sdr|bdr|sales|account executive|account manager|business development"
                   r"|customer success|inside sales|renewal|partnership)\b", re.I)
ISRAEL = re.compile(R.get("location_regex",
    r"israel|tel aviv|ramat gan|herzliya|petah|petach|raanana|ra'anana|bnei brak|netanya"
    r"|rehovot|haifa|jerusalem|ness ziona|hod hasharon|givatayim|holon|kfar saba|yokneam"), re.I)
BONUS = re.compile(R.get("bonus_regex", r"spanish|latam|iberia"), re.I)
NEAR = re.compile(R.get("near_home_regex", r"tel aviv"), re.I)


def norm(c):
    return re.sub(r"[^a-z0-9. ]", "", (c or "").lower()).strip()


def screen(j):
    txt = (j.get("text") or "") + " " + (j.get("title") or "")
    comp = norm(j.get("company"))
    reasons, score = [], 50
    cap_company = R.get("max_applications_per_company", 2)

    for k, n in SEEN.get("applied", {}).items():
        if k and (k in comp or comp in k):
            if n >= cap_company:
                return None, f"ALREADY APPLIED {n}x to {j.get('company')}"
            reasons.append(f"note: already applied {n}x to {j.get('company')}")
    for k, why in SEEN.get("ruled_out", {}).items():
        if k and (k in comp or comp in k):
            return None, f"RULED OUT earlier: {why}"

    is_sales = bool(SALES.search(j.get("title") or ""))

    if R.get("reject_commission_only", True) and COMM_ONLY.search(txt):
        return None, "commission-only, no base salary"
    if hebrew_ad(txt):
        return None, "ad is written in Hebrew (so the job is in Hebrew)"
    if HEB_BLOCK.search(txt) and not (HEB_OK.search(txt) or HEB_NO_NEED.search(txt)):
        return None, "requires fluent/native Hebrew"

    loc = (j.get("location") or "") + " " + txt[:400]
    if not ISRAEL.search(loc) and not (R.get("allow_remote", True) and "remote" in loc.lower()):
        return None, "outside Israel"

    yrs = [int(y) for y in YEARS.findall(txt) if int(y) <= 15]
    req = min(yrs) if yrs else None
    cap = R.get("max_years_sales_role", 3) if is_sales else R.get("max_years_other_role", 2)
    if req and req > cap:
        return None, f"asks {req} years (cap {cap} for this kind of role)"

    if req is not None and req <= 2:
        score += 20
    if is_sales:
        score += 15
    if BONUS.search(txt):
        score += R.get("bonus_points", 30)
        reasons.append("asks for or values your differentiating language")
    if re.search(r"\bai\b|artificial intelligence|automation tools", txt, re.I):
        score += 5
    if NEAR.search(loc):
        score += 8
        reasons.append("close to home")
    if HEB_OK.search(txt):
        reasons.append("Hebrew only basic / an advantage")
    if re.search(r"native english", txt, re.I):
        reasons.append("asks native English (NOT a rejection reason for sales)")
    if re.search(r"monday to friday|sunday to thursday", txt, re.I):
        reasons.append("ad specifies the working week: check it")
    if req:
        reasons.append(f"asks {req} years")
    return score, "; ".join(reasons) or "passes the filters"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage: python3 tools/screen.py jobs.json")
    jobs = json.load(open(sys.argv[1], encoding="utf-8"))
    keep, drop = [], []
    for j in jobs:
        s, why = screen(j)
        (keep if s else drop).append((s, j, why))
    keep.sort(key=lambda x: -x[0])
    print(f"=== PASS {len(keep)} of {len(jobs)} ===")
    for s, j, why in keep:
        print(f"[{s}] {j.get('company')} - {j.get('title')} "
              f"({j.get('location')}, {j.get('posted')})\n      {why}\n      {j.get('url')}")
    print(f"\n=== REJECTED {len(drop)} ===")
    for _, j, why in drop:
        print(f"  {j.get('company')} - {j.get('title')}: {why}")
