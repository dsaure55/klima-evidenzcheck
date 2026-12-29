# Statistischer Analyseplan (SAP) – Format "Schnellcheck"

**Titel:** Wie ungewöhnlich war das Jahresmittel der Lufttemperatur 2026 in
Deutschland – Rekord, Ausreißer oder im Rahmen des Messtrends?

**Version:** 1.0
**Status:** final, eingefroren am 29.12.2026
**Datum:** 29.12.2026
**Autor:in:** Claude (sap-autor-Subagent), geprüft durch Daniel Saure
**Freigabe/Einfrieren:** Daniel Saure, 29.12.2026 (im Chat, nach Zusendung des Volltexts v0.1 und der fünf Rückfragen mit Empfehlungen: „Alles gelesen und Zustimmung“). Rückfragen 1–5 damit wie empfohlen beantwortet (Abschnitt 12). Inhaltlich identisch mit v0.1. Zur Bedingung in Abschnitt 0: Eine Kenntnis des DWD-Jahreswerts 2026 wurde vor dem Einfrieren nicht gemeldet; ob die DWD-Jahresbilanz zu diesem Zeitpunkt bereits veröffentlicht war, prüft der analyst beim Datenabruf (Datum/Uhrzeit der Pressemitteilung gegen den Commit-Zeitstempel dieses Einfrierens) und dokumentiert es im run_log; liegt die Pressemitteilung vor dem Commit, gilt Abschnitt 0 (Status „Exploratorisch (retrospektiv)“, Methode unverändert).

**Geplanter Ordner:** `Analysen/2026-12-jahr-2026-temperatur/`

**Versionshistorie:**
- v0.1 draft (29.12.2026): Erstentwurf. Methodik übernommen aus SAP
  `2026-09-sommer-2026-normal` v1.0 (Abschnitte 5.1 R1–R3, 5.3, 8.x). Kein
  Datenzugriff.
- v1.0 final (29.12.2026): Eingefroren nach Freigabe durch Daniel Saure; Rückfragen 1–5 wie empfohlen. Ab jetzt Änderungen nur als gekennzeichnetes Amendment bzw. „Post-hoc“.

---

## 0. Status dieser Analyse

[x] Präregistriert (Methode), **unter der Bedingung unten**
[ ] Exploratorisch (retrospektiv)

**Was vorregistriert ist:** die Methode (Estimands, Modelle, Fenster,
Sensitivitäten, Überschriften-Regel). Der Jahreswert 2026 war beim Verfassen
(29.12.2026) nach Kenntnis des Projekts noch nicht veröffentlicht und wurde nicht
angesehen. Die DWD-Datei wurde für diesen SAP nicht gesichtet, kein Code
ausgeführt.

**Offenlegung Vorwissen:**
- Die DWD-Monatswerte Januar–November 2026 sind öffentlich. Sie wurden für diesen
  SAP nicht aufsummiert und werden auch nicht vorab aufsummiert. Trotzdem gilt:
  Ein großer Teil des Jahreswerts ist aus öffentlichen Daten bestimmbar. E1 und E2
  sind daher für Kundige teilweise absehbar; das wird im Bericht erwähnt.
- Das Sommermittel 2026 (vorläufig, DWD-Pressemitteilung 31.08.2026) ist dem
  Projekt bekannt (steht im Sommer-SAP). Ergebnisdateien der Sommer-Analyse
  wurden für diesen SAP nicht gelesen.
- Im Projekt wurden bereits der Sommer 2026 und der Kältewinter 2010 analysiert;
  die DWD-Reihe ist dem Projekt damit vertraut, ebenso die öffentlich bekannten
  bisherigen Rekordjahre.

**Bedingung für den Status "präregistriert":** Der SAP muss eingefroren werden,
**bevor** die DWD-Jahresbilanz 2026 (Pressemitteilung, üblicherweise um den
30.12.) veröffentlicht ist. Wird er erst danach eingefroren, wird der Status vor
dem Einfrieren auf **"Exploratorisch (retrospektiv)"** geändert, mit Datum und
Uhrzeit der Pressemitteilung als Begründung. Methode bleibt dann trotzdem
unverändert verbindlich.

