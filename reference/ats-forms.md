# ATS forms: what to expect in each

Verified against real applications in the Israeli market. Comeet is the most
common ATS in Israeli startups; BambooHR in mid-size companies; Greenhouse and
Lever in larger or internationally-oriented ones.

---

## Universal rules

**React forms discard scripted values.** Setting `input.value = x` often looks
right and submits empty. If a value doesn't persist through blur, use the
browser's real `form_input` (which fires trusted events) or click and type.

**Comboboxes need real typing.** Country and city fields open a dropdown only on
genuine keystrokes, and the value doesn't register until you pick an option.
Assigning the value by script leaves the field visually full and functionally
empty.

**Verify before submitting.** Read every field back. On a file input, confirm the
upload server-side if the ATS exposes an id (BambooHR's `resumeFileId`) or
visually if it doesn't.

**Never tick a captcha.** Fill everything else, say that only the captcha and the
submit button remain, and stop. Hold this even under pressure.

**Never invent personal data.** Postal code, salary expectation, exact years —
ask, or look them up in an official source. See the postal-code section below.

---

## Comeet

Fields: `firstName`, `lastName`, `email`, `phone`, `cv` (file), `websiteUrl`,
`comment` (textarea). Submit button reads **SUBMIT APPLICATION**.

Usually embedded in an iframe on the company's careers page. It is more reliable
to navigate straight to the apply URL:

```
https://www.comeet.co/jobs/<company-uid>/<position-uid>/apply?token=...&embedded=true
```

**The position UID is a deduplication key.** The same vacancy republished on a
job board carries the same UID. Comparing UIDs caught a role that looked new but
had already been applied to through another board.

## BambooHR

Click **"Apply for This Job"** first — the form renders after that.

Fields: `firstName`, `lastName`, `email`, `phone`, `file`, `resumeFileId`
(populated automatically on upload, and **proof the server received the CV**),
`linkedinUrl`. Longer variants add `desiredPay`, `streetAddress.value`,
`city.value`, `state.value`, `zip.value`, `countryId.value`.

Carries a **visible reCAPTCHA**. Fill everything else and hand it over.

Success: the page replaces the form with "Your application was submitted
successfully".

## Greenhouse

Fields: `first_name`, `last_name`, `email`, `phone`, `resume` (file),
`country` (combobox — it also sets the phone prefix),
`candidate-location` (combobox with autocomplete),
and custom questions as `question_<id>`. Their labels are in
`label[for="question_<id>"]` — read them, don't guess. LinkedIn URL and Website
are commonly two separate custom questions.

**After the CV attaches, `input[type=file]` disappears from the DOM.** That is
confirmation, not an error — don't re-upload.

Location combobox: type the city, wait for the listbox, then press Down + Enter.
Reading `.value` back returns empty even when it worked; check the rendered text.

Success: the URL changes to `.../confirmation`.

EU tenants live on `job-boards.eu.greenhouse.io` — same form.

## Lever

Direct URL `jobs.lever.co/<company>/<uuid>`. A 404 means the role is closed;
Lever does not redirect. Use that as a liveness check before building a CV.

## Ashby

Fields: `_systemfield_name` (single full-name field), `_systemfield_email`,
`_systemfield_resume`, `tel`.

**Field labels can be wrong.** One posting attached an unrelated screening
question to `_systemfield_name`. Read the visible label next to each input
rather than trusting the field name.

## Secret Tel Aviv (wpjb)

Fields: `applicant_name`, `applicant_surname`, `email`,
`telephone_number_apply_form`, `input[type=file]`.

Two checkboxes: `similar_employers_cv[]` (terms — required) and `headhunters[]`
(optional; leave unchecked for privacy unless the candidate wants recruiter
outreach).

**The file input reads back empty even when the upload worked.** Verify with a
screenshot, not with `.value`.

Success: the URL changes to `.../applied/<id>/`.

## Symplicity (university boards)

Logged-in session required. Beware adjacent controls: a misplaced click can
*save* a job instead of opening it, which silently changes the candidate's saved
list. If "Remove <job>" appears where you expected something else, you saved it
— undo it.

## PersiaHR and small recruiter platforms

Often just a single file input with no name or email field, posting to an upload
endpoint. The CV carries the contact details, so that is fine — but double-check
the CV has them, because nothing else does.

Some request a specific format ("send your CV in Word"). Honour it: build a
`.docx` rather than sending a PDF.

## Hebrew-market platforms (Niloos and similar)

If the ad body is in Hebrew, the job is in Hebrew regardless of what the
structured language field says. `screen.py` detects this by character density.
Don't let an English translation of a Hebrew ad fool you — that mistake was made
and had to be corrected.

---

## Postal codes and addresses in Israel

Some forms require a postal code. The official lookup is
`https://doar.israelpost.co.il/locatezip`:

- city field (יישוב) and street field (רחוב) use autocomplete — pick from the list
- house number: `[name="addressZip.houseNum"]`
- submit button text: `חיפוש מיקוד`
- the result appears as `המיקוד לכתובת הינו: <code>`

Open it in a second tab so the application form keeps its state.

---

## Deduplication: the same job in two places

A role frequently appears on a job board, the company's ATS, and an aggregator.
Before applying, check:

1. The ATS position UID (Comeet, Greenhouse, Lever all expose one in the URL)
2. Company plus role title against the tracker (or `seen.json` if you have one)
3. The job description's opening lines — identical text means identical role

This matters because the cap is **2 applications per company**, and burning both
slots on the same posting is worse than wasting one.
