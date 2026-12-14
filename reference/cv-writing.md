# Writing the CV

This is the part that most decides the outcome. Everything else in the pipeline
exists to get to here with the right information.

---

## One CV per posting

Keep **base versions by role type** — SDR, AE full-cycle, Account Manager,
Customer Success, plus whatever else the candidate targets — and tailor each
send from the closest base.

Tailoring means: the headline matches the title, the summary answers their
first requirement, and the bullets use their vocabulary for things the candidate
genuinely did. It does not mean inventing anything.

**If the ad asks for two things, the CV covers both explicitly.** A "Sales &
Onboarding Specialist" posting needs a CV where one half is prospecting,
objection handling and conversion, and the other is onboarding, training,
adoption and retention. Splitting the same experience into the two halves the
employer asked about is the single highest-leverage edit available.

---

## Never invent

No fabricated employers, titles, dates, metrics or skills. If a number isn't
real, leave it out — "closed 50+ deals end to end" only goes in if they did.

The honest version is also the better one. A candidate who ran their own
business for five years has genuine full-cycle sales experience: cold opening,
pricing, negotiation, contracts, collections, delivery. That beats a padded
corporate title, and it survives the interview.

Where there's a real gap, the CV doesn't paper over it — the tracker records it
so the candidate can prepare an answer.

---

## Structure that works

One page. Always. In order:

1. **Name**, then a one-line headline that mirrors the target title
2. **Contact line**: city, phone, email, LinkedIn
3. **Professional summary** — four to six lines, written for this posting
4. **Professional experience** — roles with dated sub-positions and bullets
   starting with a verb
5. **Additional experience** — internships, independent projects
6. **Education**
7. **Skills & languages** — language levels stated honestly

### Language levels

State them accurately: native / fluent professional / conversational / basic.
Overstating Hebrew gets the candidate screened out on first calls for weeks
before they work out why. It is the one line on the CV most worth being
scrupulous about.

---

## Make it machine-readable

The CV is parsed before a human sees it:

- Real text, never an image or a scan
- No tables, columns, text boxes or headers/footers for important content
- Standard section headings
- Dates in a consistent format
- No graphics carrying information

`tools/ats_check.py` verifies the text layer, the contact details, single-page
length and stray HTML entities. **Run it before every send if you have a shell
where the file is.** Most users don't, so check by hand instead: open the PDF,
select the text and confirm it is selectable (not an image), one page, no
tables or text boxes, contact line present, no stray `&amp;`. A perfect CV an
ATS cannot parse does not exist.

---

## File naming

Always the candidate's own name: `Firstname_Lastname_CV.pdf`. Never the
company's name in the filename — it exposes that the CV was tailored, and worse,
it is how the wrong file ends up attached to the wrong application.

---

## Format

PDF by default. **Build a `.docx` when the posting asks for Word** — some
recruiter platforms say so explicitly, and ignoring it is an avoidable
disadvantage.

---

## Review before sending

For roles that genuinely matter, have a second agent — one that didn't write the
CV — compare it against the posting and report what the posting asks for that
the CV doesn't answer. The writer doesn't see their own gaps.
