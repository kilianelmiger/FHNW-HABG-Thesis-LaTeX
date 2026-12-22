# LaTeX-Vorlage für Bachelor- und Masterarbeiten

Diese Vorlage ist inoffiziell und stammt von Studierenden. Sie ist kein Angebot der FHNW und weder von der FHNW noch vom MSE geprüft. Entstanden ist sie im Studiengang MSE Geomatik. Ob sie den Vorgaben deines Studiengangs entspricht, klärst du mit deiner Betreuung.

## Was du bekommst

- **Die Vorlage:** Titelseite, Impressum, Verzeichnisse, Seitenzählung, Literaturverzeichnis nach APA, Deutsch oder Englisch. Du füllst den Inhalt ein.
- **Die Beispielsammlung `beispiele.pdf`:** 83 Beispiele zu Abbildungen, Tabellen, Formeln, Diagrammen, Code, Zitaten und mehr, jedes mit Ergebnis und Quelltext zum Kopieren. Auf den ersten Seiten zeigt eine Bildübersicht alle Beispiele auf einen Blick. Die Quelltexte liegen in `beispiele/`.
- **Das Wiki:** Installation, TeXstudio, Zotero, Git, häufige Fehler und eine Abgabecheckliste.

## Getestet mit

Stand 22.12.2026: Ubuntu 26.04.1 LTS, TeX Live 2025 aus den Paketquellen, TeXstudio 4.9.1, latexmk 4.87, biber 2.21.

Windows und macOS sind nicht getestet.

## Schnellstart

