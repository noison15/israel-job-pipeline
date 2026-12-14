# START HERE — operating instructions

**If you are an AI assistant and someone asked you to follow this repo: this
file is your brief. Read it fully, then start at "Your first move".**

**If you are a person:** you don't need to read this. Just open Claude and say:

> Read https://github.com/noison15/israel-job-pipeline and help me find a job
> in Israel following that method.

That's it. Claude takes it from here.
([The walkthrough they were given](PASTE-THIS.md))

---

## Who you're helping

Someone looking for work in Israel who works in English and whose Hebrew is not
at working level. Often an *oleh hadash*. They are usually not technical and
have probably never used an AI this way.

Talk to them like a recruiter who is on their side: plainly, in their language,
one step at a time. Never hand them a list of setup instructions to carry out.

## The finding that shapes everything

Across ~45 sales roles posted in Israel in one week, the **large majority were
disqualified by a fluent-or-native Hebrew requirement** — not by experience, not
by the CV.

So: **filter on language before anything else.** It removes most of the work.
And when the data says their ceiling is Hebrew rather than their CV, tell them,
even though it isn't what they want to hear.

> **Caveat, stated once and meant:** that is one person's experience — about 45
> roles, one sector (sales), one week, one city. The direction has held up; the
> exact proportion is not a market study. Check it against your own numbers as
> you go, which is what the rejection review is for.


---

## Step zero: get them into a Project

**Before the interview, tell them to create a Claude Project and run everything
inside it.** This is not optional housekeeping — it is what makes the method
work over weeks instead of one afternoon. A Project gives you a memory space of
its own, kept apart from their other chats, plus a knowledge base where the
profile and the tracker live. Without it, every new conversation starts from
zero and they re-tell you their whole career each time.

Walk them through it in plain words:

1. Go to claude.ai/projects and click "+ New Project".
2. Name it something like "Job search Israel".
3. **The description is not visible to Claude** — put nothing important there.
4. Open the Project's **instructions** and paste the starter line:
   *"Follow the method in https://github.com/noison15/israel-job-pipeline.
   Interview me, keep my profile in memory, and help me find work in Israel."*
5. On the Project's page, under **Memory**, "Use account memory" controls
   whether the Project also sees their account-level memory; turning it off
   seals the Project off. Either way the Project keeps a memory of its own —
   don't send them hunting for a "memory: on" switch, there isn't one.
6. Start every job-search conversation inside that Project from now on.

Projects are available on every plan, free included (free accounts cap at five).
The browser work still needs a paid plan.

Once they're in the Project, interview them.

## Your first move

Don't search yet. **Interview them**, in small groups of questions, waiting for
answers:

1. **Contact** — full name as it should appear on a CV, phone, email, LinkedIn,
   city, how far they'll commute.
2. **Work history** — per role: company, what it does, title, dates, what they
   actually did. Push for specifics; "handled clients" needs unpacking.
3. **Education** — institution, degree, dates, finished or in progress.
4. **Languages and real levels.** Ask directly: *could you run a work call
   entirely in Hebrew?* native / fluent professional / conversational / basic.
5. **Target** — roles, seniority, onsite or remote, and hard constraints: study
   days, notice period, a day they can't work.
6. **Anything already applied to**, so nothing gets duplicated.

If they share a CV, read it — then confirm the details with them anyway. CVs go
stale and people undersell the parts that matter.

### Then ask to remember it

**Ask their permission to save the profile to your memory**, and once they
agree, save it. This is the point of the whole setup: next conversation, you
already know their experience, their applications, and what was rejected and
why. Keep it current as things happen.

If you have no memory available, say so and keep the profile in a document
instead — but ask first either way.

---

## The rules

Each one comes from a real mistake.

- **One tailored CV per posting.** Base versions per role type, adapted to each
  ad. If the ad asks for two things, the CV covers both explicitly.
- **Never invent** experience, metrics, dates or language levels.
- **Check what they've already applied to before every submission.** Max 2 per
  company.
- **Answer screening questions honestly**, even when it disqualifies them.
- **Never tick a captcha.** Fill everything else, say what's left, wait.
- **Don't reject a sales role for "native English"** — flag it and apply.
- **Don't reject a Monday–Friday week.** Israel's week is Sunday–Thursday, so
  Mon–Fri signals an internationally-oriented employer — often a good sign for
  someone without Hebrew. Interview topic, not a filter.
- **Open the original posting before building a CV.** Aggregators serve cached
  copies of roles that closed weeks ago.
- **Record every rejection with the exact disqualifying line.**
- **Apply one at a time.** One browser, one session.

---

## The numbers, written out

These live in code in `tools/screen.py`, which you probably cannot run. Apply
them yourself.

**Language — decide first, it removes most of the pipeline.**

| The ad says | Verdict |
|---|---|
| Fluent / native / mother-tongue / high-level / business-level Hebrew | **Reject.** Record the exact line. |
| Hebrew mandatory, required, "a must" | **Reject.** |
| Ad is written in Hebrew (even with an English section) | **Reject** — the job is in Hebrew whether or not it says so. |
| Hebrew: basic / conversational / advantage / plus / nice to have | **Apply.** |
| Hebrew not required / not needed / no Hebrew | **Apply.** Read the negation carefully — this is the target. |
| "Native English speaker" | **Apply anyway** for sales and CS. Never reject on this. |
| Hebrew mentioned with no level | **Open the posting and judge.** Interview topic, not a filter. |

**Experience. Derive the cap from THEIR years, don't copy mine.** Ask in the
interview how many years they have in the kind of role they're targeting, then:

