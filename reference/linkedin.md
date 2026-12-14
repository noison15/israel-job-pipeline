# Automatizar LinkedIn Jobs

Requiere el navegador con la sesión de la persona ya iniciada.

**Menús y desplegables exigen eventos de ratón reales.** Los `.click()` y
`dispatchEvent` sintéticos no los abren — comprobado intentando borrar CVs
guardados desde el menú de tres puntos. Para *navegar* (abrir una tarjeta de
vacante) el `.click()` sintético sí suele funcionar, y `tools/extract_linkedin.js`
lo usa con un `try` por si falla. Si necesitas abrir un menú, usa el `computer`
con coordenadas, no JavaScript.

## Extraer resultados

La lista está virtualizada: `a[href*="/jobs/view/"]` sólo devuelve los nodos
visibles. El selector estable es el atributo `componentkey`:

```js
document.querySelectorAll('[componentkey^="job-card-component-ref-"]')
// el id de la vacante va al final: job-card-component-ref-4500838100
```

`tools/extract_linkedin.js` hace scroll acumulando ids y devuelve JSON listo para
`tools/screen.py`.

## Leer las descripciones sin reventar el contexto

Volcar la descripción entera de 25 vacantes son ~100 KB inservibles. Extrae sólo
las frases que deciden: años, idiomas, estructura de comisión.

```js
const re = /(\d+\s*\+?\s*(?:-\s*\d+)?\s*(?:years|yrs)|hebrew|spanish|english|native|fluen|commission|base salary)/i;
```

Procesa en lotes de 6-7 vacantes por llamada: abrir cada tarjeta cuesta ~2,5 s y
las ejecuciones largas se cortan por timeout. Guarda el progreso en `window` con
un índice para poder reanudar.

## Easy Apply

El modal es el `div` cuyo `innerText` empieza por "Aplicar a " (o "Apply to") y
contiene el contador de páginas. De los varios que coinciden, el bueno es el más
corto.

Flujo: Siguiente → Siguiente → Revisar → Enviar solicitud. Los botones son
exactamente `Siguiente`, `Revisar`, `Enviar solicitud` (o sus equivalentes en
inglés según el idioma de la cuenta).

**Subir el CV correcto es el punto crítico.** LinkedIn guarda todos los CVs
anteriores y los muestra con el mismo nombre de archivo. Sube el nuevo y
**verifica que el seleccionado sea el de hoy** comprobando la fecha que aparece
junto al primero de la lista. Subir el CV de otra empresa es el error más fácil y
más caro de todo el pipeline.

Para inyectar el archivo sin diálogo del sistema, intercepta el click del input:

```js
const orig = HTMLInputElement.prototype.click;
HTMLInputElement.prototype.click = function () {
  if (this.type === 'file' && window.__pendingFile) {
    const dt = new DataTransfer();
    dt.items.add(window.__pendingFile);
    this.files = dt.files;
    this.dispatchEvent(new Event('change', { bubbles: true }));
    window.__pendingFile = null;
    return;
  }
  return orig.call(this);
};
```

## Preguntas de criba

Respóndelas con la verdad, siempre, aunque la verdad descalifique. Si no sabes el
dato (años exactos, expectativa salarial, disponibilidad), **pregunta a la
persona en vez de inventarlo**.
