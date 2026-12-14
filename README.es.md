# Israel Job Pipeline

🇪🇸 **Español** (esta página) · 🇬🇧 [Read in English](README.md)

**Un método de búsqueda de empleo para quienes buscan trabajo en Israel y no
hablan hebreo con fluidez.** Sin instalar nada, sin archivos que manejar. Le
pasas un link a Claude y conversas con él.

---

## Cómo empezar

**Primero arma un Proyecto en Claude** — entra a claude.ai/projects, dale a
"+ New Project" y pega la línea de abajo en las *instrucciones* del proyecto
(no en la descripción: esa Claude no la ve). Un proyecto tiene su propia
memoria, así que Claude se acuerda de tu perfil, tus postulaciones y tus
rechazos entre conversaciones. Después trabaja ahí dentro:

> **Lee https://github.com/noison15/israel-job-pipeline y ayúdame a buscar
> trabajo en Israel siguiendo ese método.**

Claude lee el repo, te entrevista sobre tu experiencia, te pide permiso para
recordarla, y empieza a buscar. La próxima vez que vuelvas, ya sabe quién eres.

Los proyectos existen en todos los planes, incluso el gratis. Para navegar y
postular necesitas uno de pago.

*Guía más larga: [Español](PEGA-ESTO.md) · [English](PASTE-THIS.md)*

*¿Prefieres no depender de que Claude lea GitHub? Las dos guías traen el prompt
maestro completo — el método entero escrito, listo para pegar.*

> **Si eres una IA leyendo este repo a pedido de alguien:** tus instrucciones
> están en [START-HERE.md](START-HERE.md). Léelo y empieza por la entrevista.

---

## Por qué existe

Si buscas trabajo en Israel en inglés, conoces la sensación: decenas de avisos
prometedores y casi todos terminan en la misma línea.

> Es la experiencia de una persona — ~45 vacantes, un sector, una semana, una
> ciudad. La dirección se sostiene; la proporción exacta no es un estudio de
> mercado. Contrástala con tus propios números: para eso está el análisis de
> rechazos.

Un barrido de ~45 vacantes de ventas publicadas en Israel durante una semana se
descompuso así:

- **Exigen hebreo fluido o nativo** — la gran mayoría
- Piden demasiados años de experiencia — unas pocas
- Fuera de Israel, o ya cerradas — el resto

La experiencia casi nunca fue el problema. **El hebreo sí.** Saber eso cambia
cómo buscas: filtras por idioma primero y dejas de quemar horas en avisos que
nunca estuvieron abiertos para ti.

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

No hay nada que instalar. Toda la configuración es el Proyecto de arriba más
una línea pegada. Si prefieres el método escrito en vez de confiar en que la IA
lea este repo, las dos guías traen el prompt maestro completo:
[Español](PEGA-ESTO.md) · [English](PASTE-THIS.md).

<details>
<summary><strong>Solo para desarrolladores</strong> — no es la vía del usuario</summary>

`tools/` trae un generador de CV, un filtro por reglas y un verificador de
legibilidad ATS. **La mayoría no va a poder correrlos**: el sandbox de Python
de Claude está separado de tus propios archivos, así que para alguien que usa
un proyecto de claude.ai los scripts no tienen dónde ejecutarse. El método no
depende de ellos — un agente aplica los mismos filtros leyendo las reglas.

```bash
git clone https://github.com/noison15/israel-job-pipeline && cd israel-job-pipeline
pip install reportlab pypdf          # pdftotext viene en poppler-utils
cp profile.example.json profile.json
cp seen.example.json seen.json
python3 tools/test_screen.py            # los tests del filtro
python3 tools/screen.py jobs.json       # filtra un lote de vacantes extraídas
python3 tools/ats_check.py ruta/CV.pdf  # verifica un CV antes de mandarlo
```

</details>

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
