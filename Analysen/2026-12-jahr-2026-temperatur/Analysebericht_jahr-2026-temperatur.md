# Analysebericht – Jahresmittel der Lufttemperatur 2026 in Deutschland

**SAP:** `SAP_jahr-2026-temperatur.md` v1.0 final (Commit b254bc2, eingefroren
2026-12-29T06:45:01Z)
**Skript:** `jahr-2026-temperatur.R` · **Lauf:** 2026-12-30T11:03:16Z, R 4.3.3, fehlerfrei
(Modus VOLLSTÄNDIG)
**Stand:** noch **nicht validiert**. Kernaussagen erst nach dem Validator-Review
(SAP 11). Offene Rückfragen: P9 und P10 (Abweichungsprotokoll).

## 1. Status der Präregistrierung (SAP 0)

| Zeitpunkt (UTC) | Ereignis | Beleg |
|---|---|---|
| 2026-12-29 06:45:01 | Einfrier-Commit b254bc2 (SAP v1.0 final) | git |
| 2026-12-29 07:01:19 | DWD-Presseübersicht: **keine** PM „Deutschlandwetter im Jahr 2026“; neueste Meldung 09.12.2026 | `rohdaten/dwd_presse_uebersicht_20261229.html` (+ Header) |
| 2026-12-29 07:03–07:09 | Vorbereitungslauf: Trendprognosen und PIs für 2026 berechnet, ohne den Wert 2026 | run_log damals; Werte unverändert |
| 2026-12-29 (vor PM) | Entscheidung zu P1 und P4 durch Daniel Saure | Abweichungsprotokoll |
| 2026-12-29 23:00:00 (frühestens) | PM datiert „30.12.2026“; Uhrzeit nicht angegeben. Frühestmöglich ist 30.12. 00:00 MEZ | `rohdaten/dwd_pm_jahr2026_20261230.html` |
| 2026-12-30 11:01:02 | PM abgerufen; Übersicht listet „30.12.2026 – Deutschlandwetter im Jahr 2026“ | `rohdaten/dwd_pm_jahr2026_20261230*.{html,txt}`, `rohdaten/dwd_presse_uebersicht_20261230*` |

**Status: präregistriert (Methode).** Die PM ist frühestens rund 16 Stunden
nach dem Einfrieren erschienen. Belegt ist außerdem, dass sie 16 Minuten nach dem
Einfrieren noch nicht gelistet war. Die Bedingung aus SAP 0 ist damit erfüllt.

Einschränkungen:
- Die Monatswerte Januar bis November 2026 waren öffentlich. E1 und E2 waren
  daher für Kundige teilweise absehbar (SAP 0, 9). Sie wurden hier nicht
  aufsummiert.
- P9, P10 und P11 sind nach Kenntnis des Werts 2026 entstanden. P10 betrifft den
  Rang. Siehe Abschnitt 6.

## 2. Daten und Integrität (SAP 3, 4)

- **Reihe 1881–2025:** DWD-CDC `regional_averages_tm_year.txt`, Stand
  03.12.2026, SHA256 `2a78539d…b9ace`, abgerufen am 2026-12-29T07:00:17Z.
  Am 2026-12-30T11:02:17Z erneut geprüft: unverändert, ohne 2026.
- **Primärwert 2026 (A):** **10,4 °C** laut DWD-PM vom 30.12.2026
  („voraussichtlich“). Genauigkeit 0,1 K. Nach SAP 8.4 vorläufig.
- **Vollständigkeit:** 1881–2025 vollständig, keine NA.
- **Integritäts-Check (a)**, CDC gegen PM: nicht anwendbar, weil 2026 nicht in
  der CDC-Datei steht.
- **Integritäts-Check (b): OK.**

  | Referenz | aus der Datei berechnet | DWD-Angabe |
  |---|---|---|
  | 1961–1990 | 10,4 − 8,240 = 2,16 K | 2,2 K |
  | 1991–2020 | 10,4 − 9,303 = 1,10 K | 1,1 K |

  Beide Werte liegen innerhalb ±0,1 K. Auch die Referenzmittel 8,2 und 9,3 °C
  stimmen mit der PM überein.
- **Integritäts-Check (c): nur als Teilprüfung möglich (P9).** Die PM nennt
  keinen exakten Rang, nur „zu den zehn wärmsten Jahren seit 1881“. Der Rang
  laut Datei ist 5 und damit ≤ 10, also OK. Ein exakter Abgleich ist offen.

## 3. Tabelle 1 – Primäranalyse (SAP 11)

