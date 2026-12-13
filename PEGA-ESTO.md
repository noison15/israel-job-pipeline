# Pega esto y listo

🇪🇸 **Español** (esta página) · 🇬🇧 [Read in English](PASTE-THIS.md)

No tienes que configurar nada tú. Copias el texto de abajo, lo pegas en Claude,
y él te va preguntando y dejando todo listo.

**Antes de pegar**, solo dos cosas:

1. Ten la **app de escritorio de Claude** abierta (claude.ai → Download).
2. Descomprime la carpeta `israel-job-pipeline` y arrástrala a la conversación,
   o añádela con el botón **+** → *Add folder*.

Si no te resulta, pega el prompt igual: Claude te va a guiar desde ahí.

---

## El prompt

Copia **todo** lo que está en el recuadro:

```
Quiero que me ayudes a buscar trabajo en Israel y que te encargues tú de la
parte técnica. No sé programar y es la primera vez que uso una IA para esto,
así que ve paso a paso y pregúntame cuando necesites algo.

Te conecté (o voy a conectarte) una carpeta llamada israel-job-pipeline.
Haz esto en orden:

1. Lee el archivo SKILL.md de esa carpeta y sigue su procedimiento.

2. Revisa qué me falta para que esto funcione bien: conectores, permisos,
   dependencias. Dime en lenguaje simple qué tengo que activar yo y dónde,
   un paso a la vez, y espera a que te confirme antes de seguir.

3. Entrevístame para armar mi perfil: mis datos de contacto, qué estudié,
   dónde he trabajado y por cuánto tiempo, qué idiomas hablo y a qué nivel
   real, qué tipo de puesto busco y dónde. Pregúntame todo, no inventes nada.
   Si tengo un CV te lo paso, pero igual confírmame los datos.

4. Con eso, crea mi profile.json y mi seen.json, y ármame un tracker de
   postulaciones.

5. Cuando todo esté listo, dime qué quedó configurado y cuál es el primer
   paso para empezar a buscar.

Háblame en español. Si algo no se puede hacer o te falta un permiso, dímelo
derecho en vez de dar un rodeo.
```

---

## Qué va a pasar

Claude te va a hacer preguntas tipo:

- ¿Cómo te llamas, cuál es tu teléfono y tu correo?
- ¿Dónde vives y hasta dónde estás dispuesto a viajar?
- ¿Qué estudiaste y dónde?
- ¿Cuántos años llevas trabajando y en qué?
- **¿Qué nivel de hebreo tienes, de verdad?**
- ¿Qué puestos buscas?

Contesta con la verdad, sobre todo lo del hebreo. Si dices que hablas más de
lo que hablas, te va a postular a trabajos donde te van a filtrar en la
primera llamada y vas a perder semanas sin entender por qué.

Después de eso ya no configuras nada más. Cada vez que quieras buscar, abres
la conversación y le dices **"busca"**.

---

## El segundo prompt, para buscar

Cuando ya esté todo armado, este es el que vas a usar siempre:

```
Busca vacantes nuevas según mi perfil. Antes de postular a nada, muéstrame
las que pasaron el filtro y también las que descartaste con el motivo.
```

Y cuando una te guste:

```
Postula a la de [empresa]. Ármame un CV específico para ese aviso y avísame
si queda algo por hacer de mi parte.
```

---

## Lo que tienes que hacer tú sí o sí

Claude llena los formularios, pero hay cosas que no hace y no debe hacer:

- **Los captchas los marcas tú.** Te va a avisar cuando llegue a uno.
- **El botón de enviar, en algunos casos, también.** Te lo dice.
- **Las decisiones de sueldo y las entrevistas** son tuyas.
- **No va a mentir por ti.** Si no tienes los años que piden, el CV no se los
  va a inventar.

No lo dejes corriendo solo pensando que avanza: cuando llega a un captcha se
detiene y te espera.

---

## Si algo sale mal

Copia el error y pégaselo con un "esto falló, arréglalo". Es la forma más
rápida, en serio. No tienes que entender qué pasó.
