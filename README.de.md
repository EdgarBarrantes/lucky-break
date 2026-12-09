# lucky-break

[English](README.md) | [Español](README.es.md) | [Français](README.fr.md) | Deutsch

Ein Bewerbungs-Kit, mit dem Claude deine Jobsuche übernimmt. Du sprichst; Claude befragt dich zu deiner Arbeit, führt eine Faktensammlung mit allem, was du getan hast, und erstellt daraus maßgeschneiderte Lebensläufe, Antworten für Formulare und Anschreiben, verfolgt deine Bewerbungen, findet Stellen und hilft dir bei der Vorbereitung auf Vorstellungsgespräche. Jede Aussage geht auf etwas zurück, das du gesagt hast, also ist in deinem Lebenslauf nichts erfunden.

Ich habe das während meiner eigenen Jobsuche 2026 gebaut. Es hat mir geholfen, in weniger als drei Wochen ein Angebot zu bekommen, und das im aktuellen Markt. Ich hoffe, es bringt auch dir Glück. (Edgar)

## Was du brauchst

- Einen bezahlten Claude-Tarif, der [Claude Code](https://claude.com/claude-code) enthält.
- Ein kostenloses GitHub-Konto (github.com). Dort liegt deine eigene private Kopie des Kits.
- Etwa 30 Minuten für das erste Gespräch. Dein aktueller Lebenslauf oder ein LinkedIn-PDF-Export hilft, aber du kannst auch ohne beides anfangen.

Du musst nicht programmieren können, und um im Web zu starten, musst du nichts installieren.

## In drei Schritten starten

1. **Lege deine private Kopie an.** Klicke auf dieser Seite auf den grünen Button **Use this template** (diese Vorlage verwenden) und dann auf **Create a new repository** (neues Repository erstellen). Gib ihm einen beliebigen Namen, wähle **Private** (privat) und klicke auf **Create repository** (Repository erstellen). Benutze nicht **Fork**: Ein Fork eines öffentlichen Repositorys lässt sich nicht privat machen, und diese Kopie enthält deine persönlichen Daten (deine Telefonnummer, deine Gehaltsvorstellung, deine privaten Notizen).
2. **Öffne deine Kopie in Claude Code.** Eine dieser Möglichkeiten reicht:
   - Im Web: Gehe auf claude.ai/code und wähle dein neues Repository (du wirst gebeten, dein GitHub-Konto zu verbinden).
   - In der Claude-Desktop-App: Öffne den Tab Code und wähle dein Repository oder dessen Ordner.
   - In einem Terminal: Klone dein Repository mit `git clone`, wechsle mit `cd` hinein und starte `claude`.
3. **Sag "Richte alles für mich ein"** (in deiner Sprache). Den Rest übernimmt Claude.

Nach etwa 30 Minuten Gespräch hast du ein Profil, eine Faktensammlung und einen ersten Lebenslauf. Danach fügst du einen Link zu einer Stelle ein und sagst "Hilf mir bei der Bewerbung", oder du fragst, auf welche Stellen du dich heute bewerben solltest.

Im Web und in manchen anderen Umgebungen kann Claudes Arbeit auf einem separaten Branch (einer parallelen Version deiner Dateien) gespeichert werden. Am Ende des Gesprächs sagt Claude dir das und bittet dich, ihn zu mergen (oder einen Pull Request zu öffnen und zu mergen), damit dein nächstes Gespräch dort weitermacht.

## Sprachen

Claude spricht mit dir in der Sprache, in der du schreibst. Lebenslauf, Anschreiben und Formularantworten schreibt es in der Sprache der jeweiligen Stellenanzeige, sofern du nichts anderes sagst, und es kann pro Sprache einen eigenen Basis-Lebenslauf führen. Die Abschnittsüberschriften des Lebenslaufs gibt es fertig auf Englisch, Spanisch, Französisch und Deutsch; für jede andere Sprache lassen sie sich von Hand festlegen. Das Kit enthält außerdem Hinweise zu den Gepflogenheiten einzelner Länder bei Lebenslauf und Bewerbung (Foto, persönliche Angaben, Länge, Anschreiben). Claude behandelt sie als Anhaltspunkte, nicht als Regeln.

## Was du fragen kannst

| Du sagst | Was passiert |
|---|---|
| "Richte alles für mich ein" / "Aktualisiere mein Profil" | Das Einrichtungsgespräch (`setup`) |
| ein Link zu einer Stelle, oder "Hilf mir bei der Bewerbung bei X" | Einschätzung der Passung, Eintrag im Tracker, maßgeschneiderter Lebenslauf, vorbereitete Antworten, Formular ausgefüllt bis kurz vor dem Absenden (`apply`) |
| "Mach mir einen Lebenslauf für diese Stelle" | Ein maßgeschneiderter Lebenslauf, gegen die Anzeige geprüft (`cv`) |
| "Such mir Stellen" | Stellen, die zu deinem Profil passen, im Tracker eingetragen (`scout`) |
| "Ich habe am Dienstag ein Vorstellungsgespräch" | Recherche, wahrscheinliche Fragen mit deinen Geschichten verknüpft, ein Probegespräch (`prep`) |
| "Ich habe auch das Projekt X geleitet..." | Wird für das nächste Mal in deiner Faktensammlung gespeichert |

## Was Claude nie tun wird

- Für dich auf Absenden klicken, für dich eine Nachricht oder E-Mail schicken oder ein Angebot annehmen. Das machst du selbst.
- Eine Fähigkeit, eine Zahl, eine Berufsbezeichnung oder ein Datum erfinden. Was nicht in deiner Faktensammlung steht, kommt nicht in deinen Lebenslauf.
- Dein LinkedIn-Profil oder andere öffentliche Profile ändern, ohne dass du den genauen Text freigegeben hast.
- Deine Daten in ein öffentliches Repository hochladen. Bevor Claude deine Arbeit auf GitHub speichert, prüft es, ob dein Repository privat ist. Kann es das nicht bestätigen, lädt es nichts hoch und sagt dir, wie du das behebst; es kann dich bitten, die Seite deines Repositorys anzusehen und ihm zu sagen, was du dort siehst. Im Web geht Arbeit, die nicht hochgeladen wurde, am Ende der Sitzung verloren, deshalb klärt Claude das gleich am Anfang, vor dem Gespräch.

## Datenschutz

Deine Daten liegen nur in deinem eigenen privaten Repository, in den Ordnern `me/` und `jobs/`. An den Autor dieses Kits wird nichts gesendet. Claude liest deine Dateien in deiner Claude-Sitzung, mit deinen eigenen Claude- und GitHub-Konten, wie bei jedem anderen Gespräch mit ihm.

## Was du bekommst

```
me/          deine Daten: Profil, Faktensammlung, Schreibstil, Basis-Lebenslauf (cv.json), Erkenntnisse, Dateien, die du geteilt hast
jobs/        STATUS.md (Notizen zwischen den Gesprächen), Tracker-CSVs, Lebenslauf-Varianten und PDFs, Anzeigen, Firmennotizen, Vorbereitung
kit/         die Skripte (cv, check, Faktensuche, Tracker) und das Regelwerk, dem Claude folgt
.claude/     die Skills: setup, apply, cv, scout, prep
examples/    vollständige, erfundene Beispiele: Maya (Backend-Entwicklerin, Englisch), Lucía (Krankenpflegerin, Spanisch), Claire (Assistentin der Geschäftsleitung, Französisch), Jonas (Industriemechaniker, Deutsch)
```

Die Skripte sind schlichtes Python (`pip install -r requirements.txt`; Claude erledigt das für dich): `kit/scripts/cv.py` erzeugt ein einspaltiges, ATS-taugliches PDF plus eine Textkopie; `check.py` prüft die Stellen, an denen ATS-Parser und KI-Filter häufig scheitern; `facts.py` durchsucht deine Faktensammlung nach dem, was eine Anzeige verlangt; `tracker.py` führt die CSV-Dateien für Bewerbungen und vorgemerkte Stellen, die du auch in einer Tabellenkalkulation öffnen kannst (Kopfzeile behalten, als CSV speichern). Du möchtest Google Sheets für den Tracker? Sag es bei der Einrichtung.

## Updates

Von Zeit zu Zeit erscheinen neue Versionen des Kits (siehe `CHANGELOG.md`). Um eine zu bekommen, bitte Claude, das Kit zu aktualisieren, oder führe selbst `sh kit/update.sh` aus. Der Befehl lädt die neueste Version des Kits herunter und ersetzt die kiteigenen Dateien (Anleitungen, Skills, Skripte, Regelwerk, Beispiele und diese README) durch die neue Version; Kit-Dateien, die es in der neuen Version nicht mehr gibt, entfernt er. Dateien, die du selbst hinzugefügt hast, bleiben erhalten, und deine Ordner `me/` und `jobs/` fasst er nie an. Er bricht ab, wenn Kit-Dateien ungespeicherte Änderungen haben. Änderungen, die du an Kit-Dateien (etwa `CLAUDE.md` oder den Skills) per Commit festgehalten hast, werden durch die neue Version ersetzt; schreibe eigene Regeln deshalb in `me/profile.md`. Das Ergebnis ist vorgemerkt, aber noch nicht committet: Bitte Claude oder führe `git diff --cached` aus, um zu sehen, was sich geändert hat, und committe dann. Stammt deine Kopie nicht aus diesem Repository, kannst du die Adresse (oder einen Ordnerpfad) hinter den Befehl schreiben: `sh kit/update.sh <Adresse>`.

## Als Plugin

Du kannst dieses Repository auch als Plugin-Marketplace in Claude Code hinzufügen. Dann stehen die Skills (`setup`, `apply`, `cv`, `scout`, `prep`) in jeder Claude-Code-Sitzung zur Verfügung:

```
/plugin marketplace add EdgarBarrantes/lucky-break
/plugin install lucky-break@lucky-break
```

Danach `/lucky-break:setup`, `/lucky-break:apply` und so weiter. Wichtig zu wissen, was das bewirkt und was nicht: Das Plugin liefert nur die Skills. Deine Daten bleiben in deiner eigenen Kopie der Vorlage, und das Regelwerk und die Skripte liegen in dieser Kopie. In deiner Kopie brauchst du das Plugin gar nicht, denn die Skills sind dort schon vorhanden. Jeder Skill trägt die Grundregeln selbst (nichts erfunden, nichts in ein öffentliches Repository hochgeladen, auf Absenden klickst du), die vollständigen Regeln stehen aber in der `CLAUDE.md` deiner Kopie; führe deine Jobsuche deshalb in deiner Kopie.

## Lizenz

MIT
