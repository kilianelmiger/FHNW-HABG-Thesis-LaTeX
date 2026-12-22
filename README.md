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

Das PDF liegt neben `main.tex`, alle Hilfsdateien liegen in `build/`. Mit `latexmk -C` räumst du auf. Die verkleinerten Bilder in `build/klein/` bleiben dabei liegen, siehe unten.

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
| `preamble/` | Entwurfsmodus, Pakete, Layout, feste Texte, Literatur, eigene Befehle, Kommentare, Einbinden der verkleinerten Bilder |
| `frontmatter/` | Titelseite, Impressum, Zusammenfassung, Abstract, Dank, Parameter, Abkürzungen |
| `chapters/` | Kapitel. `02_grundlagen.tex` zeigt alle Elemente je einmal |
| `backmatter/` | Verzeichnisse, Anhang, Hilfsmittel, Redlichkeitserklärung |
| `figures/`, `tables/`, `code/`, `bib/` | Abbildungen, Tabellen, Code, Literatur |
| `beispiele.tex`, `beispiele/` | Beispielsammlung |
| `tools/` | Skript zum Verkleinern grosser Bilder (Schalter `smallimages`) |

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
| `smallimages` | verkleinerte Kopien grosser Bilder, siehe unten | aus |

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

### Grosse Bilder verkleinern

pdfLaTeX bettet jedes Foto und jedes PNG in voller Auflösung ins PDF ein, auch wenn es klein auf der Seite steht. Das PDF wird gross, und jeder Durchgang dauert länger. Mit `smallimages` auf `true` legt das Skript `tools/bilder_verkleinern.py` verkleinerte Kopien in `build/klein/` an, passend zur Grösse, in der das Bild gesetzt ist. Beim Einbetten ins PDF nimmt LaTeX dann die Kopie. Deine Originale bleiben unverändert. An `\includegraphics` änderst du nichts.

**So bleibt alles sicher:** Grösse und Lage jedes Bildes rechnet LaTeX immer aus dem Original, Seitenumbrüche sind deshalb mit `true` und `false` gleich. Eine Kopie nimmt LaTeX nur, wenn ihr Stempel in `build/klein/stand.tex` zum Original passt (Grösse und Prüfsumme). Ist der Stempel ungültig, nimmt LaTeX das Original. Hast du ein Bild ersetzt, steht sofort das neue Original im PDF, bis die neue Kopie da ist. Das Skript schreibt und löscht nur in `build/klein/`. Ist dort ein symbolischer Link im Weg, bricht es ab, bevor es etwas schreibt.

**Was nicht abgesichert ist:** Die Vorlage schützt vor Fehlern im normalen Gebrauch. Sie schützt nicht vor einem Ordner `build/`, in dem jemand von Hand symbolische Links angelegt oder Hilfsdateien verändert hat. Lege keine symbolischen Links in `build/` an, LaTeX überschreibt deren Ziel. Das gilt auch mit `smallimages` auf `false`. Der Schalter stützt sich auf interne Befehle von LaTeX. Kompiliere deshalb nach einem Update von TeX Live einmal mit `true` und sieh dir die Bilder im PDF an.

**Voraussetzung:** Python 3 und Pillow. Unter Ubuntu installierst du Pillow mit `sudo apt install python3-pil`. Getestet mit Python 3.14.4 und Pillow 12.1.1. latexmk ruft das Skript nach jedem erfolgreichen pdfLaTeX-Durchgang selbst auf, eingestellt in `.latexmkrc`. Entstehen neue Kopien, folgt noch ein Durchgang. Fehlen Python oder Pillow, entsteht das PDF trotzdem. Es kommen dann keine neuen Kopien dazu, vorhandene gültige Kopien verwendet LaTeX weiter. Für alle anderen Bilder nimmt es das Original. Von Hand geht es auch: `python3 tools/bilder_verkleinern.py`.

**latexmk im Ordner der Vorlage aufrufen.** Nur dort liest latexmk die Datei `.latexmkrc` und damit den Aufruf des Skripts. Von ausserhalb geht es mit `latexmk -r Pfad/zur/Vorlage/.latexmkrc -cd Pfad/zur/Vorlage/main.tex`.

