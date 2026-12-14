# Using the inbox as a feedback loop

The candidate's email is the only place that knows what actually happened to an
application. Check it at the start of each session.

---

## What to look for

| Signal | What it means |
|---|---|
| "Thank you for applying to X" from an ATS domain | The application landed. Proof, when the form's own confirmation was ambiguous |
| "An update on your application" | Almost always a rejection |
| LinkedIn "Your application to…" / "Tu solicitud para el puesto de…" | A rejection relayed through LinkedIn. The subject arrives in the account's interface language, so match both. |
| Interview scheduler invite | Move the row to `Entrevista` and read it carefully — see below |
| Nothing at all after ~2 weeks | Treat as a silent no for planning purposes, but don't close the row |

ATS confirmation emails come from recognisable domains:
`<company>.comeet-notifications.com`, `no-reply@ashbyhq.com`,
`mail@hire.lever.co`, `no-reply@careers.<company>.com`.

A LinkedIn rejection can be identified by the tracking string
`email_jobs_application_rejected` inside the message body's URLs, which is more
reliable than the subject line.

---

## Verifying a submission actually went through

If a session ended mid-application, or a form's success state was unclear,
**search the inbox before re-applying**. A real case: an application looked
unsubmitted, the inbox confirmed no acknowledgement existed, and it was redone
correctly. The opposite case — re-applying when it had gone through — would
have produced a duplicate.

Useful searches:

```
newer_than:2d -in:sent
from:linkedin.com newer_than:7d
<company name> newer_than:30d
```

---

## Reading interview invitations properly

Scheduler emails carry details that change what the candidate should do:

- Exact address and floor
- Parking instructions (some ask you to reply with a licence plate in advance)
- Who the interviewer is, and their role — a CEO interview is a different
  conversation from a recruiter screen
- Whether anything is expected beforehand

Surface all of it. Don't just report "you have an interview Sunday."

---

## Job alert emails as a discovery channel

LinkedIn, Glassdoor and Indeed alert emails arrive daily and are cheap to scan.
They surface roles hours after posting, which matters: listings that fit a
narrow profile can appear and close within a day.

Treat them as a queue — pull the role names, run them through the normal
verification, discard the rest.

---

## Privacy

Read only what the task needs. Don't summarise unrelated mail, and don't carry
personal details out of the inbox into anything that gets published or shared.
