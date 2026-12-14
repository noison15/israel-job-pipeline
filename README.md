# Israel Job Pipeline

**A job-search method for people looking for work in Israel who don't speak
fluent Hebrew.** No files to manage and nothing to configure — you hand Claude a
link and talk to it. (Applying to jobs needs a browser extension; see below.)

---

## How to start

Two steps, about two minutes.

**1. Make a Project and give it the method.** Go to
[claude.ai/projects](https://claude.ai/projects) → **+ New Project** → name it
*Job search Israel*. Open the Project's **instructions** box and paste exactly
this (not the description box — Claude cannot see that one):

```
Follow the method in https://github.com/noison15/israel-job-pipeline.
Interview me, keep my profile in memory, and help me find work in Israel.
```

**2. Open a chat inside that Project** and send: `Let's start.`

Claude reads the repo, interviews you about your experience, asks permission to
remember it, and starts searching. Next time you come back, it already knows who
you are — that memory is why this goes in a Project rather than a loose chat.

**Before the applying half, you need a browser Claude can drive.** Finding and
filtering roles works without one; opening a form and submitting it does not.
Install the **Claude in Chrome** extension
([how to](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome))
and allow it on linkedin.com and the career sites, or use the **built-in
browser** in the Claude desktop app — that one keeps its own sign-ins, so you
log into LinkedIn inside it once. Prefer not to? Say so at the start and Claude
will shortlist roles and write the CVs while you send them yourself.

Projects exist on every plan, free included (five on free). Driving a browser
needs a paid plan.

*Longer walkthrough: [PASTE-THIS.md](PASTE-THIS.md)*

*Prefer not to rely on Claude reading GitHub? [PASTE-THIS.md](PASTE-THIS.md)
carries the full master prompt — the whole method written out, ready to paste.*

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

📄 [**Finding work in Israel without Hebrew**](guide/Finding-work-in-Israel-without-Hebrew.pdf)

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
- **Running parallel sweeps with subagents**, including what they can and
  cannot reach, and how to tell the difference
- **Compensation research and negotiation** in the Israeli market: base/OTE
  splits, the commission trap specific to FX and fintech, gross vs net, and when
  in the process to negotiate at all
- **Take-homes and interview prep**, including the rule that the candidate
  writes their own assignment

## Quick start

The whole setup is the Project above plus one pasted line. If you want the
method written out instead of trusting the AI to read this repo,
[PASTE-THIS.md](PASTE-THIS.md) carries the full master prompt.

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
