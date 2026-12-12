# lucky-break

[English](README.md) | [Español](README.es.md) | [Français](README.fr.md) | Deutsch

Ein Helfer für die Jobsuche, den Claude für dich führt. Er ist für Menschen gemacht, die keine Programmierer sind: jeder Beruf, jedes Fachgebiet.

Ich habe das während einer Suche gebaut, und es hat mir geholfen, im aktuellen Markt Angebote zu bekommen. Ich hoffe, es bringt auch dir Glück. :)

Webseite: [edgarbarrantes.github.io/lucky-break](https://edgarbarrantes.github.io/lucky-break/)

## Starten

Du brauchst Claude und etwa 30 Minuten. Es geht auf zwei Wegen.

**Mit einem Ordner** (bezahlter Claude-Tarif; nichts zu verwalten):

1. **Plugin hinzufügen.** In der Claude-App: **Customize**, **Plugins**, **Add**, **Add marketplace**, gib `EdgarBarrantes/lucky-break` ein und klicke neben lucky-break auf **Install**. In Claude Code gibst du das ein (Version 2.1.275 oder neuer):

   ```
   /plugin install lucky-break --marketplace EdgarBarrantes/lucky-break
   ```
2. **Einen Ordner öffnen.** Am besten ein leerer Ordner, zum Beispiel ein neuer namens `job-search` auf dem Desktop. Klicke in der Claude-App auf den Tab **Code** und wähle ihn.
3. **Sag "hilf mir, einen Job zu finden"**, in deiner Sprache.

**Im normalen Claude-Chat** (neu): Laut der Dokumentation von Anthropic sind Plugins im Chat auch im kostenlosen Tarif verfügbar. Lade [lucky-break-plugin.zip](https://github.com/EdgarBarrantes/lucky-break/releases/latest/download/lucky-break-plugin.zip) unter **Customize**, **Plugins** hoch (oder füge das Plugin wie oben hinzu). Mit einem echten kostenlosen Konto ist das noch nicht ausprobiert, und der Chat ist nur per Simulation getestet. Dann sag "hilf mir, einen Job zu finden". Du behältst eine Datei, `my-job-search.txt`: Claude gibt sie dir am Ende, du hängst sie beim nächsten Mal an. Für den Lebenslauf als Datei schalte "Code execution and file creation" in Settings, Capabilities ein.

Oder ein fertiger Ordner: [job-search.zip](https://github.com/EdgarBarrantes/lucky-break/releases/latest/download/job-search.zip).

## Gut zu wissen

- Auf deinem Computer wird nichts installiert. Dein Lebenslauf ist eine Datei, die sich im Browser öffnet: dort speicherst du ihn als PDF (Strg+P, auf dem Mac Cmd+P, dann "Als PDF speichern").
- Claude drückt nie auf Absenden und schickt nichts für dich ab, und es ist angewiesen, nichts in deinem Lebenslauf zu erfinden. Lies trotzdem, was es schreibt.
- Deine Daten bleiben in deinem Ordner, oder in der Datei, die du behältst, und in deinem Claude-Chatverlauf (Bedingungen von Anthropic). Mehr in [PRIVACY.md](PRIVACY.md).
- Es ist kostenlos und Open Source ([MIT](LICENSE)).

## Hilfe

Fragen oder Probleme: die [Issues-Seite](https://github.com/EdgarBarrantes/lucky-break/issues). Sie ist öffentlich, also füge keine persönlichen Daten ein.

Wie es gebaut ist, mitmachen: [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md)