## 1. Hintergrund / Rationale

Zum Jahreswechsel meldet der DWD Jahresmittel, Rang und Abweichung. Medien
verkürzen das oft auf "Rekord" oder "kein Rekord". Offen bleibt die Frage,
die die Einordnung eigentlich trägt: War 2026 ungewöhnlich **gegenüber dem
heutigen Trend** – oder genau das, was der Messtrend erwarten lässt? Mehrwert:
Rang, klassische Referenzperioden und Trenderwartung vorab festgelegt und
nebeneinander, mit Unsicherheit.

## 2. Fragestellung (Estimands)

Zielgröße überall: T = Jahresmittel der Lufttemperatur, Gebietsmittel
Deutschland, °C. T₂₀₂₆ = Primärwert nach Abschnitt 3.

### E1 – Rang und Rekordabstand
- Rang von T₂₀₂₆ unter allen Jahren 1881–2026 (n = 146), absteigend
  (Rang 1 = wärmstes Jahr). Bindungen: gemeinsamer niedrigster Rang ("min").
- Abstand Δ = T₂₀₂₆ − max(T₁₈₈₁…T₂₀₂₅) in K, mit dem Jahr des bisherigen
  Höchstwerts.
- Vergleich in der Genauigkeit der Quelle. Liegt T₂₀₂₆ nur auf 0,1 K gerundet vor
  (Pressemitteilung), wird der Vorjahres-Höchstwert ebenfalls auf 0,1 K gerundet
  verglichen.
- **Begriff "Rekord" (vorab):** Rang 1 und Δ > 0. Bei Δ = 0 (nach Rundung):
  "gleichauf mit dem bisherigen Rekord". Bei |Δ| ≤ 0,1 K wird die Vorläufigkeit
  (8.4) ausdrücklich genannt.

### E2 – Abweichung gegenüber Klimanormalperioden (analog R1/R2)
| Rahmen | Referenz | n |
|---|---|---|
| R1 | 1961–1990 | 30 |
| R2 | 1991–2020 | 30 |

Je Rahmen: Abweichung T₂₀₂₆ − Mittel (K); z = (T₂₀₂₆ − Mittel) / SD
(Stichproben-SD der 30 Referenzjahre); Rang von 2026 unter den 31 Werten
(Referenz + 2026).

### E3 – Ausreißer oder Trend? (analog R3)
- OLS: T ~ Jahr, Fit auf **1971–2025 (n = 55)**; 2026 nicht im Fit.
- Prognose ŷ₂₀₂₆ mit **95 %-Prognoseintervall** (PI, t-Verteilung, df = 53).
- Kennzahlen: T₂₀₂₆ − ŷ₂₀₂₆ (K); z = (T₂₀₂₆ − ŷ₂₀₂₆) / √(σ̂²·(1 + h₂₀₂₆));
  liegt T₂₀₂₆ im PI (ja/nein; Grenzwert gilt als "im PI").
- **Begriffe (vorab):** "im Rahmen des Messtrends" = innerhalb des 95 %-PI;
  "Ausreißer über dem Trend" = oberhalb; "Ausreißer unter dem Trend" = unterhalb.
  Rekord (E1) und "im Rahmen des Trends" (E3) schließen sich nicht aus; beides
  wird dann so berichtet.

### Einstufung von z (E2, E3; übernommen aus Sommer-SAP)
| \|z\| | Einstufung |
|---|---|
| ≤ 1 | im Normalbereich |
| > 1 bis ≤ 2 | ungewöhnlich (warm/kalt) |
| > 2 bis ≤ 3 | außergewöhnlich |
| > 3 | extrem außergewöhnlich |

