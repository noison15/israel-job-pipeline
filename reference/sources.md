# Where to look for jobs in Israel

Ranked by what actually produced usable results, not by how many listings each
one has. "Usable" = survives a Hebrew-requirement filter.

---

## Tier 1 — the ones that pay off

### jobs.secrettelaviv.com
**A strong source for an English-speaking candidate**: a board aimed at English
speakers in Israel, so the base rate of Hebrew-free roles is far better than on
LinkedIn. Ads here often state the Hebrew level expected, which is exactly the
filter you need — but **do not assume it is a structured field you can filter
on**. The site is JavaScript-heavy: a plain fetch returns the category nav and
little else, and no language filter was visible that way. Open it in a browser
and read the ads.

- Browse by category from the top nav (Sales, Account Management, Marketing,
  Product, Operations, Data, Engineering, Entry Level).
- Individual ads live at `jobs.secrettelaviv.com/job/<slug>/`.
- Apply through its own form (wpjb) — see `ats-forms.md`.
- Category URLs change; navigate from the homepage nav rather than guessing.
- Pages 1-6 cover roughly the last two weeks.

### LinkedIn Jobs
Maximum volume and the freshest listings (ads minutes old). Requires a
logged-in session in the browser. Full scraping and Easy Apply notes in
`linkedin.md`.

Useful URL parameters:

| Parameter | Meaning |
|---|---|
| `f_TPR=r86400` | posted in the last 24 h |
| `f_TPR=r172800` | last 48 h |
| `f_TPR=r604800` | last 7 days |
| `sortBy=DD` | sort by date, newest first |
| `f_E=1,2` | entry level + associate |
| `start=25` | page 2 (then 50, 75…) |
| `location=Israel` | country-wide |

**Don't over-filter with `f_E`.** Experience filters hide roles that ask for
2-3 years, which are often exactly right for someone with ~2 years. Sweep wide,
filter in code.

### Company ATS boards
When a listing names a company, go to its own board. It is the only place the
posting is definitely current, and it often carries roles that never reach the
aggregators.

| ATS | URL shape | Notes |
|---|---|---|
| Comeet | `comeet.com/jobs/<company>/<uid>` or `<company>.com/careers-apply/...` | Very common in Israeli startups |
| Greenhouse | `job-boards.greenhouse.io/<company>` | EU tenants: `job-boards.eu.greenhouse.io` |
| Lever | `jobs.lever.co/<company>` | 404 = the role is closed, no redirect |
| BambooHR | `<company>.bamboohr.com/careers` | Mid-size Israeli companies |
| Ashby | `jobs.ashbyhq.com/<company>` | |
| Niloos | Hebrew-market recruiter platform | Ads usually in Hebrew |
| Symplicity | `<university>-csm.symplicity.com` | University career boards |

---

## Tier 2 — worth a pass

### nbn.org.il/jobboard (Nefesh B'Nefesh)
Aimed at olim, so a higher share of Hebrew-free roles. Many are posted through
NBN's own recruitment arm without naming the employer. **Needs a browser**: a
plain fetch returns about three featured jobs plus a notice that JavaScript is
required, against a board that advertises over a thousand. If you fetch it and
see three jobs, that is the JavaScript wall, not an empty board.

### janglo.net
English-speaking community board. Low volume, little noise.

### builtin.com
Aggregates tech companies and is easy to read. **Its listings go stale:** roles
appear there that are no longer on the company's own board. Always confirm
against the ATS before investing in a tailored CV.

### University career boards (Symplicity)
If the candidate is a student or alum, this is an underused channel: fewer
applicants per posting, and many roles are built around part-time study.

### jobsinforex.com
Only if targeting forex, fintech, payments or iGaming. Its Israel section is
small — a sales-category filter returned about ten roles total.

---

## Tier 3 — blocked, paywalled or stale

| Source | Problem |
|---|---|
| **AllJobs** | Needs a paid VIP subscription to see the full ad. Search results show enough to identify a role but not to qualify it. |
| **Drushim, Jobmaster** | Mostly Hebrew, and they block automated fetching. |
| **Glassdoor, Indeed** | Their job alert emails are useful as a discovery trigger; the sites themselves resist scraping. Subscribe to alerts and work from the email. |
| **jobify360, jobswipe, jobgether, welcometothejungle, wellfound** | Undated cached copies. Fine for discovering that a role exists; never trust them that it is open. |
| **fintechfans.com** | Its Israel listings are from 2017-2018. Do not use. |

---

## Set up alerts, don't just sweep

Speed is a real constraint. A role that matched perfectly — 1-2 years, native
Spanish, CALA territory — appeared and disappeared inside one day.

Set job alerts on LinkedIn, Secret Tel Aviv, Glassdoor and Indeed for the
target titles. The alert emails arrive in the inbox, which makes them cheap to
check daily and turns a weekly sweep into same-day applications. See
`email-tracking.md`.

---

## Two structural options worth raising with the candidate

When the Hebrew-free pool runs dry — and it will, within a few weeks of
intensive searching — these are the only two levers left:

1. **Remote roles for foreign companies.** Removes the Hebrew requirement
   entirely and opens markets where the candidate's other languages are an
   asset rather than a footnote.
2. **Learning Hebrew to working level.** It is the thing closing most doors.
   Say so plainly, with the rejection data to back it up.

Raise both once the data supports them. Generating more applications into a
pool that is already exhausted is not a strategy.
