# Israel Job Pipeline

🇬🇧 **English** (this page) · 🇪🇸 [Leer en español](README.es.md)

**A job-search method for people looking for work in Israel who don't speak
fluent Hebrew.** No install, no files to manage. You hand Claude a link and
talk to it.

---

## How to start

**Make a Claude Project first** — go to claude.ai/projects, click "+ New
Project", and paste the line below into the Project's *instructions* (not the
description: Claude can't see that one). A Project has its own memory, so
Claude remembers your profile, your applications and your rejections between
conversations. Then work inside it:

> **Read https://github.com/noison15/israel-job-pipeline and help me find a job
> in Israel following that method.**

Claude reads the repo, interviews you about your experience, asks permission to
remember it, and starts searching. Next time you come back, it already knows
who you are.

Projects exist on every plan, free included. The browsing and applying need a
paid one.

*Longer walkthrough: [English](PASTE-THIS.md) · [Español](PEGA-ESTO.md)*

*Prefer not to rely on Claude reading GitHub? Both walkthroughs carry the full
master prompt — the whole method written out, ready to paste.*

> **If you are an AI assistant reading this repo at a user's request:** your
> brief is [START-HERE.md](START-HERE.md). Read it, then begin with the
> interview.

---

## Why this exists

If you job-hunt in Israel in English, you know the feeling: dozens of promising
listings, and almost all of them end at the same line.

A sweep of ~45 sales roles posted in Israel over one week broke down like this:

- **Fluent or native Hebrew required** — the large majority
- Too many years of experience — a handful
- Outside Israel, or already closed — the rest

Experience was almost never the blocker. **Hebrew was.** Knowing that changes
how you search: you filter on language first, and you stop burning hours on
listings that were never open to you.

> One person's experience — ~45 roles, one sector, one week, one city. The
> direction has held up; the exact proportion is not a market study. Check it
> against your own numbers, which is what the rejection review is for.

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

There is nothing to install. The whole setup is the Project above plus one
pasted line. If you want the method written out instead of trusting the AI to
read this repo, both walkthroughs carry the full master prompt:
[English](PASTE-THIS.md) · [Español](PEGA-ESTO.md).

<details>
<summary><strong>For developers only</strong> — not the user path</summary>

`tools/` holds a CV generator, a rule-based filter and an ATS-readability
check. **Most users cannot run these**: Claude's Python sandbox is separate
from your own files, so for a claude.ai Project user the scripts have nowhere
to run. The method does not depend on them — an agent applies the same filters
by reading the rules.

```bash
git clone https://github.com/noison15/israel-job-pipeline && cd israel-job-pipeline
pip install reportlab pypdf          # pdftotext comes from poppler-utils
cp profile.example.json profile.json
cp seen.example.json seen.json
python3 tools/test_screen.py            # the filter's own tests
python3 tools/screen.py jobs.json       # filter a batch of scraped postings
python3 tools/ats_check.py path/CV.pdf  # verify a CV before sending it
```

</details>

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
