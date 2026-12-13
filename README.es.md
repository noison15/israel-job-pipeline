# Israel Job Pipeline

🇪🇸 **Español** (esta página) · 🇬🇧 [Read in English](README.md)

Un pipeline de búsqueda y postulación a empleos en Israel para quienes **no
hablan hebreo con fluidez**.

Está pensado para correr con un agente de IA (Claude Code o similar) manejando un
navegador, pero las herramientas en Python funcionan por separado.

**¿Nunca hiciste esto? Empieza por [PEGA-ESTO.md](PEGA-ESTO.md)** — un solo prompt que copias a Claude y él se configura entrevistándote. Para el recorrido largo, [EMPEZAR-AQUI.md](EMPEZAR-AQUI.md).

## Por qué existe

Si buscas trabajo en Israel en inglés ya conoces la sensación: decenas de avisos
prometedores y casi todos terminan en la misma línea.

Un barrido de ~45 vacantes de ventas publicadas en Israel durante una semana se
descompuso así:

- **Exigen hebreo fluido o nativo** — la gran mayoría
- Piden demasiados años de experiencia — unas pocas
- Fuera de Israel, o ya cerradas — el resto

La experiencia casi nunca fue el problema. **El hebreo sí.** Saber eso cambia
cómo buscas: filtras por idioma primero y dejas de quemar horas en avisos que
nunca estuvieron abiertos para ti.

Este repo codifica eso, más la mecánica de efectivamente mandar postulaciones.

## Qué contiene

```
PEGA-ESTO.md              El prompt que pegas — empieza aquí
EMPEZAR-AQUI.md           Instalación paso a paso para no técnicos
guide/                    La guía escrita en PDF, español e inglés
SKILL.md                  El procedimiento, escrito para un agente de IA
profile.example.json      Tus datos y reglas de filtro — cópialo y rellénalo
seen.example.json         Historial de postulaciones, para no duplicar
tools/
  extract_linkedin.js     Extrae resultados de LinkedIn como JSON estructurado
  screen.py               Filtra y puntúa vacantes contra tus reglas duras
  cv_lib.py               Generador de CV de una página, legible por ATS
  ats_check.py            Verifica la capa de texto del CV antes de enviarlo
  tracker_template.csv    Punto de partida para el tracker de postulaciones
reference/
  sources.md              Boards israelíes ordenados por lo que de verdad rinde
  search-queries.md       Búsquedas y URLs que sacan los roles correctos
  linkedin.md             Scraping de LinkedIn y automatización de Easy Apply
  ats-forms.md            Mapa de campos: Comeet, BambooHR, Greenhouse, Lever,
                          Ashby, wpjb, Symplicity, y códigos postales de Israel
  cv-writing.md           Adaptación, reglas de honestidad, estructura ATS
  tracker.md              Esquema del tracker y para qué sirve cada columna
  email-tracking.md       Leer el correo: rechazos, confirmaciones, entrevistas
  subagents.md            Barridos en paralelo, y dónde fallan
  salary.md               Sueldos en Israel: investigación y negociación
  interviews.md           Tareas a casa, preparación, declarar restricciones
```

## La guía escrita

Si prefieres leer antes que ejecutar nada, el repo incluye una guía
independiente para olim hadashim — el mismo método, escrito para una persona:

- 📄 [**Buscar trabajo en Israel sin hebreo**](guide/Buscar-trabajo-en-Israel-sin-hebreo.pdf) (Español)
- 📄 [**Finding work in Israel without Hebrew**](guide/Finding-work-in-Israel-without-Hebrew.pdf) (English)

## Qué cubre

Más allá de buscar y generar CVs, la documentación recoge lo aprendido usándolo
de verdad:

- **Qué boards israelíes rinden**, y cuáles están tras pago, bloqueados o
  mostrando avisos de hace dos años
- **Mapa de campos de cada ATS** con el que te vas a topar — Comeet, BambooHR,
  Greenhouse, Lever, Ashby, el formulario de Secret Tel Aviv, boards
  universitarios — más las rarezas de React que hacen que rellenar por script
  falle en silencio
- **Cómo usar el correo como circuito de retroalimentación**: detectar rechazos,
  confirmar que una postulación entró de verdad, y leer las invitaciones a
  entrevista con los detalles que importan
- **Barridos en paralelo con subagentes**, incluidos los que no funcionan (los
  boards ATS están bloqueados para las herramientas de fetch de los agentes,
  comprobado)
- **Investigación y negociación de sueldo** en el mercado israelí: división
  base/OTE, la trampa de la comisión propia de FX y fintech, bruto contra neto,
  y en qué momento del proceso conviene negociar
- **Tareas a casa y preparación de entrevistas**, incluida la regla de que la
  tarea la escribe el candidato

## Arranque rápido

**La vía fácil** (sin terminal): descarga el zip, descomprímelo, conecta la
carpeta a la app de escritorio de Claude y pega el mensaje que está en
[EMPEZAR-AQUI.md](EMPEZAR-AQUI.md). La IA te entrevista y se configura sola. No
hay nada que editar a mano.

**Si trabajas con terminal:**

```bash
git clone <este repo> && cd israel-job-pipeline
pip install reportlab pypdf          # pdftotext viene en poppler-utils
cp profile.example.json profile.json # o deja que la IA te entreviste y lo rellene
cp seen.example.json seen.json
```

Apunta tu agente a `SKILL.md` y dale un board para barrer.

Por separado, las dos piezas útiles son:

```bash
python3 tools/screen.py jobs.json       # filtra un lote de vacantes extraídas
python3 tools/ats_check.py ruta/CV.pdf  # verifica un CV antes de mandarlo
```

## Las reglas que impone

Cada una viene de un error real:

- Un CV adaptado por vacante, nunca uno genérico
- Nunca inventes experiencia, métricas ni datos personales: pregunta o búscalos
- Consulta tu historial antes de cada envío (las duplicaciones pasan)
- Máximo 2 postulaciones por empresa
- Responde las preguntas de criba con la verdad, aunque te descalifique
- **Nunca dejes que el agente marque un captcha** — eso lo haces tú
- No descartes un rol de ventas por pedir "native English": postula igual
- No descartes una jornada de lunes a viernes: en Israel eso indica una empresa
  orientada a mercados internacionales, y se conversa en la entrevista

## Privacidad

`profile.json` y `seen.json` están en el `.gitignore`. Mantén tus datos
personales fuera de los commits.

## Licencia

MIT. Úsalo, bifúrcalo, adáptalo a otro mercado: la estructura sirve en cualquier
lugar donde el requisito de idioma sea el verdadero portero.
