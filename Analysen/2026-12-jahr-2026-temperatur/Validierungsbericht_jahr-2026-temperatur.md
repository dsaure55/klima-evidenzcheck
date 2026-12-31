# Validierungsbericht – Jahresmittel der Lufttemperatur 2026 in Deutschland

**Bezug:** `SAP_jahr-2026-temperatur.md` v1.0 final (Commit b254bc2, 2026-12-29T06:45:01Z)
**Geprüfter Analysestand:** Commit fdac522 (2026-12-31T08:50:10Z): `jahr-2026-temperatur.R`,
`output/`, `output/run_log.txt`, `rohdaten/`, `Analysebericht_jahr-2026-temperatur.md`,
`Abweichungsprotokoll_jahr-2026-temperatur.md`
**Prüfer:** Claude (validator-Subagent), unabhängig. Ich habe weder den SAP noch das Skript verfasst.
**Datum:** 31.12.2026
**Arbeitsweise:**
- Eigene Nachrechnung in R 4.3.3 mit eigenem Code: eigener Parser (Feld 19 = „Deutschland“), Ränge über ganzzahlige Hundertstel/Zehntel (ohne Gleitkomma-Rundung), OLS per Matrixalgebra, eigener ARIMA-Fit.
- Das Analyse-Skript habe ich zusätzlich in einer Scratch-Kopie neu ausgeführt.
- Git-Historie, Rohdaten-Hashes und Pressemitteilungs-Schnappschüsse geprüft.
- Als Kontext einmalig die DWD-PM „Deutschlandwetter im Jahr 2018“ (28.12.2018) abgerufen. Sie liegt nur im Scratch, nicht im Analyseordner.
- Im Analyseordner habe ich nur diese Datei angelegt. Kein Commit, kein Freigabevermerk.

Befundklassen: **kritisch** (Gate gesperrt) / **hoch** / **mittel** / **gering**.

---

## 1. Gesamturteil

**Bestanden mit Auflagen. Kein Befund „kritisch“, kein Befund „hoch“.**

- Ich habe alle Primär- und Sensitivitätszahlen unabhängig nachgerechnet. Sie stimmen exakt.
- Der Lauf ist reproduzierbar: Alle CSV- und PNG-Ausgaben sind bitidentisch. Das run_log ist bis auf den Zeitstempel identisch.
- Die Präregistrierung ist belegt. Der SAP ist seit dem Einfrieren unverändert.
- Die Diagnostik ist nach SAP 5.2/5.3 umgesetzt.

**P10 (Rundung):** Ich werte die Korrektur als **legitime Fehlerbehebung**. Sie ist keine ergebnisgetriebene Anpassung (Begründung in Abschnitt 5).

**Darstellung des Rangs:** Hier bleibt eine wesentliche Auflage (V-1). Die vom Menschen beschlossene Spanne „Rang 4–6“ passt nicht zur Information im PM-Wert. Mit 10,4 °C (also 10,35 bis < 10,45) ist **Rang 4 logisch ausgeschlossen**. Möglich sind nur Rang 5 oder 6.

Gate „Validierungsbericht ohne kritisch“: formal erfüllt. Ich empfehle, V-1 bis V-3 vor der Formulierung der Kernaussagen und des Titels umzusetzen. Die Umsetzung sollte in einem Nachtrag zu dieser Datei nachgeprüft werden (CLAUDE.md, Dokumentationspflicht).

## 2. Ampel je Prüfpunkt (Validator-Checkliste)

| Nr. | Prüfpunkt | Ampel |
|---|---|---|
| 1 | SAP-Konformität | Abweichung: P9 und P10 nach Kenntnis des Werts, gekennzeichnet und vom Menschen entschieden. P10-Darstellung mittel (V-1), P9 mittel (V-2). |
| 2 | Diagnostik | bestanden (Hinweis G-3 zu S4) |
| 3 | Mehrfachtestung / Cherry-Picking | bestanden: alle Fenster S1, S2, S4 berichtet, S3 als ausstehend. P10 geht gegen die „spektakulärere“ Richtung (siehe Abschnitt 5). |
| 4 | Rechenprüfung | bestanden (exakte Übereinstimmung) |
| 5 | Limitationen im Bericht sichtbar | bestanden. Bericht-Kopf und §6 sind aber veraltet (G-1). |
| 6 | Rundung / Darstellung | Abweichung (gering): Grafik-Beschriftung, SD- und Ungerundet-Angaben (G-2, G-4) |

