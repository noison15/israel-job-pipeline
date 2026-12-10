// Pegar en javascript_tool sobre una pagina de resultados de LinkedIn Jobs.
// Hace scroll, abre cada tarjeta, y devuelve JSON listo para tools/screen.py
(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const sc = [...document.querySelectorAll('div')]
      .filter(d => d.scrollHeight > d.clientHeight + 200 && d.clientHeight > 300)
      .sort((a,b) => b.scrollHeight - a.scrollHeight)[0];
  if (sc) for (let i=0;i<8;i++){ sc.scrollTop = sc.scrollHeight*(i+1)/8; await sleep(700); }
  const cards = [...document.querySelectorAll('li')]
      .filter(li => li.querySelector('a[href*="/jobs/view/"]'));
  const out = [];
  for (const li of cards) {
    const a = li.querySelector('a[href*="/jobs/view/"]');
    const lines = li.innerText.split('\n').map(s=>s.trim()).filter(Boolean);
    a.click(); await sleep(2600);
    const mas = [...document.querySelectorAll('main button')]
        .find(b => /…\s*m[áa]s|ver m[áa]s|see more/i.test(b.innerText.trim()));
    if (mas) { mas.click(); await sleep(900); }
    const mt = document.querySelector('main').innerText;
    const i = mt.lastIndexOf('Acerca del empleo') >= 0
            ? mt.lastIndexOf('Acerca del empleo') : mt.lastIndexOf('About the job');
    out.push({
      company:  lines[1] || '',
      title:    lines[0] || '',
      location: lines[2] || '',
      posted:   (lines.find(l=>/hace|ago/i.test(l)) || ''),
      url:      a.href.split('?')[0],
      text:     i >= 0 ? mt.slice(i, i+4000).replace(/\n{2,}/g,'\n') : ''
    });
  }
  return JSON.stringify(out);
})()
