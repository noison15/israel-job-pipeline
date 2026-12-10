# Empezar desde cero

🇪🇸 **Español** (esta página) · 🇬🇧 [Read in English](GETTING-STARTED.md)

Esta guía asume que **nunca** has usado una IA para algo así. No hace falta saber
programar. Si en algún paso te pierdes, copia el mensaje de error y pégaselo a la
IA: para eso está.

---

## Qué necesitas antes de empezar

1. **Una cuenta de Claude de pago.** La gratuita no alcanza: esto necesita que la
   IA maneje un navegador durante un buen rato.
2. **La app de escritorio de Claude**, instalada en tu computador.
   Descárgala en claude.ai → Download.
3. **Tu CV actual**, en el formato que sea. Lo vas a usar de referencia.
4. **Una sesión de LinkedIn abierta** en el navegador de tu computador.
5. **Estar presente.** La IA rellena los formularios, pero **los captchas los
   marcas tú**. No la dejes sola creyendo que avanza.

Calcula entre 30 y 45 minutos la primera vez. Después, cada sesión de búsqueda
son 10 o 15 minutos de tu atención.

---

## Paso 1: Descargar y descomprimir

Descarga el archivo `israel-job-pipeline.zip` y descomprímelo. Te queda una
carpeta llamada `israel-job-pipeline`.

Ponla en un lugar que encuentres fácil: tu escritorio o tu carpeta de documentos.
No importa dónde, solo que sepas llegar.

---

## Paso 2: Conectar la carpeta a Claude

1. Abre la app de escritorio de Claude.
2. Abre una conversación nueva.
3. Busca el botón **+** (abajo, junto a donde escribes).
4. Elige **"Add folder"** (añadir carpeta).
5. Selecciona la carpeta `israel-job-pipeline` que descomprimiste.

Listo. Claude ya puede leer y escribir ahí.

---

## Paso 3: Decirle que arranque

Copia y pega esto tal cual en la conversación:

> Lee el archivo SKILL.md de la carpeta que te conecté. Después hazme las
> preguntas que necesites sobre mi experiencia, mis estudios y mis datos de
> contacto para rellenar el archivo profile.json por mí. No lo rellenes
> inventando nada: pregúntame todo lo que te falte.

Claude te va a entrevistar: nombre, teléfono, email, LinkedIn, dónde vives, qué
estudiaste, cuántos años llevas trabajando, qué idiomas hablas y a qué nivel.

**Contesta con la verdad, incluso lo que creas que te resta.** Si dices que
hablas hebreo cuando no es así, la IA te va a postular a trabajos donde te van a
filtrar en la primera llamada, y vas a perder semanas.

Cuando termine, Claude guarda tu `profile.json`. Ese archivo es tuyo y **nunca
se sube a ningún lado**.

---

## Paso 4: Primera búsqueda

Pégale esto:

> Busca vacantes de [el puesto que buscas] en Israel publicadas en los últimos
> 3 días. Usa el procedimiento de SKILL.md. Muéstrame las que pasan el filtro
> antes de postular a ninguna.

Claude va a:
1. Barrer LinkedIn y Secret Tel Aviv
2. Filtrar lo que pide hebreo, lo que pide demasiados años y lo que es pura comisión
3. Mostrarte lo que sobrevive, con el motivo de cada descarte

La primera vez **revisa los descartes**. Si ves que tiró algo que sí te servía,
díselo: "esa no la descartes, el hebreo que piden es básico y eso sí lo tengo".
Así ajustas el filtro.

---

## Paso 5: Postular

Cuando una vacante te convenza:

> Postula a la de [empresa]. Ármame un CV específico para ese aviso.

Claude escribe un CV adaptado a esa vacante, verifica que un sistema automático
pueda leerlo, llena el formulario y **se detiene antes de enviar si hay captcha**.
Ahí entras tú: marcas el captcha, le das a enviar, y le avisas.

---

## Lo que esta herramienta NO hace

Vale la pena saberlo antes de empezar:

- **No te consigue trabajo.** Te quita el trabajo mecánico de buscar y postular.
  Las entrevistas las haces tú.
- **No miente por ti.** Si no tienes los años que piden, el CV no se los va a
  inventar. Esa es la idea.
- **No resuelve el hebreo.** Si el mercado te pide hebreo y no lo tienes, esta
  herramienta te lo va a mostrar con datos — pero no lo arregla.
- **No se queda sola.** Captchas, decisiones de salario y entrevistas son tuyos.

---

## Si algo falla

Pégale el error a Claude y di "esto falló, arréglalo". En serio: es la forma más
rápida. Los problemas típicos:

| Qué ves | Qué pasa |
|---|---|
| "Falta profile.json" | El paso 3 no se completó. Repítelo. |
| Claude no ve la carpeta | Se desconectó. Vuelve a añadirla con el botón +. |
| LinkedIn pide iniciar sesión | Entra tú en el navegador y vuelve a pedírselo. |
| Dice que no puede marcar el captcha | Correcto, es a propósito. Márcalo tú. |

---

## Una recomendación honesta

Después de 20 o 30 postulaciones, pídele esto:

> Mírame los descartes acumulados y dime qué patrón ves. ¿Qué me está cerrando
> más puertas?

Esa respuesta vale más que otras 50 postulaciones. En el caso que originó esta
herramienta, el patrón era el hebreo, y verlo con números cambió la estrategia
completa.
