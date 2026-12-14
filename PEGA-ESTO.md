# Pega esto. Eso es toda la instalación.

🇪🇸 **Español** (esta página) · 🇬🇧 [Read in English](PASTE-THIS.md)

Sin carpetas. Sin archivos. Sin instalar nada. Le pasas un link a Claude, él te
entrevista sobre tu experiencia, te pide permiso para recordarla, y de ahí en
adelante ya sabe quién eres cada vez que vuelves.

**Lo que necesitas:**

- **Una cuenta de Claude de pago.** La gratuita no puede manejar un navegador.
- **Un navegador que Claude pueda usar.** Esto es lo que a todo el mundo se le
  pasa, y sin eso Claude encuentra vacantes pero no puede abrir un formulario
  ni enviar nada. O instalas la extensión **Claude in Chrome** (solo Chrome) y
  le das acceso a linkedin.com y a los sitios de empleo, o usas el **navegador
  integrado** de la app de escritorio — ojo que ese tiene sus propias sesiones,
  así que entras a LinkedIn ahí dentro, una vez.
- **Una cuenta de LinkedIn**, con sesión iniciada donde Claude vaya a navegar.

Si te saltas el navegador, dilo de entrada y Claude te arma la lista corta y
los CVs mientras tú pegas las postulaciones. Igual sirve, solo que más lento.

---

## Primero: arma un Proyecto (2 minutos, no te lo saltes)

Esto va dentro de un **Proyecto** de Claude, no en un chat suelto. Un Proyecto
tiene su propia memoria, separada del resto de tus conversaciones, así que
Claude se acuerda de tu experiencia, a qué postulaste y qué te rechazaron —
cada vez que vuelves. Sin eso, empiezas de cero en cada conversación.

1. Entra a **claude.ai/projects** → **"+ New Project"**.
2. Ponle de nombre **Búsqueda de trabajo Israel**.
3. La descripción da lo mismo — **Claude no la ve**.
4. Abre las **instrucciones** del proyecto y pega esto:

```
Sigue el método de https://github.com/noison15/israel-job-pipeline.
Entrevístame, guarda mi perfil en tu memoria y ayúdame a buscar trabajo en
Israel. Háblame en español.
```

5. En la página del proyecto, busca **Memory**. Deja **"Use account memory"**
   como está, salvo que quieras este proyecto aislado del resto de tus chats:
   apagarlo es lo que lo aísla. No hay un interruptor de "memoria: sí" que
   buscar; los proyectos tienen su propia memoria igual.

Los proyectos funcionan en todos los planes, incluso el gratis (el gratis
permite cinco). Para navegar y postular sí necesitas plan de pago.

Ahora abre una conversación **dentro de ese proyecto** y arranca.

---

## El mensaje

Abre una conversación nueva en Claude y pega esto:

```
Lee https://github.com/noison15/israel-job-pipeline y ayúdame a buscar trabajo
en Israel siguiendo ese método. Háblame en español.
```

Eso es todo. Claude lee el repo, entiende el método y arranca.


---

## El prompt maestro (si quieres el control completo)

La línea de arriba alcanza: Claude lee el repo y saca de ahí el método. Pero si
prefieres no depender de que lea GitHub —o quieres ver con tus propios ojos qué
le estás pidiendo— pega este mensaje completo en vez de la línea corta.

Va en inglés a propósito. El método se construyó en inglés y así lo sigue mejor;
la última línea le dice que te hable en español igual.

