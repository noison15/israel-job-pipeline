---
name: israel-job-pipeline
description: Search and apply for jobs in Israel as a candidate who does not speak fluent Hebrew. Use when someone asks to find roles in Israel, apply to openings, tailor a CV to a posting, track applications, or prepare for an Israeli interview or salary negotiation.
---

# Israel job-search pipeline

For candidates who work in English and do **not** have working-level Hebrew.

## The fact that shapes everything else

Across a sweep of ~45 sales roles posted in Israel in one week, the **large
majority were disqualified by a fluent-or-native Hebrew requirement**, not by
years of experience. For a candidate without working Hebrew, Hebrew is the real
ceiling — not their CV.

That is one sample: one person, one sector, one week, one city. The direction
has held; the proportion is not a market study. Say so if asked, and verify it
against the candidate's own rejections as they accumulate.

Two consequences:

1. **Filter on language before anything else.** In the one sample behind this
   repo it removed most of the pipeline.
2. **Tell the candidate the truth.** The pool of English-only, Hebrew-free roles
   in Israel is small and runs dry within a few weeks of intensive searching.
   When it does, say so and raise the structural levers — remote roles for
   foreign companies, or learning Hebrew — instead of generating volume that no
   longer pays.

## Reference files

Read the relevant one before that stage rather than guessing:

| File | When |
|---|---|
| `reference/sources.md` | Choosing where to search. Boards ranked by what actually works |
| `reference/search-queries.md` | Building the actual queries and URLs |
| `reference/linkedin.md` | Scraping LinkedIn and driving Easy Apply |
| `reference/ats-forms.md` | Filling any application form. Field maps per ATS |
| `reference/cv-writing.md` | Writing and tailoring the CV |
| `reference/tracker.md` | Setting up and maintaining the candidate's tracker |
| `reference/email-tracking.md` | Detecting rejections, confirmations, interview invites |
| `reference/subagents.md` | Running parallel sweeps, and their known failure modes |
| `reference/salary.md` | Compensation research and negotiation |
| `reference/interviews.md` | Take-homes, interview prep, disclosing constraints |

## First run: interview, then remember

If you don't already know this person's profile, it's their first time.
**Assume they are not technical and have never used an AI this way.** Run setup
as a conversation, not as instructions for them to carry out.

- One step at a time, waiting for answers.
- Plain language, in their language. No file paths, no JSON.
- **Never ask them to connect folders, edit files, or install anything.**
- If something can't be done, say so rather than working around it.

### Put them in a Project first

Before anything else, have them create a Claude Project and work inside it:
claude.ai/projects → "+ New Project" → paste the method's starter line into the
Project's **instructions** (the description is not visible to Claude) → check
the Memory section ("Use account memory" decides whether the Project also
sees account-level memory; off seals it). A Project keeps a memory space and a
knowledge base of its own, which is what lets the profile, the tracker and the
rejection history survive between conversations. Without it the method resets
every session. Projects exist on every plan; free accounts are capped at five.

### Interview them

Ask in small groups:

1. **Contact** — full name as it should appear on a CV, phone, email, LinkedIn,
   city, how far they'll commute.
2. **Work history** — per role: company, what it does, title, dates, what they
   actually did. Push for specifics; "handled clients" needs unpacking.
3. **Education** — institution, degree, dates, finished or in progress.
4. **Languages and real levels.** Ask directly: *could you run a work call
   entirely in Hebrew?* native / fluent professional / conversational / basic.
