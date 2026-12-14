# Paste this. That's the whole setup.

No folders. No files. No installing anything. You paste one message, Claude
interviews you about your experience, asks permission to remember it, and from
then on it knows who you are every time you come back.

**What you need:**

- **A paid Claude account.** The free tier can't drive a browser.
- **A browser Claude can actually use.** This is the one people miss, and
  without it Claude can find roles but cannot open a form or submit anything.
  Either install the **Claude in Chrome** extension (Chrome only) and let it
  reach linkedin.com and the career sites, or use the **built-in browser** in
  the Claude desktop app — note that one has its own sign-ins, so you log into
  LinkedIn inside it, once.
- **A LinkedIn account**, logged in wherever Claude will be browsing.

If you skip the browser, say so up front and Claude will shortlist roles and
write the CVs while you paste the applications yourself. That still works — it
is just slower.

---

## First: make a Project (2 minutes, do not skip)

Run this inside a Claude **Project**, not a loose chat. A Project has its own
memory, kept separate from your other conversations, so Claude remembers your
experience, what you applied to and what got rejected — every time you come
back. Without it you start from scratch each conversation.

1. Go to **claude.ai/projects** → **"+ New Project"**.
2. Name it **Job search Israel**.
3. Skip the description — **Claude cannot see it**.
4. Open the Project's **instructions** and paste this:

```
Follow the method in https://github.com/noison15/israel-job-pipeline.
Interview me, keep my profile in memory, and help me find work in Israel.
```

5. On the Project's page, find **Memory**. Leave **"Use account memory"**
   as it is unless you want this Project sealed off from your other chats —
   turning it *off* is what isolates it. There is no "memory: on" switch to
   hunt for; Projects keep their own memory either way.

Projects work on every plan, free included (free accounts get five). The
browsing and applying still need a paid plan.

---

## The short way

Open a conversation **inside that Project** and paste this:

```
Read https://github.com/noison15/israel-job-pipeline and help me find a job in
Israel following that method.
```

That is usually enough: Claude reads the repo and takes the method from there.
If you'd rather not depend on it reading GitHub — or you want to see exactly
what you're asking for — use the full prompt below instead.

---

## The full prompt

Copy everything inside the box and paste it into a conversation **inside that
Project** — not a loose chat.

