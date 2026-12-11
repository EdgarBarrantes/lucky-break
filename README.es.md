# lucky-break

[English](README.md) | Español | [Français](README.fr.md) | [Deutsch](README.de.md)

Un ayudante de búsqueda de empleo que Claude gestiona por ti. Está pensado para personas que no son programadoras: cualquier trabajo, cualquier sector.

Lo creé durante mi propia búsqueda de empleo en 2026. Me ayudó a conseguir una oferta en menos de tres semanas, con el mercado como está. Ojalá te traiga suerte a ti también. (Edgar)

Sitio web: [edgarbarrantes.github.io/lucky-break](https://edgarbarrantes.github.io/lucky-break/)

## Empieza

Necesitas Claude (la aplicación de escritorio o Claude Code) con un plan de pago de Claude, y unos 30 minutos.

1. **Añade el plugin.** En la aplicación de Claude: **Customize**, **Plugins**, **Add**, **Add marketplace**, escribe `EdgarBarrantes/lucky-break` y pulsa **Install** junto a lucky-break. En Claude Code, escribe esto (versión 2.1.275 o posterior):

   ```
   /plugin install lucky-break --marketplace EdgarBarrantes/lucky-break
   ```
2. **Abre una carpeta.** Lo mejor es una carpeta vacía, por ejemplo una nueva llamada `job-search` en el Escritorio. En la aplicación de Claude, haz clic en la pestaña **Code** y elígela.
3. **Escribe "ayúdame a buscar trabajo"**, en tu idioma.

¿Prefieres una carpeta ya preparada? [Obtén job-search.zip](https://github.com/EdgarBarrantes/lucky-break/releases/latest/download/job-search.zip), descomprímelo, abre esa carpeta en Claude y saluda. Más ayuda, en cuatro idiomas: [el sitio web](https://edgarbarrantes.github.io/lucky-break/).

## Qué puedes decir

- Un enlace a una oferta, o "ayúdame a candidatarme"
- "Hazme un CV para esto"
- "Búscame trabajo"
- "Tengo una entrevista el martes"

## Conviene saber

- No se instala ni se ejecuta nada en tu ordenador. Claude solo lee y escribe archivos en tu carpeta. Tu CV es un archivo que se abre en el navegador: lo guardas como PDF desde ahí (Ctrl+P, o Cmd+P en Mac, y "Guardar como PDF").
- Claude nunca pulsa Enviar ni manda nada por ti, y tiene la instrucción de no inventar nada en tu CV. Aun así, lee lo que escribe.
- Tus datos se quedan en esa carpeta de tu ordenador. Más en [PRIVACY.md](PRIVACY.md).
- Los CV salen listos en inglés, español, francés, alemán, italiano, portugués y neerlandés.
- Es gratis y de código abierto ([MIT](LICENSE)).

## Ayuda

Preguntas o problemas: la [página de issues](https://github.com/EdgarBarrantes/lucky-break/issues). Es pública, así que no pegues datos personales.

Cómo está hecho, colaborar: [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md)
