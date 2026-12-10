# Fuentes de vacantes en Israel, ordenadas por rendimiento real

Medido sobre barridos reales. "Rendimiento" = vacantes que sobreviven al filtro
de hebreo, no vacantes totales.

## Las que funcionan

| Fuente | Por qué | Cómo leerla |
|---|---|---|
| **jobs.secrettelaviv.com** | La mejor con diferencia: es un board para angloparlantes y **publica el nivel de hebreo requerido en cada aviso**, como campo estructurado. | Navegador o WebFetch. Postula con su propio formulario (wpjb). |
| **LinkedIn Jobs** | Volumen máximo y avisos de pocas horas. Requiere sesión iniciada. | Navegador + `tools/extract_linkedin.js`. Ver `reference/linkedin.md`. |
| **nbn.org.il/jobboard** (Nefesh B'Nefesh) | Orientado a olim, muchos roles sin hebreo. | WebFetch funciona. |
| **janglo.net** | Comunidad angloparlante. Volumen bajo pero limpio. | WebFetch funciona. |
| **builtin.com** | Agrega empresas tech; a veces muestra avisos que ya no están en el ATS de la empresa. **Verificar siempre contra el board original.** | WebFetch funciona. |

## Las que estorban

| Fuente | Problema |
|---|---|
| **AllJobs** | Requiere suscripción VIP para ver el aviso completo. |
| **Drushim, Jobmaster** | Mayoritariamente en hebreo, y bloquean el fetch automatizado. |
| **jobify360, mploy y otros agregadores** | Copias en caché sin fecha. Útiles para *descubrir* que una vacante existe, nunca para verificar que sigue abierta. |
| **fintechfans.com** | Listado israelí desactualizado (avisos de 2017-2018). No usar. |

## Advertencia sobre subagentes

Los subagentes **no pueden leer boards ATS** (Greenhouse, Lever, Comeet): el proxy
de salida devuelve 403. Comprobado. Úsalos solo para fuentes que WebFetch sí abre
(Secret TLV, NBN, Janglo, builtin). Para cualquier ATS, usa el navegador.

Los subagentes de barrido deberían correr en un modelo barato: es trabajo de
extracción, no de criterio, sobre todo si el filtrado lo hace `screen.py`.

## Verificación obligatoria

Antes de dar una vacante por viva, **abre el aviso original**. En un solo día de
trabajo aparecieron: un rol que ya no estaba en el board de la empresa, un enlace
de Lever que devolvía 404, y varias copias en caché sin fecha que parecían
abiertas. Un agregador que dice "publicado hace 2 días" puede estar mostrando una
captura de hace dos meses.
