#!/usr/bin/env python3
"""Verifica que un CV PDF sea legible por un ATS antes de enviarlo.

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

# El telefono suele reformatearse (+972 54... -> 054-...), asi que comprobamos
# solo los ultimos digitos, que sobreviven a cualquier formato.
PHONE_TAIL = re.sub(r"\D", "", ID["phone"])[-7:]

MUST = [
    (ID["full_name"], ID["full_name"]),
    (ID["email"], ID["email"]),
    ("telefono", PHONE_TAIL),
    (ID["linkedin"], ID["linkedin"].split("//")[-1]),
    (ID["city"].split(",")[0], ID["city"].split(",")[0]),
    ("seccion de experiencia", "EXPERIENCE"),
    ("seccion de educacion", "EDUCATION"),
]


def check(path):
    out = []
    if not os.path.exists(path):
        return ["FILE NOT FOUND: " + path]
    txt = subprocess.run(["pdftotext", "-layout", path, "-"],
                         capture_output=True, text=True).stdout
    if len(txt.strip()) < 800:
        out.append("CAPA DE TEXTO VACIA O MINIMA (%d chars) - el ATS no lo leera"
                   % len(txt.strip()))
    flat = re.sub(r"\s+", " ", txt)
    digits = re.sub(r"\D", "", flat)
    for label, probe in MUST:
        hit = probe in digits if probe is PHONE_TAIL else probe.lower() in flat.lower()
        if not hit:
            out.append("NO APARECE: " + label)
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
