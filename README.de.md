# lucky-break

[English](README.md) | [Español](README.es.md) | [Français](README.fr.md) | Deutsch

Ein Bewerbungs-Kit, das Claude für dich führt. Du sprichst; Claude befragt dich zu deiner Arbeit, führt eine Faktensammlung mit allem, was du getan hast, und erstellt daraus maßgeschneiderte Lebensläufe, Antworten für Formulare und Anschreiben, verfolgt deine Bewerbungen, findet Stellen und hilft dir bei der Vorbereitung auf Vorstellungsgespräche. Jede Aussage geht auf etwas zurück, das du gesagt hast, also ist in deinem Lebenslauf nichts erfunden.

Ich habe das während meiner eigenen Jobsuche 2026 gebaut, und es hat mir geholfen, ein Angebot zu bekommen. Ich teile das Glück. (Edgar)

## Was du brauchst

- Einen bezahlten Claude-Tarif, der [Claude Code](https://claude.com/claude-code) enthält.
- Ein kostenloses GitHub-Konto (github.com). Dort liegt deine eigene private Kopie des Kits.
- Etwa 30 Minuten für das erste Gespräch. Dein aktueller Lebenslauf oder ein LinkedIn-PDF-Export hilft, aber du kannst auch ohne beides anfangen.

Du musst nicht programmieren können, und um im Web zu starten, musst du nichts installieren.

## In drei Schritten starten

1. **Lege deine private Kopie an.** Klicke auf dieser Seite auf den grünen Button **Use this template** (diese Vorlage verwenden) und dann auf **Create a new repository** (neues Repository erstellen). Gib ihm einen beliebigen Namen, wähle **Private** (privat) und klicke auf **Create repository** (Repository erstellen). Benutze nicht **Fork**: Ein Fork eines öffentlichen Repositorys lässt sich nicht privat machen, und diese Kopie enthält deine persönlichen Daten (deine Telefonnummer, deine Gehaltsvorstellung, deine privaten Notizen).
2. **Öffne deine Kopie in Claude Code.** Eine dieser Möglichkeiten reicht:
   - Im Web: Gehe auf claude.ai/code und wähle dein neues Repository (du wirst gebeten, dein GitHub-Konto zu verbinden).
   - In der Claude-Desktop-App: Starte eine Code-Sitzung und wähle dein Repository.
   - In einem Terminal: Klone dein Repository mit `git clone`, wechsle mit `cd` hinein und starte `claude`.
3. **Sage "richte mich ein"** (oder "set me up"; du kannst in deiner Sprache schreiben). Den Rest übernimmt Claude.

Nach etwa 30 Minuten Gespräch hast du ein Profil, eine Faktensammlung und einen ersten Lebenslauf. Danach fügst du einen Link zu einer Stelle ein und sagst "bewirb dich", oder du fragst, worauf du dich heute bewerben solltest.

## Sprachen

Claude spricht mit dir in der Sprache, in der du schreibst. Lebenslauf, Anschreiben und Formularantworten schreibt es in der Sprache der jeweiligen Stellenanzeige, sofern du nichts anderes sagst, und es kann pro Sprache einen eigenen Basis-Lebenslauf führen. Die Abschnittsüberschriften des Lebenslaufs gibt es fertig auf Englisch, Spanisch, Französisch und Deutsch; für jede andere Sprache lassen sie sich von Hand festlegen. Das Kit enthält außerdem Hinweise zu den Gepflogenheiten einzelner Länder bei Lebenslauf und Bewerbung (Foto, persönliche Angaben, Länge, Anschreiben). Claude behandelt sie als Anhaltspunkte, nicht als Regeln.

## Was du fragen kannst

| Du sagst | Was passiert |
|---|---|
| "richte mich ein" / "aktualisiere mein Profil" | Das Einrichtungsgespräch (`setup`) |
| ein Link zu einer Stelle, oder "hilf mir bei der Bewerbung bei X" | Einschätzung der Passung, Eintrag im Tracker, maßgeschneiderter Lebenslauf, vorbereitete Antworten, Formular ausgefüllt bis kurz vor dem Absenden (`apply`) |
| "mach mir einen Lebenslauf für diese Stelle" | Ein maßgeschneiderter Lebenslauf, gegen die Anzeige geprüft (`cv`) |
| "such mir Stellen" | Stellen, die zu deinem Profil passen, im Tracker eingetragen (`scout`) |
| "ich habe am Dienstag ein Gespräch" | Recherche, wahrscheinliche Fragen mit deinen Geschichten verknüpft, ein Probegespräch (`prep`) |
| "ich habe auch das Projekt X geleitet..." | Wird für das nächste Mal in deiner Faktensammlung gespeichert |

## Was Claude nie tun wird

- Für dich auf Absenden klicken, für dich eine Nachricht oder E-Mail schicken oder ein Angebot annehmen. Das machst du selbst.
- Eine Fähigkeit, eine Zahl, eine Berufsbezeichnung oder ein Datum erfinden. Was nicht in deiner Faktensammlung steht, kommt nicht in deinen Lebenslauf.
- Dein LinkedIn-Profil oder andere öffentliche Profile ändern, ohne dass du den genauen Text freigegeben hast.
- Deine Daten in ein öffentliches Repository hochladen. Bevor Claude deine Arbeit auf GitHub speichert, prüft es, ob dein Repository privat ist; wenn nicht, behält es die Änderungen nur auf deinem Computer und sagt dir, wie du das behebst.

## Datenschutz

Deine Daten liegen nur in deinem eigenen privaten Repository, in den Ordnern `me/` und `jobs/`. An den Autor dieses Kits wird nichts gesendet. Claude liest deine Dateien in deiner Claude-Sitzung, mit deinen eigenen Claude- und GitHub-Konten, wie bei jedem anderen Gespräch mit ihm.

## Was du bekommst

```
me/          deine Daten: Profil, Faktensammlung, Stimme, Basis-Lebenslauf (cv.json), Erkenntnisse, Dateien, die du geteilt hast
jobs/        STATUS.md (Notizen zwischen den Gesprächen), Tracker-CSVs, Lebenslauf-Varianten und PDFs, Anzeigen, Firmennotizen, Vorbereitung
kit/         die Skripte (cv, check, Faktensuche, Tracker) und das Regelwerk, dem Claude folgt
.claude/     die Skills: setup, apply, cv, scout, prep
examples/    vollständige, erfundene Beispiele: Maya (Backend-Entwicklerin, Englisch), Lucía (Krankenpflegerin, Spanisch), Claire (Assistentin der Geschäftsleitung, Französisch), Jonas (Industriemechaniker, Deutsch)
```

Die Skripte sind schlichtes Python (`pip install -r requirements.txt`; Claude erledigt das für dich): `kit/scripts/cv.py` erzeugt ein einspaltiges, ATS-taugliches PDF plus eine Textkopie; `check.py` prüft es so, wie es ein Bewerbermanagementsystem und ein KI-Filter tun würden; `facts.py` durchsucht deine Faktensammlung nach dem, was eine Anzeige verlangt; `tracker.py` führt die CSV-Dateien für Bewerbungen und vorgemerkte Stellen. Du möchtest Google Sheets für den Tracker? Sag es bei der Einrichtung.

## Updates

Von Zeit zu Zeit erscheinen neue Versionen des Kits (siehe `CHANGELOG.md`). Um eine zu bekommen, bitte Claude, das Kit zu aktualisieren, oder führe selbst `sh kit/update.sh` aus. Der Befehl lädt die neueste Version des Kits (Anleitungen, Skills, Skripte, Beispiele und diese README) und ersetzt damit deine Kit-Dateien. Deine Ordner `me/` und `jobs/` fasst er nie an. Er bricht ab, wenn du Kit-Dateien geändert und diese Änderungen noch nicht gespeichert hast, damit nichts von dir versehentlich überschrieben wird. Wenn er fertig ist, sieh dir an, was sich geändert hat, und mache einen Commit. Stammt deine Kopie nicht aus diesem Repository, kannst du die Adresse (oder einen Ordnerpfad) hinter den Befehl schreiben: `sh kit/update.sh <Adresse>`.

## Als Plugin

Du kannst dieses Repository auch als Plugin-Marketplace in Claude Code hinzufügen. Dann stehen die Skills (`setup`, `apply`, `cv`, `scout`, `prep`) in jeder Claude-Code-Sitzung zur Verfügung:

```
/plugin marketplace add EdgarBarrantes/lucky-break
/plugin install lucky-break@lucky-break
```

Danach `/lucky-break:setup`, `/lucky-break:apply` und so weiter. Wichtig, was das tut und was nicht: Das Plugin liefert nur die Skills. Deine Daten bleiben in deiner eigenen Kopie der Vorlage, und das Regelwerk und die Skripte liegen in dieser Kopie. In deiner Kopie brauchst du das Plugin gar nicht, denn die Skills sind dort schon vorhanden.

## Lizenz

MIT