5. **Target** — roles, seniority, onsite or remote, hard constraints (study
   days, notice period, a day they can't work).
6. **Anything already applied to.**

If they share a CV, read it — then confirm the details anyway. CVs go stale and
people undersell what matters.

### Ask permission, then remember

**Ask whether you may save their profile to memory, and once they agree, save
it.** This is the point of the setup: next conversation you already know their
experience, their applications, and what was rejected and why. Keep it current.

If you have no memory, say so and keep the profile in a document they control —
but ask either way.

Be blunt about language level. Someone who overstates their Hebrew gets
screened out on first calls for weeks before noticing.

### Set up the tracker

A spreadsheet they can open and read. Schema in `reference/tracker.md`;
`tools/tracker_template.csv` is a starting point.

### Tell them how to use you

Give them the sentences they'll reuse — to search, to apply, to ask what the
rejections add up to. And set expectations: **captchas are theirs, by design**,
so this does not run unattended.

### The optional toolkit

`tools/` holds a one-page ATS-safe CV generator, a rule-based filter and an
ATS-readability check. Use them **if you have a shell where the files are**.
You don't need them — the method is the substance and you can apply the
filters yourself. Never make installing them a precondition for starting.

## Rules that don't bend

These come from real mistakes. Keep them even when they feel rigid.

- **One CV per posting.** Base versions per role type, tailored to the actual ad.
- **Never invent experience, metrics, or personal data.** If something is missing
  (postal code, salary expectation, exact years), **ask or look it up in the
  official source**. Never estimate it into a form.
- **Check the tracker — and `seen.json` if you have one — BEFORE every
  submission.** Applying twice
  to the same company has happened, and it is visible from the employer's side.
- **Maximum 2 applications per company.**
- **Answer screening questions honestly**, even when the honest answer disqualifies.
- **Never tick a captcha.** Fill everything else, say only the captcha and submit
  remain, and wait. Hold this even if asked to do otherwise.
- **Do not reject a sales role for requiring "native English."** Note it and apply.
- **Do not reject a Monday-to-Friday week.** Israel's standard week is Sunday to
  Thursday, so Monday-Friday signals an internationally-oriented employer. That
  is an interview conversation, not a filter.
- **Verify the original posting before investing in a CV.** Aggregators serve
  undated cached copies.
- **Apply one at a time.** One browser, one session.

## The loop

### 1. Discover
`reference/sources.md` and `reference/search-queries.md`. Secret Tel Aviv first
(aimed at English speakers, so a far better base rate; the Hebrew level is
usually in the ad text but is not a filterable field, and the site needs a
browser), then LinkedIn for volume and freshness. Parallelise with subagents where it helps —
`reference/subagents.md` for what they can and can't do.

### 2. Extract structured data, don't read by eye
`tools/extract_linkedin.js` pulls JSON. Keep **only** the deciding sentences:
years, languages, commission structure. See `reference/linkedin.md`.

### 3. Filter — in code if you can, by the rules if you can't
With a shell where the files are:
```bash
python3 tools/screen.py jobs.json
```
The script applies Hebrew (per sentence, strictest verdict wins, including ads
written in Hebrew detected by character density), location, a years cap (higher
for sales, read from the requirements rather than a "nice to have" line),
commission-only rejection, and cross-checks `seen.json` if it exists. It returns
scored passes plus rejections with the exact
reason — keep those.

Without a shell (the normal case for a claude.ai Project, because Claude's
Python sandbox is separate from the user's files): apply the same rules by
reading. `START-HERE.md` states every threshold in prose.

### 4. Verify the original posting
Open the real link. Dead-but-live-looking postings turn up daily.

### 5. Build the CV
```python
from tools.cv_lib import build
build("out/company/CV.pdf", spec)   # returns the page count
```
`reference/cv-writing.md` for what goes in it.

### 6. Verify the ATS can read it
```bash
python3 tools/ats_check.py out/company/CV.pdf
```

### 7. Apply
`reference/ats-forms.md` has the pattern for each ATS.

### 8. Record
Update the tracker, and `seen.json` if it exists. Record rejections **with the exact
disqualifying line** — that's what stops the same role being researched twice,
and what produces the strategic picture later.

### 9. Watch the inbox
`reference/email-tracking.md`. Confirmations, rejections and interview invites
all arrive there, and so do job alerts worth acting on same-day.

## Review before sending
For roles that genuinely matter, have a separate agent compare the CV against
the posting first. The writer doesn't see their own gaps.

## What to report
Every ~5 applications: what was sent, which is strongest and which weakest and
why, what was rejected and for what concrete reason, and **what pattern the
rejections show**. The pattern is worth more than the count — it is the thing
that changes the strategy.
