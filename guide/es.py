# -*- coding: utf-8 -*-
import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_guide import *

b = []
b += [P('Para quién es esta guía','h1'), RULEF(),
P('Eres olé hadash. Trabajas en inglés, tu hebreo todavía no es de nivel laboral, '
  'y llevas semanas postulando a avisos que encajan perfecto contigo sin recibir '
  'respuesta. Esta guía es para ti.','lead'),
P('No es una lista de consejos genéricos de búsqueda de empleo. Es el método que quedó '
  'después de buscar trabajo en serio en el mercado israelí, medir qué funcionaba y qué no, '
  'y corregir sobre la marcha. Está escrita al revés: parte de los resultados y explica qué '
  'los produjo.'),
P('Todo lo que viene de datos sale de una muestra concreta: unas 45 vacantes de ventas '
  'publicadas en Israel durante una semana, abiertas y clasificadas una por una. Es la '
  'experiencia de una persona en un sector, no un estudio de mercado. Pero el patrón que '
  'apareció es tan marcado que vale la pena que lo conozcas antes de perder otro mes.'),

P('El hallazgo que lo cambia todo','h1'), RULEF(),
P('De esas 45 vacantes, <b>la gran mayoría se descartó por una sola razón: exigían hebreo '
  'fluido o nativo.</b> No por falta de experiencia. No por el CV. Por el idioma.'),
P('El desglose de los descartes fue aproximadamente así:'),
table([['Motivo del descarte','Peso'],
       ['Hebreo fluido o nativo obligatorio','La gran mayoría'],
       ['Pedían más años de los que tenía','Unas pocas'],
       ['Fuera de Israel, o ya cerradas','El resto'],
       ['Falta de experiencia relevante','Casi ninguna']],
      [110*mm, 55*mm]),
box('Lo que esto significa para ti',
    ['Si llevas meses pensando «me falta currículum», probablemente te equivocas de diagnóstico. '
     'Lo que te falta es hebreo, y eso cambia completamente qué deberías hacer con tu tiempo.',
     '',
     'Un candidato con tu mismo CV y hebreo de nivel laboral tendría varias veces más vacantes '
     'disponibles. El techo no es tu experiencia.']),

P('Los seis principios','h1'), RULEF(),

P('1. Filtra por idioma antes que por nada más','h2'),
P('Es el filtro que elimina el 80% del trabajo. Antes de leer responsabilidades, antes de '
  'pensar en el CV, antes de emocionarte: busca el requisito de idioma.'),
P('Y aprende a leerlo bien. No es lo mismo:'),
B('<b>«Fluent Hebrew», «Native Hebrew», «Hebrew – must»</b> → descarta, no pierdas el rato.'),
B('<b>«Hebrew – an advantage», «basic Hebrew»</b> → sirve, postula.'),
B('<b>El aviso escrito en hebreo</b> → el trabajo es en hebreo aunque el campo de idioma '
  'diga otra cosa. Que exista una traducción al inglés no cambia nada.'),

P('2. Un CV por aviso. Nunca uno genérico','h2'),
P('Esto es lo que más mueve la aguja, y es donde casi todos ahorran esfuerzo por la razón '
  'equivocada. Ten versiones base por tipo de puesto y adapta cada envío al aviso concreto: '
  'el titular refleja el título de ellos, el resumen responde a su primer requisito, y las '
  'viñetas usan su vocabulario para cosas que de verdad hiciste.'),
P('<b>Si el aviso pide dos cosas, el CV cubre las dos explícitamente.</b> Un puesto de '
  '«Ventas y Onboarding» necesita un CV donde una mitad sea prospección y cierre, y la otra '
  'sea capacitación, adopción y retención. Partir tu misma experiencia en las dos mitades que '
  'ellos pidieron es la edición más rentable que existe.'),
P('Y lo contrario también: <b>nunca inventes</b>. Ni empresas, ni cargos, ni fechas, ni '
  'métricas, ni idiomas. La versión honesta además es la mejor: cinco años con tu propio '
  'negocio son ventas de ciclo completo de verdad —abrir en frío, cotizar, negociar, cerrar, '
  'cobrar— y eso aguanta la entrevista. Un cargo inflado no.'),

P('3. Verifica que la vacante siga viva','h2'),
P('Los agregadores muestran copias guardadas sin fecha. Pasó varias veces en una sola semana: '
  'vacantes que se veían abiertas y no lo estaban, enlaces que devolvían error al abrirlos, '
  'avisos que ya no figuraban en el sitio de la propia empresa.'),
P('Antes de invertir una hora en un CV adaptado, abre el aviso original en el sitio de la '
  'empresa. Treinta segundos que te ahorran la hora.'),

P('4. Anota cada rechazo con la frase exacta que te descalificó','h2'),
P('No «pedían hebreo». Copia la línea: <i>«Fluency in Hebrew and English, written and spoken»</i>.'),
P('Dos razones. La primera es que no vuelves a investigar la misma vacante dentro de tres '
  'semanas. La segunda, y mucho más importante: <b>después de veinte rechazos puedes contar '
  'los motivos y ver qué te está cerrando las puertas de verdad.</b> Ese conteo es lo que te '
  'dice si tu problema es el idioma, el nivel de seniority, la ubicación, o el sector. Sin él '
  'estás adivinando.'),

P('5. La velocidad importa más de lo que crees','h2'),
P('Un puesto que encajaba perfecto —pocos años de experiencia, español nativo requerido, '
  'territorio latinoamericano— apareció y desapareció en menos de un día.'),
P('Configura alertas de empleo en LinkedIn, Secret Tel Aviv, Glassdoor e Indeed para tus '
  'títulos objetivo. Llegan al correo, las revisas en dos minutos cada mañana, y conviertes '
  'un barrido semanal en postulaciones del mismo día. En un mercado chico, llegar primero es '
  'la mitad del juego.'),

P('6. Conoce tu diferenciador y búscalo explícitamente','h2'),
P('Como olé tienes algo que la mayoría de los candidatos locales no tiene: otro idioma nativo '
  'y el contexto cultural que viene con él. Español, francés, ruso, portugués, inglés nativo.'),
P('Hay vacantes donde ese idioma no es un plus en la lista: <b>es la razón por la que '
  'contratan.</b> Búscalas por nombre: «Spanish speaker», «LATAM», «Iberia», «French desk», '
  '«Russian speaking», el mercado que te corresponda. Son pocas, aparecen y se van rápido, y '
  'en esas compites contra muy poca gente.'),
box('Un matiz honesto',
    ['Este nicho es chico. En una semana de búsqueda intensiva en un sector concreto apareció '
     'casi nada. No construyas toda tu estrategia encima — pero ten una alerta puesta, porque '
     'cuando aparece una, eres de los pocos candidatos posibles.']),


PageBreak(),

P('Los prompts, listos para copiar','h1'), RULEF(),
P('Van en inglés a propósito: los avisos, los formularios y los sistemas de postulación '
  'israelíes están en inglés, y la IA trabaja con menos fricción si le hablas en el mismo '
  'idioma que el material. Tú puedes contestarle en español sin problema.'),

P('1. La primera vez, para configurarlo todo','h2'),
box('Copia esto completo',
    ['<font face="Courier">I want you to help me find a job in Israel and handle the technical '
     'side yourself. I don\'t code and this is my first time using an AI for this, so go step '
     'by step and ask me whenever you need something.</font>','',
     '<font face="Courier">Read https://github.com/noison15/israel-job-pipeline and '
     'follow the method in it, starting with START-HERE.md.</font>','',
     '<font face="Courier">Then: check what\'s missing for this to work (connectors, '
     'permissions, dependencies) and tell me in plain language what I need to turn on and '
     'where, one step at a time. Interview me to build my profile: contact details, education, '
     'work history, what languages I speak and at what real level, and what roles I\'m after. '
     'Ask me everything, invent nothing. Then create my profile and tracker, and tell me what '
     'the first step is.</font>','',
     '<font face="Courier">Answer me in Spanish. If something can\'t be done, tell me straight.</font>']),

P('2. Cada vez que quieras buscar','h2'),
box('Copia esto',
    ['<font face="Courier">Find new openings that match my profile, posted in the last 3 days. '
     'Before applying to anything, show me what passed the filter and also what you rejected, '
     'with the exact disqualifying line for each.</font>']),

P('3. Cuando una vacante te convenza','h2'),
box('Copia esto',
    ['<font face="Courier">Apply to the one at [COMPANY]. Build a CV specific to that posting, '
     'check an ATS can read it, and tell me if anything is left for me to do.</font>']),

P('4. Cada 20 o 30 postulaciones — el más importante','h2'),
box('Copia esto',
    ['<font face="Courier">Look at all my accumulated rejections and group them by reason. What '
     'pattern do you see? What is actually closing the most doors on me, and what should I '
     'change about my strategy?</font>','',
     'Esta es la pregunta que convierte un montón de rechazos en información útil. Es la que '
     'me hizo entender que mi problema era el hebreo y no el currículum.']),

P('5. Antes de una entrevista','h2'),
box('Copia esto',
    ['<font face="Courier">I have an interview at [COMPANY] for [ROLE]. Using what\'s in my '
     'tracker for that row, prepare me: the likely hard questions based on the gaps, what to '
     'ask them about compensation structure, and anything I should disclose up front.</font>']),

P('6. Si algo se rompe','h2'),
box('Copia el error y agrega',
    ['<font face="Courier">This failed. Fix it.</font>','',
     'En serio, es la vía más rápida. No necesitas entender qué pasó.']),

PageBreak(),

P('Dónde buscar','h1'), RULEF(),
table([['Fuente','Por qué','Veredicto'],
       ['jobs.secrettelaviv.com',
        'Board para angloparlantes. Publica el nivel de hebreo exigido como campo en cada aviso.',
        'La mejor, con diferencia'],
       ['LinkedIn Jobs',
        'Máximo volumen y avisos de pocas horas. Filtra por fecha y ordena por más reciente.',
        'Imprescindible'],
       ['Sitio de carreras de la empresa',
        'Único lugar donde el aviso está garantizadamente vigente. Muchas empresas publican ahí roles que no llegan a los agregadores.',
        'Siempre verifica aquí'],
       ['nbn.org.il/jobboard',
        'Nefesh B\'Nefesh. Orientado a olim, más proporción de roles sin hebreo.',
        'Vale la pena'],
       ['janglo.net',
        'Comunidad angloparlante. Poco volumen, poco ruido.',
        'Vale la pena'],
       ['Bolsa de tu universidad',
        'Si estudias o estudiaste acá: menos competencia por aviso, y roles pensados para compaginar.',
        'Infrautilizada'],
       ['AllJobs',
        'Requiere suscripción de pago para ver el aviso completo.',
        'De pago'],
       ['Drushim, Jobmaster',
        'Mayoritariamente en hebreo.',
        'Poco útil sin hebreo'],
       ['Agregadores varios',
        'Copias guardadas sin fecha.',
        'Solo para descubrir, nunca para confiar']],
      [42*mm, 86*mm, 37*mm]),

P('Los errores que cometí','h1'), RULEF(),
P('Todos reales, todos evitables:'),
NUM(1,'<b>Postular dos veces a la misma empresa.</b> Se nota desde el otro lado. Lleva un '
      'registro y consúltalo antes de cada envío. Dos postulaciones por empresa es el techo.'),
NUM(2,'<b>Filtrar por «nivel inicial».</b> Ese filtro esconde los puestos que piden dos o tres '
      'años, que son justamente los que te corresponden si llevas un par de años trabajando. '
      'Barre amplio y filtra después.'),
NUM(3,'<b>Descartar por «native English».</b> En roles comerciales es más aspiración que '
      'requisito. Anótalo y postula igual.'),
NUM(4,'<b>Descartar por jornada de lunes a viernes.</b> La semana estándar israelí es domingo '
      'a jueves, así que lunes-viernes indica una empresa orientada a mercados internacionales '
      '— o sea, exactamente donde tu inglés vale y tu hebreo no estorba. Es tema de entrevista, '
      'no motivo de descarte.'),
NUM(5,'<b>Fiarme de una traducción.</b> Di por bueno un aviso leyéndolo traducido; el original '
      'estaba íntegro en hebreo y el puesto era para el mercado local. Abre siempre el original.'),

PageBreak(),

P('El CV que funciona','h1'), RULEF(),
P('Una página, siempre. En este orden: nombre, titular que refleje el puesto al que postulas, '
  'línea de contacto, resumen de cuatro a seis líneas escrito para ese aviso, experiencia con '
  'fechas y viñetas que empiecen con verbo, experiencia adicional, educación, e idiomas con el '
  'nivel real.'),
P('<b>Que la máquina lo pueda leer.</b> Antes de que lo vea una persona lo procesa un sistema '
  'automático. Texto de verdad, nunca una imagen. Sin tablas, sin columnas, sin cuadros de '
  'texto, sin información en encabezados o pies de página. Títulos de sección estándar. Un CV '
  'precioso que el sistema no parsea no existe.'),
P('<b>El nombre del archivo es el tuyo</b>, nunca el de la empresa. Además de que delata que '
  'lo adaptaste, es así como terminas mandando el archivo equivocado a la empresa equivocada.'),
box('La línea de idiomas',
    ['Decláralos con precisión: nativo / fluido profesional / conversacional / básico.',
     '',
     'Inflar el hebreo es el error más caro que puedes cometer en todo el proceso. Te filtran '
     'en la primera llamada telefónica, no te dicen por qué, y repites el ciclo durante semanas '
     'sin entender qué pasa.'], WARNBG, WARNED),

P('Cuando te responden','h1'), RULEF(),

P('La tarea a casa','h2'),
P('Varias empresas israelíes mandan un ejercicio antes de la primera entrevista real. '
  '<b>Escríbelo tú.</b> Pide ayuda para pensarlo, para que te corrijan el inglés, para que te '
  'discutan el razonamiento — pero el trabajo es tuyo, porque te lo van a hacer defender en '
  'vivo y defender algo que no escribiste se nota en treinta segundos.'),

P('Qué significa realmente cada etapa','h2'),
P('<b>Un número por WhatsApp no es una oferta.</b> Hasta que esté por escrito con fecha de '
  'inicio, es una indicación. Y si todavía te queda una entrevista con el CEO, no te han '
  'elegido: esa reunión es parte de la selección, no de la negociación.'),
P('Gasta esa reunión en entender el puesto y en poner sobre la mesa tus restricciones. '
  'Negocia después, con la oferta formal en la mano.'),

P('Restricciones contra peticiones','h2'),
P('Si tienes un compromiso fijo —clases, preaviso, un día que no puedes trabajar— eso es una '
  '<b>declaración</b>, no una ficha de negociación. Dilo temprano y planteado como problema '
  'resuelto: «este semestre tengo clases los viernes, lo cubro así». Esconderlo hasta después '
  'de firmar convierte un no-problema en un problema.'),
P('Y no apiles un aumento de sueldo con una reducción de disponibilidad en la misma frase. '
  'Pedir más dinero y menos horas a la vez suena a que estás negociando el trabajo hacia abajo '
  'antes de empezarlo.'),

P('Preguntas que valen oro en la oferta','h2'),
B('¿Cuál es el ingreso promedio del primer año por cliente?'),
B('¿Cuántos negocios cierra al mes un vendedor ya rampeado, hoy?'),
B('¿La comisión se paga sobre lo facturado o sobre lo cobrado?'),
B('¿Hay período de rampa o garantía los primeros meses?'),
B('¿Qué porcentaje del equipo llega a la cuota?'),
P('Si te responden con potencial en vez de con números de la gente que ya trabaja ahí, eso '
  'también es una respuesta.'),

PageBreak(),

P('Cuándo cambiar de estrategia','h1'), RULEF(),
P('Esta es la parte que nadie te dice. <b>El pozo de vacantes en inglés, sin hebreo, de tu '
  'nivel, es finito, y se agota en pocas semanas de búsqueda intensa.</b>'),
P('Vas a notarlo porque los barridos empiezan a devolver lo mismo que ya revisaste. Cuando '
  'pase, generar más volumen deja de servir. Quedan dos palancas reales:'),
box('1. Remoto para empresas extranjeras',
    ['Elimina el requisito de hebreo de un plumazo y abre mercados donde tu otro idioma pasa '
     'de ser una nota al pie a ser el motivo de contratación. Es el cambio de estrategia más '
     'rápido disponible.']),
box('2. Hebreo a nivel laboral',
    ['Es, literalmente, lo que te está cerrando la mayoría de las puertas. Seis meses de '
     'estudio serio te abren el grueso del mercado israelí. No es consuelo: es el dato que '
     'salió de contar los rechazos.']),
P('Decidir entre las dos es tuyo. Pero decídelo con el conteo de rechazos delante, no con la '
  'sensación de que «está difícil». Por eso el principio número 4 importa tanto.'),

P('La herramienta','h1'), RULEF(),
P('Todo esto está implementado y es gratis. Filtra el muro del hebreo automáticamente, genera '
  'un CV adaptado a cada aviso y, en cuanto tiene un navegador que pueda manejar, completa '
  'los formularios de los sistemas de postulación más comunes en Israel. Sin navegador igual '
  'busca, filtra y te escribe los CV, y tú los mandas.'),
P('<b>github.com/noison15/israel-job-pipeline</b>'),
P('Trae una guía de instalación paso a paso en español e inglés, pensada para quien nunca ha '
  'usado una IA para esto. No hay que programar ni instalar nada: armas un proyecto en Claude, '
  'pegas una línea, y la IA te entrevista. Para la parte de postular necesitas además un '
  'navegador que pueda manejar, y la guía te explica cuál.'),
box('Lo que la herramienta no hace',
    ['No te consigue trabajo: te quita el trabajo mecánico de buscar y postular.',
     'No miente por ti: si no tienes los años que piden, el CV no se los inventa.',
     'No resuelve el hebreo: te lo muestra con datos, no lo arregla.',
     'No funciona sola: los captchas, el sueldo y las entrevistas son tuyos.'],
    WARNBG, WARNED),
Spacer(1,8), RULEF(),
P('Sobre esta guía','h1'), RULEF(),
P('Escrita por <b>Natan Israel Ratner</b>, olé hadash en Ramat Gan, a partir de su propia '
  'búsqueda de trabajo en el mercado israelí durante diciembre de 2026.'),
P('<b>Libre para compartir, copiar y adaptar</b>, incluso con fines comerciales, citando la '
  'fuente. Si le sirve a alguien más, pásala. Si la mejoras con tu propia experiencia, mejor '
  'todavía.'),
P('La herramienta que la acompaña es código abierto bajo licencia MIT: '
  '<b>github.com/noison15/israel-job-pipeline</b>'),
Spacer(1,6), RULEF(),
P('<i>Los datos salen de la experiencia de una persona buscando trabajo comercial en Israel. '
  'La muestra es pequeña y de un solo sector. El método vale en general; las proporciones '
  'exactas, compruébalas tú.</i>','foot'),
]

build('Buscar-trabajo-en-Israel-sin-hebreo.pdf',
      'Buscar trabajo en Israel<br/>sin hebreo',
      'Guía para olim hadashim<br/><font size="10">por Natan Israel Ratner</font>',
      'Lo que aprendí filtrando 45 vacantes en una semana,<br/>y por qué casi todas se cayeron por la misma razón',
      b,
      'Buscar trabajo en Israel sin hebreo — Guía para olim hadashim')
print('PDF ES listo')