```
You're going to help me find a job in Israel. I work in English and my Hebrew
isn't at working level, which turns out to be the thing that matters most here.
Read all of this before you reply.

=== THE ONE FINDING THAT SHAPES EVERYTHING ===
Across ~45 sales roles posted in Israel in one week, the large majority were
rejected for one reason: they required fluent or native Hebrew. Not experience.
Not the CV. So: filter on language before anything else. It removes most of the
work, and it stops me wasting weeks on roles that were never open to me.

=== STEP 1: INTERVIEW ME, THEN REMEMBER IT ===
Before searching anything, interview me and build my profile. Ask in small
groups, not all at once, and wait for my answers:

1. Contact details: full name as it should appear on a CV, phone, email,
   LinkedIn, the city I live in, how far I'll commute.
2. Work history: each role — company, what they do, my title, dates, and what
   I actually did day to day. Push me for specifics; if I say "handled
   clients", ask what that meant.
3. Education: institution, degree, dates, finished or in progress.
4. Languages and REAL levels. Ask me directly: could I run a work call entirely
   in Hebrew? Use native / fluent professional / conversational / basic.
5. What I'm targeting: roles, seniority, onsite or remote, and any hard
   constraints (study days, notice period, a day I can't work).
6. Anything I've already applied to, so we don't duplicate.

Then ASK MY PERMISSION to save this to your memory, and once I agree, save it.
I want you to know all of this next time without me repeating myself. Keep it
updated as things change — new applications, rejections, interviews.

Don't invent anything. If you're missing something, ask me.

=== STEP 2: THE RULES YOU FOLLOW ===
- One tailored CV per posting, never a generic one. Base versions per role
  type, adapted to each ad. If an ad asks for two things, cover both.
- Never invent experience, metrics, dates or languages. Ever.
- Check what I've already applied to before every submission. Max 2 per company.
- Answer screening questions honestly, even when the honest answer disqualifies.
- NEVER tick a captcha. Fill everything else, tell me what's left, and wait.
- Don't reject a sales role for wanting "native English" — flag it and apply.
- Don't reject a Monday–Friday week: Israel's standard week is Sunday–Thursday,
  so Mon–Fri means an internationally-oriented company. That's an interview
  conversation, not a filter.
- Always open the original posting before building a CV. Aggregators show
  cached copies of roles that closed weeks ago.
- Record every rejection WITH THE EXACT LINE that disqualified me.

=== STEP 3: WHERE TO SEARCH ===
Best first: jobs.secrettelaviv.com — it publishes the required Hebrew level on
every ad. Then LinkedIn Jobs (filter by last 24–72h, sort by newest). Then
nbn.org.il/jobboard and janglo.net. Always verify on the company's own careers
page. Skip AllJobs (paywalled) and Drushim (Hebrew).
If I have a second native language, search for it by name — "Spanish speaker",
"LATAM", "Iberia", whichever is mine. Those are roles where my language is the
reason they hire, and I compete against very few people.

=== STEP 4: THE TRACKER ===
Set me up a tracker I can open and read — a spreadsheet. One row per
application: company, role (linked), status, location, date posted, years
required, language requirement quoted, why it fits, what's missing, which CV
went out, next action. A second tab for everything rejected before applying,
with the exact disqualifying line. Keep it updated.

=== STEP 5: TELL ME HOW TO USE YOU ===
When setup is done, tell me what you saved, and give me the exact sentences
I'll reuse to search and to apply.

Be straight with me. If something can't be done, say so instead of working
around it. If after a few weeks the rejections show a pattern, tell me what it
is even if I won't like it.
```

---

## Qué va a pasar

Claude te va a entrevistar por tandas, no todo de golpe:

- Tus datos de contacto y hasta dónde estás dispuesto a viajar
- Tu historial laboral, puesto por puesto, y qué hacías realmente
- Qué estudiaste
- **Qué nivel de hebreo tienes de verdad** — te va a preguntar si podrías
  llevar una llamada de trabajo entera en hebreo
- Qué puestos buscas y qué restricciones tienes

Después te va a **pedir permiso para guardar tu perfil en su memoria**. Dile
que sí: ese es todo el punto. La próxima vez que abras una conversación, ya
sabe tu experiencia, a qué postulaste y qué te rechazaron y por qué.

Contesta con la verdad, sobre todo lo del hebreo. Si dices que hablas más de lo
que hablas, te van a filtrar en la primera llamada y vas a perder semanas sin
entender por qué.

---

## Los mensajes que vas a reusar

**Para buscar:**

```
Busca vacantes nuevas según mi perfil, publicadas en los últimos 3 días. Antes
de postular a nada, muéstrame las que pasaron y las que descartaste, con la
línea exacta que las descalificó.
```

**Para postular:**

```
Postula a la de [EMPRESA]. Ármame un CV específico para ese aviso y avísame si
queda algo por hacer de mi parte.
```

**Cada 20 o 30 postulaciones — el más importante de todos:**

```
Mira todos mis rechazos y agrúpalos por motivo. ¿Qué patrón ves? ¿Qué me está
cerrando más puertas y qué debería cambiar?
```

Esa última pregunta es la que convierte un montón de rechazos en información
útil. Es la que me hizo entender que mi problema era el hebreo y no el
currículum.

**Antes de una entrevista:**

```
Tengo entrevista en [EMPRESA] para [PUESTO]. Prepárame: las preguntas difíciles
que me pueden hacer según mis brechas, qué preguntar sobre el sueldo, y qué
debería declarar de entrada.
```

---

## Lo que haces tú

- **Los captchas.** Claude se detiene y te espera. Es a propósito.
- **Las decisiones de sueldo y las entrevistas.** Son tuyas.
- **No va a mentir por ti.** Ni años inventados, ni métricas inventadas.

---

## Si algo falla

Pégale el error con un "esto falló, arréglalo". Es la vía más rápida y no
necesitas entender qué pasó.

---

## ¿Quieres el kit completo?

El método funciona solo con el link. Si además quieres que Claude tenga el
generador de CVs, el filtro en código y los mapas de formularios ATS, puedes
clonar el repo y apuntar tu agente a `SKILL.md` — el bloque para
desarrolladores del [README](README.es.md) lo explica. Es
opcional.
