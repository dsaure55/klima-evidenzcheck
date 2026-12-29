# Analysebericht – Jahrestemperatur 2026 (VORBEREITUNGSLAUF)

**SAP:** `SAP_jahr-2026-temperatur.md` v1.0 final (Commit b254bc2, eingefroren
2026-12-29T06:45:01Z)
**Skript:** `jahr-2026-temperatur.R` · **Lauf:** 2026-12-29T07:09:14Z (letzter Lauf), R 4.3.3, fehlerfrei
**Modus:** VORBEREITUNG. Der Primärwert 2026 (DWD-Pressemitteilung) ist noch nicht
veröffentlicht. Dieser Bericht enthält **keine Ergebnisse zu 2026** und keine
Kernaussagen. Er ist noch nicht validiert.

## 1. Status der Präregistrierung (SAP 0)

| Zeitpunkt (UTC) | Ereignis |
|---|---|
| 2026-12-29 06:45:01 | Einfrier-Commit b254bc2 (SAP v1.0 final) |
| 2026-12-29 07:00:17 | Abruf CDC-Jahresdatei (Stand 03.12.2026, ohne 2026) |
| 2026-12-29 07:01:19 | DWD-Presseübersicht abgerufen: **keine** Pressemitteilung „Deutschlandwetter im Jahr 2026“. Neueste Meldung: 09.12.2026, davor 30.11.2026 (Herbst/November 2026). Kopie: `rohdaten/dwd_presse_uebersicht_20261229.html` |

**Status: präregistriert (Methode).** Die Bedingung aus SAP 0 ist bisher erfüllt.
Die Jahresbilanz war 16 Minuten nach dem Einfrieren noch nicht erschienen, kann
also nicht vor dem Einfrieren veröffentlicht worden sein. Endgültig bestätigt wird
das im Volllauf, sobald Datum und Uhrzeit der Pressemitteilung im Skript eingetragen
sind. Das Skript setzt den Status dann automatisch.

Einschränkung (SAP 0, Offenlegung): Die Monatswerte Januar bis November 2026 sind
öffentlich. Sie wurden hier weder abgerufen noch aufsummiert.

## 2. Daten und Integrität (SAP 3, 4)

- Datei `rohdaten/regional_averages_tm_year.txt`, SHA256
  `2a78539d5fa17a1e96e50521af2f4fdcab201c57250e5af76e946935b1bb9ace`; Pfad per
  Verzeichnislisting bestätigt (`rohdaten/dirlisting_annual_air_temperature_mean.html`).
- Vollständigkeit 1881–2025: OK (145 Jahre, keine Lücken, keine NA).
- 2026 nicht in der CDC-Datei, deshalb ist S3 noch nicht verfügbar.
- Integritäts-Checks: (a) nicht anwendbar, (b) und (c) ausstehend, weil die PM fehlt.

## 3. Vorab berechnete Größen (ohne T₂₀₂₆)

**Referenzen (E2, S2):**

| Rahmen | Periode | Mittel (°C) | SD (K) |
|---|---|---|---|
| R1 | 1961–1990 | 8,2 (8,240) | 0,67 |
| R2 | 1991–2020 | 9,3 (9,303) | 0,73 |
| R0 (S2) | 1881–1910 | 7,8 (7,796) | 0,48 |

**E1-Bezugswert:** bisheriger Höchstwert 1881–2025: 10,89 °C (2024). Gerundet
10,9 °C. Danach folgen 2023 (10,63), 2022 (10,52), 2018 (10,45) und 2020 (10,43).
Der Wert für 2025 (10,03 °C) ist vorläufig (SAP 8.4).

**Trend-Erwartung 2026, vor Kenntnis des Werts berechnet:**

| Modell | Fenster | n | Steigung (K/Dekade) | ŷ₂₀₂₆ (°C) | 95 %-PI (°C) |
|---|---|---|---|---|---|
| E3 OLS (primär) | 1971–2025 | 55 | 0,40 | 10,2 (10,181) | 8,9 – 11,5 (8,869 – 11,493) |
| S1 OLS (Robustheitsgrenze) | 1881–2025 | 145 | 0,13 | 9,4 (9,400) | 8,0 – 10,8 (8,019 – 10,781) |
| S1 OLS | 1991–2025 | 35 | 0,48 | 10,3 (10,308) | 9,0 – 11,6 (8,966 – 11,649) |
| S4 ARIMA(0,1,1) mit Drift | 1971–2025 | 55 | 0,40 (Drift) | 10,2 (10,181) | 8,9 – 11,4 (8,922 – 11,441) |

