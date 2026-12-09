# lucky-break

[English](README.md) | [Español](README.es.md) | [Français](README.fr.md) | Deutsch

Ein Bewerbungs-Kit, mit dem Claude deine Jobsuche übernimmt. Du sprichst; Claude befragt dich zu deiner Arbeit, führt eine Faktensammlung mit allem, was du getan hast, und erstellt daraus maßgeschneiderte Lebensläufe, Antworten für Formulare und Anschreiben, verfolgt deine Bewerbungen, findet Stellen und hilft dir bei der Vorbereitung auf Vorstellungsgespräche. Claude ist angewiesen, nur zu verwenden, was du gesagt hast, also sollte sich jede Aussage in deinem Lebenslauf auf deine eigenen Worte zurückführen lassen.

Ich habe das während meiner eigenen Jobsuche 2026 gebaut. Es hat mir geholfen, in weniger als drei Wochen ein Angebot zu bekommen, und das im aktuellen Markt. Ich hoffe, es bringt auch dir Glück. (Edgar)

## Was du brauchst

- Einen bezahlten Claude-Tarif, der [Claude Code](https://claude.com/claude-code) enthält.
- Etwa 30 Minuten für das erste Gespräch. Dein aktueller Lebenslauf oder ein LinkedIn-PDF-Export hilft, aber du kannst auch ohne beides anfangen.
- Python auf deinem Computer, um das PDF deines Lebenslaufs zu erstellen. Claude installiert die zwei kleinen Pakete, die es dafür braucht, selbst. Fehlt Python selbst, erstellt Claude deinen Lebenslauf trotzdem (er öffnet sich in deinem Browser, wo du ihn als PDF speichern kannst) und kann unter Windows anbieten, Python für dich zu installieren (nicht auf jedem Computer).
- Ein kostenloses GitHub-Konto (github.com), aber nur für den zweiten Weg unten.

Du musst nicht programmieren können.

## Starten (der einfache Weg): das Plugin

1. **Füge das Plugin hinzu.**
   - In der Claude-Desktop-App oder auf claude.ai: **Customize** (anpassen), dann **Plugins**, dann **Add** (hinzufügen) und **Add marketplace** (Marketplace hinzufügen). Gib `EdgarBarrantes/lucky-break` ein und installiere **lucky-break**.
   - In Claude Code im Terminal: `/plugin marketplace add EdgarBarrantes/lucky-break`, dann `/plugin install lucky-break@lucky-break`.
   - Die Namen der Menüs können sich ändern; das Plugin findest du immer unter dem Namen dieses Repositorys, EdgarBarrantes/lucky-break.
2. **Lege einen neuen, leeren Ordner an** für deine Jobsuche (zum Beispiel "job-search" in Dokumente) und öffne ihn in Claude. Kein Ordner, der andere Projekte enthält, und nicht dein ganzer Home-Ordner (dann bittet Claude dich um einen leeren Ordner). In der Desktop-App: der Tab Code, dann den Ordner wählen. Im Terminal: mit `cd` in den Ordner wechseln und `claude` starten.
3. **Sag "Richte alles für mich ein"** (in deiner Sprache). Claude legt alles, was es braucht, in diesen Ordner und übernimmt den Rest.

Nach etwa 30 Minuten Gespräch hast du ein Profil, eine Faktensammlung und einen ersten Lebenslauf. Danach fügst du einen Link zu einer Stelle ein und sagst "Hilf mir bei der Bewerbung", oder du fragst, auf welche Stellen du dich heute bewerben solltest.

Was getestet wurde: Claude Code im Terminal unter Linux sowie automatische Tests unter Windows und Linux. Cowork und die Desktop-App nutzen dasselbe Plugin-System, wurden aber weniger getestet. Rückmeldungen sind willkommen auf der [Issues-Seite](https://github.com/EdgarBarrantes/lucky-break/issues).

## Der andere Weg: deine private Kopie auf GitHub (Vorlage)

Wähle diesen Weg, wenn du Claude Code im Web nutzen willst (dafür braucht es ein GitHub-Repository, also einen auf GitHub gespeicherten Projektordner), oder wenn deine Jobsuche in deinem eigenen privaten GitHub-Repository gesichert sein soll.

1. **Lege deine private Kopie an.** Klicke auf dieser Seite auf den grünen Button **Use this template** (diese Vorlage verwenden) und dann auf **Create a new repository** (neues Repository erstellen). Gib ihm einen beliebigen Namen, wähle **Private** (privat) und klicke auf **Create repository** (Repository erstellen). Verwende nicht **Fork**: Ein Fork eines öffentlichen Repositorys lässt sich nicht privat machen, und diese Kopie wird deine persönlichen Daten enthalten (deine Telefonnummer, deine Gehaltsvorstellungen, deine privaten Notizen).
2. **Öffne deine Kopie in Claude Code**: im Web unter claude.ai/code (du wirst gebeten, dein GitHub-Konto zu verbinden), in der Desktop-App (Tab Code) oder im Terminal (`git clone` deines Repositorys, `cd`, dann `claude`).
3. **Sag "Richte alles für mich ein"** (in deiner Sprache).

Im Web und in manchen anderen Umgebungen kann Claudes Arbeit auf einem separaten Branch (einer parallelen Version deiner Dateien) gespeichert werden. Am Ende des Gesprächs sagt Claude dir das und bittet dich, ihn zu mergen (oder einen Pull Request zu öffnen und zu mergen), damit dein nächstes Gespräch dort weitermacht.

## Sprachen

Claude spricht mit dir in der Sprache, in der du schreibst. Lebenslauf, Anschreiben und Formularantworten schreibt es in der Sprache der jeweiligen Stellenanzeige, sofern du nichts anderes sagst, und es kann pro Sprache einen eigenen Basis-Lebenslauf führen. Die Abschnittsüberschriften des Lebenslaufs gibt es fertig auf Englisch, Spanisch, Französisch, Deutsch, Italienisch, Portugiesisch und Niederländisch; für jede andere Sprache lassen sie sich von Hand festlegen. Das Kit enthält außerdem Hinweise zu den Gepflogenheiten einzelner Länder bei Lebenslauf und Bewerbung (Foto, persönliche Angaben, Länge, Anschreiben). Claude behandelt sie als Anhaltspunkte, nicht als Regeln.

## Was du fragen kannst

| Du sagst | Was passiert |
|---|---|
| "Richte alles für mich ein" / "Aktualisiere mein Profil" | Das Einrichtungsgespräch (`setup`) |
| ein Link zu einer Stelle, oder "Hilf mir bei der Bewerbung bei X" | Einschätzung der Passung, Eintrag im Tracker, maßgeschneiderter Lebenslauf, vorbereitete Antworten, Formular ausgefüllt bis kurz vor dem Absenden (`apply`) |
| "Mach mir einen Lebenslauf für diese Stelle" | Ein maßgeschneiderter Lebenslauf, gegen die Anzeige geprüft (`cv`) |
| "Such mir Stellen" | Stellen, die zu deinem Profil passen, im Tracker eingetragen (`scout`) |
| "Ich habe am Dienstag ein Vorstellungsgespräch" | Recherche, wahrscheinliche Fragen mit deinen Geschichten verknüpft, ein Probegespräch (`prep`) |
| "Ich habe auch das Projekt X geleitet..." | Wird für das nächste Mal in deiner Faktensammlung gespeichert |

## Was Claude laut Anweisung nie tun soll

Das sind die Regeln des Kits für Claude. Claude kann trotzdem Fehler machen, also lies, was es entwirft, bevor du es verwendest.

- Für dich auf Absenden klicken, für dich eine Nachricht oder E-Mail schicken oder ein Angebot annehmen. Das machst du selbst.
- Eine Fähigkeit, eine Zahl, eine Berufsbezeichnung oder ein Datum erfinden. Die Regel: Was nicht in deiner Faktensammlung steht, kommt nicht in deinen Lebenslauf.
- Dein LinkedIn-Profil oder andere öffentliche Profile ändern, ohne dass du den genauen Text freigegeben hast.
- Deine Daten in ein öffentliches Repository hochladen. Bevor Claude deine Arbeit auf GitHub speichert, soll es prüfen, ob dein Repository privat ist, und falls es das nicht bestätigen kann, nichts hochladen und dir sagen, wie du das behebst; es kann dich bitten, die Seite deines Repositorys anzusehen und ihm zu sagen, was du dort siehst. Im Web geht Arbeit, die nicht hochgeladen wurde, am Ende der Sitzung verloren, deshalb klärt Claude das gleich am Anfang, vor dem Gespräch.

## Wo deine Daten liegen

Alles liegt in `me/` und `jobs/`: in dem Ordner, den du geöffnet hast (Plugin-Weg), oder in deinem privaten Repository (Vorlagen-Weg). An den Autor dieses Kits wird nichts gesendet. Claude liest deine Dateien in deiner eigenen Claude-Sitzung, nach den Bedingungen von Anthropic für deinen Tarif, wie bei jedem anderen Gespräch mit ihm. Beim Plugin-Weg verlässt nichts deinen Computer, außer über diese Claude-Sitzung. Es gibt kein automatisches Backup: Kopiere den Ordner ab und zu an einen sicheren Ort. Mehr in [PRIVACY.md](PRIVACY.md) (auf Englisch).

## Was du bekommst

```
me/          deine Daten: Profil, Faktensammlung, Schreibstil, Basis-Lebenslauf (cv.json), Erkenntnisse, Dateien, die du geteilt hast
jobs/        STATUS.md (Notizen zwischen den Gesprächen), Tracker-CSVs, Lebenslauf-Varianten und PDFs, Anzeigen, Firmennotizen, Vorbereitung
kit/         die Skripte (cv, letter, check, Faktensuche, Tracker) und das Regelwerk, dem Claude folgt
.claude/     die Skills: setup, apply, cv, scout, prep (nur in der Kopie aus der Vorlage)
examples/    vollständige, erfundene Beispiele: Maya (Backend-Entwicklerin, Englisch), Lucía (Krankenpflegerin, Spanisch), Claire (Assistentin der Geschäftsleitung, Französisch), Jonas (Industriemechaniker, Deutsch)
```

In einem Plugin-Ordner gibt es kein `.claude/`: Die Skills kommen vom Plugin. Enthält der geöffnete Ordner schon andere Dateien, kommt alles in einen Ordner `job-search` darin, und eine kurze `CLAUDE.md`-Notiz wird in den geöffneten Ordner gelegt und verweist auf den Ordner `job-search` darin.

Die Skripte sind schlichtes Python (`pip install -r requirements.txt`; Claude erledigt das für dich): `kit/scripts/cv.py` erzeugt ein einspaltiges, ATS-taugliches PDF plus eine Textkopie; `letter.py` macht aus einem Anschreiben ein einseitiges PDF; `check.py` prüft die Stellen, an denen ATS-Parser und KI-Filter häufig scheitern; `facts.py` durchsucht deine Faktensammlung nach dem, was eine Anzeige verlangt; `tracker.py` führt die CSV-Dateien für Bewerbungen und vorgemerkte Stellen, die du auch in einer Tabellenkalkulation öffnen kannst (Kopfzeile behalten, als CSV speichern). Du möchtest Google Sheets für den Tracker? Sag es bei der Einrichtung.

## Updates

Von Zeit zu Zeit erscheinen neue Versionen des Kits (siehe `CHANGELOG.md`).

- **Plugin-Weg:** Aktualisiere das Plugin in Claude (**Customize**, dann **Plugins**, oder `/plugin update lucky-break@lucky-break` im Terminal). Wenn du das nächste Mal in deinem Ordner chattest, bringt Claude die Kit-Dateien von selbst auf den neuesten Stand. Deine Ordner `me/` und `jobs/` werden nie angefasst.
- **Vorlagen-Weg:** Bitte Claude, das Kit zu aktualisieren, oder führe selbst `sh kit/update.sh` aus. Der Befehl ersetzt die kiteigenen Dateien durch die neueste Version und behält Dateien, die du hinzugefügt hast. Deine Ordner `me/` und `jobs/` werden nie angefasst. Änderungen, die du an Kit-Dateien gemacht hast (etwa an `CLAUDE.md` oder den Skills), werden ersetzt, also schreibe eigene Regeln in `me/profile.md`. Der Befehl stoppt, wenn Kit-Dateien ungespeicherte Änderungen haben, und lässt das Ergebnis zum Prüfen und Bestätigen bereit (frag Claude oder führe `git diff --cached` aus). Stammt deine Kopie von einem anderen Ort, gib die Adresse hinter dem Befehl an: `sh kit/update.sh <Adresse>`.

## Ist das etwas für mich?

- Du brauchst einen bezahlten Claude-Tarif, der Claude Code enthält.
- Claude kann sich irren. Lies alles, was es entwirft, bevor du es abschickst.
- Es bewirbt sich nicht für dich und klickt nicht auf Absenden. Das machst du selbst.
- Die Überschriften des Lebenslaufs gibt es fertig in sieben Sprachen (Englisch, Spanisch, Französisch, Deutsch, Italienisch, Portugiesisch, Niederländisch); für andere Sprachen lassen sie sich von Hand festlegen.

## Fragen, Probleme, Ideen

Eröffne ein Issue auf der [Issues-Seite](https://github.com/EdgarBarrantes/lucky-break/issues). Issues sind öffentlich: Füge weder deinen Lebenslauf noch persönliche Daten ein. Ein Sicherheitsproblem meldest du privat, siehe [SECURITY.md](SECURITY.md).

## Mitwirken

Siehe [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md).

## Lizenz

MIT
