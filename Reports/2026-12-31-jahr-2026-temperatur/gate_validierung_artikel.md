# Gate-Prüfung Substack-Entwurf v1 – Jahrestemperatur 2026 (Stufe Evidenzcheck)

**Geprüfter Entwurf:** `Reports/2026-12-31-jahr-2026-temperatur/kanal-entwuerfe/substack.md` (Fassung v1, 31.12.2026, Commit 25f8c12)
**Grundlage:** `Analysen/2026-12-jahr-2026-temperatur/`: SAP v1.0 (b254bc2), Analysebericht, Abweichungsprotokoll (P0–P12), Validierungsbericht inkl. Nachtrag 1 (Stand b31cd74), `output/`, `rohdaten/` (DWD-PM-HTML vom 30.12.2026, CDC-Datei)
**Prüfer:** Claude (validator-Subagent), unabhängig. Den Artikel habe ich nicht geändert. Außer dieser Datei habe ich nichts angelegt. Kein Commit.
**Datum:** 31.12.2026

**Arbeitsweise:**
- Jeden Satz des Entwurfs gegen den Analysebericht, die CSV-Ausgaben und den aus dem PM-HTML extrahierten Fließtext geprüft.
- CDC-Datei mit eigenem Parser gelesen (Feld 19 „Deutschland“). Geprüft: Top 7, Maximum 1961–1990 und Top 3 1991–2020.
- SHA256 der Grafik verglichen.
- Git-Zeitstempel und HTTP-Header der Rohdateien geprüft.
- Öffentlichen GitHub-Stand per `git ls-remote` und GitHub-API abgefragt (nur lesend).
- Wörter gezählt (Skript, URLs und Markdown-Zeichen nicht mitgezählt).

Befundklassen: **kritisch** (Gate gesperrt) / **hoch** (vor Veröffentlichung zwingend beheben) / **mittel** (sollte vor Veröffentlichung behoben werden) / **gering**.

---

## 1. Gesamturteil

**Gate bestanden mit Auflagen. Kein Befund „kritisch“. 2 Befunde „hoch“, 4 „mittel“, 8 „gering“.**

- Alle Kernzahlen stimmen mit der validierten Analyse und der PM überein.
- Der Titel entspricht P12 wörtlich.
- Die Grafik ist bitidentisch mit `output/grafik1.png`.
- Die Pflichtangaben sind weitgehend enthalten. Es fehlt „gleichauf mit 2020 bei Vergleich auf 0,1 K“ (M-1).
- Nicht freigabereif machen den Entwurf zwei Punkte:
  - **H-1:** Eine Zeitangabe zur Präregistrierung ist unbelegt zugespitzt.
  - **H-2:** Der Transparenz-Link zeigt öffentlich derzeit nur den SAP, nicht Code, Ergebnisse oder Abweichungsprotokoll.

## 2. Ampel je Prüfpunkt

| Nr. | Prüfpunkt | Ampel |
|---|---|---|
| 1 | Zahlen und Aussagen gegen Analyse bzw. PM | Abweichung (H-1, M-2, M-3, G-5) |
| 2 | Titel = P12 | bestanden (wörtlich identisch) |
| 3 | Pflichtangaben (Rang 5 oder 6; DWD ohne exakten Rang; vorläufig; E2 1991–2020 Rang 2 oder 3) | Abweichung: Alle vier sind enthalten. Es fehlt der Zusatz „gleichauf mit 2020 bei Vergleich auf 0,1 K“ aus Bedingung 2 von Nachtrag 1 (M-1). |
| 4 | SAP 8.1 keine Attribution | bestanden |
| 5 | SAP 8.2 Trend nur „Gemessen am Trend 1971–2025“ | Abweichung (M-4) |
| 6 | SAP 8.3 Rahmenabhängigkeit | bestanden mit Hinweis (G-3) |
| 7 | SAP 8.4 Vorläufigkeit | Abweichung (M-3) |
| 8 | SAP 8.5 nur eine Dimension / 8.6 Neutralität | bestanden |
| 9 | Uhrzeit „07:45 Uhr“ gegen Einfrier-Commit 06:45:01 UTC | bestanden: 06:45:01 UTC entspricht 07:45:01 MEZ (UTC+1, Dezember). Die Zeitzone sollte genannt werden (G-1). |
| 10 | Grafik identisch mit `output/grafik1.png` | bestanden. SHA256 beider Dateien: `f7c30018…3c1ded46` |
| 11 | Quellen-URLs plausibel | [1] ist die Canonical-URL aus dem PM-HTML, [2] ist das CDC-Verzeichnis aus dem SAP. Abweichungen siehe H-2 (GitHub-Link) und G-6 (Lizenzangabe). |
| 12 | ≤ 800 Wörter (SAP 11) | bestanden: rund 700 Wörter veröffentlichter Text inkl. Quellen, rund 630 ohne Quellen und Fußzeile. Mit internem Hinweisblock rund 780. |
| 13 | Keine Superlative ohne Beleg | Abweichung („Genau im Trend“, „sicher davor“; M-2, M-3) |