## 3. Prüfung der Einzelpunkte des Auftrags

### 3.1 Präregistrierung (SAP 0) – bestanden

| Zeitpunkt (UTC) | Ereignis | Beleg (selbst geprüft) |
|---|---|---|
| 2026-12-29 06:45:01 | Einfrier-Commit b254bc2 | git |
| 2026-12-29 06:56:06 | GitHub-Merge 2656954 (PR #3) mit b254bc2 als Vorfahre | Committer „GitHub“, serverseitig. Das stützt die Einfrierzeit unabhängig von der lokalen Commit-Zeit. |
| 2026-12-29 07:01:20 | Presseübersicht ohne „Deutschlandwetter im Jahr 2026“; oberster Eintrag 09.12.2026 | `rohdaten/dwd_presse_uebersicht_20261229.html` (0 Treffer „Jahr 2026“) und HTTP-`Date` im Header |
| 2026-12-29 07:06:13 / 07:09:50 | Vorbereitungsläufe b6fba33 / fa49547 | run_log aus fa49547: `T_2026 NICHT VERFUEGBAR`, Modus VORBEREITUNG. Dort ŷ = 10,181, PI [8,869; 11,493], S1a/S1b/S4 identisch mit dem Volllauf. |
| 2026-12-30 11:01:04 | Übersicht listet „30.12.2026 – Deutschlandwetter im Jahr 2026“ | `rohdaten/dwd_presse_uebersicht_20261230.html` |

- Die PM erschien nachweislich nach 07:01:20Z am 29.12., also nach dem Einfrieren.
- Dieser Beleg hängt nicht von der angenommenen Untergrenze „30.12. 00:00 MEZ“ ab.
- SAP-Datei: `git diff b254bc2 HEAD` ist leer.
- Code-Diff fa49547 → fe305e3 (nach Kenntnis des Werts): Er enthält nur die PM-Konfiguration, P9, P10 und die Quellenzeile der Grafik. Fenster, Modelle und Schwellen sind unverändert.
- Status „präregistriert (Methode)“ ist korrekt.
- Hinweis: Die Entscheidungen von Daniel Saure zu P1/P4 (29.12.) und P9/P10 (30./31.12.) sind nur durch Einträge des Subagenten belegt. Laut CLAUDE.md (Verifikationspflicht) sollte die Top-Level-Session sie gegen die Originalnachricht prüfen. Das kann ich nicht.

### 3.2 Datenspalte, Primärwert, Integritäts-Checks – bestanden (c nur teilweise, siehe P9)

- **Spalte:** Feld 19 der Kopfzeile ist „Deutschland“. Das Skript liest es per Name (`roh$Deutschland`).
- **Rohdatei:** SHA256 `2a78539d…b9ace` stimmt. 1881–2025 vollständig, ohne NA.
- **Primärwert:** Die PM nennt wörtlich „mit voraussichtlich 10,4 Grad Celsius … um 2,2 Grad über … 1961 bis 1990 (8,2 °C) und um 1,1 Grad über dem Mittel von 1991 bis 2020 (9,3 °C) … gehört zu den zehn wärmsten Jahren seit 1881“. Der PM-SHA256 stimmt mit dem Skriptkopf überein.
- **(a)** nicht anwendbar, weil 2026 nicht in der CDC-Datei steht. Korrekt geloggt.
- **(b)** Eigene Rechnung: 10,4 − 8,2403 = 2,160 K (DWD 2,2) und 10,4 − 9,303 = 1,097 K (DWD 1,1). Beide liegen innerhalb ±0,1 K. OK.
- **(c)** Siehe P9 (Abschnitt 5).

### 3.3 Unabhängige Nachrechnung (eigener Code)

| Größe | Validator | Analyse | Übereinstimmung |
|---|---|---|---|
| Höchstwert 1881–2025 | 10,89 (2024) | 10,89 (2024) | ja |
| Top 6 | 2024 10,89; 2023 10,63; 2022 10,52; 2018 10,45; 2020 10,43; 2014 10,33 | identisch | ja |
| E1 Rang (P1/P10, halbe aufwärts) | 5, Bindung mit 2020 | 5 | ja |
| E1 Δ (gerundet) | −0,5 K | −0,5 | ja |
| E2 R1 Mittel / SD / Abw. / z / Rang | 8,2403 / 0,6697 / +2,160 / 3,225 / 1 | identisch | ja |
| E2 R2 | 9,303 / 0,7306 / +1,097 / 1,502 / 2 | identisch | ja |
| S2 R0 | 7,7963 / 0,4822 / +2,604 / 5,399 / 1 | identisch | ja |
| E3 OLS 1971–2025 | n 55, df 53, 0,4042 K/Dek., ŷ 10,1813, PI [8,8695; 11,4931], h 0,0747, SD_pred 0,6540, T−ŷ +0,219, z 0,334 | identisch | ja |
| S1 1881–2025 | ŷ 9,400, PI [8,019; 10,781], z 1,431 | identisch | ja |
| S1 1991–2025 | ŷ 10,308, PI [8,966; 11,649], z 0,140 | identisch | ja |
| S4 ARIMA(0,1,1)+Drift | ma1 −0,99999, Drift 0,04042, ŷ 10,181, PI [8,922; 11,441] | identisch | ja |
| S4 nachrichtlich auto.arima | ARIMA(0,1,1) ohne Drift, ma1 −0,739, PI [8,915; 11,622] | identisch | ja |
| DW (zweiseitig) | 1,621, p = 0,117 | identisch | ja |
| Shapiro-Wilk | W 0,9328, p = 0,00426 | identisch | ja |
| AIC lin. / quad. | 109,38 / 108,96 | identisch | ja |
| Newey-West | SE 0,0645 K/Dek., p 6,8·10⁻⁸ | identisch | ja |
| Empirischer Residuenrang 2026 | 24 von 56 | 24 | ja |

Neu ausgeführtes Skript: Alle vier CSV und alle drei PNG sind bitidentisch. Das run_log unterscheidet sich nur in der Zeitstempelzeile.

### 3.4 E1–E3, S1, S2, S4, Diagnostik, Überschriften-Regel

- **E1–E3, S1, S2:** Fenster, Referenzen, df, Rangregel „min“, PI-Grenzregel („Grenzwert = im PI“) und z-Einstufung entsprechen exakt dem SAP.
- **Diagnostik (5.2):**
  - Alle Pflichtbestandteile liegen vor: Residuen-vs-Fitted, AIC lin./quad., DW, ACF/PACF, Shapiro-Wilk, Q-Q, Cook's D, Q-Q der Referenzen.
  - Die Interpretation ist korrekt: DW ist nicht signifikant, die NW-HAC-SE ist trotzdem berechnet (nur dokumentiert).
  - Normalität ist abgelehnt. Die Korrektur 5.3 ist **tatsächlich angewendet**: z nur als grobe Orientierung, empirischer Residuenrang ergänzt.
- **Grenznähe (8.4):** Alle z-Werte und PI-Abstände sind selbst geprüft; keiner ist grenznah. Die Erweiterung auf Rang-Bindungen (2014, 2018, 2020 innerhalb ±0,1 K) ist sachgerecht.
- **Überschriften-Regel:** Das Urteil „im PI“ gilt in E3, S1 1881–2025, S1 1991–2025 und S4. Das gilt auch für die nachrichtliche auto.arima-Variante ohne Drift. (b) darf also in den Titel. Der Titel nach Regel „2026: Rang 5 seit 1881 – im Rahmen des Messtrends“ ist formal SAP-konform. Zur Darstellung siehe V-1 und V-2.

### 3.5 Grafik 1 (SAP 11) – bestanden mit Hinweis

Vorhanden sind:
- Reihe 1881–2026
- OLS-Trend 1971–2025 mit 95 %-Prognoseband bis 2026
- 2026 farblich hervorgehoben (orange)
- Höchstwert-Linie „bisheriger Hoechstwert 2024: 10,9 °C“
- Quellenzeile mit DWD, CDC 1881–2025 und „2026 vorläufig, DWD-Pressemitteilung 30.12.2026“ (P11 korrekt)
- „2026 vorlaeufig“ im Untertitel

Mängel siehe G-2.

## 4. Befunde

| Nr. | Schwere | Befund | Fundstelle | Vorschlag |
|---|---|---|---|---|
| M-1 | **mittel** | Die Rang-Spanne „4–6“ (P10-Entscheidung) und der Satz „Schon wenige Hundertstel ändern ihn zwischen 4 und 6“ sind inhaltlich nicht haltbar. Für den PM-Wert 10,4 °C gilt 10,35 ≤ T < 10,45. 2018 (10,45) liegt damit sicher darüber, Rang 4 ist ausgeschlossen. Ungerundet ist T ≥ 10,43 → Rang 5, T < 10,43 → Rang 6. Rang 4 entsteht nur durch eine Rundung, die 2018 auf 10,4 setzt. Diese Rundung wäre das Gleitkomma-Artefakt oder die Halbe-zur-geraden-Rundung, und beide widersprechen der Information über die Werte. | Abweichungsprotokoll P10 (Status-Spalte); Analysebericht §3 „Grenznähe“, §6 „Vorbehalt P10“ | Siehe V-1 |
| M-2 | **mittel** | Integritäts-Check (c) war nur als Teilprüfung „Rang ≤ 10“ möglich (P9). Ein schwaches, aber konkretes Indiz für Rang > 5 beim DWD: Dieselbe PM nutzt für Länder „Top 5“ bzw. „zu den fünf wärmsten“, für Deutschland aber nur „zu den zehn wärmsten“. Das passt eher zu einem internen DWD-Rang von 6 (ungerundeter Wert < 10,43) als zu 5. Der Titel-Bestandteil (a) „Rang 5“ ist damit nicht gegen die Quelle abgesichert. | P9; Analysebericht §2, §6 | Siehe V-2 |
| G-1 | gering | Analysebericht nicht nachgeführt: Kopf „Offene Rückfragen: P9 und P10“ und §6 „braucht deshalb eine Bestätigung“ sind seit fdac522 überholt. Das Abweichungsprotokoll trägt „Stand: 30.12.2026“, enthält aber Einträge vom 31.12. | Analysebericht Z. 7–8, §6; Abweichungsprotokoll Z. 6 | Kopf und §6 auf Stand fdac522 bringen. „Stand“ im Protokoll auf 31.12.2026 setzen. |
| G-2 | gering | Grafik 1: Umlaute als ASCII („Hoechstwert“, „vorlaeufig“). Kein Etikett oder keine Legende am orangen Punkt (z. B. „2026: 10,4 °C (vorläufig)“). Der Rang-Bezug fehlt (ist laut SAP auch nicht verlangt). | Skript Z. 729–751 | Vor Veröffentlichung Umlaute in UTF-8 und Direktbeschriftung des Punkts 2026 ergänzen. Keine inhaltliche Änderung. |
| G-3 | gering | S4: Das erzwungene ARIMA(0,1,1)+Drift hat ma1 = −0,99999. Genau solche Modelle verwirft `auto.arima` intern: `forecast:::myarima` setzt ic = Inf, wenn eine MA-Wurzel < 1,01 ist. Deshalb fiel die Wahl auf „ohne Drift“, obwohl dessen AIC schlechter ist (117,0 gegenüber 112,5). Das S4-Modell ist faktisch Trend plus weißes Rauschen, also kein unabhängiger Robustheitscheck zu E3. Sein PI ist durch die nicht berücksichtigte Drift-Schätzunsicherheit leicht enger als das OLS-PI. Kein Einfluss auf das Ergebnis: Beide ARIMA-Varianten enthalten 10,4. | Abweichungsprotokoll P4; Analysebericht §5 | Im Text S4 als „praktisch identisch mit dem linearen Trend“ beschreiben. Beide S4-Varianten in Tabelle 2 nennen (die auto.arima-Variante steht derzeit nur in den Erläuterungen). |
| G-4 | gering | SAP 11 verlangt Temperaturen und Abweichungen auf 0,1 K. Der Bericht nennt SD mit 0,01 K (0,67, 0,73, 0,48) und Ungerundetes mit 3 Stellen. Für den internen Analysebericht ist das akzeptabel. | Analysebericht §3, §5 | Im veröffentlichten Text nur Werte nach SAP 11. |
| G-5 | gering | Tabelle 1, E3: Die Einstufung „z im Normalbereich“ steht ohne den nach 5.3 nötigen Zusatz „grobe Orientierung“. Der Zusatz steht nur in §4. | Analysebericht §3 Tabelle 1; `tabelle1_primaer.csv` | Fußnote an der E3-Einstufung mit Verweis auf Shapiro-Wilk und den Residuenrang 24/56. |
| G-6 | gering | Der empirische Residuenrang vergleicht ein Prognoseresiduum (out-of-sample) mit In-Sample-Residuen. Diese sind um den Faktor √(1−hᵢ) gestaucht. Das überzeichnet die Auffälligkeit minimal. Hier ohne Bedeutung, weil Rang 24/56 im Mittelfeld liegt. | Skript Z. 517–520 | Nur als Hinweis; keine Änderung nötig. |
| G-7 | gering | S3 und Integritäts-Check (a) stehen aus. Sobald die CDC-Datei 2026 enthält, kann sich der Rang ändern (5 oder 6, bei Revision ±0,1 K Rang 3 bis 8). | Analysebericht §5 | Siehe V-3 |

## 5. Gezielte Bewertung P10, P4, P9

### P10 – Rundungsregel: legitime Fehlerbehebung, Darstellung nachbessern

**Was vorab festgelegt war:**
- SAP E1: Bei einem PM-Wert mit 0,1 K wird der Vorjahres-Höchstwert „ebenfalls auf 0,1 K gerundet“ verglichen.
- P1 (vor Kenntnis des Werts entschieden): alle Vergleichsjahre ebenso.
- Festgelegt war also das **Ziel**: Vergleich in der Genauigkeit der Quelle. Eine Halbe-Regel war nicht festgelegt.

**Warum die Korrektur eine Fehlerbehebung ist:**
1. Der alte Code `round(x/0.1)*0.1` setzt **keine erkennbare Regel** um. Eigene Prüfung aller 20 Werte mit Endziffer 5 in der Reihe: 8 werden auf-, 12 abgerundet. Nur 15 von 20 entsprechen der Halbe-zur-geraden-Rundung; Beispiele sind 1911 9,05 → 9,0 und 1916 8,45 → 8,4. Das Ergebnis hängt von der Binärdarstellung ab, nicht von einer Konvention. Das ist ein Implementierungsfehler, keine Regel, an die man vorab gebunden gewesen wäre.
2. Die Quelldaten sind Dezimalzahlen mit zwei Stellen. „Auf 0,1 K runden“ meint in deutscher Fachpraxis DIN 1333 (halbe aufwärts). Die Korrektur stellt also die vorab beabsichtigte Regel her.
3. **Richtung:** Die Korrektur verschlechtert den Rang von 4 auf 5. Sie macht 2026 also weniger auffällig. Ein ergebnisgetriebenes Motiv („möglichst nah am Rekord“) hätte die alte Fassung behalten.
4. Die Abweichung ist vollständig offengelegt: alle Alternativen im run_log, gekennzeichnet als „nach Kenntnis“, Entscheidung durch den Menschen.

**Restrisiko:**
- Der Fehler wurde erst entdeckt, als er das Ergebnis berührte („asymmetrische Fehlersuche“).
- Halbe-aufwärts gegenüber halbe-zur-geraden war vorab nicht festgelegt.
- Das spricht nicht gegen die Korrektur. Es spricht dafür, den Rang **nicht als scharfe Zahl** zu verkaufen.

**Angemessene Darstellung des Rangs:**
- Rang 5 ist das korrekte Primärergebnis nach SAP + P1 + P10.
- Die Unsicherheit ist aber **5 oder 6**, nicht 4–6. Begründung in M-1.
- Bei einer Revision um ±0,1 K (SAP 8.4) wäre der Bereich Rang 3 (bei 10,5) bis 6 (bei 10,3, gerundet) bzw. bis 8 (ungerundet).
- Kontext: Die DWD-PM 2018 nannte vorläufig 10,4 °C für 2018. Die CDC-Reihe führt heute 10,45 °C. Vorläufige Werte verschieben sich also tatsächlich um Hundertstel. Das ist ein weiterer Grund, Rang-Bindungen auf 0,1 K nicht zu überinterpretieren.
- Titel: „Rang 5 seit 1881“ ist nach der Überschriften-Regel zulässig. Dann muss aber der erste Satz oder Untertitel die Bindung und die Spanne nennen (V-1).

### P4 – ARIMA mit Drift: legitim

- Die Entscheidung fiel nachweislich vor Kenntnis des Werts (fa49547, 07:09:50Z). Der Vorbereitungslauf enthielt das S4-PI bereits.
- Option (ii) erfüllt den SAP-Wortlaut „mit Drift“. Die auto.arima-Variante ist nachrichtlich offengelegt.
- Methodischer Hinweis siehe G-3. Er hat keinen Einfluss auf das Titel-Urteil.

### P9 – Teilprüfung Integritäts-Check (c): vertretbar, aber offen

- Die PM nennt keinen exakten Rang. Ein Stopp nach SAP 3 („bei Abweichung“) war nicht ausgelöst, weil keine Abweichung feststellbar ist.
- Die Teilprüfung „≤ 10“ ist eine sinnvolle Notlösung. Sie hat keinen Einfluss auf die Zahlen.
- Der Zweck von (c) ist aber, genau die Rang-Frage gegen die Quelle abzusichern. Diese Absicherung fehlt beim ohnehin fragilen Rang (M-2).

## 6. Auflagen

- **V-1 (mittel, vor Titel und Text):** Die Rang-Spanne korrigieren auf „Rang 5 (gleichauf mit 2020 bei Vergleich auf 0,1 K); je nach den Hundertsteln des endgültigen Werts Rang 5 oder 6“. Die Begründung, warum Rang 4 ausgeschlossen ist, kommt ins Abweichungsprotokoll P10. Den Satz „wenige Hundertstel … zwischen 4 und 6“ im Analysebericht §3 ersetzen. Weil der Mensch am 30./31.12. „Spanne 4–6“ entschieden hat, braucht die Korrektur seine erneute Bestätigung. Ich ändere die Entscheidung nicht, ich empfehle nur.
- **V-2 (mittel, vor Veröffentlichung):** Im Text ausdrücklich sagen: „Der DWD nennt keinen Rang, nur ‚unter den zehn wärmsten‘.“ Bei der Veröffentlichung vor S3 soll der Mensch bewusst entscheiden, ob der Titel „Rang 5“ trägt oder ob er bis zum CDC-Wert wartet. Optional: DWD-Pressestelle nach dem Rang fragen. Eine Antwort schließt Check (c) nach SAP ab.
- **V-3 (gering, Nachtrag):** Sobald `regional_averages_tm_year.txt` 2026 enthält, S3 und Check (a) rechnen. Die Ergebnisse kommen als Nachtrag in Bericht und Validierungsbericht. Weicht der Rang laut CDC vom veröffentlichten Rang ab, ist eine Korrekturzeile im Artikel vorzusehen.
- **V-4 (gering):** G-1, G-2, G-4, G-5 vor der Übernahme in einen Report-Entwurf beheben. G-3 im Text berücksichtigen.

Keine Auflage verlangt eine neue Hauptrechnung oder eine Methodenänderung.

## 7. Geprüfte Dateien

- `Analysen/2026-12-jahr-2026-temperatur/SAP_jahr-2026-temperatur.md`
- `Analysen/2026-12-jahr-2026-temperatur/jahr-2026-temperatur.R`
- `Analysen/2026-12-jahr-2026-temperatur/Abweichungsprotokoll_jahr-2026-temperatur.md`
- `Analysen/2026-12-jahr-2026-temperatur/Analysebericht_jahr-2026-temperatur.md`
- `Analysen/2026-12-jahr-2026-temperatur/output/*` (alle)
- `Analysen/2026-12-jahr-2026-temperatur/rohdaten/*` (alle, SHA256 neu berechnet)
- Git: b254bc2, 2656954, b6fba33, fa49547, fe305e3, fdac522
