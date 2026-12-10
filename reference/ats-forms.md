# Formularios ATS: qué esperar en cada uno

Patrones verificados sobre postulaciones reales en Israel. Comeet es el ATS más
común en startups israelíes; BambooHR en empresas medianas; Greenhouse y Lever en
las más grandes o con presencia internacional.

## Regla general para rellenar

Muchos formularios son React y **descartan los valores puestos por script** al
perder el foco. Si `input.value = x` no persiste, usa el `form_input` del
navegador (eventos reales) o escribe con clics y teclado de verdad.

Para campos combobox (país, ciudad) hay que escribir de verdad para que se abra el
desplegable, y después seleccionar la opción: asignar el valor por script deja el
campo visualmente lleno pero vacío para el formulario.

## Comeet
Campos: `firstName`, `lastName`, `email`, `phone`, `cv` (file), `websiteUrl`,
`comment` (textarea). Botón **SUBMIT APPLICATION**.
Suele ir embebido en un iframe; es más fiable navegar directo a
`https://www.comeet.co/jobs/<company-uid>/<position-uid>/apply?token=...&embedded=true`.
El UID de la posición en la URL permite detectar que dos avisos distintos son en
realidad **la misma vacante** publicada en dos sitios.

## BambooHR
Primero hay que pulsar **"Apply for This Job"**; el formulario aparece después.
Campos: `firstName`, `lastName`, `email`, `phone`, `file`, `resumeFileId`
(se rellena solo al subir, y confirma que el servidor recibió el CV),
`linkedinUrl`, y a veces `desiredPay`, `streetAddress.value`, `city.value`,
`state.value`, `zip.value`, `countryId.value`.
**Lleva reCAPTCHA visible.** Ver la sección de captchas abajo.

## Greenhouse
Campos: `first_name`, `last_name`, `email`, `phone`, `resume` (file),
`candidate-location` (combobox con autocompletado), `country` (combobox que
además fija el prefijo telefónico), y preguntas extra como `question_<id>`
(las etiquetas están en `label[for=question_<id>]`).
Tras adjuntar el CV el `input[type=file]` **desaparece del DOM**: eso confirma
que se adjuntó, no es un error.
Éxito = la URL pasa a `/confirmation`.

## Lever
URL directa `jobs.lever.co/<empresa>/<uuid>`. Si devuelve 404, la vacante se
cerró: Lever no redirige.

## Secret TLV (wpjb)
Campos: `applicant_name`, `applicant_surname`, `email`,
`telephone_number_apply_form`, `input[type=file]`.
Checkbox `similar_employers_cv[]` (términos, obligatorio) y `headhunters[]`
(opcional: déjalo sin marcar por privacidad).
El input de archivo **se lee vacío aunque el CV haya subido**: verifica con
captura de pantalla, no con `.value`.
Éxito = la URL pasa a `.../applied/<id>/`.

## Captchas

**Nunca los marques tú.** Déjalos para la persona. Rellena todo lo demás, avisa
de que solo queda el captcha y el botón de enviar, y espera. Esto no es
negociable aunque te pidan lo contrario.

## Dirección postal y código postal (Israel)

Algunos formularios piden código postal. El buscador oficial es
`https://doar.israelpost.co.il/locatezip`: campos de ciudad (יישוב) y calle (רחוב),
número de casa en `[name="addressZip.houseNum"]`, y botón `חיפוש מיקוד`.
**Nunca inventes un código postal ni ningún otro dato personal**: búscalo en la
fuente oficial o pregunta.