## 3. Zahlenabgleich (Auszug, alle geprüft)

| Aussage im Entwurf | Beleg | Ergebnis |
|---|---|---|
| 10,4 °C, „voraussichtlich“, PM vom 30.12. | PM-Text: „mit voraussichtlich 10,4 Grad Celsius“ | ok |
| Rang 5 oder 6; Rekord 2024 mit 10,9 °C; 0,5 Grad Abstand | Tabelle 1 E1; CDC 2024 = 10,89 | ok |
| +2,2 Grad über 8,2 °C; kein so warmes Jahr in 1961–1990 | PM; E2 R1 Rang 1/31; Maximum 1961–1990 = 9,49 (1990) | ok, auch für jeden Wert in [10,35; 10,45) |
| +1,1 Grad; „zweit- oder drittwärmstes“ | PM; Tabelle 1 Fußnote ³ (N-1) | ok |
| Gemessen am Trend 10,2 °C, Spanne 8,9 bis 11,5 °C | E3: ŷ 10,181, PI [8,870; 11,493] | ok |
| etwa 0,4 Grad pro Jahrzehnt | Steigung 0,404 K/Dekade | ok, Formulierung siehe M-4 |
| Gegenproben 1881–2025 und 1991–2025 in der Spanne | Tabelle 2, S1 | ok, Darstellung siehe G-4 |
| 2018 10,45 °C, 2020 10,43 °C | CDC-Datei | ok (zwei Nachkommastellen, siehe G-5) |
| DWD: „zu den zehn wärmsten Jahren seit 1881“ | PM-Text wörtlich | ok |
| Rundungsfehler, sonst Rang 4, korrigiert, unabhängig geprüft | Abweichungsprotokoll P10; Validierungsbericht Abschnitt 5 | ok, Ergänzung siehe G-7 |
| Hitzerekorde im Juni, Länderrekorde, Sonnenstunden | PM (41,8 °C am 27.6., Landesrekorde, 2 009 Sonnenstunden) | ok |
| „Der Dezember ging teils als Prognose ein“ | PM nennt „vorläufige Auswertungen“. Prognosen nennt sie nur für Dezember in NI/HB/NRW und für Sonnenstunden. | nicht wörtlich belegt, siehe G-2 |
| „rund 16 Stunden bevor die Bilanz erschien“ | Analysebericht §1: „**frühestens** rund 16 Stunden nach dem Einfrieren“ | **Abweichung (H-1)** |
| eingefroren 29.12.2026, 07:45 Uhr | Commit b254bc2 06:45:01 UTC; GitHub-Merge 2656954 06:56:06 UTC | ok (MEZ) |
| Erwartung „am selben Morgen berechnet und gespeichert“ | Commits b6fba33 (07:06:13 UTC) und fa49547 (07:09:50 UTC) | inhaltlich ok, öffentliche Belegbarkeit siehe H-2 |

## 4. Befunde

### Hoch

**H-1 – Zeitabstand Einfrieren/PM als Tatsache statt als Untergrenze**
- **Fundstelle:** Entwurf Z. 11: „Unseren Analyseplan hatten wir am 29. Dezember eingefroren, rund 16 Stunden bevor die Bilanz erschien.“
- **Problem:** Die PM nennt keine Uhrzeit. Belegt sind nur drei Dinge:
  - Um 07:01:20 UTC am 29.12. war die PM noch nicht gelistet.
  - Sie ist auf den 30.12. datiert. Frühestmöglich ist damit 30.12., 00:00 MEZ, also gut 16 Stunden nach dem Einfrieren.
  - Am 30.12. um 11:01 UTC war sie online.