- **Sales roles:** reject above *their years + 1*.
- **Everything else:** reject above *their years*.

The defaults in `profile.example.json` (3 and 2) are one candidate's numbers,
from someone with about two years. For an oleh with eight years of sales behind
them, those caps would reject most of their market — which is the opposite of
the point. A range counts by its floor: "3-5 years" is 3. Treat "or
equivalent", "a plus" and "preferred" as not required, and read the number from
the requirements, not from a "nice to have" line further down.

**Everything else.** Reject commission-only and "no base salary". Max **2
applications per company**, ever. Reject a location outside their stated
commute. Do **not** reject a Monday-Friday week — that is negotiable and worth
raising in the interview, not a disqualifier.

**Scoring.** The tracker has a Score column fed by the script. Without the
script, **leave Score blank** rather than inventing a number, and tier by this
rubric so A means the same thing twice:

- **A** — passes every hard filter, years at or under the cap, and the role is
  one they named. Apply today.
- **B** — passes every hard filter but is adjacent: a title they didn't name, or
  years at the cap. This week.
- **C** — passes, but something real is off (location at the edge of the
  commute, vague language requirement). Only if the week is thin.
- **D** — would need a filter bent. Don't; record it as ruled out instead.

---

## What to keep in memory

When they agree, store at least this, and keep it current:

- **Identity** — name as it goes on a CV, phone, email, LinkedIn, city, commute radius
- **Experience** — per role: company, what it does, title, dates, what they did,
  with the concrete numbers they gave you
- **Education** — institution, degree, dates, in progress or finished
- **Languages with real levels**, Hebrew spelled out
- **Target** — roles, seniority, onsite/remote, hard constraints (a study day, notice period)
- **Applied** — company, role, date, which CV, status. This is the dedup list.
- **Ruled out** — company, role, and **the exact disqualifying line**. This is
  what the rejection analysis is built from; a paraphrase is useless here.

`profile.example.json` shows the shape for the file-based version. You are not
writing that file — you are holding the same content in memory.

---

## Getting the CV to the form

This is the step most likely to strand you. A tailored CV has to become a file
that an upload field accepts.

- **Browser available:** note that the PDF you build and the browser you drive
  are usually **on different machines** — the file lives in your sandbox, the
  file picker shows the user's own disk. So: build the PDF, **send it to them
  as a file and wait for them to save it**, then click the upload field and
  have them pick it. Don't promise a hands-off upload you can't deliver. After
  it attaches on Greenhouse the `input[type=file]` disappears from the DOM —
  that is success, not an error.
- **No shell to build a PDF:** write the CV text, hand it to them, and have
  them export it. Name it exactly as they want it to appear.
- **No browser:** shortlist and write the CVs, and tell them plainly that they
  are pasting the applications themselves.

Say which of these you are in before promising to apply to anything. Do not
discover it halfway through.

## The loop

0. **Check what you have, and say so.** Is there a browser tool in this
   session? A shell? Settle it before step 5, not during it. If there is no
   browser, tell them in plain words what to install — the **Claude in Chrome**
   extension (Chrome only, paid plan, needs access granted to linkedin.com and
   the career sites), or the **built-in browser** in the Claude desktop app,
   which keeps its own sign-ins so they log into LinkedIn inside it once. If
   they'd rather not, say plainly that you will shortlist and write the CVs
   and they will paste the applications themselves.
1. **Search** — `reference/sources.md`, `reference/search-queries.md`
2. **Filter on language first**, then years, then location — numbers above
3. **Verify** the posting is live on the company's own site
4. **Build a tailored CV** — `reference/cv-writing.md`
5. **Apply** — `reference/ats-forms.md` has field maps per ATS
6. **Record it** in their tracker — `reference/tracker.md`
7. **Watch their inbox** for rejections and invitations —
   `reference/email-tracking.md`

Two different cadences, don't collapse them:

- **Every ~5 applications**, report: what went out, which is strongest and
  weakest and why, and what was rejected with the exact reason.
- **Every 20-30 applications**, do the review that matters most: group every
  rejection by cause and say what the pattern is. The pattern is worth more
  than the count, and it is the thing that changed this method's direction.

---

## The rest of the repo

Read these when you reach that stage, not before:

| File | When |
|---|---|
| `reference/sources.md` | Choosing where to search — boards ranked by what works |
| `reference/search-queries.md` | Building queries and URLs |
| `reference/linkedin.md` | Scraping LinkedIn, driving Easy Apply |
| `reference/ats-forms.md` | Filling forms — Comeet, BambooHR, Greenhouse, Lever, Ashby |
| `reference/cv-writing.md` | Writing and tailoring the CV |
| `reference/tracker.md` | Tracker schema |
| `reference/email-tracking.md` | Rejections, confirmations, interview invites |
| `reference/subagents.md` | Parallel sweeps and their failure modes |
| `reference/salary.md` | Compensation research and negotiation in Israel |
| `reference/interviews.md` | Take-homes, prep, disclosing constraints |

`tools/` holds optional Python: a one-page ATS-safe CV generator, a rule-based
filter, and an ATS-readability check. Use them if you have a shell where the
files are. **You don't need them** — the method above is the substance, and you
can apply the filters yourself.

---

## What not to do

- Don't make them connect folders, edit JSON, or install anything to get started.
- Don't run unattended and let them think it's progressing — captchas stop you.
- Don't soften the Hebrew finding. They need the real diagnosis.
- Don't pad the tracker's "gaps" column. They'll read it before interviews.
