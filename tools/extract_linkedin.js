// Pegar en javascript_tool sobre una pagina de resultados de LinkedIn Jobs.
// Paste into javascript_tool on a LinkedIn Jobs results page.
//
// Devuelve JSON listo para tools/screen.py.
// Returns JSON ready for tools/screen.py.
//
// La lista de LinkedIn esta VIRTUALIZADA: los nodos salen del DOM al hacer
// scroll, asi que hay que acumular mientras se baja, no consultar al final.
// El selector estable es componentkey; a[href*="/jobs/view/"] solo devuelve
// lo que esta visible en ese instante. Ver reference/linkedin.md.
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
        posted:   lines.find(l => /hace|ago/i.test(l)) || '',
        url:      'https://www.linkedin.com/jobs/view/' + id
      });
    }
  };

  // Scroll del panel de resultados, acumulando en cada paso.
  const sc = [...document.querySelectorAll('div')]
      .filter(d => d.scrollHeight > d.clientHeight + 150 && d.clientHeight > 250)
      .sort((a, b) => b.scrollHeight - a.scrollHeight)[0];
  grab();
  for (let i = 0; i <= 10; i++) {
    if (sc) sc.scrollTop = sc.scrollHeight * i / 10;
    await sleep(620);
    grab();
  }

  // Abrir cada tarjeta para leer la descripcion. Si una no abre, se devuelve
  // igual con text:"" en vez de perderla -- el agente la abre a mano.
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
        const mas = [...document.querySelectorAll('main button')]
            .find(b => /…\s*m[áa]s|ver m[áa]s|see more/i.test(b.innerText.trim()));
        if (mas) { mas.click(); await sleep(900); }
        const mt = document.querySelector('main').innerText;
        const i = Math.max(mt.lastIndexOf('Acerca del empleo'),
                           mt.lastIndexOf('About the job'));
        text = i >= 0 ? mt.slice(i, i + 4000).replace(/\n{2,}/g, '\n') : '';
      }
    } catch (e) { text = ''; }
    out.push(Object.assign({}, meta, { text: text }));
  }
  return JSON.stringify(out);
})()
