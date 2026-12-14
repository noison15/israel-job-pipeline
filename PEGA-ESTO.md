# Pega esto. Eso es toda la instalación.

🇪🇸 **Español** (esta página) · 🇬🇧 [Read in English](PASTE-THIS.md)

Sin carpetas. Sin archivos. Sin instalar nada. Le pasas un link a Claude, él te
entrevista sobre tu experiencia, te pide permiso para recordarla, y de ahí en
adelante ya sabe quién eres cada vez que vuelves.

**Lo que necesitas:** una cuenta de Claude de pago (la gratuita no aguanta el
navegador) y tu sesión de LinkedIn iniciada.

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

5. Revisa que la **memoria** del proyecto esté activada (en la página del
   proyecto).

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
instalar el repo como skill — está explicado en el [README](README.es.md). Es
opcional.
