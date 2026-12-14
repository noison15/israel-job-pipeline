#!/usr/bin/env python3
"""Verify a CV PDF is ATS-readable before sending it.

Usage: python3 tools/ats_check.py path/to/CV.pdf [another.pdf ...]
Reads profile.json to know which contact details must appear.
Exits 1 on failure, so it can be chained before applying.
"""
import subprocess, sys, re, os, json

HERE = os.path.dirname(os.path.abspath(__file__))
PROFILE_PATH = os.environ.get("JOBSEARCH_PROFILE",
                              os.path.join(os.path.dirname(HERE), "profile.json"))
try:
    with open(PROFILE_PATH, encoding="utf-8") as f:
        ID = json.load(f)["identity"]
except FileNotFoundError:
    sys.exit("Missing profile.json. Copy profile.example.json and fill it in.")

# The phone number is often reformatted (+972 54... -> 054-...), so we check
# only the trailing digits, which survive any formatting.
PHONE_TAIL = re.sub(r"\D", "", ID["phone"])[-7:]

MUST = [
    (ID["full_name"], ID["full_name"]),
    (ID["email"], ID["email"]),
    ("phone number", PHONE_TAIL),
    (ID["linkedin"], ID["linkedin"].split("//")[-1]),
    (ID["city"].split(",")[0], ID["city"].split(",")[0]),
    ("experience section", "EXPERIENCE"),
    ("education section", "EDUCATION"),
]


def check(path):
    out = []
    if not os.path.exists(path):
        return ["FILE NOT FOUND: " + path]
    try:
        txt = subprocess.run(["pdftotext", "-layout", path, "-"],
                             capture_output=True, text=True).stdout
    except FileNotFoundError:
        return ["pdftotext not installed - install poppler-utils "
                "(apt install poppler-utils / brew install poppler), "
                "or check the PDF by hand: select the text and confirm it is "
                "selectable, one page, no tables, contact line present."]
    if len(txt.strip()) < 800:
        out.append("TEXT LAYER EMPTY OR MINIMAL (%d chars) - an ATS will not read it"
                   % len(txt.strip()))
    flat = re.sub(r"\s+", " ", txt)
    digits = re.sub(r"\D", "", flat)
    for label, probe in MUST:
        hit = probe in digits if probe is PHONE_TAIL else probe.lower() in flat.lower()
        if not hit:
            out.append("NOT FOUND: " + label)
    pages = txt.count("\f")
    if pages > 1:
        out.append("HAS %d PAGES (should be 1)" % pages)
    if re.search(r"&amp;|&lt;|&gt;|<b>|</b>", txt):
        out.append("UNESCAPED HTML VISIBLE IN THE TEXT")
    words = len(flat.split())
    if words < 250:
        out.append("TOO SHORT: %d words" % words)
    return out or ["OK (%d words, 1 page, all fields present)" % words]


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage: python3 tools/ats_check.py CV.pdf [...]")
    bad = 0
    for p in sys.argv[1:]:
        name = p.split("/")[-2] if "/" in p else p
        for r in check(p):
            print(f"[{name}] {r}")
            if not r.startswith("OK"):
                bad = 1
    sys.exit(bad)
