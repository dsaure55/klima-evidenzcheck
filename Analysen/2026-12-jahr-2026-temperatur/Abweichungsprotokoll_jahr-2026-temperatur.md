# Abweichungsprotokoll – Jahrestemperatur 2026

**Bezug:** `SAP_jahr-2026-temperatur.md` v1.0 final, eingefroren 29.12.2026
(Commit b254bc2, 2026-12-29T06:45:01Z)
**Skript:** `jahr-2026-temperatur.R`
**Stand:** 29.12.2026, Vorbereitungslauf (letzter Lauf 07:09 UTC, nach Entscheidung zu P1/P4), analyst-Subagent

Kennzeichnung: **Post-hoc** = Festlegung, die der SAP nicht enthält oder offen
lässt und die nach dem Einfrieren getroffen wurde. **Rückfrage** = braucht
Bestätigung durch den Menschen. Keine dieser Festlegungen wurde mit Kenntnis des
Werts 2026 getroffen, denn dieser war zum Zeitpunkt aller Festlegungen noch nicht
veröffentlicht.

| Nr. | SAP-Abschnitt | Art | Inhalt | Umsetzung im Skript | Status |
|---|---|---|---|---|---|
| P0 | 3, Auftrag | Ablauf (keine Methodenänderung) | Primärwert (A) DWD-Pressemitteilung „Deutschlandwetter im Jahr 2026“ ist am 29.12.2026 07:01 UTC noch nicht veröffentlicht. CDC-Datei endet mit 2025. | Vorbereitungsmodus: alles ohne T₂₀₂₆ gerechnet; E1, E2, E3-Bewertung, S2-Bewertung, S3 und Überschriften-Regel „ausstehend“. Kein Ersatzwert, keine Aufsummierung von Monatswerten. | offen, Volllauf nach Veröffentlichung |
| P1 | 2 (E1), auch E2/S2 | Post-hoc | SAP: „Vergleich in der Genauigkeit der Quelle … wird der Vorjahres-Höchstwert ebenfalls auf 0,1 K gerundet“. Offen bleibt, ob für den **Rang** alle Vergleichsjahre auf 0,1 K gerundet werden. | Umgesetzt: Bei PM-Wert mit 0,1 K Genauigkeit werden für Rang (E1, E2, S2) alle Vergleichsjahre auf 0,1 K gerundet, Bindungen „min“. S3 (CDC-Wert, 0,01 K) ungerundet. Folge: Bindungen werden wahrscheinlicher. Integritäts-Check (c) kann allein wegen dieser Konvention scheitern, wenn der DWD anders rangiert. | **entschieden durch Daniel Saure, 29.12.2026, vor Kenntnis des Werts 2026** (bestätigt wie umgesetzt) |
| P2 | 5.2 | Post-hoc (Implementierungsdetail) | Cook's Distance: keine Schwelle im SAP. | Kennzeichnung bei D > 4/n (= 0,073). Nur Kennzeichnung, kein Ausschluss (wie SAP). | dokumentiert |
| P3 | 5.3 | Post-hoc (Implementierungsdetail) | Newey-West: Lag/Bandbreite nicht vorgegeben. | `sandwich::NeweyWest` mit Standardeinstellungen (automatische Bandbreite, prewhite = TRUE). DW-Test nicht signifikant, deshalb laut SAP nicht vorgeschrieben; NW-SE trotzdem dokumentiert. | dokumentiert |
| P4 | 6 (S4) | Post-hoc-Klarstellung gemäß SAP-Wortlaut „ARIMA mit Drift“ | SAP: „ARIMA mit Drift (`forecast::auto.arima`)“. Mit Standardeinstellungen (allowdrift = TRUE) wählt `auto.arima` auf 1971–2025 **ARIMA(0,1,1) ohne Drift**. „Mit Drift“ und „auto.arima“ widersprechen sich damit. | Ordnung aus `auto.arima` (0,1,1); S4 = `Arima(1971–2025, order = c(0,1,1), include.drift = TRUE)`. Koeffizienten: ma1 = −1,00, Drift = 0,0404 K/Jahr. **S4-PI 2026 = [8,9; 11,4] °C** (8,922–11,441; ŷ = 10,181). Nachrichtlich im run_log: auto.arima-Wahl ohne Drift, ŷ = 10,269, PI [8,915; 11,622]; für S4 nicht verwendet. Hinweis für den Validator: ma1 liegt auf der Invertierbarkeitsgrenze (−1). Das Modell entspricht damit praktisch einem linearen Trend mit weißem Rauschen. Rein beschreibend, keine Änderung. | **entschieden durch Daniel Saure, 29.12.2026, vor Kenntnis des Werts 2026** (Option ii) |
| P5 | 3 (Integritäts-Check b) | Post-hoc (Implementierungsdetail) | Toleranz ±0,1 K gegen DWD-Angaben aus der PM (dort auf 0,1 K gerundet). | Vergleich: ungerundete Rechnung gegen DWD-Angabe, Toleranz 0,1 K. | dokumentiert |
| P6 | 11 (Grafik 1) | Ablauf | Im Vorbereitungslauf fehlt 2026. | Datei `output/grafik1_vorbereitung.png` mit Untertitel „VORBEREITUNG“. Die endgültige Grafik `output/grafik1.png` entsteht erst im Volllauf. | dokumentiert |
| P7 | 5.2 (E2) | Post-hoc (Ergänzung zur Dokumentation) | SAP verlangt für E2 nur einen Q-Q-Plot der Referenzjahre. | Zusätzlich Shapiro-Wilk der Referenzjahre im run_log, nur zur Dokumentation. Ohne Einfluss auf Estimands oder Einstufung. | dokumentiert |
| P8 | 6 (S4) | Post-hoc (Ergänzung zur Dokumentation) | Kein Residuentest für ARIMA im SAP. | Ljung-Box (Lag 10) der Residuen des S4-Modells mit Drift im run_log (p = 0,32), nur zur Dokumentation. | dokumentiert |

## Methodischer Hinweis (keine Änderung, nur zur Kenntnis)

Die Überschriften-Regel (SAP 2) verlangt für das E3-Urteil im Titel gleiche
Urteile über **alle** Trendfenster aus S1, also auch über 1881–2025. Das SAP
nennt dieses Fenster in Abschnitt 6 selbst „erwartbar schlecht angepasst“ und
eine bloße „Robustheitsgrenze“. Das PI dieses Fensters ist deutlich niedriger
(obere Grenze 10,8 °C) als im Primärfenster (11,5 °C). Wie vorab festgelegt
umgesetzt; keine Änderung. Der Hinweis dient nur der Transparenz für das
Validator-Review. Er wurde vor Kenntnis des Werts 2026 notiert.
