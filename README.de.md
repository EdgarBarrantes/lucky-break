# lucky-break

[English](README.md) | [Español](README.es.md) | [Français](README.fr.md) | Deutsch

Ein Helfer für die Jobsuche, den Claude für dich führt. Er ist für Menschen gemacht, die keine Programmierer sind: jeder Beruf, jedes Fachgebiet.

Ich habe das während meiner eigenen Jobsuche 2026 gebaut. Es hat mir geholfen, in weniger als drei Wochen ein Angebot zu bekommen, und das im aktuellen Markt. Ich hoffe, es bringt auch dir Glück. (Edgar)

Webseite: [edgarbarrantes.github.io/lucky-break](https://edgarbarrantes.github.io/lucky-break/)

## Starten

Du brauchst Claude (die Desktop-App oder Claude Code) mit einem bezahlten Claude-Tarif und etwa 30 Minuten.

1. **Plugin hinzufügen.** In der Claude-App: **Customize**, **Plugins**, **Add**, **Add marketplace**, gib `EdgarBarrantes/lucky-break` ein und klicke neben lucky-break auf **Install**. In Claude Code gibst du das ein (Version 2.1.275 oder neuer):

   ```
   /plugin install lucky-break --marketplace EdgarBarrantes/lucky-break
   ```
2. **Einen Ordner öffnen.** Am besten ein leerer Ordner, zum Beispiel ein neuer namens `job-search` auf dem Desktop. Klicke in der Claude-App auf den Tab **Code** und wähle ihn.
3. **Sag "hilf mir, einen Job zu finden"**, in deiner Sprache.

Lieber einen fertigen Ordner? [job-search.zip holen](https://github.com/EdgarBarrantes/lucky-break/releases/latest/download/job-search.zip), entpacken, den Ordner in Claude öffnen und hallo sagen. Mehr Hilfe, in vier Sprachen: [die Webseite](https://edgarbarrantes.github.io/lucky-break/).

## Was du sagen kannst

- Ein Link zu einer Stelle, oder "hilf mir bei der Bewerbung"
- "Mach mir einen Lebenslauf dafür"
- "Finde Stellen für mich"
- "Ich habe am Dienstag ein Vorstellungsgespräch"

## Gut zu wissen

- Auf deinem Computer wird nichts installiert oder ausgeführt. Claude liest und schreibt nur Dateien in deinem Ordner. Dein Lebenslauf ist eine Datei, die sich im Browser öffnet: dort speicherst du ihn als PDF (Strg+P, auf dem Mac Cmd+P, dann "Als PDF speichern").
- Claude drückt nie auf Absenden und schickt nichts für dich ab, und es ist angewiesen, nichts in deinem Lebenslauf zu erfinden. Lies trotzdem, was es schreibt.
- Deine Daten bleiben in diesem Ordner auf deinem Computer. Mehr in [PRIVACY.md](PRIVACY.md).
- Lebensläufe gibt es fertig auf Englisch, Spanisch, Französisch, Deutsch, Italienisch, Portugiesisch und Niederländisch.
- Es ist kostenlos und Open Source ([MIT](LICENSE)).

## Hilfe

Fragen oder Probleme: die [Issues-Seite](https://github.com/EdgarBarrantes/lucky-break/issues). Sie ist öffentlich, also füge keine persönlichen Daten ein.

Wie es gebaut ist, mitmachen: [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md)
