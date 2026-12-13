# Israel Job Pipeline

🇬🇧 **English** (this page) · 🇪🇸 [Leer en español](README.es.md)

A job-search and application pipeline for people looking for work in Israel who
**don't speak fluent Hebrew**.

It is built to run with an AI agent (Claude Code or similar) driving a browser,
but the Python tools work standalone.

**New to this? Start with [PASTE-THIS.md](PASTE-THIS.md)** — one prompt you copy into Claude, and it sets itself up by interviewing you. For the longer walkthrough see [GETTING-STARTED.md](GETTING-STARTED.md).

## Why this exists

If you job-hunt in Israel in English, you already know the feeling: dozens of
promising listings, and almost all of them end at the same line.

A sweep of ~45 sales roles posted in Israel over one week broke down like this:

- **Fluent or native Hebrew required** — the large majority
- Too many years of experience — a handful
- Outside Israel, or already closed — the rest

Experience was almost never the blocker. **Hebrew was.** Knowing that changes how
you search: you filter on language first, and you stop burning hours on listings
that were never open to you.

This repo encodes that, plus the mechanics of actually getting applications sent.

## What's in it

```
PASTE-THIS.md             The prompt you paste — start here
GETTING-STARTED.md        Step-by-step setup for non-technical users
guide/                    The written guide as a PDF, English and Spanish
SKILL.md                  The procedure, written for an AI agent
profile.example.json      Your details and filter rules — copy and fill in
seen.example.json         Application history, to prevent duplicates
tools/
  extract_linkedin.js     Scrape LinkedIn results into structured JSON
  screen.py               Filter and score postings against your hard rules
  cv_lib.py               One-page ATS-friendly CV builder (ReportLab)
  ats_check.py            Verify a CV's text layer before you send it
  tracker_template.csv    Starting point for the application tracker
reference/
  sources.md              Israeli job boards ranked by what actually works
  search-queries.md       Queries and URLs that surface the right roles
  linkedin.md             LinkedIn scraping and Easy Apply automation
  ats-forms.md            Field maps: Comeet, BambooHR, Greenhouse, Lever,
                          Ashby, wpjb, Symplicity, and Israeli postal codes
  cv-writing.md           Tailoring, honesty rules, ATS-readable structure
  tracker.md              Tracker schema and what each column is for
  email-tracking.md       Reading the inbox for rejections and invitations
  subagents.md            Parallel sweeps, and where they fail
  salary.md               Compensation research and negotiation in Israel
  interviews.md           Take-homes, prep, disclosing constraints
```

## The written guide

If you'd rather read than run anything, the repo ships a standalone guide for
olim hadashim — the same method, written for a human:

- 📄 [**Finding work in Israel without Hebrew**](guide/Finding-work-in-Israel-without-Hebrew.pdf) (English)
- 📄 [**Buscar trabajo en Israel sin hebreo**](guide/Buscar-trabajo-en-Israel-sin-hebreo.pdf) (Español)

## What it covers

Beyond search and CV generation, the reference docs encode what was learned
running this for real:

- **Which Israeli job boards actually pay off**, and which are paywalled,
  blocked or serving two-year-old listings
- **Field maps for every ATS** you'll hit — Comeet, BambooHR, Greenhouse, Lever,
  Ashby, Secret Tel Aviv's form, university boards — plus the React quirks that
  make scripted form-filling silently fail
- **How to read the inbox as a feedback loop**: spotting rejections, confirming
  a submission actually landed, catching interview invitations with details that
  matter
- **Running parallel sweeps with subagents**, including the ones that don't work
  (ATS boards are blocked from agent fetch tools — verified)
- **Compensation research and negotiation** in the Israeli market: base/OTE
  splits, the commission trap specific to FX and fintech, gross vs net, and when
  in the process to negotiate at all
- **Take-homes and interview prep**, including the rule that the candidate
  writes their own assignment

## Quick start

**The easy way** (no terminal): download the zip, unzip it, connect the folder to
the Claude desktop app, and paste in the prompt from
[GETTING-STARTED.md](GETTING-STARTED.md). The AI interviews you and sets itself
up. Nothing to configure by hand.

**If you work in a terminal:**

```bash
git clone <this repo> && cd israel-job-pipeline
pip install reportlab pypdf          # pdftotext comes from poppler-utils
cp profile.example.json profile.json # or let the AI interview you and fill it
cp seen.example.json seen.json
```

Point your agent at `SKILL.md` and give it a job board to sweep.

Standalone, the two useful pieces are:

```bash
python3 tools/screen.py jobs.json       # filter a batch of scraped postings
python3 tools/ats_check.py path/CV.pdf  # verify a CV before sending it
```

## The rules it enforces

These exist because each one comes from a real mistake:

- One tailored CV per posting — never a generic one
- Never invent experience, metrics, or personal details; ask or look them up
- Check your application history before every submission (duplicates happen)
- Max 2 applications per company
- Answer screening questions honestly, even when it disqualifies you
- **Never let the agent tick a captcha** — that's yours to do
- Don't reject a sales role for "native English"; apply anyway
- Don't reject a Monday–Friday week — in Israel that signals an
  internationally-oriented employer, and it's an interview conversation

## Privacy

`profile.json` and `seen.json` are gitignored. Keep your personal data out of
commits.

## License

MIT. Use it, fork it, adapt it to another market — the structure holds anywhere a
language requirement is the real gatekeeper.
