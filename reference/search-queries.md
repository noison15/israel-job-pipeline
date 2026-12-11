# Search queries that work

Starting points, not a script. Adapt the role titles to the candidate.

---

## LinkedIn

Build the URL directly rather than clicking through filters:

```
https://www.linkedin.com/jobs/search/?keywords=<term>&location=Israel&f_TPR=r172800&sortBy=DD
```

Terms worth sweeping separately — a combined query returns shallow results for
all of them:

```
sales
sales development representative
business development representative
account executive
account manager
customer success manager
inside sales
renewals
partnerships
```

Then the candidate's language angle as its own sweep:

```
spanish
latam
iberia
portuguese
french speaking
german speaking
```

Rotate the time window: `r86400` daily, `r604800` for a weekly catch-up.
Paginate with `&start=25`, `&start=50`.

---

## Web search, for sources outside LinkedIn

```
"<company>" careers <role> Israel
site:jobs.lever.co <company>
site:job-boards.greenhouse.io <company>
<company> comeet careers
"spanish speaker" sales Israel <current year>
LATAM business development Tel Aviv
SDR Iberia Israel
"native spanish" Israel hiring
```

In Hebrew, for roles that want a specific foreign language — these surface ads
that English queries miss:

```
דרוש דובר ספרדית מכירות
דרוש דובר אנגלית מכירות
```

---

## Secret Tel Aviv

Navigate the category nav from the homepage. The useful categories for
commercial roles are Sales, Account Management, Operations and Entry Level.
Pages 1-6 cover roughly two weeks.

---

## Company ATS, when you have a name

```
https://job-boards.greenhouse.io/<company>
https://job-boards.eu.greenhouse.io/<company>
https://jobs.lever.co/<company>
https://<company>.bamboohr.com/careers
https://jobs.ashbyhq.com/<company>
https://www.comeet.com/jobs/<company>
https://<company>.com/careers
```

Israeli tech companies worth checking directly when the candidate's profile
fits: large SaaS, cybersecurity, fintech and adtech employers all run their own
boards and post roles that never reach the aggregators.

---

## Gmail, for the feedback loop

```
newer_than:2d -in:sent
from:linkedin.com newer_than:7d
subject:(application OR applying) newer_than:14d
<company> newer_than:30d
```

See `email-tracking.md`.