### Überschriften-Regel (vorab festgelegt)
- In den Titel dürfen **nur zwei Angaben**: (a) Rang aus E1 (bzw. "Rekord"/
  "gleichauf" nach Definition E1) und (b) das E3-Urteil "im Rahmen des
  Messtrends" / "über dem Trend" / "unter dem Trend".
- (b) darf nur in den Titel, wenn das Urteil (im/außerhalb PI) in allen
  Trendfenstern aus S1 und in S4 gleich ausfällt. Sonst nur (a) im Titel, und
  der Text nennt die Modellabhängigkeit.
- Nicht in den Titel: z-Werte, Abweichungen ggü. R1/R2, Sensitivitäten.
- Beispielform (ohne Ergebnis): "2026: Rang [k] seit 1881 – [Urteil E3]".

## 3. Datenquelle

- **Primärquelle:** DWD Climate Data Center, Gebietsmittel Deutschland,
  Lufttemperatur, Jahresmittel:
  `https://opendata.dwd.de/climate_environment/CDC/regional_averages_DE/annual/air_temperature_mean/regional_averages_tm_year.txt`
  (Pfad vor Abruf bestätigen). Lizenz: DWD Open Data, Quellenangabe "Deutscher
  Wetterdienst".
- **Wert 2026:** Primär- vs. Sensitivitätswert ist **offene Rückfrage 1**.
  Kandidaten: (A) vorläufiger Wert aus der DWD-Jahresbilanz-Pressemitteilung;
  (B) Wert in der CDC-Datei, sobald enthalten. Der jeweils andere läuft als S3.
- Zugriffsdatum, Dateistand und Quelle des 2026-Werts in Skript-Header und
  `run_log.txt`; Rohdatei und Pressemitteilung (PDF/Text) unverändert im Ordner.
- **Integritäts-Check vor der Analyse:** (a) 2026-Wert CDC vs. Pressemitteilung
  innerhalb ±0,1 K (falls beide vorliegen); (b) aus der Datei berechnete
  Abweichungen ggü. 1961–1990 und 1991–2020 reproduzieren die DWD-Angaben auf
  ±0,1 K; (c) Rang laut Datei = Rang laut DWD. Bei Abweichung: stoppen,
  Rückfrage an den Menschen.
- **OWID / Copernicus (CLAUDE.md):** nur Plausibilisierung, nicht in Estimands.
  Hinweis: OWID/Copernicus liefern Deutschland-Werte aus Reanalysen (ERA5), nicht
  das DWD-Gebietsmittel; Abweichungen sind erwartbar und kein Fehlerbefund.
  Bei Widerspruch gilt DWD.

## 4. Analysepopulation

- Einheit: Kalenderjahr, Deutschland-Gebietsmittel, °C; Zeitraum 1881–2026.
- E1: 1881–2026. E2: Referenzjahre + 2026. E3: Fit 1971–2025, Bewertung 2026.
- Kein Ausschluss einzelner Jahre. Fehlt ein Jahr in der Datei: stoppen,
  Rückfrage.
- 2025 und 2026 gelten als vorläufig (8.4).

## 5. Statistische Methoden

### 5.1 Primäranalyse
Wie in Abschnitt 2 spezifiziert: E1 Rang/Δ; E2 Mittel, SD, z, Rang (R1, R2);
E3 OLS 1971–2025, ŷ₂₀₂₆, 95 %-PI, z. Keine weiteren Modelle in der Primäranalyse.

### 5.2 Modellannahmen-Prüfung (E3)
- Linearität: Residuen-vs-Fitted-Plot; AIC linear vs. quadratisch (nur
  berichtet, kein Modellwechsel).
- Autokorrelation: Durbin-Watson-Test, ACF/PACF der Residuen.
- Normalität: Shapiro-Wilk, Q-Q-Plot (PI und z beruhen darauf).
- Einfluss: Cook's Distance (nur Kennzeichnung, kein Ausschluss).
- Für E2: Q-Q-Plot der Referenzjahre (Plausibilität des z-Maßstabs).

