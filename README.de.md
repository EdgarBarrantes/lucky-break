# lucky-break

[English](README.md) | [Español](README.es.md) | [Français](README.fr.md) | Deutsch

Ein Helfer für die Jobsuche, den Claude für dich führt, gemacht für Menschen, die keine Programmierer sind: jeder Beruf, jedes Fachgebiet. Du sprichst; Claude erledigt die Arbeit. Es fragt dich nach deiner Arbeit, führt eine private Liste von allem, was du getan hast, und erstellt daraus Lebensläufe und Anschreiben für jede Stelle, füllt Bewerbungsformulare aus (auf Absenden drückst du selbst), verfolgt deine Bewerbungen, findet Stellen und hilft dir bei der Vorbereitung auf Vorstellungsgespräche. Claude ist angewiesen, nur zu verwenden, was du gesagt hast, also sollte sich jede Aussage in deinem Lebenslauf auf deine eigenen Worte zurückführen lassen.

Ich habe das während meiner eigenen Jobsuche 2026 gebaut. Es hat mir geholfen, in weniger als drei Wochen ein Angebot zu bekommen, und das im aktuellen Markt. Ich hoffe, es bringt auch dir Glück. (Edgar)

Webseite: [edgarbarrantes.github.io/lucky-break/de/](https://edgarbarrantes.github.io/lucky-break/de/)

## Was du brauchst

- Die Claude-Desktop-App, mit einem bezahlten Claude-Tarif.
- Etwa 30 Minuten für das erste Gespräch. Dein alter Lebenslauf hilft, wenn du einen hast, aber du kannst auch ohne ihn anfangen.

Sonst nichts, und nichts Technisches zu wissen. (Claude nutzt Python auf deinem Computer für das PDF und installiert, was es braucht; ohne Python öffnet sich dein Lebenslauf im Browser und du speicherst ihn als PDF. Ein GitHub-Konto brauchst du nur für den alternativen Weg ganz unten.)

## Starten

1. **Lade den Ordner herunter.** [job-search.zip herunterladen](https://github.com/EdgarBarrantes/lucky-break/releases/latest/download/job-search.zip). Es ist eine einzige Datei: ein fertiger Ordner für deine Jobsuche, ohne etwas von dir darin.
2. **Entpacke ihn.** Windows: Klicke mit der rechten Maustaste auf die Datei und wähle **Alle extrahieren**. Mac: Doppelklick auf die Datei. Verschiebe dann den Ordner `job-search` auf den Desktop oder in Dokumente. Wenn du ihn öffnest und nur einen weiteren Ordner `job-search` siehst, nimm den inneren.
3. **Öffne ihn in Claude und sag hallo.** Klicke in der Claude-Desktop-App auf den Tab **Code**, wähle den Ordner `job-search` und schreibe Hallo oder "Hilf mir bei der Jobsuche", in deiner Sprache. Claude übernimmt den Rest.

**Lieber als Plugin hinzufügen?** Klicke in der Claude-Desktop-App auf **Customize** (anpassen), dann auf **Plugins**, dann auf **Add** (hinzufügen) und **Add marketplace** (Marketplace hinzufügen). Gib `EdgarBarrantes/lucky-break` ein und bestätige. Klicke dann neben **lucky-break** auf **Install** (installieren). Mit dem Plugin startest du in einem leeren Ordner: Lege einen neuen Ordner namens `job-search` an, wähle ihn im Tab **Code** und sag hallo.

- Wenn das Hinzufügen per Name auf deinem Computer nicht angeboten wird: Öffne auf dieser Seite **Releases** (rechts), lade die Datei `lucky-break.zip` herunter, klicke dann auf **Customize**, **Plugins**, **Add**, **Upload plugin** (Plugin hochladen) und wähle diese Datei.

Was getestet wurde: Claude Code im Terminal unter Linux sowie automatische Tests unter Windows und Linux. Die Desktop-App und Cowork nutzen dasselbe Plugin-System, wurden aber weniger getestet. Wenn du es dort ausprobierst, sind die Notizen einer ersten Testerin oder eines ersten Testers sehr willkommen auf der [Issues-Seite](https://github.com/EdgarBarrantes/lucky-break/issues).

## Wie es weitergeht

Beim ersten Mal unterhält sich Claude etwa 30 Minuten mit dir: deine Arbeit, was du suchst, worauf du stolz bist. Am Ende hast du einen ersten Lebenslauf. Danach ist ein gewöhnlicher Tag kurz: Füge den Link zu einer Stelle ein und sag "Hilf mir bei der Bewerbung", und du bekommst eine Einschätzung der Passung, einen Lebenslauf für genau diese Stelle und vorbereitete Antworten zum Durchlesen. Oder frag, auf welche Stellen du dich heute bewerben solltest. Deine fertigen Lebensläufe und Anschreiben liegen im Ordner `jobs`, dann `cv`, dann `pdf`.

## Sprachen

Claude spricht mit dir in der Sprache, in der du schreibst. Es schreibt deinen Lebenslauf, deine Anschreiben und die Antworten in Formularen in der Sprache der jeweiligen Stellenanzeige, außer du sagst etwas anderes. Die Abschnittsüberschriften im Lebenslauf gibt es fertig auf Englisch, Spanisch, Französisch, Deutsch, Italienisch, Portugiesisch und Niederländisch; für jede andere Sprache lassen sie sich von Hand festlegen. Claude hat außerdem Notizen zu Lebenslauf-Gepflogenheiten je Land (Foto, Länge, Anschreiben) und behandelt sie als Hinweise, nicht als Regeln.

## Was du fragen kannst

| Du sagst | Was passiert |
|---|---|
| "Hilf mir bei der Jobsuche" / "Aktualisiere mein Profil" | Das Gespräch, das dein Profil aufbaut |
| ein Link zu einer Stelle, oder "Hilf mir bei der Bewerbung bei X" | Einschätzung der Passung, Eintrag in deiner Liste, maßgeschneiderter Lebenslauf, vorbereitete Antworten, Formular ausgefüllt bis kurz vor Absenden |
| "Mach mir einen Lebenslauf für diese Stelle" | Ein maßgeschneiderter Lebenslauf, gegen die Anzeige geprüft |
| "Such mir Stellen" | Stellen, die zu deinem Profil passen, in deiner Liste eingetragen |
| "Such jeden Montag und Donnerstag neue Stellen für mich" | Eine regelmäßige Suche, die dir eine kurze Liste bereitlegt (braucht die geplanten Aufgaben der Claude-Desktop-App; Claude bietet sie einmal an) |
| "Ich habe am Dienstag ein Vorstellungsgespräch" | Recherche, wahrscheinliche Fragen mit deinen Geschichten verknüpft, ein Probegespräch |
| "Ich habe auch das Projekt X geleitet..." | Wird für das nächste Mal gespeichert |

## Was Claude laut Anweisung nie tun soll

Das sind die Regeln des Kits für Claude. Es kann trotzdem Fehler machen, also lies, was es entwirft.

- Für dich auf Absenden drücken, für dich eine Nachricht oder E-Mail senden oder ein Angebot annehmen. Das machst du selbst.
- Eine Fähigkeit, eine Zahl, einen Jobtitel oder ein Datum erfinden. Die Regel: Was nicht in deiner privaten Liste von Fakten steht, kommt nicht in deinen Lebenslauf.
- Dein LinkedIn-Profil oder andere öffentliche Profile ändern, ohne dass du den genauen Text freigibst.
- Deine Daten irgendwo öffentlich ablegen. Bevor es eine Kopie online speichert (nur, falls du das je einrichtest), soll Claude prüfen, dass der Ort privat ist, und wenn es das nicht bestätigen kann, nicht speichern und dir sagen, wie du es behebst.

## Wo deine Daten liegen

In dem Ordner, den du geöffnet hast, auf deinem Computer, ob du den fertigen Ordner (`job-search.zip`), das Plugin oder die Vorlage nutzt: dein Profil und deine Fakten in `me`, deine Bewerbungen und Lebensläufe in `jobs`. Nichts wird an den Autor dieses Kits gesendet. Claude liest deine Dateien in deinem eigenen Claude-Gespräch, nach den Bedingungen von Anthropic für deinen Tarif, wie in jedem anderen Gespräch mit ihm. Es gibt keine automatische Sicherung: Kopiere den Ordner ab und zu an einen sicheren Ort. Mehr in [PRIVACY.md](PRIVACY.md).

## Updates

Von Zeit zu Zeit erscheinen neue Versionen (siehe `CHANGELOG.md`). Aktualisiere das Plugin in Claude (**Customize**, dann **Plugins**); beim nächsten Gespräch in deinem Ordner bringt Claude seine eigenen Dateien auf den neuesten Stand. Deine eigenen Dateien bleiben unberührt. In einem fertigen Ordner öffnest du ihn in Claude und sagst "update lucky-break" (Claude fragt vorher), oder du lädst `job-search.zip` noch einmal herunter, entpackst es und kopierst deine Ordner `me` und `jobs` in den neuen Ordner. Ein Update ersetzt `me` und `jobs` nie.

## Ist das etwas für mich?

Es ist etwas für dich, wenn du in fast jedem Fachgebiet Arbeit suchst (Pflege, Mechanik, Assistenz, Lehre, Design), sprechen und Claude das Schreiben und den Papierkram überlassen willst und alles gern liest, bevor es rausgeht. Du brauchst die Claude-Desktop-App und einen bezahlten Claude-Tarif.

Es ist nichts für dich, wenn du Entwicklerin oder Entwickler bist und viele Jobbörsen in großer Menge durchsuchen oder mit Dashboards und Skripten arbeiten willst: Entwickler-Werkzeuge helfen dir mehr. Es bewirbt sich auch nicht für dich: Claude entwirft, du drückst auf Absenden.

## Fragen, Probleme, Ideen

Öffne ein Issue auf der [Issues-Seite](https://github.com/EdgarBarrantes/lucky-break/issues). Issues sind öffentlich: Füge weder deinen Lebenslauf noch persönliche Daten ein. Ein Sicherheitsproblem meldest du privat, siehe [SECURITY.md](SECURITY.md).

## Für Technik-Interessierte

**Was das Plugin von selbst ausführt.** Zu Beginn jedes Chats gibt es eine feste Notiz aus (ein einfaches `echo`: kein Programm, kein Netzwerk), die Claude sagt, was ein leerer Ordner oder ein Bewerbungsordner bedeutet. In anderen Ordnern steht in der Notiz, dass sie nicht gilt.

**Im Terminal.** In Claude Code: `/plugin marketplace add EdgarBarrantes/lucky-break`, dann `/plugin install lucky-break@lucky-break`. Lege einen leeren Ordner an, wechsle mit `cd` hinein, starte `claude` und sag "Hilf mir bei der Jobsuche". Aktualisieren mit `/plugin update lucky-break@lucky-break`. Wenn der geöffnete Ordner schon andere Dateien enthält, kommt alles in einen Ordner `job-search` darin, mit einer kurzen `CLAUDE.md`-Notiz außerhalb, die darauf verweist.

**Der andere Weg: deine private Kopie auf GitHub (Vorlage).** Für Claude Code im Web (es braucht ein GitHub-Repository, einen auf GitHub gespeicherten Projektordner) oder eine Sicherung in deinem eigenen privaten Repository.

1. Klicke auf dieser Seite auf die grüne Schaltfläche **Use this template** (diese Vorlage verwenden), dann auf **Create a new repository** (neues Repository erstellen). Gib einen Namen ein, wähle **Private** (privat) und klicke auf **Create repository**. Nutze nicht **Fork**: Ein Fork eines öffentlichen Repositorys lässt sich nicht privat machen, und diese Kopie enthält deine persönlichen Daten (Telefonnummer, Gehaltsvorstellungen, private Notizen).
2. Öffne deine Kopie in Claude Code: im Web unter claude.ai/code (es bittet dich, dein GitHub-Konto zu verbinden), in der Desktop-App (Tab Code) oder im Terminal (`git clone` deines Repositorys, `cd`, dann `claude`).
3. Sag "Hilf mir bei der Jobsuche".

Im Web kann Claudes Arbeit auf einem separaten Branch gespeichert werden (einer parallelen Version deiner Dateien); am Ende des Gesprächs bittet Claude dich, ihn zusammenzuführen. Bevor es etwas hochlädt, soll Claude prüfen, dass dein Repository privat ist. Im Web geht Arbeit, die nicht hochgeladen wurde, am Ende der Sitzung verloren.

**Die Vorlagen-Variante aktualisieren.** Bitte Claude, das Kit zu aktualisieren, oder führe selbst `sh kit/update.sh` aus. Es ersetzt die eigenen Dateien des Kits und behält Dateien, die du hinzugefügt hast; `me/` und `jobs/` bleiben unberührt. Änderungen, die du an Kit-Dateien machst, werden ersetzt, also schreibe eigene Regeln in `me/profile.md`. Es bricht ab, wenn Kit-Dateien ungespeicherte Änderungen haben, und legt das Ergebnis zur Durchsicht bereit (`git diff --cached`). Stammt deine Kopie von woanders: `sh kit/update.sh <Adresse>`.

**Was der Ordner enthält.**

```
me/          deine Daten: Profil, Faktensammlung, Stimme, Basis-Lebenslauf, Lektionen, geteilte Dateien
jobs/        Statusnotizen, Tracker-CSVs, Lebenslauf-Varianten und PDFs, Anzeigen, Firmennotizen, Vorbereitung
kit/         die Skripte und das Handbuch, dem Claude folgt
.claude/     die Skills: setup, apply, cv, scout, prep (nur in der Vorlagenkopie)
examples/    erfundene Beispiele: Maya, Lucía, Claire, Jonas (nur in der Vorlagenkopie)
```

Ein Plugin-Ordner enthält nur `CLAUDE.md`, `AGENTS.md`, `requirements.txt`, `READ ME.txt`, `kit/`, `me/` und `jobs/`; die Skills und `examples/` bleiben im Plugin.

**Die Skripte** sind einfaches Python (`pip install -r requirements.txt`; Claude erledigt das für dich): `cv.py` erstellt ein einspaltiges PDF, das Bewerbermanagementsysteme (ATS, die Software, mit der Arbeitgeber Lebensläufe vorsortieren) gut lesen; `letter.py` ein einseitiges Anschreiben; `check.py` prüft, woran ATS-Parser und KI-Filter oft scheitern; `facts.py` durchsucht deine Faktensammlung anhand einer Anzeige; `tracker.py` führt die CSV-Dateien für Bewerbungen und mögliche Stellen (öffne sie in einer Tabellenkalkulation, lass die Kopfzeile stehen). Lieber Google Sheets für den Tracker? Sag es bei der Einrichtung.

**Mitwirken.** Siehe [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md).

## Lizenz

MIT