| Estimand | Bezug | Ergebnis | Einstufung / Urteil |
|---|---|---|---|
| **E1** Rang 1881–2026 (n = 146) | bisheriger Höchstwert 10,9 °C (2024; 10,89) | **Rang 5** (gleichauf mit 2020); Δ = **−0,5 K** | kein Rekord |
| **E2 R1** 1961–1990 | Mittel 8,2 °C, SD 0,67 K | Abweichung **+2,2 K**, z = **3,2**, Rang **1/31** | extrem außergewöhnlich (warm) |
| **E2 R2** 1991–2020 | Mittel 9,3 °C, SD 0,73 K | Abweichung **+1,1 K**, z = **1,5**, Rang **2/31** | ungewöhnlich warm |
| **E3** OLS-Trend 1971–2025 | ŷ₂₀₂₆ = **10,2 °C**, 95 %-PI **8,9 bis 11,5** | T − ŷ = **+0,2 K**, z = **0,3**, im PI: **ja** | **im Rahmen des Messtrends**; z im Normalbereich |

Ungerundete Werte:
- E2 R1: +2,160 K, z = 3,225
- E2 R2: +1,097 K, z = 1,502
- E3: T − ŷ = +0,219 K, z = 0,334

Zum E3-Modell:
- PI 8,869 bis 11,493; Prognose-SD 0,654 K.
- Steigung 0,404 K/Dekade, p = 6·10⁻¹⁰.
- Die Prognose für 2026 wurde am 29.12. berechnet, also vor Kenntnis des Werts.

Zu Rang 5 in E1:
- Er beruht auf Vergleichsjahren, die auf 0,1 K gerundet sind (P1).
- Vor 2026 liegen 2024 (10,9), 2023 (10,6), 2022 (10,5) und 2018 (10,45 → 10,5).
- 2020 (10,43 → 10,4) ist gleichauf.

**Grenznähe (SAP 8.4):**
- |Δ| = 0,5 K liegt nicht innerhalb 0,1 K der Rekordgrenze.
- Kein z-Wert liegt innerhalb ±0,1 um 1, 2 oder 3.
- T₂₀₂₆ liegt in keinem Modell innerhalb 0,1 K einer PI-Grenze. Der kleinste
  Abstand beträgt 0,38 K, und zwar zur Obergrenze in S1 1881–2025.
- **Aber:** Drei Vergleichsjahre liegen innerhalb ±0,1 K von 10,4 °C: 2014
  (10,33), 2018 (10,45) und 2020 (10,43). Der Rang ist deshalb gegenüber der
  Vorläufigkeit des Werts 2026 empfindlich. Schon wenige Hundertstel ändern ihn
  zwischen 4 und 6 (siehe P10). Das muss im Text ausdrücklich genannt werden.

## 4. Diagnostik (SAP 5.2, 5.3)

| Prüfung | Ergebnis | Konsequenz laut SAP |
|---|---|---|
| Linearität | AIC linear 109,38, quadratisch 108,96 | nur berichtet |
| Durbin-Watson | DW = 1,621, p = 0,117 | nicht signifikant; NW-SE zur Dokumentation: 0,065 K/Dekade (OLS 0,054), p = 7·10⁻⁸ |
| ACF/PACF Lag 1 | 0,18 / 0,18 (Grenze ±0,26) | – |
| **Shapiro-Wilk** | W = 0,933, **p = 0,0043**, Normalität abgelehnt | z-Einstufungen nur als **grobe Orientierung**. Ergänzend der empirische Rang des Residuums 2026 (+0,22 K) unter den 56 Residuen 1971–2026: **Rang 24 von 56** |
| Cook's Distance | max 0,108 (2010); D > 4/n: 1996, 2010 | nur Kennzeichnung |
| E2 Q-Q (Referenzen) | SW R1 p = 0,36, R2 p = 0,16 | Plausibilität des z-Maßstabs |

Grafiken: `output/diagnostik_E3.png` und `output/diagnostik_E2_qq_referenz.png`.

## 5. Tabelle 2 – Sensitivitäten (SAP 6, vollständig)

| Nr. | Variation | ŷ bzw. Referenz | 95 %-PI | Abweichung | z | Rang | Urteil |
|---|---|---|---|---|---|---|---|
| S1 | OLS 1881–2025 (Robustheitsgrenze) | 9,4 | 8,0 bis 10,8 | +1,0 | 1,4 | – | im Rahmen des Messtrends |
| S1 | OLS 1991–2025 | 10,3 | 9,0 bis 11,6 | +0,1 | 0,1 | – | im Rahmen des Messtrends |
| S2 | Referenz R0 1881–1910 | 7,8 (SD 0,48) | – | +2,6 | 5,4 | 1/31 | extrem außergewöhnlich (warm) |
| S3 | 2026-Wert aus CDC-Datei (B) | – | – | – | – | – | **noch nicht verfügbar** (CDC-Datei ohne 2026) |
| S4 | ARIMA(0,1,1) mit Drift, 1971–2025 (P4) | 10,2 | 8,9 bis 11,4 | +0,2 | 0,3 | – | im Rahmen des Messtrends |

