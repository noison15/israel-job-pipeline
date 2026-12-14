# The application tracker

A spreadsheet the candidate can open and read. It is the system's memory —
`seen.json` is for the machine, the tracker is for the human. With no
`seen.json` — the normal case — the tracker *is* the dedup list, and the
applied/ruled-out lists in memory back it up.

Keep it in whatever the candidate already uses (Google Sheets, Excel, a Claude
artifact). `tools/tracker_template.csv` is a starting point.

---

## Sheet 1: Openings

One row per application. Columns, in this order — `tools/tracker_template.csv`
is this exact header row, so start from it if you can:

| Column | What goes in it |
|---|---|
| **Tier** | A / B / C / D — gut-level fit, A = apply today |
| **Score** | From `screen.py` (it starts at 50 and adds bonuses, so it runs past 100 — treat it as a ranking number, not a percentage). No script? **Leave it blank** and rely on Tier — an invented number is worse than an empty cell. |
| **Company** | Plain name, plus a parenthetical of what they do |
| **Role** | Title as a link to the posting |
| **URL** | The posting URL in plain text too — links break when the sheet is exported |
| **Status** | Dropdown — see below |
| **Location** | City plus onsite / hybrid / remote |
| **Posted** | Date the ad went up, not the date you applied |
| **Experience required** | Years required, quoted, plus whether the candidate clears it |
| **Language requirement** | Quoted, word for word. The single most predictive column |
| **Why it fits** | Two lines, concrete. Which of their experience maps to which requirement |
| **Gaps** | The honest version. What they'll get asked about |
| **CV version** | Which tailored version was sent |
| **Next action** | Date sent, how, what was answered to screening questions, when to follow up |

### Status values
`To review` → `Preparing` → `Ready to send` → `Applied` →
`Interview` → `Offer` / `Rejected` / `Ruled out`

Keeping `Ruled out` distinct from `Rejected` matters: one is the candidate's
decision, the other is the employer's. They mean different things when you look
back for patterns.

---

## Sheet 2: Ruled out (before applying)

Everything that was screened out, **with the exact disqualifying line quoted**.

This sheet is what stops the same role being researched three times by three
different sweeps. It is also where the strategic picture comes from: after
twenty rows you can count the reasons and see what is really blocking the
search.

| Column | What goes in it |
|---|---|
| Company | |
| Role | Linked |
| Status | `Ruled out` |
| Reason | **The quoted line.** "Fluency in Hebrew and English" beats "needs Hebrew" |

---

## Sheet 3: Summary

Counts that answer the only question that matters: *is this working?*

- Applications sent, total and this week
- Responses, interviews, offers
- **Rejections grouped by reason** — this is the one that changes strategy
- Median days from application to first response

---

## Keeping it honest

Write the gaps column as if the candidate will read it before the interview,
because they will. "Senior title, they want a quota-attainment history you
can't document" is useful. "Great fit!" is not.

When an application is a long shot, say so in the row. A tracker where
everything looks promising is a tracker nobody learns from.

## Updating it

Update after each batch, not after each application — batching keeps the
spreadsheet's revision history readable. Always re-read the current state before
writing: if the candidate has the sheet open, their own edits are in there too.
