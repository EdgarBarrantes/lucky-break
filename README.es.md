# lucky-break

[English](README.md) | Español | [Français](README.fr.md) | [Deutsch](README.de.md)

Un ayudante de búsqueda de empleo que Claude gestiona por ti. Está pensado para personas que no son programadoras: cualquier trabajo, cualquier sector.

Lo creé durante una búsqueda y me ayudó a conseguir ofertas con el mercado como está. Ojalá te traiga suerte a ti también. :)

Sitio web: [edgarbarrantes.github.io/lucky-break](https://edgarbarrantes.github.io/lucky-break/)

## Empieza

Necesitas Claude y unos 30 minutos. Funciona de dos maneras.

**Con una carpeta** (requiere un plan de pago de Claude; nada que gestionar):

1. **Añade el plugin.** En la aplicación de Claude: **Customize**, **Plugins**, **Add**, **Add marketplace**, escribe `EdgarBarrantes/lucky-break` y pulsa **Install** junto a lucky-break. En Claude Code, escribe esto (versión 2.1.275 o posterior):

   ```
   /plugin install lucky-break --marketplace EdgarBarrantes/lucky-break
   ```
2. **Abre una carpeta.** Lo mejor es una carpeta vacía, por ejemplo una nueva llamada `job-search` en el Escritorio. En la aplicación de Claude, haz clic en la pestaña **Code** y elígela.
3. **Escribe "ayúdame a buscar trabajo"**, en tu idioma.

**En el chat normal de Claude** (novedad): según la documentación de Anthropic, el chat gratuito admite plugins. Sube [lucky-break-plugin.zip](https://github.com/EdgarBarrantes/lucky-break/releases/latest/download/lucky-break-plugin.zip) en **Customize**, **Plugins** (o añade el plugin como arriba). Nunca probado en una cuenta gratuita real (solo simulación). Luego escribe "ayúdame a buscar trabajo". Guardas un solo archivo, `my-job-search.txt`: Claude te lo da al final y lo adjuntas la próxima vez. Para el CV como archivo, activa "Code execution and file creation" en Settings, Capabilities.

O una carpeta ya preparada: [job-search.zip](https://github.com/EdgarBarrantes/lucky-break/releases/latest/download/job-search.zip).

## Conviene saber

- No se instala nada en tu ordenador. Tu CV es un archivo que se abre en el navegador: lo guardas como PDF desde ahí (Ctrl+P, o Cmd+P en Mac, y "Guardar como PDF").
- Claude nunca pulsa Enviar ni manda nada por ti, y tiene la instrucción de no inventar nada en tu CV. Aun así, lee lo que escribe.
- Tus datos se quedan en tu carpeta, o en el archivo que guardas y en tu historial de chats de Claude (términos de Anthropic). Más en [PRIVACY.md](PRIVACY.md).
- Es gratis y de código abierto ([MIT](LICENSE)).

## Ayuda

Preguntas o problemas: la [página de issues](https://github.com/EdgarBarrantes/lucky-break/issues). Es pública, así que no pegues datos personales.

Cómo está hecho, colaborar: [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md)