- Der tatsächliche Abstand liegt also irgendwo zwischen rund 16 und rund 28 Stunden. Der Analysebericht schreibt deshalb ausdrücklich „frühestens“. Der Entwurf macht daraus eine Punktangabe.
- Das ist die zentrale Glaubwürdigkeitsaussage des Artikels. Sie darf nicht genauer sein als der Beleg.
- **Vorschlag:** „Unseren Analyseplan hatten wir am 29. Dezember eingefroren, also am Vortag der Bilanz und mindestens rund 16 Stunden vor ihrem Erscheinen.“ Kürzer: „… eingefroren, einen Tag bevor die Bilanz erschien.“

**H-2 – Transparenz-Link zeigt öffentlich nur den SAP**
- **Fundstelle:** Entwurf Z. 48: „Plan, Code, Zeitstempel und Abweichungsprotokoll: https://github.com/dsaure55/klima-evidenzcheck/tree/main/Analysen/2026-12-jahr-2026-temperatur“
- **Problem:** Laut `git ls-remote` steht `main` öffentlich auf 02792a7. Die GitHub-API listet für diesen Ordner auf `main` nur `SAP_jahr-2026-temperatur.md`.
  - Skript, `output/`, Abweichungsprotokoll, Analyse- und Validierungsbericht liegen nur auf dem Branch `claude/nice-edison-iyjrk6` (Kopf 25f8c12). Dieser Branch ist 8 Commits vor dem lokalen Stand von `origin/main`.
  - Leser fänden unter dem Link also weder Code noch die Erwartung vom 29.12.
  - Zusätzlich ist die Aussage „Die Erwartung … am selben Morgen berechnet und gespeichert“ nur über lokale Commit-Zeitstempel belegt (b6fba33, fa49547). Anders als beim SAP (GitHub-Merge 06:56 UTC) gibt es dafür keinen serverseitigen Beleg.
- **Vorschlag:**
  - Vor der Veröffentlichung die Analyse-Commits per PR nach `main` mergen und den Link danach selbst aufrufen.
  - Den Satz zur Erwartung präzisieren: „Die Erwartung für 2026 haben wir am selben Morgen berechnet und im Repository abgelegt (Commit vom 29.12.2026, 08:06 Uhr MEZ).“ Optional den Commit-Hash oder einen direkten Link auf die Commit-Historie des Ordners ergänzen.

### Mittel

**M-1 – Pflichtangabe „gleichauf mit 2020 bei Vergleich auf 0,1 K“ fehlt**
- **Fundstelle:** Z. 15 und Z. 34. Bedingung 2 in Nachtrag 1 (N.5) und Analysebericht §6 „Pflichtangaben im Text“.
- **Problem:** Der Entwurf erklärt die Spanne zwar gut, nennt aber den Primärbefund nach SAP + P1 + P10 nicht: Rang 5, gleichauf mit 2020 auf 0,1 K.
- **Vorschlag:** In Z. 34 nach „…entscheidet die zweite Nachkommastelle.“ ergänzen: „Auf eine Nachkommastelle gerundet liegen 2026 und 2020 gleichauf (beide 10,4 °C), das ergibt Rang 5.“

**M-2 – „Genau im Trend“ / „mitten darin“ überzeichnet das vorab festgelegte Urteil**
- **Fundstelle:** Z. 18 (Fettdruck „Genau im Trend.“, „liegen mitten darin“) und Z. 28 („gegenüber dem Trend normal“).
- **Problem:**
  - Vorab festgelegt ist der Begriff „im Rahmen des Messtrends“ (SAP E3). „Genau“ suggeriert eine Punktgenauigkeit, die die Spanne von 2,6 K nicht trägt. 2026 liegt 0,2 K über der Erwartung.
  - „Normal“ stützt sich auf die z-Einstufung „im Normalbereich“. Diese ist nach SAP 5.3 nur grobe Orientierung, weil Shapiro-Wilk die Normalität ablehnt (p = 0,004). Der Entwurf erwähnt das nicht.
- **Vorschlag:**
  - Z. 18: „**Im Rahmen des Messtrends.** Gemessen am Trend 1971–2025 hatten wir 10,2 °C erwartet, mit einer Spanne von 8,9 bis 11,5 °C. 10,4 °C liegen deutlich innerhalb dieser Spanne.“
  - Z. 28: „gegenüber dem Trend unauffällig“ statt „normal“.

