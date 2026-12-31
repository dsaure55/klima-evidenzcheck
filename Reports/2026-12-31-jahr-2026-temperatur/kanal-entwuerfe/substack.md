**ENTWURF – nicht veröffentlicht. Freigabe durch Daniel Saure erforderlich vor Publikation.**

Klima Kompass · Evidenzcheck #?

[Hinweise für Daniel, nicht mitveröffentlichen: Fassung v2 vom 31.12.2026 nach Gate (`../gate_validierung_artikel.md`): H-1, H-2 (Text), M-1 bis M-4, G-1 bis G-5, G-7 eingearbeitet. G-6: CC BY 4.0 beibehalten (DWD Open Data steht unter CC BY 4.0, wie im Kältewinter-Artikel). H-2: GitHub-Link funktioniert erst nach Merge in main! Grundlage: Analyse `Analysen/2026-12-jahr-2026-temperatur/`, Validierungsbericht „bestanden mit Auflagen“ plus Nachtrag 1 „bestanden“ (0 kritisch). Titel nach P12 (deine Entscheidung vom 31.12.). Pflichtangaben laut Validierung: Rang 5 oder 6, DWD nennt keinen exakten Rang, Wert vorläufig, Rang E2 1991–2020 „2 oder 3“. Grafik: `assets/grafik1_jahresmittel_1881_2026.png` (identisch mit `output/grafik1.png`). Offen: Nummer „#?“; V-3 (CDC-Nachtrag im Januar, ggf. Korrekturzeile).]

# 2026: unter den sechs wärmsten Jahren seit 1881 – im Rahmen des Messtrends

*Wir haben vor der DWD-Zahl festgelegt, was wir erwarten. So ist es ausgegangen.*

Der Deutsche Wetterdienst (DWD) hat am 30. Dezember seine Jahresbilanz veröffentlicht: 2026 wird in Deutschland mit voraussichtlich 10,4 °C abschließen [1]. Unseren Analyseplan hatten wir am Vortag eingefroren, am 29. Dezember und damit mindestens rund 16 Stunden vor Erscheinen der Bilanz. Auch unsere Erwartung für 2026 stand da schon fest. Die Frage: War 2026 ein Rekord, ein Ausreißer oder ein Jahr im Trend?

## Die Ergebnisse auf einen Blick

- **Kein Rekord.** 2026 liegt auf Rang 5 oder 6 seit 1881. Rekordjahr bleibt 2024 mit 10,9 °C, also 0,5 Grad wärmer [2].
- **Gegenüber 1961–1990 extrem außergewöhnlich warm.** 2026 lag 2,2 Grad über dem damaligen Mittel von 8,2 °C. In der ganzen Periode 1961–1990 gab es kein so warmes Jahr [1, 2].
- **Gegenüber 1991–2020 ungewöhnlich warm.** Das Plus beträgt 1,1 Grad. Damit wäre 2026 dort das zweit- oder drittwärmste Jahr [1, 2].
- **Im Rahmen des Messtrends.** Gemessen am Trend 1971–2025 hatten wir 10,2 °C erwartet, mit einer Spanne von 8,9 bis 11,5 °C. 10,4 °C liegen innerhalb dieser Spanne.

## 146 Jahre im Bild

![Jahresmittel der Lufttemperatur in Deutschland 1881–2026 mit Trend 1971–2025 und Erwartungsspanne für 2026](assets/grafik1_jahresmittel_1881_2026.png)

*Jahresmittel der Lufttemperatur in Deutschland, 1881–2026. Linie: Trend 1971–2025 mit 95-%-Spanne. 2026 vorläufig. Quelle: Deutscher Wetterdienst [1, 2].*

Gemessen am Trend 1971–2025 ist es in Deutschland im Mittel um etwa 0,4 Grad pro Jahrzehnt wärmer geworden. Setzt man diese Linie fort, landet man für 2026 bei 10,2 °C. Gemessen an diesem Trend fällt 2026 nicht aus der Reihe.

Dasselbe Jahr wirkt je nach Vergleich sehr unterschiedlich. Gegenüber 1961–1990 ist es extrem außergewöhnlich, gegenüber dem Trend unauffällig. Das ist kein Widerspruch: Beide Vergleiche sind richtig, sie beantworten nur verschiedene Fragen. Der erste fragt, wie 2026 im Vergleich zum Klima der Jahre 1961 bis 1990 dasteht. Der zweite fragt, ob 2026 aus der bisherigen Entwicklung herausfällt.

Das Ergebnis hält auch in unseren Gegenproben: mit einem Trend nur über 1991–2025, mit einem Zeitreihenmodell und als äußerste Grenzprobe mit einem Trend über alle Jahre seit 1881. 2026 lag jeweils in der Erwartungsspanne. Statistische Tests zeigen allerdings, dass die Abweichungen vom Trend nicht ganz normalverteilt sind; die Spannen sind daher als Orientierung zu lesen. Eine weitere Gegenprobe mit dem endgültigen DWD-Wert folgt, sobald er vorliegt.

## Warum nur „Rang 5 oder 6“?

Die Jahre um 2026 liegen sehr dicht beieinander: 2018 hatte 10,45 °C, 2020 hatte 10,43 °C [2], 2026 voraussichtlich 10,4 °C [1]. Der DWD meldet 2026 nur auf eine Nachkommastelle. Hinter „10,4“ kann sich alles zwischen 10,35 und knapp 10,45 °C verbergen. Bleibt es bei diesem Wert, liegt 2018 davor. Ob 2026 vor oder hinter 2020 landet, entscheidet die zweite Nachkommastelle. Vergleicht man alle Jahre auf eine Nachkommastelle, liegt 2026 gleichauf mit 2020 auf Rang 5. Ändert sich der vorläufige Wert noch um ein Zehntel, wären auch Rang 3 bis 8 möglich. Der DWD selbst nennt keinen Rang, nur „zu den zehn wärmsten Jahren seit 1881“ [1].

In eigener Sache: In unserem Code steckte ein Rundungsfehler, der 2018 auf 10,4 statt auf 10,5 °C setzte. Damit hätte 2026 auf Rang 4 gestanden. Aufgefallen ist der Fehler erst, nachdem der DWD-Wert bekannt war. Wir haben ihn korrigiert, das hat 2026 einen Platz nach hinten gerückt. Die Korrektur ist offen dokumentiert und wurde unabhängig geprüft.

## Was diese Analyse nicht sagt

- **Nichts über Ursachen.** Wir messen, wie ungewöhnlich 2026 war, nicht warum.
- **Keine Klimaprognose.** Die Trendlinie ist eine statistische Fortschreibung, keine physikalische Vorhersage.
- **Nur das Jahresmittel für Deutschland.** Hitzerekorde im Juni, Rekordwerte in einzelnen Bundesländern oder Sonnenstunden [1] haben wir nicht untersucht.
- **Ein vorläufiger Wert.** Der DWD nennt 10,4 °C ausdrücklich „voraussichtlich“; auch 2025 ist noch vorläufig. Die frühen Jahrzehnte der Messreihe beruhen auf weniger Stationen. Sobald der DWD den endgültigen Wert mit zwei Nachkommastellen veröffentlicht, prüfen wir den Rang nach und melden eine Änderung hier.
- **Nicht ganz blind.** Die Monatswerte bis November waren schon öffentlich. Die Größenordnung war daher absehbar. Vorab festgelegt waren Methode und Erwartung, nicht unser Wissen über das Jahr.

## So haben wir gerechnet

Den Analyseplan haben wir am 29.12.2026 um 07:45 Uhr MEZ eingefroren, bevor der DWD seine Jahresbilanz veröffentlichte. Die Erwartung für 2026 haben wir am selben Morgen berechnet und um 08:06 Uhr MEZ im Repository festgehalten. Eine unabhängige Validierung hat Code und Ergebnisse nachgerechnet, ohne kritischen Befund. Plan, Code, Zeitstempel und Abweichungsprotokoll: https://github.com/dsaure55/klima-evidenzcheck/tree/main/Analysen/2026-12-jahr-2026-temperatur

## Quellen

[1] Deutscher Wetterdienst: Deutschlandwetter im Jahr 2026. Pressemitteilung, 30.12.2026. https://www.dwd.de/DE/presse/pressemitteilungen/DE/2026/20261230_deutschlandwetter_jahr2026_news.html

[2] Deutscher Wetterdienst, Climate Data Center: Gebietsmittel Deutschland, Jahreswerte der Lufttemperatur 1881–2025, abgerufen 29.12.2026. Lizenz CC BY 4.0. https://opendata.dwd.de/climate_environment/CDC/regional_averages_DE/annual/air_temperature_mean/

## Mehr erfahren

- Klima Kompass · Evidenzcheck: Kälte wie 2010: Wie wahrscheinlich ist so ein Spätwinter heute? [Link ergänzen]

---
Klima Kompass auch auf [Instagram](https://www.instagram.com/klima_kompass/) · [Facebook](https://www.facebook.com/profile.php?id=61595673411252) · [WhatsApp-Kanal](https://whatsapp.com/channel/0029Vb7dScK5kg74YY4ksf1j) · [Über / Impressum](https://klimaevidenzcheck.substack.com/about)
