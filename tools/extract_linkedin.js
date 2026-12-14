// Paste into javascript_tool on a LinkedIn Jobs results page.
// Returns JSON ready for tools/screen.py.
//
// LinkedIn's list is VIRTUALISED: nodes leave the DOM as you scroll, so you
// must accumulate while scrolling rather than query once at the end. The stable
// selector is componentkey; a[href*="/jobs/view/"] only returns what is visible
// at that instant. See reference/linkedin.md.
(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const CARD = '[componentkey^="job-card-component-ref-"]';
  const seen = new Map();   // jobId -> {title, company, location, posted, url}

  const grab = () => {
    for (const el of document.querySelectorAll(CARD)) {
      const key = el.getAttribute('componentkey') || '';
      const id = key.split('job-card-component-ref-')[1];
      if (!id || seen.has(id)) continue;
      const lines = el.innerText.split('\n').map(s => s.trim()).filter(Boolean);
      seen.set(id, {
        title:    lines[0] || '',
        company:  lines[1] || '',
        location: lines[2] || '',
        posted:   lines.find(l => /hace|ago|\u05dc\u05e4\u05e0\u05d9/i.test(l)) || '',
        url:      'https://www.linkedin.com/jobs/view/' + id
      });
    }
  };

  // Scroll the results panel, accumulating at every step.
  const sc = [...document.querySelectorAll('div')]
      .filter(d => d.scrollHeight > d.clientHeight + 150 && d.clientHeight > 250)
      .sort((a, b) => b.scrollHeight - a.scrollHeight)[0];
  grab();
  for (let i = 0; i <= 10; i++) {
    if (sc) sc.scrollTop = sc.scrollHeight * i / 10;
    await sleep(620);
    grab();
  }

  // Open each card to read the description. If one won't open it is still
  // returned with text:"" rather than dropped -- the agent opens that one by hand.
  const out = [];
  for (const [id, meta] of seen) {
    let text = '';
    try {
      const el = document.querySelector(
        '[componentkey="job-card-component-ref-' + id + '"]');
      const link = el && (el.querySelector('a[href*="/jobs/view/"]') || el);
      if (link) {
        link.click();
        await sleep(2600);
        const more = [...document.querySelectorAll('main button')]
            .find(b => /…\s*m[áa]s|ver m[áa]s|see more|\u05e2\u05d5\u05d3/i.test(b.innerText.trim()));
        if (more) { more.click(); await sleep(900); }
        const mt = document.querySelector('main').innerText;
        // Section heading in the account's UI language: EN / ES / HE.
        const i = Math.max(mt.lastIndexOf('About the job'),
                           mt.lastIndexOf('Acerca del empleo'),
                           mt.lastIndexOf('\u05e2\u05dc \u05d4\u05de\u05e9\u05e8\u05d4'));
        text = i >= 0 ? mt.slice(i, i + 4000).replace(/\n{2,}/g, '\n') : '';
      }
    } catch (e) { text = ''; }
    out.push(Object.assign({}, meta, { text: text }));
  }
  return JSON.stringify(out);
})()