**M-3 – „sicher davor“ und „der wahre Wert“ blenden die Vorläufigkeit aus (SAP 8.4)**
- **Fundstelle:** Z. 34: „Der wahre Wert liegt also irgendwo zwischen 10,35 und knapp 10,45 °C. Damit liegt 2018 sicher davor.“
- **Problem:** Das Intervall gilt nur unter der Annahme, dass der vorläufige PM-Wert nicht revidiert wird. Nach SAP 8.4 kann er sich um wenige Zehntel ändern. Laut Validierungsbericht (G-7, Abschnitt 5) wäre dann Rang 3 bis 8 möglich. Auch 2018 wurde vorläufig mit 10,4 °C gemeldet und steht heute bei 10,45 °C.
- **Vorschlag:** „Die Angabe 10,4 °C steht für einen Wert zwischen 10,35 und knapp 10,45 °C. Bleibt es dabei, liegt 2018 vor 2026. Ob 2026 vor oder hinter 2020 landet, entscheidet die zweite Nachkommastelle.“ Den Bezug zu Z. 43 (endgültiger Wert) beibehalten.

**M-4 – Trendaussage außerhalb der SAP-Formel 8.2; Einstufung R1 uneinheitlich**
- **Fundstelle:**
  - Z. 26: „Seit 1971 ist es in Deutschland im Mittel um etwa 0,4 Grad pro Jahrzehnt wärmer geworden. Setzt man diese Linie fort, landet man … bei 10,2 °C. Ein Jahr wie 2026 überrascht deshalb nicht.“
  - Z. 16 („außergewöhnlich warm“) gegenüber Z. 28 („extrem“).
- **Problem:**
  - SAP 8.2 verlangt wörtlich „Gemessen am Trend 1971–2025 …“. Z. 26 formuliert die Steigung als Tatsachenaussage und setzt die Fortschreibung ohne die vorgeschriebene Einleitung.
  - Für E2 R1 gilt z = 3,2. Nach der vorab festgelegten Skala ist das „extrem außergewöhnlich (warm)“. Z. 16 stuft eine Stufe niedriger ein, Z. 28 sagt „extrem“. Die Einstufung muss der SAP-Skala folgen und im Text einheitlich sein.
- **Vorschlag:**
  - Z. 26: „Gemessen am Trend 1971–2025 ist es in Deutschland um etwa 0,4 Grad pro Jahrzehnt wärmer geworden. Gemessen an diesem Trend war für 2026 ein Wert von 10,2 °C zu erwarten.“
  - Den Satz „Ein Jahr wie 2026 überrascht deshalb nicht.“ streichen oder ersetzen durch „Gemessen an diesem Trend ist 2026 kein Ausreißer.“ Der Grund: „überrascht nicht“ bewertet aus einem einzigen Rahmen und steht damit in Spannung zu 8.3.
  - Z. 16: „**Gegenüber 1961–1990 extrem außergewöhnlich warm.**“ Neutraler wäre auch „**Gegenüber 1961–1990 wärmer als jedes Jahr dieser Periode.**“

### Gering

**G-1 – Zeitzone bei „07:45 Uhr“ nennen.**
- Fundstelle: Z. 48.
- Die Umrechnung ist korrekt: 06:45:01 UTC = 07:45 MEZ. Im öffentlichen, verlinkten Git-Log steht aber 06:45 (UTC). Ohne Zeitzone wirkt das für Leser wie ein Widerspruch.
- Vorschlag: „um 07:45 Uhr (MEZ; im Git-Protokoll 06:45 UTC)“.

**G-2 – „Der Dezember ging teils als Prognose ein.“**
- Fundstelle: Z. 43.
- Für das Deutschlandmittel sagt die PM das so nicht wörtlich. Belegt sind „nach vorläufigen Auswertungen“, „voraussichtlich“ und die Veröffentlichung vor Jahresende. Der Analysebericht §7 enthält dieselbe Schlussfolgerung.
- Vorschlag: „Der DWD hat die Bilanz vor Jahresende veröffentlicht und nennt den Wert ‚voraussichtlich‘.“

**G-3 – Rahmenabhängigkeit (8.3).**
- Fundstelle: Z. 28.
- Der Absatz ist inhaltlich gut. „Im Klima unserer Eltern“ ist für eine 30-jährige Referenzperiode aber unscharf.
- Vorschlag: „Der erste fragt, wie 2026 im Vergleich zum Klima von 1961 bis 1990 dasteht.“