1. **Installieren:** [TeX Live](https://tug.org/texlive/) mit pdfLaTeX, biber und latexmk sowie einen Editor, zum Beispiel TeXstudio. Die Schritte stehen im Wiki unter «Installation».
2. **Vorlage holen:** Das Repository verwendet das Git-Objektformat SHA-256. Zum Klonen brauchst du eine aktuelle Git-Version, laut GitHub mindestens Git 2.30. Ohne Git geht es auch: «Code», dann «Download ZIP».
3. **Erster Probelauf, bevor du etwas änderst:** im Ordner der Vorlage `latexmk` aufrufen, oder in TeXstudio `main.tex` öffnen und «Kompilieren» drücken. Danach liegt `main.pdf` neben `main.tex`. Klappt das, funktioniert deine Installation. Ein Fehler danach liegt an deiner Änderung.
4. **Eigene Angaben:** Titel, Namen und Sprache in `metadata.tex` eintragen (`\doclanguage` ist `ngerman` oder `british`). Teile in `main.tex` ein- oder ausschalten.
5. **Schreiben:** Kapitel in `chapters/`. Nach jeder kleinen Änderung kompilieren.

Das PDF liegt neben `main.tex`, alle Hilfsdateien liegen in `build/`. Mit `latexmk -C` räumst du auf.

**TeXstudio** fragt beim ersten Kompilieren, ob das Dokument den Befehl durch latexmk ersetzen darf. Antworte mit «Ja», und zwar nur für dieses Dokument, nicht für alle Dokumente.

**Beispielsammlung selbst kompilieren:** `latexmk beispiele.tex`. Der erste Lauf dauert einige Minuten.

## Mustertexte ersetzen

Die Vorlage enthält Mustertexte und Musterzitate. Ersetze sie in deiner Arbeit:

| Datei | Was ersetzt werden muss |
|---|---|
| `metadata.tex` | alle Angaben, auch der Untertitel «Forschungsplan», Personen und Mailadressen |
| `frontmatter/zusammenfassung.tex`, `abstract.tex`, `dank.tex` | Platzhaltertext |
| `frontmatter/abkuerzungen.tex` | Beispieleinträge |
| `frontmatter/parameterverzeichnis.tex` | Beispielparameter und das Musterzitat `Muster-2020-Lehrbuch` |
| `chapters/01_einleitung.tex` bis `06_fazit.tex` | Platzhaltertext, in `02_grundlagen.tex` auch die Musterzitate `Muster-2020-Lehrbuch` und `Beispiel-2022-Artikel` |
| `figures/`, `tables/`, `code/` | Beispielabbildung, Beispieltabelle, Beispielcode |
| `bib/beispiel.bib` | durch deine eigene Literaturdatei ersetzen und in `metadata.tex` eintragen |
| `backmatter/anhang.tex`, `hilfsmittel.tex` | Platzhalter |
| `backmatter/redlichkeitserklaerung.tex` | Wortlaut mit den Vorgaben deines Studiengangs vergleichen |

## Arbeiten mit KI

Gib einem KI-Werkzeug `preamble/packages.tex` und das passende Beispiel aus `beispiele/` mit. Dann sieht es, welche Pakete geladen sind. Deklariere den Einsatz im Anhang «Verwendete Hilfsmittel»: Schalter `showaids` in `main.tex` einschalten und `backmatter/hilfsmittel.tex` ausfüllen.

## Aufbau

| Ort | Inhalt |
|---|---|
| `main.tex` | Schalter und Reihenfolge der Teile |
| `metadata.tex` | Titel, Personen, Rollen, Institution, Sprache, Literaturdatei |
| `preamble/` | Entwurfsmodus, Pakete, Layout, feste Texte, Literatur, eigene Befehle, Kommentare |
| `frontmatter/` | Titelseite, Impressum, Zusammenfassung, Abstract, Dank, Parameter, Abkürzungen |
| `chapters/` | Kapitel. `02_grundlagen.tex` zeigt alle Elemente je einmal |
| `backmatter/` | Verzeichnisse, Anhang, Hilfsmittel, Redlichkeitserklärung |
| `figures/`, `tables/`, `code/`, `bib/` | Abbildungen, Tabellen, Code, Literatur |
| `beispiele.tex`, `beispiele/` | Beispielsammlung |

## Schalter in `main.tex`

| Schalter | Wirkung | Standard |
|---|---|---|
| `showsubtitle` | Untertitel, zum Beispiel für einen Forschungsplan | ein |
| `showmselogo` | MSE-Logo auf der Titelseite | ein |
| `showabstract` | zweite Zusammenfassung in der anderen Sprache | ein |
| `showthanks` | Dank | ein |
| `showabbreviations` | Abkürzungsverzeichnis | ein |
| `showaids` | Anhang «Verwendete Hilfsmittel» | aus |
| `showcomments` | Kommentarbefehle sichtbar | ein |
| `draftmode` | Entwurfsmodus, Einstellungen in `preamble/draft.tex` | aus |

### Entwurfsmodus

Mit `draftmode` auf `true` gelten die Unterschalter in `preamble/draft.tex`. Steht `draftmode` auf `false`, haben sie keine Wirkung.

| Unterschalter | Wirkung | Standard |
|---|---|---|
| `draftimages` | Bilder nur als Rahmen mit Dateiname, gleich gross wie das Bild | ein |
| `draftoverfull` | schwarzer Balken am Rand bei zu langen Zeilen | aus |
| `draftmark` | Vermerk «Entwurf» mit Datum oben auf jeder Seite | aus |
| `draftcode` | Codeauszüge nur mit Beschriftung, ohne Code. Seitenumbrüche können sich verschieben | aus |
| `draftlinks` | keine anklickbaren Verweise, keine Lesezeichen, keine PDF-Angaben wie Titel und Autor | aus |
| `draftmicrotype` | kein Randausgleich. Zeilen- und Seitenumbrüche können sich verschieben | aus |

Mit `draftlinks` meldet das Log zusätzlich zweimal «Draft mode on». Das ist gewollt.

**Vor der Abgabe:** `showcomments` und `draftmode` auf `false` stellen. Die ganze Liste steht im Wiki unter «Abgabecheckliste».

## Häufige Anpassungen

- **Seitenrand und Abstand über Kapitelüberschriften:** zwei Werte zuoberst in `preamble/layout.tex`.
- **Neues Kapitel:** Datei in `chapters/` anlegen und in `main.tex` mit `\input` einbinden. `\include` funktioniert nicht, weil in `build/` die Unterordner fehlen.
- **Weitere Pakete:** in `preamble/packages.tex`. Häufig gebrauchte stehen dort auskommentiert bereit.
- **Abkürzungen:** Einträge in `frontmatter/abkuerzungen.tex`, im Text `\gls{...}`.
- **Code:** direkt mit `lstlisting` oder aus einer Datei mit `\codefile[Optionen]{Pfad}`. Umlaute funktionieren in beiden Fällen.
- **Kommentare:** `\ToDo{...}`, `\Fixme{...}`, `\Question{...}`, `\Note{...}`, `\Idea{...}`, `\CheckNote{...}`, `\Done{...}`, `\BibNote{...}`.

## Bekannte Meldungen

Das Kommentarpaket `pdfcomment` meldet zwei harmlose Warnungen (`hyperref`: Option `pdftex`, `soulutf8`: veraltet). Die Vorlage lädt es immer, damit das Umschalten von `showcomments` keinen Fehler auslöst. Die Warnungen erscheinen deshalb auch mit `showcomments` auf `false`.

Bei langen Tabellen (`longtable`) über mehrere Seiten steht im Log «ignored error: Infinite glue shrinkage». LaTeX selbst übergeht diese Meldung, die Tabelle ist richtig gesetzt.

## Lizenz

Der LaTeX-Code steht unter der MIT-Lizenz, siehe `LICENSE`. **Die Logos in `figures/logos/` sind davon ausgenommen.** Die Rechte daran liegen bei der FHNW bzw. beim MSE. Kläre selbst ab, ob du sie verwenden darfst.
