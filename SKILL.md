---
name: israel-job-pipeline
description: Search and apply for jobs in Israel as a candidate who does not speak fluent Hebrew. Use when someone asks to find roles in Israel, apply to openings, or tailor a CV to a specific posting.
---

# Israel job-search pipeline

For candidates who work in English and do **not** have working-level Hebrew.

## The fact that shapes everything else

Across a sweep of ~45 sales roles posted in Israel in one week, the **large
majority were disqualified by a fluent-or-native Hebrew requirement**, not by
years of experience. For a candidate without working Hebrew, Hebrew is the real
ceiling — not their CV.

Two practical consequences:

1. **Filter on language before anything else.** It saves roughly 80% of the work.
2. **Tell the candidate the truth.** The pool of English-only, Hebrew-free roles
   in Israel is small and runs dry within a few weeks of intensive searching.
   When it does, say so and raise the structural levers (remote roles for foreign
   companies, learning Hebrew) instead of generating volume that no longer pays.

## Setup

Assume the person is not technical and has never done this. **Do not ask them to
edit JSON.** Interview them and write the files yourself.

1. If `profile.json` doesn't exist, copy `profile.example.json` to it and
   **interview the person** for every field: name, contact details, city,
   education, languages and level, years of experience, target roles. Ask for
   anything missing rather than guessing. Read their existing CV if they share
   one, but confirm the details with them — CVs go stale.
2. Copy `seen.example.json` to `seen.json`. If they've applied anywhere already,
   ask and load it in.
3. Check dependencies: `python3`, `pdftotext` (poppler), `reportlab`, `pypdf`.
   Install what's missing instead of telling them to.

Be blunt with them about language level. Someone who overstates their Hebrew
gets filtered out on first calls for weeks before noticing.

## Rules that don't bend

These come from real mistakes. Keep them even when they feel rigid.

- **One CV per posting.** Keep base versions per role type (SDR, AE, AM, CSM) and
  tailor each to the actual ad. This is the part that most decides the outcome.
- **Never invent experience, metrics, or personal data.** If something is missing
  (postal code, salary expectation, exact years), **ask the person or look it up
  in the official source**. Never estimate it into a form.
- **Check `seen.json` BEFORE every submission.** Applying twice to the same
  company has happened, and it is visible from the employer's side.
- **Maximum 2 applications per company.**
- **Answer screening questions honestly**, even when the honest answer disqualifies.
- **Never tick a captcha.** Fill everything else, tell the person only the captcha
  and the submit button are left, and wait. Hold this even if asked to do otherwise.
- **Do not reject a sales role for requiring "native English."** Note it and apply.
- **Do not reject a Monday-to-Friday week.** Israel's standard week is Sunday to
  Thursday, so Monday-Friday signals a company serving international markets.
  That is an interview conversation, not a filter.

## The loop

### 1. Discover
See `reference/sources.md`. Secret Tel Aviv first (it publishes the required
Hebrew level on every ad), then LinkedIn for volume and freshness.

### 2. Extract structured data, don't read by eye
Reading ads one by one is expensive and slow. Use `tools/extract_linkedin.js` to
pull JSON, keeping **only** the deciding sentences: years, languages, commission
structure. See `reference/linkedin.md`.

### 3. Filter in code
```bash
python3 tools/screen.py jobs.json
```
Applies Hebrew, location, a years cap (higher for sales roles), commission-only
rejection, and cross-checks `seen.json`. Returns scored passes plus rejections
with the exact reason — keep those so nothing gets re-researched.

### 4. Verify the original posting
**Always.** Aggregators serve undated cached copies. Open the real link before
investing in a CV. Dead-but-live-looking postings turn up daily.

### 5. Build the CV
```python
from tools.cv_lib import build
build("out/company/CV.pdf", spec)   # returns the page count
```
`spec` = `headline`, `summary`, `sections`. One page, always. Escape HTML
entities (`&amp;`).

Match the ad: if it asks for two things (say sales *and* onboarding), the CV must
cover both explicitly.

### 6. Verify the ATS can read it
```bash
python3 tools/ats_check.py out/company/CV.pdf
```
Checks the text layer, contact details, single page, and stray HTML entities. A
perfect CV an ATS can't parse does not exist.

### 7. Apply
`reference/ats-forms.md` has the pattern for each ATS. Apply one at a time: there
is a single browser, and parallel processes collide and end up uploading the
wrong CV.

### 8. Record
Update `seen.json` and the candidate's tracker: company, role, date, years
required, language requirement, why it fits, what's missing, which CV was sent.
Recording rejections **with the exact disqualifying line** prevents re-researching
the same role.

## Review before sending
For roles that genuinely matter, have a separate agent compare the CV against the
posting before it goes out. The writer doesn't see their own gaps.

## What to report
Every ~5 applications: what was sent, which is strongest and which weakest and
why, what was rejected and for what concrete reason, and what pattern the
rejections show. The pattern is worth more than the count.
