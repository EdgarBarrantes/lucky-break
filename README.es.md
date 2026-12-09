# lucky-break

[English](README.md) | Español | [Français](README.fr.md) | [Deutsch](README.de.md)

Un kit de búsqueda de empleo que Claude gestiona por ti. Tú conversas; Claude te entrevista sobre tu trabajo, guarda un banco de logros con todo lo que has hecho y, a partir de él, prepara CVs a medida, respuestas de formularios y cartas de presentación, lleva el seguimiento de tus candidaturas, busca ofertas y te ayuda a preparar las entrevistas. A Claude se le indica que use solo lo que tú dijiste, así que cada afirmación de tu CV debería poder rastrearse hasta tus propias palabras.

Lo creé durante mi propia búsqueda de empleo en 2026. Me ayudó a conseguir una oferta en menos de tres semanas, con el mercado como está. Ojalá te traiga suerte a ti también. (Edgar)

## Qué necesitas

- Un plan de pago de Claude que incluya [Claude Code](https://claude.com/claude-code).
- Unos 30 minutos para la primera conversación. Tu CV actual o una exportación de LinkedIn en PDF ayudan, pero puedes empezar sin ellos.
- Python en tu ordenador, para generar el PDF de tu CV. Claude instala por su cuenta los dos paquetes pequeños que necesita. Si falta Python, Claude te hace el CV igualmente (se abre en tu navegador, donde puedes guardarlo como PDF) y en Windows puede ofrecerse a instalar Python por ti (no en todos los ordenadores).
- Una cuenta gratuita de GitHub (github.com), pero solo para la segunda vía de más abajo.

No hace falta saber programar.

## Empieza (la vía fácil): el plugin

1. **Añade el plugin.**
   - En la aplicación de escritorio de Claude o en claude.ai: **Customize** (personalizar), luego **Plugins**, luego **Add** (añadir) y **Add marketplace** (añadir marketplace). Escribe `EdgarBarrantes/lucky-break` e instala **lucky-break**.
   - En Claude Code, en una terminal: `/plugin marketplace add EdgarBarrantes/lucky-break` y después `/plugin install lucky-break@lucky-break`.
   - Los nombres de los menús pueden cambiar; siempre puedes encontrar el plugin por el nombre de este repositorio, EdgarBarrantes/lucky-break.
2. **Crea una carpeta nueva y vacía** para tu búsqueda de empleo (por ejemplo "job-search" en Documentos) y ábrela en Claude. No una carpeta que contenga otros proyectos, ni toda tu carpeta personal (si es así, Claude te pedirá una carpeta vacía). En la aplicación de escritorio: la pestaña Code y elige la carpeta. En una terminal: entra en la carpeta con `cd` y ejecuta `claude`.
3. **Di "ayúdame a empezar"** (en tu idioma). Claude pone en esa carpeta todo lo que necesita y se encarga del resto.

Después de unos 30 minutos de conversación tendrás un perfil, un banco de logros y un primer CV. A partir de ahí, pega el enlace de una oferta y di "quiero presentarme a esta oferta", o pregunta a qué ofertas conviene presentarse hoy.

Lo que se ha probado: Claude Code en una terminal en Linux, y pruebas automáticas en Windows y Linux. Cowork y la aplicación de escritorio usan el mismo sistema de plugins, pero se han probado menos. Se agradecen los avisos en la [página de issues](https://github.com/EdgarBarrantes/lucky-break/issues).

## La otra vía: tu copia privada en GitHub (plantilla)

Elígela si quieres usar Claude Code en la web (necesita un repositorio de GitHub, que es una carpeta de proyecto guardada en GitHub), o si quieres tener tu búsqueda de empleo respaldada en tu propio repositorio privado de GitHub.

1. **Crea tu copia privada.** En esta página, pulsa el botón verde **Use this template** (usar esta plantilla) y luego **Create a new repository** (crear un repositorio nuevo). Ponle el nombre que quieras, elige **Private** (privado) y pulsa **Create repository** (crear repositorio). No uses **Fork**: un fork de un repositorio público no se puede hacer privado, y esta copia guardará tus datos personales (tu teléfono, tus expectativas de sueldo, tus notas privadas).
2. **Abre tu copia en Claude Code**: en la web, en claude.ai/code (te pedirá conectar tu cuenta de GitHub), en la aplicación de escritorio (pestaña Code) o en una terminal (`git clone` de tu repositorio, `cd` y `claude`).
3. **Di "ayúdame a empezar"** (en tu idioma).

En la web, y en algunos otros entornos, el trabajo de Claude puede guardarse en una rama aparte (una versión paralela de tus archivos). Al terminar la conversación, Claude te lo dirá y te pedirá que la fusiones (o que abras y fusiones una pull request), para que tu próxima conversación parta de ahí.

## Idiomas

Claude te habla en el idioma en el que le escribes. Redacta tu CV, tus cartas y las respuestas de formularios en el idioma de cada oferta, salvo que le digas otra cosa, y puede mantener un CV base por idioma. Los títulos de las secciones del CV vienen listos en inglés, español, francés, alemán, italiano, portugués y neerlandés; para cualquier otro idioma se pueden fijar a mano. El kit incluye además notas sobre las costumbres de cada país al preparar un CV (foto, datos personales, extensión, cartas), que Claude trata como orientación y no como normas.

## Qué le puedes pedir

| Di | Qué ocurre |
|---|---|
| "ayúdame a empezar" / "actualiza mi perfil" | La entrevista inicial (`setup`) |
| el enlace de una oferta, o "ayúdame a presentar mi candidatura a X" | Veredicto de encaje, entrada en el seguimiento, CV a medida, respuestas redactadas y formulario rellenado hasta el botón de enviar (`apply`) |
| "hazme un CV para esta oferta" | Un CV a medida, revisado contra la oferta (`cv`) |
| "búscame ofertas" | Ofertas que encajan con tu perfil, añadidas al seguimiento (`scout`) |
| "tengo una entrevista el martes" | Investigación, preguntas probables ligadas a tus historias y una entrevista de práctica (`prep`) |
| "también lideré el proyecto X..." | Se guarda en tu banco de logros para la próxima vez |

## Lo que a Claude se le indica que nunca haga

Son las reglas del kit para Claude. Claude aún puede equivocarse, así que lee lo que redacte antes de usarlo.

- Pulsar el botón de enviar por ti, mandar un mensaje o un correo por ti, ni aceptar una oferta. Eso lo haces tú.
- Inventar una habilidad, una cifra, un cargo o una fecha. La regla: si algo no está en tu banco de logros, no entra en tu CV.
- Cambiar tu LinkedIn u otros perfiles públicos sin que apruebes el texto exacto.
- Subir tus datos a un repositorio público. Antes de guardar tu trabajo en GitHub, se le indica a Claude que compruebe que tu repositorio es privado y, si no puede confirmarlo, que no suba nada y te explique cómo arreglarlo; puede pedirte que mires la página de tu repositorio y le cuentes lo que ves. En la web, el trabajo que no se ha subido se pierde al terminar la sesión, así que Claude lo aclara al principio, antes de la entrevista.

## Dónde viven tus datos

Todo está en `me/` y `jobs/`: en la carpeta que abriste (vía plugin) o en tu repositorio privado (vía plantilla). No se envía nada al autor de este kit. Claude lee tus archivos dentro de tu propia sesión de Claude, bajo las condiciones de Anthropic para tu plan, como en cualquier otra conversación que tengas con él. Con la vía plugin, nada sale de tu ordenador salvo a través de esa sesión de Claude. No hay copia de seguridad automática: copia la carpeta a un lugar seguro de vez en cuando. Más en [PRIVACY.md](PRIVACY.md) (en inglés).

## Qué obtienes

```
me/          tus datos: perfil, banco de logros, tu estilo de escritura, CV base (cv.json), lecciones, archivos que compartiste
jobs/        STATUS.md (notas entre conversaciones), CSV de seguimiento, variantes de CV y PDF, ofertas, notas de empresas, preparación
kit/         los scripts (cv, letter, check, búsqueda de hechos, seguimiento) y el manual que sigue Claude
.claude/     los skills: setup, apply, cv, scout, prep (solo en la copia de plantilla)
examples/    ejemplos completos y ficticios: Maya (ingeniera backend, inglés), Lucía (enfermera, español), Claire (asistente de dirección, francés), Jonas (mecánico industrial, alemán)
```

En una carpeta del plugin no hay `.claude/`: los skills vienen del plugin. Si la carpeta que abres ya tiene otros archivos, todo va a una carpeta `job-search` dentro de ella, y una nota corta `CLAUDE.md` se coloca en la carpeta que abriste y apunta a la carpeta `job-search` de dentro.

Los scripts son Python sencillo (`pip install -r requirements.txt`; Claude lo hace por ti): `kit/scripts/cv.py` genera un PDF de una sola columna, apto para sistemas ATS, y una copia en texto; `letter.py` convierte una carta de presentación en un PDF de una página; `check.py` revisa los puntos en los que suelen tropezar los sistemas ATS y los filtros con IA; `facts.py` busca en tu banco de logros lo que pide una oferta; `tracker.py` mantiene los CSV de candidaturas y de ofertas por mirar, que también puedes abrir en una hoja de cálculo (conserva la fila de encabezados y guarda como CSV). ¿Prefieres Google Sheets para el seguimiento? Dilo durante la configuración.

## Actualizaciones

De vez en cuando se publican versiones nuevas del kit (consulta `CHANGELOG.md`).

- **Vía plugin:** actualiza el plugin en Claude (**Customize**, luego **Plugins**, o `/plugin update lucky-break@lucky-break` en la terminal). La próxima vez que converses en tu carpeta, Claude pone al día los archivos del kit por su cuenta. Tus carpetas `me/` y `jobs/` nunca se tocan.
- **Vía plantilla:** pide a Claude que actualice el kit, o ejecuta tú mismo `sh kit/update.sh`. Reemplaza los archivos propios del kit por la última versión y conserva los que añadiste. Tus carpetas `me/` y `jobs/` nunca se tocan. Los cambios que hayas hecho en archivos del kit (como `CLAUDE.md` o los skills) se reemplazan, así que pon tus propias reglas en `me/profile.md`. Se detiene si hay cambios sin guardar en archivos del kit, y deja el resultado preparado para que lo revises y lo confirmes (pregunta a Claude o ejecuta `git diff --cached`). Si tu copia viene de otro sitio, indica la dirección tras el comando: `sh kit/update.sh <dirección>`.

## ¿Es para mí?

- Necesita un plan de pago de Claude que incluya Claude Code.
- Claude puede equivocarse. Lee todo lo que redacte antes de enviarlo.
- No se presenta a las ofertas por ti ni pulsa el botón de enviar. Eso lo haces tú.
- Los títulos del CV vienen listos en siete idiomas (inglés, español, francés, alemán, italiano, portugués, neerlandés); para otros idiomas se pueden fijar a mano.

## Preguntas, problemas, ideas

Abre un issue en la [página de issues](https://github.com/EdgarBarrantes/lucky-break/issues). Los issues son públicos: no pegues tu CV ni datos personales. Para avisar de un problema de seguridad en privado, consulta [SECURITY.md](SECURITY.md).

## Contribuir

Consulta [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md).

## Licencia

MIT