### 5.3 Korrektur bei Annahmenverletzung
- Autokorrelation signifikant (α = 0,05): Newey-West-HAC-SE für die Steigung
  berichten; Primär-PI bleibt OLS, ARIMA-PI (S4) wird im Text gleichrangig
  daneben gestellt.
- Deutliche Nicht-Normalität: z-Einstufungen nur als grobe Orientierung; Rang
  von 2026 unter den Residuen 1971–2025 (empirisch) ergänzend berichten.
- Kein Modellwechsel der Primäranalyse aufgrund der Diagnostik.

### 5.4 Unsicherheitsquantifizierung
95 %-Prognoseintervall (E3, primär OLS; S4 ARIMA). E1/E2 deskriptiv, ohne
Intervall; SD-Unsicherheit bei n = 30 als Limitation.

### 5.5 Signifikanzniveau
Schätzfokus. α = 0,05 zweiseitig für Diagnostiktests und Steigungstest.

## 6. Sensitivitätsanalysen

| Nr. | Variation | betrifft |
|---|---|---|
| S1 | Trendfenster 1881–2025 und 1991–2025 (OLS, sonst wie E3) | E3 |
| S2 | Referenzperiode R0 = 1881–1910 (z, Abweichung, Rang wie E2) | E2 |
| S3 | Alternativer 2026-Wert (A bzw. B aus Abschnitt 3) | E1–E3 |
| S4 | ARIMA mit Drift (`forecast::auto.arima`) auf 1971–2025: 95 %-PI für 2026 | E3 |

Hinweis S1: Ein linearer Trend über 1881–2025 ist wegen des nichtlinearen
Verlaufs erwartbar schlecht angepasst; er wird als Robustheitsgrenze berichtet,
nicht als gleichwertige Trenderwartung. Diese Einordnung gilt unabhängig vom
Ergebnis.

## 7. Umgang mit Mehrfachtestung / Multiplizität

- Primär fest: E1 (1881–2026), E2 (R1, R2), E3 (OLS 1971–2025, 95 %-PI).
- Alle Sensitivitäten S1–S4 werden vollständig in einer Tabelle berichtet,
  unabhängig vom Ergebnis. Keine nachträgliche Wahl von Fenster, Referenz oder
  2026-Wert, die "Rekord" oder "Ausreißer" am deutlichsten zeigt.
- Titel ausschließlich nach Überschriften-Regel (Abschnitt 2).
- Jede Abweichung vom SAP wird als "Post-hoc" gekennzeichnet.

## 8. Interpretationsrahmen / Confounder

### 8.0 Template-Standardpunkte
Produktions-/Konsumperspektive, Politikbewertung von Einheiten,
Transitivität: nicht anwendbar (eine Einheit, keine Emissionen, kein
indirekter Vergleich). Regression zur Mitte: nicht anwendbar (kein Vergleich
von Trends zwischen Einheiten).

### 8.1 Keine Attribution
Der Check sagt, wie ungewöhnlich 2026 war, nicht warum. Ursachenaussagen (Klimawandel,
El Niño, Wetterlagen) nur als Zitat mit Quelle, nicht als eigenes Ergebnis.

### 8.2 Trendfortschreibung ist keine Klimaprojektion
ŷ₂₀₂₆ ist eine statistische Erwartung aus der bisherigen Reihe, keine
physikalische Prognose. Formulierung nur: "Gemessen am Trend 1971–2025 ...".

### 8.3 "Ungewöhnlich" ist rahmenabhängig
R1, R2 und Trend sind gleichrangige Bezugsrahmen; keiner wird als "der richtige"
dargestellt. Ein Jahr kann gegenüber 1961–1990 extrem und gegenüber dem Trend
normal sein; das ist kein Widerspruch.

### 8.4 Vorläufigkeit
Der 2026-Wert (und ggf. 2025) kann sich um wenige Zehntel ändern. Liegt ein
Ergebnis nahe einer Grenze (|Δ| ≤ 0,1 K bei E1; |z| innerhalb ±0,1 um 1, 2, 3;
T₂₀₂₆ innerhalb 0,1 K einer PI-Grenze), wird das ausdrücklich genannt.

