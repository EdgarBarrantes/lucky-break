# lucky-break

[English](README.md) | Español | [Français](README.fr.md) | [Deutsch](README.de.md)

Un ayudante de búsqueda de empleo que Claude gestiona por ti, pensado para personas que no son programadoras: cualquier trabajo, cualquier sector. Tú hablas; Claude hace el trabajo. Te pregunta por tu trabajo, guarda una lista privada de todo lo que has hecho y, a partir de ella, prepara CVs y cartas de presentación para cada oferta, rellena formularios de candidatura (el botón de enviar lo pulsas tú), lleva el seguimiento de tus candidaturas, busca ofertas y te ayuda a preparar las entrevistas. A Claude se le indica que use solo lo que tú dijiste, así que cada afirmación de tu CV debería poder rastrearse hasta tus propias palabras.

Lo creé durante mi propia búsqueda de empleo en 2026. Me ayudó a conseguir una oferta en menos de tres semanas, con el mercado como está. Ojalá te traiga suerte a ti también. (Edgar)

Sitio web: [edgarbarrantes.github.io/lucky-break/es/](https://edgarbarrantes.github.io/lucky-break/es/)

## Qué necesitas

- La aplicación de escritorio de Claude, con un plan de pago de Claude.
- Unos 30 minutos para la primera conversación. Tu CV antiguo ayuda si lo tienes, pero puedes empezar sin él.

Nada más, y nada técnico que saber. (Claude usa Python en tu ordenador para el PDF e instala lo que necesita; sin Python tu CV se abre en el navegador y lo guardas como PDF. Una cuenta de GitHub solo hace falta para la vía alternativa del final.)

## Empieza

1. **Descarga la carpeta.** [Descargar job-search.zip](https://github.com/EdgarBarrantes/lucky-break/releases/latest/download/job-search.zip). Es un solo archivo: una carpeta ya preparada para tu búsqueda de empleo, sin nada tuyo dentro.
2. **Descomprímela.** Windows: haz clic con el botón derecho en el archivo y elige **Extraer todo**. Mac: haz doble clic en el archivo. Después mueve la carpeta `job-search` al Escritorio o a Documentos. Si al abrirla solo ves otra carpeta `job-search`, usa esa de dentro.
3. **Ábrela en Claude y saluda.** En la aplicación de escritorio de Claude, haz clic en la pestaña **Code**, elige la carpeta `job-search` y escribe hola o "ayúdame a buscar trabajo", en tu idioma. Claude se encarga del resto.

**¿Prefieres añadirlo como plugin?** En la aplicación de escritorio de Claude, haz clic en **Customize** (personalizar), luego en **Plugins**, luego en **Add** (añadir) y en **Add marketplace** (añadir marketplace). Escribe `EdgarBarrantes/lucky-break` y confirma. Después haz clic en **Install** (instalar) junto a **lucky-break**. Con el plugin empiezas en una carpeta vacía: crea una carpeta nueva llamada `job-search`, elígela en la pestaña **Code** y saluda.

- Si en tu ordenador no se puede añadir por nombre: en esta página abre **Releases** (a la derecha), descarga el archivo `lucky-break.zip`, y haz clic en **Customize**, **Plugins**, **Add** y **Upload plugin** (subir plugin) y elige ese archivo.

Lo que se ha probado: Claude Code en una terminal en Linux, y pruebas automáticas en Windows y Linux. La aplicación de escritorio y Cowork usan el mismo sistema de plugins, pero se han probado menos. Si lo pruebas ahí, las notas de un primer probador son muy bienvenidas en la [página de issues](https://github.com/EdgarBarrantes/lucky-break/issues).

## Qué pasa después

La primera vez, Claude conversa contigo unos 30 minutos: tu trabajo, lo que buscas, de qué estás orgulloso o orgullosa. Al final tienes un primer CV. Después, un día normal es corto: pega el enlace de una oferta y di "quiero presentarme a esta oferta", y recibes una valoración de encaje, un CV hecho para esa oferta y respuestas redactadas para que las leas. O pregunta a qué conviene presentarse hoy. Tus CVs y cartas terminados están en la carpeta `jobs`, luego `cv`, luego `pdf`.

## Idiomas

Claude te habla en el idioma en que le escribes. Redacta tu CV, tus cartas y las respuestas de formularios en el idioma de cada oferta, salvo que le digas otra cosa. Los títulos de las secciones del CV vienen listos en inglés, español, francés, alemán, italiano, portugués y neerlandés; para cualquier otro idioma se pueden fijar a mano. Claude también tiene notas sobre costumbres de CV por país (foto, extensión, cartas) y las trata como pistas, no como reglas.

## Qué le puedes pedir

| Di | Qué ocurre |
|---|---|
| "ayúdame a buscar trabajo" / "actualiza mi perfil" | La entrevista que construye tu perfil |
| el enlace de una oferta, o "ayúdame a presentar mi candidatura a X" | Veredicto de encaje, entrada en tu lista, CV a medida, respuestas redactadas y formulario rellenado hasta el botón de enviar |
| "hazme un CV para esta oferta" | Un CV a medida, revisado contra la oferta |
| "búscame ofertas" | Ofertas que encajan con tu perfil, añadidas a tu lista |
| "busca ofertas nuevas para mí todos los lunes y jueves" | Una búsqueda periódica que te deja una lista corta lista (requiere las tareas programadas de la aplicación de escritorio de Claude; Claude la ofrece una vez) |
| "tengo una entrevista el martes" | Investigación, preguntas probables ligadas a tus historias y una entrevista de práctica |
| "también lideré el proyecto X..." | Se guarda para la próxima vez |

## Lo que a Claude se le indica que nunca haga

Estas son las reglas del kit para Claude. Aun así puede equivocarse, así que lee lo que redacta.

- Pulsar Enviar por ti, mandar un mensaje o un correo por ti, o aceptar una oferta. Eso lo haces tú.
- Inventar una habilidad, una cifra, un cargo o una fecha. La regla: si no está en tu lista privada de datos, no va en tu CV.
- Cambiar tu LinkedIn u otros perfiles públicos sin que apruebes el texto exacto.
- Poner tus datos en un lugar público. Antes de guardar una copia en línea (solo si algún día lo configuras), a Claude se le indica comprobar que el lugar es privado y, si no puede confirmarlo, no guardarla y decirte cómo arreglarlo.

## Dónde viven tus datos

En la carpeta que abriste, en tu ordenador, uses la carpeta ya preparada (`job-search.zip`), el plugin o la plantilla: tu perfil y tus datos en `me`, tus candidaturas y CVs en `jobs`. Nada se envía al autor de este kit. Claude lee tus archivos dentro de tu propia conversación con Claude, bajo los términos de Anthropic para tu plan, como en cualquier conversación con él. No hay copia de seguridad automática: copia la carpeta a un lugar seguro de vez en cuando. Más en [PRIVACY.md](PRIVACY.md).

## Actualizaciones

Salen versiones nuevas de vez en cuando (mira `CHANGELOG.md`). Actualiza el plugin en Claude (**Customize**, luego **Plugins**); la próxima vez que converses en tu carpeta, Claude pone al día sus propios archivos. Tus archivos nunca se tocan. En una carpeta ya preparada, ábrela en Claude y escribe "update lucky-break" (Claude pregunta antes), o descarga `job-search.zip` otra vez, descomprímelo y copia tus carpetas `me` y `jobs` en la carpeta nueva. Una actualización nunca reemplaza `me` ni `jobs`.

## ¿Es para mí?

Es para ti si buscas trabajo en casi cualquier sector (enfermería, mecánica, asistencia de dirección, docencia, diseño), quieres hablar y que Claude se encargue de escribir y del papeleo, y te parece bien leerlo todo antes de que salga. Requiere la aplicación de escritorio de Claude y un plan de pago de Claude.

No es para ti si eres desarrollador o desarrolladora y quieres rastrear muchas bolsas de empleo en bloque o trabajar con paneles y scripts: las herramientas para desarrolladores te servirán mejor. Tampoco se presenta por ti: Claude redacta, tú pulsas Enviar.

## Preguntas, problemas, ideas

Abre un issue en la [página de issues](https://github.com/EdgarBarrantes/lucky-break/issues). Los issues son públicos: no pegues tu CV ni datos personales. Para informar de un problema de seguridad en privado, mira [SECURITY.md](SECURITY.md).

## Para quien quiera los detalles técnicos

**Lo que el plugin ejecuta por sí solo.** Al comienzo de cada chat imprime una nota fija (un simple `echo`: ningún programa, ninguna red) que le dice a Claude qué significa una carpeta vacía o una carpeta de búsqueda de empleo. En otras carpetas la nota dice que no se aplica.

**En una terminal.** En Claude Code: `/plugin marketplace add EdgarBarrantes/lucky-break` y después `/plugin install lucky-break@lucky-break`. Crea una carpeta vacía, entra con `cd`, ejecuta `claude` y di "ayúdame a buscar trabajo". Actualiza con `/plugin update lucky-break@lucky-break`. Si la carpeta que abres ya tiene otros archivos, todo va a una carpeta `job-search` dentro de ella, con una breve nota `CLAUDE.md` fuera que la señala.

**La otra vía: tu copia privada en GitHub (plantilla).** Para Claude Code en la web (necesita un repositorio de GitHub, una carpeta de proyecto guardada en GitHub), o una copia de seguridad en tu propio repositorio privado.

1. En esta página, haz clic en el botón verde **Use this template** (usar esta plantilla) y luego en **Create a new repository** (crear un nuevo repositorio). Ponle un nombre, elige **Private** (privado) y haz clic en **Create repository**. No uses **Fork**: un fork de un repositorio público no puede hacerse privado, y esta copia guardará tus datos personales (teléfono, expectativas salariales, notas privadas).
2. Abre tu copia en Claude Code: en la web en claude.ai/code (te pedirá conectar tu cuenta de GitHub), en la aplicación de escritorio (pestaña Code) o en una terminal (`git clone` de tu repositorio, `cd` y `claude`).
3. Di "ayúdame a buscar trabajo".

En la web, el trabajo de Claude puede guardarse en una rama aparte (una versión paralela de tus archivos); al final de la conversación Claude te pide que la fusiones. Antes de subir nada, a Claude se le indica comprobar que tu repositorio es privado. En la web, el trabajo que no se ha subido se pierde al terminar la sesión.

**Actualizar la vía de plantilla.** Pídele a Claude que actualice el kit, o ejecuta tú `sh kit/update.sh`. Reemplaza los archivos propios del kit y conserva los que añadiste; `me/` y `jobs/` nunca se tocan. Las ediciones que hagas en archivos del kit se reemplazan, así que pon tus propias reglas en `me/profile.md`. Se detiene si hay cambios sin guardar en archivos del kit y deja el resultado preparado para que lo revises (`git diff --cached`). Si tu copia vino de otro sitio: `sh kit/update.sh <dirección>`.

**Qué contiene la carpeta.**

```
me/          tus datos: perfil, banco de logros, voz, CV base, lecciones, archivos que compartiste
jobs/        notas de estado, CSV de seguimiento, variantes de CV y PDFs, ofertas, notas de empresas, preparación
kit/         los scripts y el manual que sigue Claude
.claude/     las skills: setup, apply, cv, scout, prep (solo en la copia de plantilla)
examples/    ejemplos ficticios: Maya, Lucía, Claire, Jonas (solo en la copia de plantilla)
```

Una carpeta de plugin contiene solo `CLAUDE.md`, `AGENTS.md`, `requirements.txt`, `READ ME.txt`, `kit/`, `me/` y `jobs/`; las skills y `examples/` se quedan en el plugin.

**Los scripts** son Python sencillo (`pip install -r requirements.txt`; Claude lo hace por ti): `cv.py` genera un PDF de una columna que los sistemas de seguimiento de candidatos (ATS, el software con el que las empresas filtran CVs) leen bien; `letter.py` una carta de una página; `check.py` comprueba lo que suele hacer tropezar a los analizadores ATS y a los filtros con IA; `facts.py` busca en tu banco de logros según una oferta; `tracker.py` mantiene los CSV de candidaturas y posibles ofertas (ábrelos en una hoja de cálculo, conserva la fila de encabezado). ¿Prefieres Google Sheets para el seguimiento? Dilo durante la configuración.

**Contribuir.** Mira [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md).

## Licencia

MIT
