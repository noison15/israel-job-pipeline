# The guide

A written guide for olim hadashim job-hunting in Israel without working Hebrew.
Same method as the tool, explained for a human to read rather than for an agent
to execute.

- **Finding-work-in-Israel-without-Hebrew.pdf** — English
- **Buscar-trabajo-en-Israel-sin-hebreo.pdf** — Español

Both are free to share, copy and adapt with attribution.

## Regenerating them

```bash
pip install reportlab
cd guide && python3 en.py && python3 es.py
```

`build_guide.py` holds the layout; `en.py` and `es.py` hold the content. Fork
them for another market — the structure transfers to anywhere a language
requirement is the real gatekeeper.