### 8.5 Jahresmittel ist nur eine Dimension
Keine Aussage zu Extremen, Niederschlag, Jahreszeiten oder Regionen.

### 8.6 Politische Neutralität
Nüchterne Wortwahl, keine Bewertung von Personen, Parteien oder Klimapolitik.

## 9. Limitationen

- Normalverteilungsannahme für PI und z; n = 30 je Referenz → SD unsicher.
- Homogenität der frühen Messreihe (Stationsdichte, Messbedingungen) betrifft
  E1, S1 (1881–2025) und S2.
- Teilweise Vorhersehbarkeit von E1/E2 durch öffentliche Monatswerte (Abschnitt 0).
- Deutschland-Mittel verdeckt regionale Unterschiede.

## 10. Software

- R (Version im Skript-Header); Pakete: stats, lmtest, sandwich, forecast,
  ggplot2.
- Skript: `jahr-2026-temperatur.R`; Ausgaben in `output/`; `run_log.txt`.

## 11. Reporting

- **Grafik 1:** Jahresmittel 1881–2026 (Punkte/Linie); OLS-Trend 1971–2025 mit
  95 %-Prognoseband bis 2026; 2026 farblich hervorgehoben; bisheriger Höchstwert
  1881–2025 als dünne horizontale Linie. Quelle "Deutscher Wetterdienst",
  Kennzeichnung "2026 vorläufig".
- **Tabelle 1:** E1 (Rang, Δ), E2 (R1, R2: Abweichung, z, Rang, Einstufung),
  E3 (ŷ, PI, z, im PI ja/nein).
- **Tabelle 2:** S1–S4.
- Rundung: Temperaturen und Abweichungen 0,1 K; z auf 0,1; Ränge ganzzahlig.
- Format Schnellcheck: Substack ≤ 800 Wörter, 1 Grafik. Kernaussagen erst nach
  Validierung.

## 12. Rückfragen (beantwortet 29.12.2026)

**Antwort Daniel Saure, 29.12.2026: „Alles gelesen und Zustimmung“.** Es gilt jeweils die Empfehlung: (1) Primärwert = DWD-Pressemitteilung (A), CDC-Datei (B) als S3; (2) Einfrieren am 29.12.2026; (3) Trendfenster 1971–2025 primär; (4) Überschriften-Regel wie formuliert; (5) keine OWID/Copernicus-Plausibilisierung, nur Fußnote.

1. **Primärwert 2026:** (A) Pressemitteilung oder (B) CDC-Datei?
   *Empfehlung:* (A) primär, weil er der zuerst verfügbare offizielle Wert ist
   und Veröffentlichung um den Jahreswechsel trägt; (B) als S3, sobald in der
   Datei. Wenn kein Zeitdruck: (B) primär (gleiche Quelle und Genauigkeit wie
   die übrige Reihe).
2. **Einfrier-Zeitpunkt:** Die DWD-Jahresbilanz erscheint vermutlich am
   30.12. Schaffst du das Einfrieren vorher (heute)?
   *Empfehlung:* Ja, heute; sonst Status "exploratorisch (retrospektiv)" laut
   Abschnitt 0.
3. **Primäres Trendfenster 1971–2025:** wie im Sommer-SAP übernehmen?
   *Empfehlung:* Ja (Konsistenz); 1881–2025 und 1991–2025 als S1.
4. **Überschriften-Regel:** nur Rang (E1) + Trend-Urteil (E3), Trend-Urteil nur
   bei Robustheit über S1/S4?
   *Empfehlung:* Ja, so übernehmen.
5. **Plausibilisierung OWID/Copernicus:** durchführen oder weglassen?
   *Empfehlung:* Weglassen für den Schnellcheck (anderer Datensatz, kein
   Mehrwert für die Frage); nur Fußnote im Bericht.
