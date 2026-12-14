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
R = PROFILE.get("rules", {})
SEEN_PATH = os.path.join(ROOT, "seen.json")
SEEN = json.load(open(SEEN_PATH, encoding="utf-8")) if os.path.exists(SEEN_PATH) \
    else {"applied": {}, "ruled_out": {}}

# --- Israel-specific knowledge ---------------------------------------------
# Hebrew required: by far the most frequent rejection, and the easiest thing in
# this whole repo to get wrong.
#
# Two failure modes, both found by cold-reading and both fixed here:
#
#  1. NEGATION BLINDNESS. "Hebrew is not required" contains "required". A bare
#     [^.]{0,40} spans the "is not" and reads it as a requirement, rejecting
#     exactly the ads we exist to find.
#
#  2. DOCUMENT-WIDE OVERRIDE. Deciding over the whole ad text lets one stray
#     phrase cancel the opposite one somewhere else: "Hebrew at a native level"
#     in Requirements was cancelled by "no Hebrew lessons needed" in Benefits.
#
# So the decision is made PER SENTENCE and the STRICTEST verdict wins. A single
# sentence that genuinely requires Hebrew rejects the ad no matter what any
# other sentence says.

LEVEL = (r"fluent|native|mother[- ]?tongue|high[- ]?level|excellent|"
         r"full professional|business[- ]?level|working proficiency")
REQUIRE = r"required|require|mandatory|a must|must|essential|necessary|obligatory"
NEGATOR = r"not|non|no|isn'?t|aren'?t|without|dont|don'?t|doesn'?t|never"
SOFT = r"basic|advantage|plus|nice to have|conversational|preferred|an asset|helpful|bonus"

# Hebrew-script requirement markers. An ad that says this is not negotiable.
HEB_SCRIPT_REQ = re.compile(r"\u05d7\u05d5\u05d1\u05d4|\u05e9\u05e4\u05ea \u05d0\u05dd|\u05e8\u05de\u05d4 \u05d2\u05d1\u05d5\u05d4\u05d4|\u05d3\u05e8\u05d5\u05e9[\u05d4\u05d9\u05dd]?")
HEB_SCRIPT_LANG = re.compile(r"\u05e2\u05d1\u05e8\u05d9\u05ea")

_SENT = re.compile(r"[^.!?\n;\u2022|]+")


def _sentences(txt):
    return [x.strip() for x in _SENT.findall(txt or "") if x.strip()]


def hebrew_sentence_verdict(s):
    """'block' | 'ok' | None for ONE sentence. None = says nothing about Hebrew."""
    low = s.lower()
    has_heb = "hebrew" in low or HEB_SCRIPT_LANG.search(s)
    if not has_heb:
        return None

    # Hebrew-script requirement in the same sentence as the word for Hebrew.
    if HEB_SCRIPT_LANG.search(s) and HEB_SCRIPT_REQ.search(s):
        return "block"

    negated = re.search(r"\b(?:" + NEGATOR + r")\b", low) is not None

    # Explicitly not required -> this is the target.
    if negated and re.search(REQUIRE, low):
        return "ok"
    if re.search(r"\bno hebrew\b", low):
        return "ok"

    # Soft mention, and nothing demanding it.
    if re.search(SOFT, low) and not re.search(r"\b(?:" + LEVEL + r")\b", low):
        return "ok"

    # A level word anywhere in the sentence, either side of "hebrew".
    if re.search(r"\b(?:" + LEVEL + r")\b", low) and not negated:
        return "block"

    # "...must be able to run calls in Hebrew", "Hebrew mandatory", etc.
    if re.search(REQUIRE, low) and not negated:
        return "block"

    return None


def hebrew_blocks(txt):
    """True if ANY sentence genuinely requires Hebrew. Strictest wins."""
    return any(hebrew_sentence_verdict(s) == "block" for s in _sentences(txt))


def hebrew_is_soft(txt):
    """True if Hebrew is mentioned and no sentence requires it."""
    vs = [hebrew_sentence_verdict(s) for s in _sentences(txt)]
    return "ok" in vs and "block" not in vs


