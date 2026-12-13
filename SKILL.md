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

Two consequences:

1. **Filter on language before anything else.** It saves roughly 80% of the work.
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

## First run: guided setup

If `profile.json` doesn't exist, this is someone's first time. **Assume they are
not technical and have never used an AI this way.** Run the setup as a
conversation, not as a list of instructions to carry out.

How to run it:

- One step at a time. Wait for confirmation before the next.
- Plain language. No file paths, no JSON, no jargon unless they use it first.
- **Never ask them to edit a file.** Interview them and write it yourself.
- If something can't be done, say so plainly instead of working around it.

### Step 1 — Check what's available, then ask for what's missing

Check quietly, then tell them only what needs action:

| What | Why it matters | If missing |
|---|---|---|
| Folder access | To read the tools and write their profile | Ask them to add it with the **+** button → *Add folder* |
| A browser you can drive | Most boards need a logged-in session | Tell them which one you'll use, and to sign in to LinkedIn there |
| Gmail connector | To catch rejections, confirmations and interview invites | See below |
| `python3`, `pdftotext`, `reportlab`, `pypdf` | CV generation and checking | Install them yourself; don't make it their problem |

**Gmail**: it's connected once from **Customize → Connectors** on claude.ai,
then signed in with Google. It's available on Pro, Max, Team and Enterprise;
on Team and Enterprise an Owner has to enable it for the organization first.
Claude can search and read mail — it cannot send, so nothing goes out on their
behalf. Explain what it's for (spotting rejections and interview invitations
automatically) and let them decide; the pipeline works without it.

### Step 2 — Interview them

Ask in small groups, not all at once:

1. **Contact**: full name as it should appear on a CV, phone, email, LinkedIn,
   city, and how far they'll commute.
2. **Work history**: each role — company, title, dates, what they actually did.
   Push gently for specifics; "handled clients" needs unpacking.
3. **Education**: institution, degree, dates, whether it's finished.
4. **Languages and real levels.** Ask directly: *could you run a sales call
   entirely in Hebrew?* Native / fluent professional / conversational / basic.
   This is the single most consequential field — overstating it costs weeks.
5. **Target**: which roles, which seniority, onsite or remote, any hard
   constraints (study days, notice period, visa timing).
6. **Anything they've already applied to**, so it goes into `seen.json`.

If they share a CV, read it — but confirm the details with them. CVs go stale
and people undersell the parts that matter.

### Step 3 — Write the files

Create `profile.json` and `seen.json` from what they told you. Set up a tracker
from `tools/tracker_template.csv` (see `reference/tracker.md`).

Read `reference/sources.md` and tune the filter rules in `profile.json` to their
actual situation before the first sweep.

### Step 4 — Offer to make it persistent

Suggest they create a **Project** on claude.ai for the job search, and keep
their master profile and current status as docs inside it. That way a new
conversation starts with the context instead of from zero.

### Step 5 — Tell them how to use it

Give them the two sentences they'll actually reuse:

- To search: *"Find new openings that match my profile. Show me what passed and
  what you rejected, with reasons, before applying to anything."*
- To apply: *"Apply to the one at X. Build a CV specific to that posting."*

And set expectations honestly:

- **It does not run unattended.** Captchas are theirs, by design. Say this
  before they walk away from the screen.
- Job alerts on LinkedIn and Secret Tel Aviv make same-day applications
  possible, which matters — good roles close within a day.
- A scheduled daily task can sweep and report, but the applying still needs
  them present.

## Rules that don't bend

These come from real mistakes. Keep them even when they feel rigid.

- **One CV per posting.** Base versions per role type, tailored to the actual ad.
- **Never invent experience, metrics, or personal data.** If something is missing
  (postal code, salary expectation, exact years), **ask or look it up in the
  official source**. Never estimate it into a form.
- **Check `seen.json` and the tracker BEFORE every submission.** Applying twice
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
(it publishes the required Hebrew level on every ad), then LinkedIn for volume
and freshness. Parallelise with subagents where it helps —
`reference/subagents.md` for what they can and can't do.

### 2. Extract structured data, don't read by eye
`tools/extract_linkedin.js` pulls JSON. Keep **only** the deciding sentences:
years, languages, commission structure. See `reference/linkedin.md`.

### 3. Filter in code
```bash
python3 tools/screen.py jobs.json
```
Applies Hebrew (including ads written in Hebrew, detected by character density),
location, a years cap (higher for sales), commission-only rejection, and
cross-checks `seen.json`. Returns scored passes plus rejections with the exact
reason — keep those.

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
Update `seen.json` and the tracker. Record rejections **with the exact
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