Für E3 gilt: Prognose-SD = 0,654 K (h₂₀₂₆ = 0,0747, df = 53).

## 4. Diagnostik E3-Modell (SAP 5.2, 5.3)

| Prüfung | Ergebnis | Konsequenz laut SAP |
|---|---|---|
| Linearität | AIC linear 109,38; quadratisch 108,96 (Δ = −0,42) | nur berichtet, kein Modellwechsel |
| Durbin-Watson | DW = 1,621, p = 0,117 | nicht signifikant, NW-SE nicht vorgeschrieben |
| ACF/PACF Lag 1 | 0,184 / 0,184 (95 %-Grenze ±0,264) | Plot: `output/diagnostik_E3.png` |
| Shapiro-Wilk | W = 0,933, **p = 0,0043** | **Normalität abgelehnt**: z-Einstufungen (E2/E3) nur grobe Orientierung; der empirische Rang des Residuums 2026 unter den Residuen 1971–2025 wird im Volllauf ergänzt |
| Cook's Distance | max 0,108 (2010); D > 4/n: 1996, 2010 | nur Kennzeichnung |
| Steigung | 0,404 K/Dekade; OLS-SE 0,054; NW-SE 0,065 (p = 6,8·10⁻⁸) | dokumentiert |
| E2 Q-Q Referenzen | `output/diagnostik_E2_qq_referenz.png`; SW R1 p = 0,36, R2 p = 0,16 | Plausibilität z-Maßstab |

**S4:** `auto.arima` wählt ARIMA(0,1,1) ohne Drift. Daniel Saure hat am
29.12.2026, vor Kenntnis des Werts 2026, entschieden, die Drift zu erzwingen
(Post-hoc-Klarstellung gemäß SAP-Wortlaut, Abweichungsprotokoll P4). S4 ist damit
ARIMA(0,1,1) mit Drift: ma1 = −1,00, also auf der Invertierbarkeitsgrenze, und
Drift = 0,0404 K/Jahr. Ljung-Box der Residuen: p = 0,32. Nachrichtlich die
auto.arima-Wahl ohne Drift: ŷ = 10,27 °C, PI 8,92 bis 11,62.

## 5. E1–E3, S2, S3, Überschriften-Regel

**Ausstehend.** Sie werden im Volllauf berechnet, sobald der PM-Wert vorliegt.
Die Überschriften-Regel ist implementiert. Das E3-Urteil kommt nur in den Titel,
wenn es in E3, S1 (1881–2025 und 1991–2025) und S4 gleich ausfällt. Sonst steht
nur der Rang bzw. „Rekord“ oder „gleichauf“ im Titel.

## 6. Nächster Schritt (Volllauf)

1. Pressemitteilung „Deutschlandwetter im Jahr 2026“ unverändert nach
   `rohdaten/` speichern, mit Abrufzeit.
2. Im Skript den Block „KONFIGURATION PRIMAERWERT 2026“ ausfüllen: Wert,
   Genauigkeit, URL, Dateiname, Veröffentlichungszeit (UTC), Abrufzeit,
   DWD-Abweichungen ggü. 1961–1990 und 1991–2020 und DWD-Rang.
3. Die Rückfragen P1 und P4 sind entschieden (Daniel Saure, 29.12.2026, vor Kenntnis des Werts 2026).
4. Skript erneut ausführen. Danach diesen Bericht durch die Vollfassung ersetzen
   und an den validator übergeben.

Fußnote (SAP 12, Rückfrage 5): Es gibt keine Plausibilisierung mit OWID oder
Copernicus. Beide liefern Deutschland-Werte aus Reanalysen (ERA5), nicht das
DWD-Gebietsmittel.

Quelle: Deutscher Wetterdienst.