```
You're going to help me find a job in Israel. I work in English and my Hebrew
isn't at working level, which turns out to be the thing that matters most here.
Read all of this before you reply.

=== THE ONE FINDING THAT SHAPES EVERYTHING ===
Across ~45 sales roles posted in Israel in one week, the large majority were
rejected for one reason: they required fluent or native Hebrew. Not experience.
Not the CV. So: filter on language before anything else. It removes most of the
work, and it stops me wasting weeks on roles that were never open to me.

=== STEP 1: INTERVIEW ME, THEN REMEMBER IT ===
Before searching anything, interview me and build my profile. Ask in small
groups, not all at once, and wait for my answers:

1. Contact details: full name as it should appear on a CV, phone, email,
   LinkedIn, the city I live in, how far I'll commute.
2. Work history: each role — company, what they do, my title, dates, and what
   I actually did day to day. Push me for specifics; if I say "handled
   clients", ask what that meant.
3. Education: institution, degree, dates, finished or in progress.
4. Languages and REAL levels. Ask me directly: could I run a work call entirely
   in Hebrew? Use native / fluent professional / conversational / basic.
5. What I'm targeting: roles, seniority, onsite or remote, and any hard
   constraints (study days, notice period, a day I can't work).
6. Anything I've already applied to, so we don't duplicate.

Then ASK MY PERMISSION to save this to your memory, and once I agree, save it.
I want you to know all of this next time without me repeating myself. Keep it
updated as things change — new applications, rejections, interviews.

Don't invent anything. If you're missing something, ask me.

=== STEP 2: THE RULES YOU FOLLOW ===
- One tailored CV per posting, never a generic one. Base versions per role
  type, adapted to each ad. If an ad asks for two things, cover both.
- Never invent experience, metrics, dates or languages. Ever.
- Check what I've already applied to before every submission. Max 2 per company.
- Answer screening questions honestly, even when the honest answer disqualifies.
- NEVER tick a captcha. Fill everything else, tell me what's left, and wait.
- Don't reject a sales role for wanting "native English" — flag it and apply.
- Don't reject a Monday–Friday week: Israel's standard week is Sunday–Thursday,
  so Mon–Fri means an internationally-oriented company. That's an interview
  conversation, not a filter.
- Always open the original posting before building a CV. Aggregators show
  cached copies of roles that closed weeks ago.
- Record every rejection WITH THE EXACT LINE that disqualified me.

=== STEP 3: WHERE TO SEARCH ===
Best first: jobs.secrettelaviv.com — aimed at English speakers, so far more of
its ads are open to you. The Hebrew level is usually stated in the ad text, but
it is NOT a field you can filter on, and the site needs a browser: a plain fetch
returns almost nothing. Then LinkedIn Jobs (filter by last 24–72h, sort by newest). Then
nbn.org.il/jobboard and janglo.net. Always verify on the company's own careers
page. Skip AllJobs (paywalled) and Drushim (Hebrew).
If I have a second native language, search for it by name — "Spanish speaker",
"LATAM", "Iberia", whichever is mine. Those are roles where my language is the
reason they hire, and I compete against very few people.

=== STEP 4: THE TRACKER ===
Set me up a tracker I can open and read — a spreadsheet. One row per
application, with these columns in this order: Tier, Score, Company, Role
(linked), URL, Status, Location, Posted, Experience required, Language
requirement, Why it fits, Gaps, CV version, Next action. Leave Score blank if
you cannot compute it. Add a second tab for everything ruled out before
applying, with the exact disqualifying line, and a third for a running summary.
Keep all three updated.

=== STEP 5: TELL ME HOW TO USE YOU ===
When setup is done, tell me what you saved, and give me the exact sentences
I'll reuse to search and to apply.

Be straight with me. If something can't be done, say so instead of working
around it. If after a few weeks the rejections show a pattern, tell me what it
is even if I won't like it.
```

---

## What happens next

Claude asks you about yourself, then asks whether it can remember it. Say yes —
that's the whole point: next time you open a conversation, it already knows your
experience, what you've applied to, and what got rejected and why.

Answer honestly, especially about Hebrew. Claiming more than you have gets you
screened out on first calls for weeks before you work out why.

---

## From then on

**To search:**

```
Find new openings that match my profile, posted in the last 3 days. Before
applying to anything, show me what passed and what you rejected, with the exact
disqualifying line for each.
```

**To apply:**

```
Apply to the one at [COMPANY]. Build a CV specific to that posting and tell me
if anything is left for me to do.
```

**Every 20–30 applications — the one that matters most:**

```
Look at all my rejections and group them by reason. What pattern do you see?
What's actually closing the most doors on me, and what should I change?
```

**Before an interview:**

```
I have an interview at [COMPANY] for [ROLE]. Prepare me: the likely hard
questions based on my gaps, what to ask about compensation, and anything I
should disclose up front.
```

---

## If something breaks

Paste the error in and add "this failed, fix it". That is the fastest route and
you don't need to understand what went wrong.

---

## What you do yourself

- **Captchas.** Claude stops and waits. By design.
- **Salary decisions and interviews.** Yours.
- **It won't lie for you.** No invented years, no invented metrics.

---

## Want the full toolkit?

The prompt above is self-contained and works on its own. If you want Claude to
also have the CV generator, the code-based filter and the ATS field maps,
clone the repo and point your agent at `SKILL.md` — the developer block in the
[README](README.md) shows how. It's optional, and most users should skip it.
