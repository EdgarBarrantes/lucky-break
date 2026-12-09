# lucky-break

[English](README.md) | Español | [Français](README.fr.md) | [Deutsch](README.de.md)

Un kit de búsqueda de empleo que Claude gestiona por ti. Tú conversas; Claude te entrevista sobre tu trabajo, guarda un banco de logros con todo lo que has hecho y, a partir de él, prepara CVs a medida, respuestas de formularios y cartas de presentación, lleva el seguimiento de tus candidaturas, busca ofertas y te ayuda a preparar las entrevistas. Cada afirmación se apoya en algo que tú dijiste, así que nada de tu CV es inventado.

Lo creé durante mi propia búsqueda de empleo en 2026. Me ayudó a conseguir una oferta en menos de tres semanas, con el mercado como está. Ojalá te traiga suerte a ti también. (Edgar)

## Qué necesitas

- Un plan de pago de Claude que incluya [Claude Code](https://claude.com/claude-code).
- Una cuenta gratuita de GitHub (github.com). Ahí vive tu copia privada del kit.
- Unos 30 minutos para la primera conversación. Tu CV actual o una exportación de LinkedIn en PDF ayudan, pero puedes empezar sin ellos.

No hace falta saber programar, y para empezar en la web no tienes que instalar nada.

## Empieza en tres pasos

1. **Crea tu copia privada.** En esta página, pulsa el botón verde **Use this template** (usar esta plantilla) y luego **Create a new repository** (crear un repositorio nuevo). Ponle el nombre que quieras, elige **Private** (privado) y pulsa **Create repository** (crear repositorio). No uses **Fork**: un fork de un repositorio público no se puede hacer privado, y esta copia guardará tus datos personales (tu teléfono, tus expectativas de sueldo, tus notas privadas).
2. **Abre tu copia en Claude Code.** Sirve cualquiera de estas opciones:
   - En la web: entra en claude.ai/code y elige tu repositorio nuevo (te pedirá conectar tu cuenta de GitHub).
   - En la aplicación de escritorio de Claude: abre la pestaña Code y elige tu repositorio o su carpeta.
   - En una terminal: haz `git clone` de tu repositorio, entra con `cd` y ejecuta `claude`.
3. **Di "ayúdame a empezar"** (en tu idioma). Claude se encarga del resto.

Después de unos 30 minutos de conversación tendrás un perfil, un banco de logros y un primer CV. A partir de ahí, pega el enlace de una oferta y di "quiero presentarme a esta oferta", o pregunta a qué ofertas conviene presentarse hoy.

En la web, y en algunos otros entornos, el trabajo de Claude puede guardarse en una rama aparte (una versión paralela de tus archivos). Al terminar la conversación, Claude te lo dirá y te pedirá que la fusiones (o que abras y fusiones una pull request), para que tu próxima conversación parta de ahí.

## Idiomas

Claude te habla en el idioma en el que le escribes. Redacta tu CV, tus cartas y las respuestas de formularios en el idioma de cada oferta, salvo que le digas otra cosa, y puede mantener un CV base por idioma. Los títulos de las secciones del CV vienen listos en inglés, español, francés y alemán; para cualquier otro idioma se pueden fijar a mano. El kit incluye además notas sobre las costumbres de cada país al preparar un CV (foto, datos personales, extensión, cartas), que Claude trata como orientación y no como normas.

## Qué le puedes pedir

| Di | Qué ocurre |
|---|---|
| "ayúdame a empezar" / "actualiza mi perfil" | La entrevista inicial (`setup`) |
| el enlace de una oferta, o "ayúdame a presentar mi candidatura a X" | Veredicto de encaje, entrada en el seguimiento, CV a medida, respuestas redactadas y formulario rellenado hasta el botón de enviar (`apply`) |
| "hazme un CV para esta oferta" | Un CV a medida, revisado contra la oferta (`cv`) |
| "búscame ofertas" | Ofertas que encajan con tu perfil, añadidas al seguimiento (`scout`) |
| "tengo una entrevista el martes" | Investigación, preguntas probables ligadas a tus historias y una entrevista de práctica (`prep`) |
| "también lideré el proyecto X..." | Se guarda en tu banco de logros para la próxima vez |

## Lo que Claude nunca hará

- Pulsar el botón de enviar por ti, mandar un mensaje o un correo por ti, ni aceptar una oferta. Eso lo haces tú.
- Inventar una habilidad, una cifra, un cargo o una fecha. Si algo no está en tu banco de logros, no entra en tu CV.
- Cambiar tu LinkedIn u otros perfiles públicos sin que apruebes el texto exacto.
- Subir tus datos a un repositorio público. Antes de guardar tu trabajo en GitHub, Claude comprueba que tu repositorio es privado. Si no puede confirmarlo, no sube nada y te explica cómo arreglarlo; puede pedirte que mires la página de tu repositorio y le cuentes lo que ves. En la web, el trabajo que no se ha subido se pierde al terminar la sesión, así que Claude lo aclara al principio, antes de la entrevista.

## Privacidad

Tus datos viven solo en tu propio repositorio privado, en las carpetas `me/` y `jobs/`. No se envía nada al autor de este kit. Claude lee tus archivos dentro de tu sesión de Claude, con tus propias cuentas de Claude y GitHub, como en cualquier otra conversación que tengas con él.

## Qué obtienes

```
me/          tus datos: perfil, banco de logros, tu estilo de escritura, CV base (cv.json), lecciones, archivos que compartiste
jobs/        STATUS.md (notas entre conversaciones), CSV de seguimiento, variantes de CV y PDF, ofertas, notas de empresas, preparación
kit/         los scripts (cv, check, búsqueda de hechos, seguimiento) y el manual que sigue Claude
.claude/     las skills: setup, apply, cv, scout, prep
examples/    ejemplos completos y ficticios: Maya (ingeniera backend, inglés), Lucía (enfermera, español), Claire (asistente de dirección, francés), Jonas (mecánico industrial, alemán)
```

Los scripts son Python sencillo (`pip install -r requirements.txt`; Claude lo hace por ti): `kit/scripts/cv.py` genera un PDF de una sola columna, apto para sistemas ATS, y una copia en texto; `check.py` revisa los puntos en los que suelen tropezar los sistemas ATS y los filtros con IA; `facts.py` busca en tu banco de logros lo que pide una oferta; `tracker.py` mantiene los CSV de candidaturas y de ofertas por mirar, que también puedes abrir en una hoja de cálculo (conserva la fila de encabezados y guarda como CSV). ¿Prefieres Google Sheets para el seguimiento? Dilo durante la configuración.

## Actualizaciones

De vez en cuando se publican versiones nuevas del kit (mira `CHANGELOG.md`). Para obtener una, pide a Claude que actualice el kit, o ejecuta tú `sh kit/update.sh`. Descarga la última versión del kit y reemplaza con ella los archivos propios del kit (instrucciones, skills, scripts, manual, ejemplos y este README), y elimina los archivos del kit que la versión nueva ya no incluye. Los archivos que añadiste tú se conservan, y tus carpetas `me/` y `jobs/` nunca se tocan. Se detiene si hay cambios sin guardar en archivos del kit. Los cambios que hayas hecho con commit en archivos del kit (como `CLAUDE.md` o las skills) se reemplazan por la versión nueva, así que escribe tus propias reglas en `me/profile.md`. El resultado queda preparado pero sin commit: pide a Claude, o ejecuta `git diff --cached`, para ver qué cambió, y luego haz commit. Si tu copia viene de otro lugar distinto de este repositorio, puedes indicar la dirección (o la ruta de una carpeta) después del comando: `sh kit/update.sh <dirección>`.

## Como plugin

También puedes añadir este repositorio como marketplace de plugins de Claude Code, lo que pone las skills (`setup`, `apply`, `cv`, `scout`, `prep`) a tu disposición en cualquier sesión de Claude Code:

```
/plugin marketplace add EdgarBarrantes/lucky-break
/plugin install lucky-break@lucky-break
```

Después, `/lucky-break:setup`, `/lucky-break:apply`, etcétera. Conviene tener claro qué hace y qué no: el plugin solo te da las skills. Tus datos siguen viviendo en tu propia copia de la plantilla, y el manual y los scripts están en esa copia. Dentro de tu copia no necesitas el plugin para nada, porque las skills ya están ahí. Cada skill lleva consigo las reglas básicas (nada inventado, nada subido a un repositorio público, el botón de enviar lo pulsas tú), pero las reglas completas están en `CLAUDE.md` de tu copia, así que haz tu búsqueda de empleo dentro de tu copia.

## Licencia

MIT
