# Amendment 1 zum SAP Prognose-Register 2027 (nur V3)

**Status: freigegeben am 29.12.2026.** Der eingefrorene SAP v1.3 ist im Wortlaut unverändert und gilt für V3 zusammen mit diesem Amendment.
**Datum des Entwurfs:** 29.12.2026
**Freigabe:** Daniel Saure, 29.12.2026, im Chat, Wortlaut: „amendment freigegeben“. Die Antwort bezog sich auf eine Nachricht mit der Empfehlung, das Amendment freizugeben, „wenn du es ganz gelesen hast“.
**Lesebestätigung:** Daniel Saure, 29.12.2026, im Chat, Wortlaut: „ich habe alles gelesen und gebe frei“, als Antwort auf die Frage, ob das Amendment ganz gelesen ist.
**Änderungen gegenüber der freigegebenen Fassung:** nur Status, Freigabe, Lesebestätigung und diese Zeile. A1 und A2 sind wortgleich.
**Rechtsgrundlage:** SAP 0.1, Sperre 3: Änderung nur als gekennzeichnetes Amendment vor der Berechnung, mit Begründung und erneuter Freigabe.

## Kenntnisstand beim Schreiben (Offenlegung)

- Mit Klimadaten wurde nichts gerechnet. Das Rechenskript lief nur mit künstlichen Zahlen.
- Die C3S-Datendatei zum Bulletin November 2026 wurde heruntergeladen. Angesehen wurden nur Kopfzeilen, Spaltennamen, Datumsspalte und die Spalte mit dem Abstand zu 1850–1900, keine Temperaturen.
- Beobachtungen aus 2027 gibt es noch nicht.
- Bei der Suche nach Veröffentlichungsterminen war die Schlagzeile sichtbar, dass der November 2026 laut Copernicus mehr als 2 °C über vorindustriell lag. Beide Änderungen folgen aus der C3S-Methodikseite und aus Veröffentlichungsterminen, nicht aus diesem Wert.

## A1: Abstand zu vorindustriell je Kalendermonat statt konstant (SAP 2.3)

**Bisher:** Zur Monatsanomalie gegenüber 1991–2020 wird „der von C3S veröffentlichte konstante Abstand“ zu 1850–1900 addiert.

**Befund:** Einen konstanten Abstand verwendet C3S nur für Jahreswerte (0,88 °C). Für Monatswerte liegt der Abstand je nach Kalendermonat zwischen 0,80 und 0,96 °C.
Quelle: https://climate.copernicus.eu/climate-bulletin-about-data-and-analysis (Abruf 29.12.2026).

**Warum das zählt:** Der SAP legt zugleich fest, dass die von C3S veröffentlichten Monatswerte maßgeblich sind. Mit 0,88 °C für alle Monate läge die Vorhersage je Monat um bis zu 0,08 °C neben der Größe, an der sie später gemessen wird. Nahe der Schwelle von 1,50 °C ändert das die Zählung.

**Neu:** Addiert wird der von C3S für den jeweiligen Kalendermonat veröffentlichte Abstand (Spalte „Applied Offset“ der Tabelle „Monthly- and annual-mean increases in global-mean temperature (°C) from 1850-1900 to 1991-2020“). 

| Jan | Feb | Mär | Apr | Mai | Jun | Jul | Aug | Sep | Okt | Nov | Dez |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0,96 | 0,96 | 0,95 | 0,91 | 0,87 | 0,83 | 0,80 | 0,80 | 0,81 | 0,85 | 0,89 | 0,93 |

Die Werte (°C) werden beim Datenzugriff noch einmal mit der Quelle abgeglichen und mit Fundstelle im `run_log.txt` festgehalten. Das gilt für die Simulation, die Sensitivitäten, den Überdeckungs-Rückblick und die naive Referenz.

## A2: Was „Dezemberwert 2026 liegt vor“ heißt (SAP 0.1 und 3.3)

**Bisher:** Der SAP erwartet den C3S-Monatswert Dezember 2026 Anfang Januar 2027. Liegt er bis 12.01.2027 nicht vor, gilt der Fallback mit Daten bis November.

**Befund:** Das Bulletin für Dezember erschien zuletzt erst nach dem 15. Januar:
- Dezember 2024: 16.01.2025 (https://climate.copernicus.eu/second-warmest-december-confirms-2024-warmest-year)
- Dezember 2025: 22.01.2026 (https://climate.copernicus.eu/december-2025-was-fifth-warmest-record-globally)

Ein Termin für Dezember 2026 ist nicht angekündigt. Im Climate Data Store (CDS) von C3S stehen die ERA5-Monatsmittel dagegen „around the 6th of each month“ bereit (https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels-monthly-means). Diesen Weg sieht SAP 3.3 bereits vor, falls keine Datendatei verfügbar ist.

**Neu:**
1. Der Dezemberwert gilt als veröffentlicht, sobald das ERA5-Monatsmittel Dezember 2026 im CDS abrufbar ist oder die Datendatei zum Bulletin erschienen ist. Das gilt für Sperre 2 (c) und für den Fallback.
2. Fehlt am Abruftag die Bulletin-Datei mit Dezember 2026, stammt die gesamte Rechenreihe aus dem CDS (2-m-Temperatur, flächengewichtetes globales Mittel, Anomalie gegenüber dem Monatsmittel 1991–2020). Quellen werden innerhalb der Reihe nicht gemischt.
3. Die Reihe wird mit der C3S-Datendatei zum Bulletin November 2026 verglichen. Abweichungen über 0,02 °C werden je Monat dokumentiert.
4. Beim CDS-Abruf werden nur Jahre bis 2026 ausgewählt, damit keine 2027-Werte sichtbar werden.
5. Steht der Dezember auch im CDS bis 12.01.2027 nicht bereit, gilt der Fallback des SAP unverändert.
6. Bewertet wird am 31.01.2028 gegen die von C3S veröffentlichten Monatswerte, wie in 2.3 festgelegt, unabhängig vom Datenweg der Rechnung.

## Unverändert

Modell, Trendfenster, Schwelle (> 1,50 °C), Intervalle, Seed, Sensitivitäten, Bewertungsregel, Stichtag 31.01.2028 und Registrierungsfrist 15.01.2027.