Erläuterungen zu Tabelle 2:
- **S1 1881–2025** ist laut SAP 6 eine Robustheitsgrenze, keine gleichwertige
  Trenderwartung.
- **S4:** Die Koeffizienten sind ma1 = −1,00 (Invertierbarkeitsgrenze) und
  Drift = 0,040 K/Jahr. Ljung-Box p = 0,32. Nachrichtlich die auto.arima-Wahl
  ohne Drift: PI 8,9 bis 11,6.
- **S3** wird nachgeholt, sobald die CDC-Datei 2026 enthält. Dann wird auch
  Integritäts-Check (a) durchgeführt.

## 6. Überschriften-Regel (SAP 2)

- **(a) Rang aus E1:** Rang 5. Kein Rekord, nicht gleichauf mit dem Rekord.
- **(b) E3-Urteil:** im Rahmen des Messtrends. Es ist in E3, S1 1881–2025,
  S1 1991–2025 und S4 gleich und damit **robust**. (b) darf deshalb in den Titel.
- **Titel nach Regel:** „2026: Rang 5 seit 1881 – im Rahmen des Messtrends“
- Nicht in den Titel: z-Werte, Abweichungen gegenüber R1/R2, Sensitivitäten.

**Vorbehalt P10:**
- Teil (b) des Titels ist von P10 nicht betroffen.
- Teil (a) hängt an der Rundungsregel für die Vergleichsjahre. Mit
  kaufmännischer Rundung (primär, umgesetzt) ergibt sich Rang 5. Mit dem Code
  vom 29.12. bzw. bei Halbe-zur-geraden-Rundung ergibt sich Rang 4. Ohne Rundung
  der Vergleichsjahre ergibt sich Rang 6.
- Der Fehler im Code vom 29.12. wurde erst nach Kenntnis des Werts bemerkt. Die
  Festlegung braucht deshalb eine Bestätigung durch den Menschen, bevor ein Titel
  verwendet wird.
- Der DWD selbst nennt nur „unter den zehn wärmsten“.

## 7. Einordnungsrahmen (SAP 8, für den späteren Text)

- **Rahmenabhängigkeit (8.3):** Gegenüber 1961–1990 ist 2026 das wärmste der 31
  Jahre (z = 3,2). Gegenüber dem Trend 1971–2025 liegt es im Normalbereich
  (z = 0,3). Das ist kein Widerspruch. Die Bezugsrahmen sind gleichrangig.
- **Trend (8.2):** nur als „Gemessen am Trend 1971–2025 …“ formulieren, nicht als
  Klimaprojektion.
- **Keine Attribution (8.1):** Ursachenaussagen nur als Zitat mit Quelle.
- **Nur eine Dimension (8.5):** Die Rekorde in der PM (Hitze, einzelne Länder,
  Sonnenscheindauer) sind nicht Gegenstand dieser Analyse.
- **Vorläufigkeit (8.4):** Der PM-Wert ist eine Hochrechnung („voraussichtlich“,
  Dezember teils nach Prognose). 2025 ist ebenfalls vorläufig.

## 8. Limitationen (SAP 9)

- Die Normalverteilungsannahme für PI und z ist für die E3-Residuen verletzt
  (Shapiro-Wilk).
- Bei n = 30 ist die SD der Referenzperioden unsicher.
- Die Homogenität der frühen Reihe betrifft E1, S1 1881–2025 und S2.
- Der Wert 2026 ist teilweise aus öffentlichen Monatswerten vorhersehbar.
- Das Deutschland-Mittel verdeckt regionale Rekorde (laut PM etwa
  Baden-Württemberg, Saarland, Rheinland-Pfalz).

Fußnote (SAP 12, Rückfrage 5): Es gibt keine Plausibilisierung mit OWID oder
Copernicus. Beide liefern Reanalyse-Werte (ERA5), nicht das DWD-Gebietsmittel.

**Ausgaben:**
- `output/tabelle1_primaer.csv`
- `output/tabelle2_sensitivitaet.csv`
- `output/referenzwerte.csv`
- `output/diagnostik_E3.csv`
- `output/diagnostik_E3.png`
- `output/diagnostik_E2_qq_referenz.png`
- `output/grafik1.png`
- `output/run_log.txt`
- `output/grafik1_vorbereitung.png` (Stand 29.12.)

Quelle: Deutscher Wetterdienst.