**Was verkleinert wird:** PNG und JPG, die mindestens 1.5-mal so viele Pixel haben, wie für die Zielauflösung von 300 dpi auf dem Papier nötig sind. Wird ein Bild mehrmals verwendet, zählt die grösste Verwendung. Die Kopie hat dasselbe Format, denselben Farbmodus, dieselbe Transparenz und dasselbe Farbprofil. EXIF-Angaben fehlen in der Kopie, also auch Kameradaten und eine GPS-Position. Am Ende meldet das Skript je Bild die alte und die neue Grösse. Vergrösserst du ein Bild nachträglich, mit `\resizebox`, `\scalebox` oder mit `scale` vor `width`, kennt das Skript die Endgrösse nicht, und die Kopie hat zu wenig Pixel. Setze die Grösse direkt mit `width` oder trage das Bild in `EXCLUDE` ein.

**Wann das Original im PDF steht.** Mit ihm können Angaben aus der Datei ins PDF gelangen, zum Beispiel Kameradaten, GPS-Position oder Name. Welche das sind, hängt vom Format ab:

- `smallimages` steht auf `false`
- das Bild steht in `EXCLUDE`, dazu gehören standardmässig die Logos in `figures/logos/`
- das Bild ist mit `trim`, `clip`, `viewport`, `bb`, `natwidth`, `decode`, `interpolate` oder `angle` gesetzt. Das gilt je Verwendung: Steht dasselbe Bild anderswo ohne diese Optionen, nimmt LaTeX dort die Kopie
- das Format wird nicht verkleinert: Vektorgrafiken (PDF, EPS), Palettenbilder, PNG mit 16 Bit je Farbe, CMYK-JPG
- das Original hat zu wenig Pixel, eine Kopie lohnt sich nicht
- es gibt keine Kopie mit gültigem Stempel, zum Beispiel nach dem Ersetzen eines Bildes, wenn Python oder Pillow fehlen oder das Skript einen Fehler hatte

Prüfe deshalb vor einer Veröffentlichung die Angaben in deinen Quellbildern und entferne, was nicht ins PDF gehört. Ein Werkzeug dafür ist zum Beispiel `exiftool`.

**Einstellungen** stehen zuoberst im Skript. Eine Änderung wirkt beim nächsten `latexmk`:

| Einstellung | Wirkung | Standard |
|---|---|---|
| `DPI` | Zielauflösung der Kopien auf dem Papier. Gerundet hat die Kopie mindestens so viele Pixel. Wird ein Bild etwas kleiner gesetzt (bis 10 %), bleibt die vorhandene Kopie | 300 |
| `WORTHWHILE` | verkleinert nur, wenn das Original mindestens so viel mal mehr Pixel hat als nötig | 1.5 |
| `JPEG_QUALITY` | Qualität der JPG-Kopien | 90 |
| `EXCLUDE` | Ausnahmen, die nie verkleinert werden, Dateien oder Muster wie `"figures/plan.png"` | `"figures/logos/*"` |
| `DPI_PER_FILE` | höhere Zielauflösung für einzelne Dateien, zum Beispiel `"figures/plan.png": 600` | leer |

**Am Bildschirm:** Im Test war bei 100 % und bei 300 % Zoom kein Unterschied zu sehen. Bei 600 % wirkte sehr feine Schrift im Bild weicher als im Original, ein Foto kaum. Zwischen 300 % und 600 % ist nicht geprüft. Wirkt ein Bild zu unscharf, trage es in `EXCLUDE` ein oder gib ihm in `DPI_PER_FILE` eine höhere Zielauflösung.

**Gemessen** in einem Testdokument mit einem PNG von 7633 × 8912 Pixeln (273 MB) und einem Foto von 8000 × 6000 Pixeln (18 MB, dreimal verwendet): PDF 19.2 MB ohne und 1.1 MB mit `smallimages`. Ein einzelner pdfLaTeX-Durchgang war mit den Kopien schneller (dreimal gemessen, 5.5 bis 5.9 s statt 8.6 bis 9.7 s). Ob ein ganzer Lauf mit latexmk schneller ist, ist nicht belegt. Die Vorlage selbst enthält nur die Logos, die als Ausnahme gelten. Ihr PDF bleibt deshalb gleich gross.

Windows und macOS sind nicht getestet, insbesondere der Aufruf `python3`. Unter Windows heisst Python oft `python` oder `py`. Findet latexmk `python3` nicht, entstehen keine neuen Kopien.

**Aufräumen:** `latexmk -C` lässt die Kopien in `build/klein/` liegen. Willst du sie entfernen, lösche den Ordner `build/klein/`. Beim nächsten `latexmk` mit `smallimages` auf `true` entstehen sie neu.

Für die Abgabe darf `smallimages` auf `true` bleiben. Willst du die Originale im PDF, stellst du den Schalter auf `false`.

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