**G-4 – Gegenproben (Z. 30).**
- Die Gegenproben werden gleichrangig dargestellt. Das Fenster 1881–2025 ist laut SAP 6 aber nur eine „Robustheitsgrenze“. S4 (ARIMA) wird nicht erwähnt, S3 steht noch aus.
- Vorschlag: „Das gilt auch in unseren vorab festgelegten Gegenproben: mit einem Trend nur über 1991–2025, mit einem Zeitreihenmodell und sogar mit einem (schlecht passenden) Trend über alle Jahre seit 1881. Die Gegenprobe mit dem endgültigen DWD-Wert folgt.“

**G-5 – Zwei Nachkommastellen (SAP 11: 0,1 K).**
- Fundstelle: Z. 34 (10,45 und 10,43 °C).
- Die Abweichung vom Reporting-Plan ist hier inhaltlich nötig und vertretbar. Sie sollte aber als Ausnahme erkennbar sein.
- Der Quellenverweis „[1, 2]“ ist ungenau: Die Werte für 2018 und 2020 stammen nur aus [2].
- Vorschlag: 2018 und 2020 mit „[2]“ belegen, „10,4 °C [1]“ separat.

**G-6 – Lizenzangabe „CC BY 4.0“ bei [2].**
- Der SAP (Abschnitt 3) und der Skriptkopf nennen „DWD Open Data, Quellenangabe ‚Deutscher Wetterdienst‘“, nicht CC BY 4.0. Frühere Projektartikel (Kältewinter 2010) verwenden zwar „CC BY 4.0“. In den Rohdaten dieser Analyse ist das aber nicht belegt.
- Vorschlag: Vor der Veröffentlichung gegen die aktuellen DWD-Nutzungsbedingungen prüfen. Bei Unsicherheit „Lizenz: DWD Open Data“ schreiben.

**G-7 – „In eigener Sache“ (Z. 36).**
- Die Angaben sind korrekt und die Offenlegung ist vorbildlich. Für volle Transparenz fehlt der Hinweis aus dem Validierungsbericht (Restrisiko „asymmetrische Fehlersuche“), dass der Fehler erst nach Kenntnis des DWD-Werts auffiel.
- Vorschlag: „Den Fehler haben wir erst bemerkt, nachdem der DWD-Wert bekannt war. Die Korrektur hat 2026 einen Platz nach hinten gerückt, also weniger spektakulär gemacht.“

**G-8 – Platzhalter und interne Hinweise.**
- Offen sind: „Evidenzcheck #?“ (Z. 3), „[Link ergänzen]“ (Z. 58), die Entwurfszeile (Z. 1) und der Hinweisblock für Daniel (Z. 5).
- Vor der Veröffentlichung Nummer und Link ergänzen und Z. 1 und Z. 5 entfernen.
- Optional „(vorläufig)“ schon im ersten Spiegelstrich nennen („2026 liegt nach dem vorläufigen Wert auf Rang 5 oder 6 seit 1881.“).
- Optional, laut Analysebericht §8: Auch 2025 ist vorläufig, und die frühe Messreihe ist weniger homogen. Das betrifft den Rang „seit 1881“. Ein Halbsatz unter „Was diese Analyse nicht sagt“ würde die SAP-Limitationen vollständig sichtbar machen.

## 5. Bedingungen für die Freigabe

1. H-1 und H-2 beheben, sonst keine Veröffentlichung. Bei H-2 den Link nach dem Merge selbst aufrufen und prüfen.
2. M-1 bis M-4 umsetzen. Sie betreffen Pflichtangaben und vorab festgelegte Formulierungsregeln.
3. G-1 bis G-8 nach Ermessen. G-8 (Platzhalter) zwingend vor der Veröffentlichung.
4. V-3 bleibt offen: Nach Eingang des CDC-Werts 2026 Nachtrag 2 zum Validierungsbericht und gegebenenfalls eine Korrekturzeile im Artikel, wie in Z. 43 angekündigt.

Eine erneute fokussierte Prüfung der geänderten Stellen empfehle ich als Nachtrag zu dieser Datei (CLAUDE.md, Dokumentationspflicht). Die Veröffentlichung bleibt Entscheidung von Daniel Saure.