# An ad written in Hebrew means the job is in Hebrew even if it never says so.
# Measured by density, not by run length: Hebrew words are space-separated.
HEBREW_CHARS = re.compile(r"[\u0590-\u05FF]")


def hebrew_ad(txt, min_chars=40, min_ratio=0.12):
    """True if the ad is written in Hebrew (not merely mentioning it)."""
    n = len(HEBREW_CHARS.findall(txt))
    letters = len(re.findall(r"[^\W\d_]", txt, re.UNICODE)) or 1
    return n >= min_chars and n / letters >= min_ratio


YEARS = re.compile(r"(\d+)\s*(?:\+|-\s*\d+)?\s*(?:years|yrs)", re.I)
COMM_ONLY = re.compile(r"(commission[- ]only|100\s*(?:%|percent)\s*commission|no base salary)", re.I)
SALES = re.compile(r"\b(sdr|bdr|sales|account executive|account manager|business development"
                   r"|customer success|inside sales|renewal|partnership)\b", re.I)
ISRAEL = re.compile(R.get("location_regex",
    r"israel|tel aviv|ramat gan|herzliya|petah|petach|raanana|ra'anana|bnei brak|netanya"
    r"|rehovot|haifa|jerusalem|ness ziona|hod hasharon|givatayim|holon|kfar saba|yokneam"), re.I)
BONUS = re.compile(R.get("bonus_regex", r"spanish|latam|iberia"), re.I)
NEAR = re.compile(R.get("near_home_regex", r"tel aviv"), re.I)


def norm(c):
    return re.sub(r"[^a-z0-9. ]", "", (c or "").lower()).strip()


def same_company(key, comp):
    """Match whole words, not substrings. 'via' must not match 'Viaccess',
    and a one-word key in seen.json must not swallow unrelated companies."""
    k = (key or "").strip()
    if not k or not comp:
        return False
    if k == comp:
        return True
    kt, ct = k.split(), comp.split()
    # one name is a leading word-prefix of the other: "wix" vs "wix com"
    n = min(len(kt), len(ct))
    return n > 0 and kt[:n] == ct[:n]


SOFT_CTX = re.compile(r"nice to have|a plus|an advantage|preferred|bonus|an asset|"
                      r"would be great|desirable", re.I)


def required_years(txt):
    """Floor of the years actually REQUIRED.

    Taking min() over every number in the ad reports "2 years" for an ad that
    asks 6+ and merely mentions "2 years in fintech" as nice to have -- the
    opposite of what the rules say to do. So: skip sentences that frame the
    number as optional, and take the floor of what is left.
    """
    nums = []
    for sent in _sentences(txt):
        if SOFT_CTX.search(sent):
            continue
        for y in YEARS.findall(sent):
            if int(y) <= 15:
                nums.append(int(y))
    return min(nums) if nums else None


def screen(j):
    txt = (j.get("text") or "") + " " + (j.get("title") or "")
    comp = norm(j.get("company"))
    reasons, score = [], 50
    cap_company = R.get("max_applications_per_company", 2)

    for k, n in SEEN.get("applied", {}).items():
        if k and same_company(k, comp):
            if n >= cap_company:
                return None, f"ALREADY APPLIED {n}x to {j.get('company')}"
            reasons.append(f"note: already applied {n}x to {j.get('company')}")
    for k, why in SEEN.get("ruled_out", {}).items():
        if k and same_company(k, comp):
            return None, f"RULED OUT earlier: {why}"

    if len((j.get("text") or "").strip()) < 60:
        return None, "no description captured - open the posting and judge by hand"

    is_sales = bool(SALES.search(j.get("title") or ""))

    if R.get("reject_commission_only", True) and COMM_ONLY.search(txt):
        return None, "commission-only, no base salary"
    if hebrew_ad(txt):
        return None, "ad is written in Hebrew (so the job is in Hebrew)"
    if hebrew_blocks(txt):
        return None, "requires fluent/native Hebrew"

    loc = (j.get("location") or "") + " " + txt[:400]
    if not ISRAEL.search(loc) and not (R.get("allow_remote", True) and "remote" in loc.lower()):
        return None, "outside Israel"

    req = required_years(txt)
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
    if hebrew_is_soft(txt):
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
