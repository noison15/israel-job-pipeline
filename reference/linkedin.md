# Automating LinkedIn Jobs

Needs a browser with the person's own session already signed in.

**Menus and dropdowns require real mouse events.** Synthetic `.click()` and
`dispatchEvent` do not open them — confirmed while trying to delete saved CVs
from the three-dot menu. For *navigation* (opening a job card) a synthetic
`.click()` usually does work, and `tools/extract_linkedin.js` uses one inside a
`try` in case it doesn't. If you need to open a menu, use the `computer` tool
with coordinates, not JavaScript.

## Extracting results

The list is virtualised: `a[href*="/jobs/view/"]` only returns the nodes
currently visible. The stable selector is the `componentkey` attribute:

```js
document.querySelectorAll('[componentkey^="job-card-component-ref-"]')
// the job id is the suffix: job-card-component-ref-4500838100
```

Nodes leave the DOM as you scroll, so **accumulate while scrolling** instead of
querying once at the end. `tools/extract_linkedin.js` does this and returns JSON
ready for `tools/screen.py`.

## Reading descriptions without blowing up the context

Dumping 25 full job descriptions is ~100 KB of unusable text. Pull only the
deciding sentences: years, languages, commission structure.

```js
const re = /(\d+\s*\+?\s*(?:-\s*\d+)?\s*(?:years|yrs)|hebrew|spanish|english|native|fluen|commission|base salary)/i;
```

Work in batches of 6-7 postings per call: opening each card costs ~2.5s and long
runs get cut off by timeout. Keep progress in `window` with an index so you can
resume.

## Easy Apply

The modal is the `div` whose `innerText` starts with "Apply to " (or the
equivalent in the account's language) and contains the page counter. Several
nodes match; the right one is the shortest.

Flow: Next → Next → Review → Submit application. The buttons are labelled in the
**account's interface language**, not the ad's. Match on all three:

| English | Hebrew | Spanish |
|---|---|---|
| `Next` | `הבא` | `Siguiente` |
| `Review` | `סקירה` | `Revisar` |
| `Submit application` | `שליחת מועמדות` | `Enviar solicitud` |

A Hebrew-interface account is the likeliest case for someone living in Israel,
even when they read the ads in English.

**Uploading the right CV is the critical point.** LinkedIn keeps every previous
CV and displays them all with the same filename. Upload the new one and **verify
the selected entry is today's** by checking the date shown next to the first
item in the list. Submitting another company's CV is the easiest and most
expensive mistake in this whole pipeline.

To inject the file without a system dialog, intercept the input's click:

```js
const orig = HTMLInputElement.prototype.click;
HTMLInputElement.prototype.click = function () {
  if (this.type === 'file' && window.__pendingFile) {
    const dt = new DataTransfer();
    dt.items.add(window.__pendingFile);
    this.files = dt.files;
    this.dispatchEvent(new Event('change', { bubbles: true }));
    window.__pendingFile = null;
    return;
  }
  return orig.call(this);
};
```

## Screening questions

Answer them truthfully, always, even when the truth disqualifies. If you don't
know the answer (exact years, salary expectation, availability), **ask the
person instead of inventing it**.
