# Abweichungsprotokoll – Jahrestemperatur 2026

**Bezug:** `SAP_jahr-2026-temperatur.md` v1.0 final, eingefroren 29.12.2026
(Commit b254bc2, 2026-12-29T06:45:01Z)
**Skript:** `jahr-2026-temperatur.R`
**Stand:** 30.12.2026, Volllauf (letzter Lauf 2026-12-30T11:03:16Z), analyst-Subagent. P0–P8 aus dem Vorbereitungslauf vom 29.12.2026; P9–P11 neu im Volllauf.

Kennzeichnung: **Post-hoc** = Festlegung, die der SAP nicht enthält oder offen
lässt und die nach dem Einfrieren getroffen wurde. **Rückfrage** = braucht
Bestätigung durch den Menschen. P0 bis P8 wurden am 29.12.2026 festgelegt, als
der Wert 2026 noch nicht veröffentlicht war. **P9 bis P11 sind am 30.12.2026 nach
Kenntnis des Werts 2026 (10,4 °C) entstanden.** Sie sind deshalb besonders
kritisch zu prüfen.

| Nr. | SAP-Abschnitt | Art | Inhalt | Umsetzung im Skript | Status |
|---|---|---|---|---|---|
| P0 | 3, Auftrag | Ablauf (keine Methodenänderung) | Am 29.12.2026 07:01 UTC war der Primärwert noch nicht veröffentlicht. Die PM ist vom 30.12.2026. | 29.12.: Vorbereitungslauf ohne T₂₀₂₆. 30.12.: Volllauf mit T₂₀₂₆ = 10,4 °C aus der PM. | erledigt (Volllauf 30.12.2026) |
| P1 | 2 (E1), auch E2/S2 | Post-hoc | SAP: „Vergleich in der Genauigkeit der Quelle … wird der Vorjahres-Höchstwert ebenfalls auf 0,1 K gerundet“. Offen bleibt, ob für den **Rang** alle Vergleichsjahre auf 0,1 K gerundet werden. | Umgesetzt: Bei PM-Wert mit 0,1 K Genauigkeit werden für Rang (E1, E2, S2) alle Vergleichsjahre auf 0,1 K gerundet, Bindungen „min“. S3 (CDC-Wert, 0,01 K) ungerundet. Folge: Bindungen werden wahrscheinlicher. Integritäts-Check (c) kann allein wegen dieser Konvention scheitern, wenn der DWD anders rangiert. | **entschieden durch Daniel Saure, 29.12.2026, vor Kenntnis des Werts 2026** (bestätigt wie umgesetzt) |
| P2 | 5.2 | Post-hoc (Implementierungsdetail) | Cook's Distance: keine Schwelle im SAP. | Kennzeichnung bei D > 4/n (= 0,073). Nur Kennzeichnung, kein Ausschluss (wie SAP). | dokumentiert |
| P3 | 5.3 | Post-hoc (Implementierungsdetail) | Newey-West: Lag/Bandbreite nicht vorgegeben. | `sandwich::NeweyWest` mit Standardeinstellungen (automatische Bandbreite, prewhite = TRUE). DW-Test nicht signifikant, deshalb laut SAP nicht vorgeschrieben; NW-SE trotzdem dokumentiert. | dokumentiert |
| P4 | 6 (S4) | Post-hoc-Klarstellung gemäß SAP-Wortlaut „ARIMA mit Drift“ | SAP: „ARIMA mit Drift (`forecast::auto.arima`)“. Mit Standardeinstellungen (allowdrift = TRUE) wählt `auto.arima` auf 1971–2025 **ARIMA(0,1,1) ohne Drift**. „Mit Drift“ und „auto.arima“ widersprechen sich damit. | Ordnung aus `auto.arima` (0,1,1); S4 = `Arima(1971–2025, order = c(0,1,1), include.drift = TRUE)`. Koeffizienten: ma1 = −1,00, Drift = 0,0404 K/Jahr. **S4-PI 2026 = [8,9; 11,4] °C** (8,922–11,441; ŷ = 10,181). Nachrichtlich im run_log: auto.arima-Wahl ohne Drift, ŷ = 10,269, PI [8,915; 11,622]; für S4 nicht verwendet. Hinweis für den Validator: ma1 liegt auf der Invertierbarkeitsgrenze (−1). Das Modell entspricht damit praktisch einem linearen Trend mit weißem Rauschen. Rein beschreibend, keine Änderung. | **entschieden durch Daniel Saure, 29.12.2026, vor Kenntnis des Werts 2026** (Option ii) |
| P5 | 3 (Integritäts-Check b) | Post-hoc (Implementierungsdetail) | Toleranz ±0,1 K gegen DWD-Angaben aus der PM (dort auf 0,1 K gerundet). | Vergleich: ungerundete Rechnung gegen DWD-Angabe, Toleranz 0,1 K. | dokumentiert |
| P6 | 11 (Grafik 1) | Ablauf | Im Vorbereitungslauf fehlte 2026. | `output/grafik1_vorbereitung.png` bleibt als Stand vom 29.12. erhalten. Final ist `output/grafik1.png`. | erledigt |
| P7 | 5.2 (E2) | Post-hoc (Ergänzung zur Dokumentation) | SAP verlangt für E2 nur einen Q-Q-Plot der Referenzjahre. | Zusätzlich Shapiro-Wilk der Referenzjahre im run_log, nur zur Dokumentation. Ohne Einfluss auf Estimands oder Einstufung. | dokumentiert |
| P8 | 6 (S4) | Post-hoc (Ergänzung zur Dokumentation) | Kein Residuentest für ARIMA im SAP. | Ljung-Box (Lag 10) der Residuen des S4-Modells mit Drift im run_log (p = 0,32), nur zur Dokumentation. | dokumentiert |
| P9 | 3 (Integritäts-Check c) | **Abweichung vom SAP – Rückfrage an Mensch** (nach Kenntnis T₂₀₂₆) | SAP: „Rang laut Datei = Rang laut DWD“. Die PM nennt **keinen exakten Rang** für Deutschland, nur „gehört zu den zehn wärmsten Jahren seit 1881“. Ein exakter Abgleich ist nicht möglich. | Teilprüfung mit Stopp-Regel: Rang laut Datei ≤ 10. Ergebnis: Rang 5, OK. Kein Stopp, weil keine Abweichung vorliegt. Der exakte Abgleich bleibt offen und ist nachholbar, sobald der DWD einen Rang nennt oder 2026 in der CDC-Datei steht. | **entschieden durch Daniel Saure, 30./31.12.2026, nach Kenntnis des Werts 2026**: Teilprüfung „Rang ≤ 10“ genügt |
| P10 | 2 (E1, E2), P1 | **Abweichung vom SAP – Rückfrage an Mensch** (nach Kenntnis T₂₀₂₆, Code-Korrektur) | Für P1 (Vergleichsjahre auf 0,1 K runden) war nur „auf 0,1 K“ festgelegt, keine Rundungsregel bei genau x,x5. Der Code vom 29.12. (`round(x/0.1)*0.1`) machte aus 2018 (10,45 °C) wegen Gleitkommadarstellung (104,4999…) 10,4 statt 10,5. Erkannt erst nach Kenntnis von T₂₀₂₆, weil 2018 genau an der Grenze liegt. | Korrigiert auf kaufmännische Rundung nach DIN 1333 (x,x5 aufwärts), gleitkommasicher. **Der Rang hängt davon ab.** E1: Rang 5 (primär, kaufmännisch, gleichauf mit 2020 = 10,43 → 10,4); Rang 4 mit dem alten Code bzw. bei Halbe-zur-geraden-Rundung (2018 dann ebenfalls 10,4); Rang 6 ohne Rundung der Vergleichsjahre (2024, 2023, 2022, 2018, 2020 liegen alle über 10,40). E2 R2: Rang 2 (primär), 1 (alter Code), 3 (ungerundet). E2 R1 und S2: unabhängig davon Rang 1. Die Alternativen stehen nur nachrichtlich im run_log. | **entschieden durch Daniel Saure, 30./31.12.2026, nach Kenntnis des Werts 2026**: kaufmännische Rundung (DIN 1333) bestätigt, Rang 5 gleichauf mit 2020; im Text Spanne Rang 4–6 nennen; Validator prüft P10 gezielt |
| P11 | 11 (Grafik 1) | Post-hoc (Beschriftung) | In der Quellenzeile stand nur „CDC“, obwohl der Wert 2026 aus der PM stammt. | Im Volllauf lautet die Quellenzeile: „Deutscher Wetterdienst (CDC-Gebietsmittel 1881–2025; 2026 vorläufig, DWD-Pressemitteilung 30.12.2026)“. | dokumentiert |

## Methodischer Hinweis (keine Änderung, nur zur Kenntnis)

Die Überschriften-Regel (SAP 2) verlangt für das E3-Urteil im Titel gleiche
Urteile über **alle** Trendfenster aus S1, also auch über 1881–2025. Das SAP
nennt dieses Fenster in Abschnitt 6 selbst „erwartbar schlecht angepasst“ und
eine bloße „Robustheitsgrenze“. Das PI dieses Fensters ist deutlich niedriger
(obere Grenze 10,8 °C) als im Primärfenster (11,5 °C). Wie vorab festgelegt
umgesetzt; keine Änderung. Der Hinweis dient nur der Transparenz für das
Validator-Review. Er wurde vor Kenntnis des Werts 2026 notiert.
