###############################################################################
# jahr-2026-temperatur.R
#
# Umsetzung des SAP "Wie ungewoehnlich war das Jahresmittel der Lufttemperatur
# 2026 in Deutschland - Rekord, Ausreisser oder im Rahmen des Messtrends?"
#   SAP-Datei : SAP_jahr-2026-temperatur.md
#   SAP-Stand : v1.0, Status "final", eingefroren 29.12.2026
#               (Commit b254bc2, Commit-Zeit 2026-12-29T06:45:01Z)
#
# Software (SAP 10): R 4.3.3; Pakete stats, lmtest, sandwich, forecast, ggplot2
#
# Datenquelle (SAP 3): Deutscher Wetterdienst (DWD), Climate Data Center,
#   Gebietsmittel Deutschland, Lufttemperatur, Jahresmittel
#   https://opendata.dwd.de/climate_environment/CDC/regional_averages_DE/annual/air_temperature_mean/regional_averages_tm_year.txt
#   Pfad am 29.12.2026 per Verzeichnislisting bestaetigt.
#   Abruf (UTC)      : 2026-12-29T07:00:17Z
#   Dateistand       : Last-Modified 03.12.2026 14:00:12 GMT; Kopfzeile
#                      "erstellt am: 20261202"; 26777 Byte
#   SHA256           : 2a78539d5fa17a1e96e50521af2f4fdcab201c57250e5af76e946935b1bb9ace
#   Lizenz           : DWD Open Data, Quellenangabe "Deutscher Wetterdienst"
#
# Wert 2026 (SAP 3, Rueckfrage 1 beantwortet): Primaerwert (A) = vorlaeufiger
#   Wert aus der DWD-Pressemitteilung "Deutschlandwetter im Jahr 2026";
#   CDC-Datei-Wert (B) = Sensitivitaet S3.
#   Stand 29.12.2026, 07:01 UTC (nach Einfrieren): PM noch nicht
#   veroeffentlicht (rohdaten/dwd_presse_uebersicht_20261229.html).
#   PM "Deutschlandwetter im Jahr 2026" vom 30.12.2026 (nur Datum, keine
#   Uhrzeit), abgerufen 2026-12-30T11:01:02Z, gespeichert als
#   rohdaten/dwd_pm_jahr2026_20261230.html (SHA256 71d2db99dcbf8ae933f41f0776fb
#   35292fdb0de5c38591fc588dd50cebb620c0); Uebersicht 30.12.2026 ebenfalls in
#   rohdaten/. Primaerwert T_2026 = 10,4 degC (Genauigkeit 0,1 K).
#   CDC-Datei am 2026-12-30T11:02:17Z erneut geprueft: unveraendert (gleicher
#   SHA256, Stand 03.12.2026), enthaelt 2026 nicht -> S3 noch nicht verfuegbar.
#   Modus VOLLSTAENDIG (der Vorbereitungsmodus greift nur bei T2026 = NA).
#
# ---------------------------------------------------------------------------
# Abweichung vom SAP - Rueckfrage an Mensch / Implementierungsdetails
# (ausfuehrlich in Abweichungsprotokoll_jahr-2026-temperatur.md)
#   P1 (Post-hoc, entschieden durch Daniel Saure, 29.12.2026, vor Kenntnis
#      des Werts 2026): SAP 2/E1 - "Vergleich in der Genauigkeit der Quelle".
#      Liegt T_2026 nur auf 0,1 K vor, werden fuer Rang (E1, E2, S2) ALLE
#      Vergleichsjahre ebenfalls auf 0,1 K gerundet. Bindungen -> "min".
#   P2 (Implementierungsdetail): SAP 5.2 Cook's Distance ohne Schwelle;
#      Kennzeichnung bei D > 4/n (Konvention).
#   P3 (Implementierungsdetail): SAP 5.3 Newey-West ohne Lag-Vorgabe;
#      sandwich::NeweyWest mit Standardeinstellungen (automatische Bandbreite,
#      prewhite = TRUE).
#   P4 (Post-hoc-Klarstellung gemaess SAP-Wortlaut "ARIMA mit Drift",
#      entschieden durch Daniel Saure, 29.12.2026, vor Kenntnis des Werts
#      2026): auto.arima (Standard) bestimmt die Ordnung; enthaelt das gewaehlte
#      Modell keine Drift, wird Arima(gleiche Ordnung, include.drift = TRUE)
#      auf 1971-2025 gefittet und fuer das S4-PI verwendet. Die auto.arima-
#      Wahl ohne Drift steht nur nachrichtlich im run_log.
#   P5 (Implementierungsdetail): Integritaets-Check (b) - die DWD-Angaben zu
#      den Abweichungen ggue. 1961-1990/1991-2020 werden aus der
#      Pressemitteilung uebernommen (dort gerundet auf 0,1 K).
#   P6 (Ablauf): Vorbereitungslauf erzeugt grafik1_vorbereitung.png ohne 2026.
#   P7/P8 (nur Dokumentation): Shapiro-Wilk der Referenzjahre (E2) und
#      Ljung-Box der ARIMA-Residuen (S4) zusaetzlich im run_log.
#   P9 (Abweichung vom SAP, nach Kenntnis T_2026; entschieden durch Daniel
#      Saure 30./31.12.2026): Integritaets-Check (c) nicht exakt
#      durchfuehrbar, PM nennt nur "zu den zehn waermsten Jahren";
#      Teilpruefung Rang <= 10 mit Stopp-Regel.
#   P10 (Abweichung vom SAP, nach Kenntnis T_2026 festgestellt; entschieden
#      durch Daniel Saure 30./31.12.2026, Rangangabe korrigiert 31.12.2026
#      nach Validator V-1: "Rang 5 oder 6"): Rundungsregel fuer P1. Code-Stand bis 29.12. rundete per
#      round(x/0.1)*0.1, was 10.45 (2018) gleitkommabedingt zu 10.4 machte.
#      Korrigiert auf kaufmaennische Rundung (DIN 1333). Der Rang E1/E2 haengt
#      davon ab; Alternativen nachrichtlich im run_log.
#   P12 (Post-hoc nach Kenntnis T_2026, Titelentscheidung Daniel Saure
#      31.12.2026): Titel ohne exakte Rangzahl - "unter den sechs waermsten
#      Jahren seit 1881" + E3-Urteil. Die SAP-Regelausgabe wird unveraendert
#      geloggt; die Entscheidung steht zusaetzlich im run_log.
#   Validator-Auflagen 31.12.2026 (V-4: G-2, G-5) umgesetzt: Grafik-Umlaute
#      und Etikett 2026; Hinweis "grobe Orientierung" an E3-Einstufung.
#      Keine Aenderung an Zahlen.
#   STAND 29.12.2026: auto.arima waehlt ARIMA(0,1,1) ohne Drift -> S4 nutzt
#      ARIMA(0,1,1) mit Drift (P4, entschieden).
###############################################################################

suppressPackageStartupMessages({
  library(stats)
  library(lmtest)
  library(sandwich)
  library(forecast)
  library(ggplot2)
})

# Arbeitsverzeichnis = Analyseordner (Skript per Rscript aus beliebigem Ort)
args_all <- commandArgs(trailingOnly = FALSE)
script_path <- sub("^--file=", "", args_all[grep("^--file=", args_all)])
if (length(script_path) == 1) setwd(dirname(normalizePath(script_path)))

dir.create("output", showWarnings = FALSE)
set.seed(20261229)  # nur der Ordnung halber; keine Zufallskomponente

###############################################################################
# KONFIGURATION PRIMAERWERT 2026 (SAP 3, Rueckfrage 1: Quelle A = DWD-PM)
###############################################################################
PM <- list(
  T2026          = 10.4,      # "voraussichtlich 10,4 Grad Celsius" (PM 30.12.2026)
  genauigkeit    = 0.1,       # Angabegenauigkeit der PM in K
  url            = "https://www.dwd.de/DE/presse/pressemitteilungen/DE/2026/20261230_deutschlandwetter_jahr2026_news.html",
  datei_rohdaten = "rohdaten/dwd_pm_jahr2026_20261230.html",
  # PM nennt nur das Datum ("Datum 30.12.2026", "Offenbach, 30. Dezember
  # 2026"), keine Uhrzeit; HTTP Last-Modified ist dynamisch (= Abrufzeit).
  # Eingetragen: fruehestmoeglicher Zeitpunkt = 30.12.2026 00:00 MEZ
  # = 2026-12-29T23:00:00Z (konservative Untergrenze).
  veroeffentlicht_utc = "2026-12-29T23:00:00Z",
  abruf_utc      = "2026-12-30T11:01:02Z",
  dwd_abw_6190   = 2.2,       # "um 2,2 Grad ueber ... 1961 bis 1990 (8,2 degC)"
  dwd_abw_9120   = 1.1,       # "um 1,1 Grad ueber dem Mittel von 1991 bis 2020 (9,3 degC)"
  dwd_rang       = NA_integer_, # PM nennt KEINEN exakten Rang (P9)
  dwd_rang_max   = 10L        # "gehoert zu den zehn waermsten Jahren seit 1881" (P9)
)
SAP_FREEZE_UTC <- as.POSIXct("2026-12-29 06:45:01", tz = "UTC")

# Nachweis der Nicht-Veroeffentlichung am 29.12.2026 (nach dem Einfrieren);
# Uebersicht vom 30.12.2026 11:01:03Z (rohdaten/dwd_presse_uebersicht_20261230.html)
# listet "30.12.2026 - Deutschlandwetter im Jahr 2026".
PM_SUCHE <- list(
  zeitpunkt_utc = "2026-12-29T07:01:19Z",
  quelle = "https://www.dwd.de/DE/presse/pressemitteilungen/pressemitteilungen_node.html",
  datei  = "rohdaten/dwd_presse_uebersicht_20261229.html",
  befund = paste("Keine Pressemitteilung 'Deutschlandwetter im Jahr 2026'",
                 "gelistet; neueste Meldung 09.12.2026 (Sommerbulletin",
                 "Alpenklima), davor 30.11.2026 (Herbst/November 2026).")
)

ROH_DATEI <- "rohdaten/regional_averages_tm_year.txt"
ROH_SHA256_ERWARTET <- "2a78539d5fa17a1e96e50521af2f4fdcab201c57250e5af76e946935b1bb9ace"
ROH_ABRUF_UTC <- "2026-12-29T07:00:17Z"
ROH_URL <- "https://opendata.dwd.de/climate_environment/CDC/regional_averages_DE/annual/air_temperature_mean/regional_averages_tm_year.txt"

###############################################################################
# Hilfsfunktionen: Log, Rundung, Rang, Einstufung
###############################################################################
LOG <- character(0)
logl <- function(...) {
  s <- paste0(...)
  LOG <<- c(LOG, s)
  cat(s, "\n", sep = "")
}
stopp <- function(msg) {
  logl("STOPP (Rueckfrage an Mensch): ", msg)
  writeLines(LOG, "output/run_log.txt")
  stop(msg, call. = FALSE)
}
fmt <- function(x, d = 1) ifelse(is.na(x), "ausstehend",
                                 formatC(round(x, d), format = "f", digits = d,
                                         decimal.mark = ","))

# Rundung auf Quellgenauigkeit, kaufmaennisch (halbe Einheit aufwaerts, DIN 1333),
# gleitkommasicher (P10). round(x/prec)*prec ergab fuer 10.45 wegen
# Gleitkommadarstellung (104.49999...) faelschlich 10.4.
rund_prec <- function(x, prec) sign(x) * floor(abs(x) / prec + 0.5 + 1e-9) * prec

# Rang absteigend (1 = waermstes), Bindungen "min" (SAP 2/E1)
rang_desc <- function(werte, ziel_index) {
  rank(-werte, ties.method = "min")[ziel_index]
}

# Einstufung z (SAP 2, Tabelle "Einstufung von z")
einstufung_z <- function(z) {
  if (is.na(z)) return("ausstehend")
  richtung <- ifelse(z >= 0, "warm", "kalt")
  a <- abs(z)
  if (a <= 1) "im Normalbereich"
  else if (a <= 2) paste0("ungewoehnlich ", richtung)
  else if (a <= 3) paste0("aussergewoehnlich (", richtung, ")")
  else paste0("extrem aussergewoehnlich (", richtung, ")")
}

# Grenznaehe z (SAP 8.4): |z| innerhalb +-0,1 um 1, 2, 3
z_grenznah <- function(z) !is.na(z) && any(abs(abs(z) - c(1, 2, 3)) <= 0.1)

logl("=== jahr-2026-temperatur.R  Lauf: ",
     format(Sys.time(), "%Y-%m-%dT%H:%M:%SZ", tz = "UTC"), " ===")
logl("R-Version: ", R.version.string)
logl("Pakete: lmtest ", as.character(packageVersion("lmtest")),
     ", sandwich ", as.character(packageVersion("sandwich")),
     ", forecast ", as.character(packageVersion("forecast")),
     ", ggplot2 ", as.character(packageVersion("ggplot2")))
logl("SAP: SAP_jahr-2026-temperatur.md v1.0 final, Einfrier-Commit b254bc2, ",
     "Commit-Zeit 2026-12-29T06:45:01Z")

###############################################################################
# SAP 3: Rohdaten einlesen, Herkunft und Integritaet
###############################################################################
logl("")
logl("--- SAP 3: Datenquelle ---")
logl("URL: ", ROH_URL)
logl("Abruf (UTC): ", ROH_ABRUF_UTC)
sha <- tryCatch(
  sub(" .*$", "", system2("sha256sum", ROH_DATEI, stdout = TRUE)),
  error = function(e) NA_character_)
logl("SHA256 (berechnet): ", sha)
logl("SHA256 (erwartet) : ", ROH_SHA256_ERWARTET)
if (is.na(sha) || sha != ROH_SHA256_ERWARTET)
  stopp("SHA256 der Rohdatei stimmt nicht mit dem dokumentierten Abruf ueberein.")
kopf <- readLines(ROH_DATEI, n = 1, warn = FALSE)
logl("Dateikopf: ", kopf)

roh <- read.table(ROH_DATEI, sep = ";", skip = 1, header = TRUE,
                  strip.white = TRUE, check.names = FALSE,
                  stringsAsFactors = FALSE)
roh <- roh[, names(roh) != ""]                 # leere Spalte durch End-";"
names(roh)[1:2] <- c("Jahr", "Typ")
if (!"Deutschland" %in% names(roh)) stopp("Spalte 'Deutschland' fehlt.")
dat <- data.frame(Jahr = as.integer(roh$Jahr),
                  T = as.numeric(roh$Deutschland))
dat <- dat[order(dat$Jahr), ]
logl("Jahre in Datei: ", min(dat$Jahr), "-", max(dat$Jahr),
     " (n = ", nrow(dat), ")")

# SAP 4: Vollstaendigkeit 1881-2025, keine Luecken, keine NA
soll <- 1881:2025
fehlend <- setdiff(soll, dat$Jahr)
if (length(fehlend) > 0)
  stopp(paste("Fehlende Jahre in der Datei:", paste(fehlend, collapse = ", ")))
if (any(duplicated(dat$Jahr))) stopp("Doppelte Jahre in der Datei.")
if (any(is.na(dat$T[dat$Jahr %in% soll]))) stopp("NA-Werte 1881-2025.")
if (any(dat$T < 4 | dat$T > 14)) stopp("Unplausible Werte (<4 oder >14 degC).")
logl("SAP 4 Vollstaendigkeit 1881-2025: OK (145 Jahre, keine Luecken, keine NA)")

# SAP 3, Wert (B): CDC-Datei 2026 (nur S3)
T2026_CDC <- if (2026 %in% dat$Jahr) dat$T[dat$Jahr == 2026] else NA_real_
logl("CDC-Datei enthaelt 2026: ", ifelse(is.na(T2026_CDC), "NEIN",
                                          paste0("JA (", T2026_CDC, " degC)")))
hist_dat <- dat[dat$Jahr %in% soll, ]   # 1881-2025

###############################################################################
# SAP 0 / 3: Primaerwert 2026 (A) und Praeregistrierungs-Status
###############################################################################
logl("")
logl("--- SAP 0 / 3: Primaerwert 2026 (Pressemitteilung) ---")
logl("PM-Suche (UTC ", PM_SUCHE$zeitpunkt_utc, "): ", PM_SUCHE$quelle)
logl("  gespeichert: ", PM_SUCHE$datei)
logl("  Befund: ", PM_SUCHE$befund)
logl("PM-Nachweis 30.12.2026: Uebersicht 2026-12-30T11:01:03Z ",
     "(rohdaten/dwd_presse_uebersicht_20261230.html) listet ",
     "'30.12.2026 - Deutschlandwetter im Jahr 2026'.")
logl("CDC-Nachpruefung 2026-12-30T11:02:17Z: Datei unveraendert (SHA256 identisch, ",
     "Last-Modified 03.12.2026), ohne 2026.")
T2026 <- PM$T2026
MODUS <- if (is.na(T2026)) "VORBEREITUNG" else "VOLLSTAENDIG"
if (MODUS == "VORBEREITUNG") {
  logl("Primaerwert T_2026 (PM): NICHT VERFUEGBAR -> Modus VORBEREITUNG.")
  logl("  Kein Ersatzwert, keine Aufsummierung von Monatswerten (Auftrag/SAP 0).")
  STATUS_PRAEREG <- paste0(
    "Praeregistriert (Methode) - Bedingung SAP 0 bisher erfuellt: Einfrieren ",
    "06:45:01 UTC am 29.12.2026; die DWD-Jahresbilanz 2026 war beim Abruf ",
    PM_SUCHE$zeitpunkt_utc, " (nach dem Einfrieren) noch nicht veroeffentlicht. ",
    "Endgueltige Bestaetigung mit Veroeffentlichungszeit der PM im Volllauf.")
} else {
  logl("Primaerwert T_2026 (PM): ", T2026, " degC, Genauigkeit ", PM$genauigkeit, " K")
  logl("  URL: ", PM$url, " ; Rohdatei: ", PM$datei_rohdaten)
  logl("  PM nennt nur Datum 30.12.2026 (keine Uhrzeit); eingetragen fruehestmoeglicher ",
       "Zeitpunkt 30.12.2026 00:00 MEZ.")
  logl("  Veroeffentlicht (UTC, fruehestens): ", PM$veroeffentlicht_utc,
       " ; Abruf (UTC): ", PM$abruf_utc)
  pm_zeit <- as.POSIXct(PM$veroeffentlicht_utc, format = "%Y-%m-%dT%H:%M:%SZ", tz = "UTC")
  if (is.na(pm_zeit)) stopp("Veroeffentlichungszeit der PM nicht angegeben/parsebar.")
  if (pm_zeit > SAP_FREEZE_UTC) {
    STATUS_PRAEREG <- paste0("Praeregistriert (Methode): PM veroeffentlicht ",
                             PM$veroeffentlicht_utc, ", nach Einfrieren 2026-12-29T06:45:01Z.")
  } else {
    STATUS_PRAEREG <- paste0("Exploratorisch (retrospektiv): PM veroeffentlicht ",
                             PM$veroeffentlicht_utc, ", VOR Einfrieren 2026-12-29T06:45:01Z ",
                             "(SAP 0). Methode unveraendert.")
  }
}
logl("Status Praeregistrierung: ", STATUS_PRAEREG)

###############################################################################
# SAP 3: Integritaets-Checks (a)-(c) mit Stopp-Regel
###############################################################################
logl("")
logl("--- SAP 3: Integritaets-Checks ---")
ref_mean <- function(a, b) mean(hist_dat$T[hist_dat$Jahr %in% a:b])
ref_sd   <- function(a, b) sd(hist_dat$T[hist_dat$Jahr %in% a:b])

# (a) CDC vs. PM innerhalb +-0,1 K
if (!is.na(T2026) && !is.na(T2026_CDC)) {
  d_a <- T2026_CDC - T2026
  logl("(a) CDC - PM = ", round(d_a, 3), " K")
  if (abs(d_a) > 0.1 + 1e-9) stopp("Integritaets-Check (a): |CDC - PM| > 0,1 K.")
  logl("(a) OK")
} else {
  logl("(a) nicht anwendbar (", ifelse(is.na(T2026), "PM-Wert fehlt", "CDC-Wert 2026 fehlt"), ")")
}
# (b) Abweichungen ggue. 1961-1990 / 1991-2020 reproduzieren DWD-Angaben +-0,1 K
if (!is.na(T2026) && !is.na(PM$dwd_abw_6190) && !is.na(PM$dwd_abw_9120)) {
  b1 <- T2026 - ref_mean(1961, 1990); b2 <- T2026 - ref_mean(1991, 2020)
  logl("(b) berechnet ggue. 1961-1990: ", round(b1, 2), " K (DWD: ", PM$dwd_abw_6190, ")")
  logl("(b) berechnet ggue. 1991-2020: ", round(b2, 2), " K (DWD: ", PM$dwd_abw_9120, ")")
  if (abs(b1 - PM$dwd_abw_6190) > 0.1 + 1e-9 || abs(b2 - PM$dwd_abw_9120) > 0.1 + 1e-9)
    stopp("Integritaets-Check (b): Abweichung > 0,1 K zu den DWD-Angaben.")
  logl("(b) OK")
} else {
  logl("(b) ausstehend (PM mit DWD-Abweichungsangaben liegt nicht vor)")
}
# (c) Rang laut Datei = Rang laut DWD  -> nach Berechnung E1 (unten)

###############################################################################
# SAP 2 / 5.1: Referenzwerte (E2 R1, R2; S2 R0)
###############################################################################
logl("")
logl("--- SAP 2 E2 / SAP 6 S2: Referenzperioden ---")
rahmen <- data.frame(
  Rahmen = c("R1", "R2", "R0 (S2)"),
  von = c(1961, 1991, 1881), bis = c(1990, 2020, 1910))
rahmen$n <- mapply(function(a, b) sum(hist_dat$Jahr %in% a:b), rahmen$von, rahmen$bis)
rahmen$Mittel <- mapply(ref_mean, rahmen$von, rahmen$bis)
rahmen$SD     <- mapply(ref_sd,   rahmen$von, rahmen$bis)
for (i in seq_len(nrow(rahmen))) {
  if (rahmen$n[i] != 30) stopp(paste("Referenz", rahmen$Rahmen[i], "hat nicht 30 Jahre."))
  logl(rahmen$Rahmen[i], " ", rahmen$von[i], "-", rahmen$bis[i], ": n = ", rahmen$n[i],
       ", Mittel = ", round(rahmen$Mittel[i], 3), " degC, SD = ", round(rahmen$SD[i], 3), " K")
}
write.csv(transform(rahmen, Mittel = round(Mittel, 3), SD = round(SD, 3)),
          "output/referenzwerte.csv", row.names = FALSE)

# Kennzahlen eines Rahmens fuer einen gegebenen 2026-Wert
kennzahlen_rahmen <- function(t26, prec, von, bis) {
  if (is.na(t26)) return(list(abw = NA, z = NA, rang = NA))
  ref <- hist_dat$T[hist_dat$Jahr %in% von:bis]
  m <- mean(ref); s <- sd(ref)
  ref_cmp <- if (!is.na(prec)) rund_prec(ref, prec) else ref   # P1, P10
  list(abw = t26 - m, z = (t26 - m) / s,
       rang = rang_desc(c(ref_cmp, t26), 31))
}

###############################################################################
# SAP 2 E1: Rang und Rekordabstand
###############################################################################
logl("")
logl("--- SAP 2 E1: Rang und Rekordabstand ---")
max_idx <- which.max(hist_dat$T)
MAX_T <- hist_dat$T[max_idx]; MAX_JAHR <- hist_dat$Jahr[max_idx]
logl("Bisheriger Hoechstwert 1881-2025: ", MAX_T, " degC (", MAX_JAHR, ")")
top5 <- head(hist_dat[order(-hist_dat$T), ], 5)
logl("Top 5 1881-2025: ", paste0(top5$Jahr, " (", top5$T, ")", collapse = ", "))

e1 <- function(t26, prec) {
  if (is.na(t26)) return(list(rang = NA, delta = NA, begriff = "ausstehend"))
  hist_cmp <- if (!is.na(prec)) rund_prec(hist_dat$T, prec) else hist_dat$T
  max_cmp  <- if (!is.na(prec)) rund_prec(MAX_T, prec) else MAX_T
  rang <- rang_desc(c(hist_cmp, t26), length(hist_cmp) + 1)
  delta <- t26 - max_cmp
  begriff <- if (rang == 1 && delta > 1e-9) "Rekord"
             else if (abs(delta) < 1e-9) "gleichauf mit dem bisherigen Rekord"
             else paste0("Rang ", rang)
  list(rang = rang, delta = delta, begriff = begriff)
}
E1 <- e1(T2026, PM$genauigkeit)
logl("E1 Rang 2026 (1881-2026, n = 146): ", ifelse(is.na(E1$rang), "ausstehend", E1$rang))
logl("E1 Delta = T2026 - max(1881-2025): ", fmt(E1$delta, 2), " K; Begriff: ", E1$begriff)
if (!is.na(E1$delta) && abs(E1$delta) <= 0.1 + 1e-9)
  logl("E1 SAP 8.4: |Delta| <= 0,1 K -> Vorlaeufigkeit ausdruecklich nennen.")

# Integritaets-Check (c)
if (!is.na(E1$rang) && !is.na(PM$dwd_rang)) {
  logl("(c) Rang Datei = ", E1$rang, ", Rang DWD = ", PM$dwd_rang)
  if (E1$rang != PM$dwd_rang) stopp("Integritaets-Check (c): Rang weicht von DWD-Angabe ab.")
  logl("(c) OK")
} else if (!is.na(E1$rang) && !is.null(PM$dwd_rang_max) && !is.na(PM$dwd_rang_max)) {
  # P9 (Abweichung vom SAP - Rueckfrage an Mensch): PM nennt keinen exakten
  # Rang, nur "zu den zehn waermsten Jahren". Exakter Abgleich nicht moeglich;
  # Teilpruefung: Rang laut Datei <= DWD-Obergrenze, sonst Stopp.
  logl("(c) DWD nennt keinen exakten Rang, nur Obergrenze ", PM$dwd_rang_max,
       " -> Teilpruefung (P9): Rang Datei = ", E1$rang)
  if (E1$rang > PM$dwd_rang_max) stopp("Integritaets-Check (c, Teilpruefung): Rang > DWD-Obergrenze.")
  logl("(c) Teilpruefung OK; exakter Abgleich nicht moeglich (Rueckfrage P9)")
} else {
  logl("(c) ausstehend (PM mit DWD-Rang liegt nicht vor)")
}

# P10 nachrichtlich (Rueckfrage an Mensch): Rang 2026 unter Rundungskonventionen.
# Nicht Teil der Estimands; nur Transparenz, weil der Rang davon abhaengt.
if (!is.na(T2026)) {
  r_halbauf <- rang_desc(c(rund_prec(hist_dat$T, 0.1), T2026), nrow(hist_dat) + 1)
  r_rbase   <- rang_desc(c(round(hist_dat$T / 0.1) * 0.1, T2026), nrow(hist_dat) + 1)
  r_ungerund <- rang_desc(c(hist_dat$T, T2026), nrow(hist_dat) + 1)
  logl("P10 nachrichtlich: Rang E1 bei kaufmaennischer Rundung (primaer) = ", r_halbauf,
       "; bei round(x/0.1)*0.1 (Code-Stand vor 30.12.) = ", r_rbase,
       "; ohne Rundung der Vergleichsjahre = ", r_ungerund)
  for (i in 1:2) {
    ref <- hist_dat$T[hist_dat$Jahr %in% rahmen$von[i]:rahmen$bis[i]]
    logl("P10 nachrichtlich: Rang E2 ", rahmen$Rahmen[i], " unter 31: kaufmaennisch = ",
         rang_desc(c(rund_prec(ref, 0.1), T2026), 31), "; round(x/0.1)*0.1 = ",
         rang_desc(c(round(ref / 0.1) * 0.1, T2026), 31), "; ungerundet = ",
         rang_desc(c(ref, T2026), 31))
  }
  # V-1: Spanne der mit der PM-Angabe vereinbaren Raenge (wahrer Wert in
  # [T2026 - prec/2; T2026 + prec/2), Vergleichsjahre ungerundet)
  t_lo <- T2026 - PM$genauigkeit / 2; t_hi <- T2026 + PM$genauigkeit / 2 - 1e-6
  r_lo <- rang_desc(c(hist_dat$T, t_hi), nrow(hist_dat) + 1)
  r_hi <- rang_desc(c(hist_dat$T, t_lo), nrow(hist_dat) + 1)
  logl("P10/V-1: Mit der PM-Angabe ", T2026, " (also ", t_lo, " <= T < ",
       T2026 + PM$genauigkeit / 2, ") vereinbare Raenge (ungerundete Vergleichsjahre): ",
       r_lo, " bis ", r_hi, ". Rang 4 ist ausgeschlossen (2018 = 10.45 liegt sicher darueber).")
  logl("P10/V-1 Rangangabe (Entscheidung Daniel Saure 31.12.2026): Rang ", r_lo,
       " oder ", r_hi, " (gleichauf mit 2020 bei kaufmaennischer Rundung)")
  nah <- hist_dat[abs(hist_dat$T - T2026) <= 0.1 + 1e-9, ]
  logl("P10 Vergleichsjahre innerhalb +-0,1 K von T2026: ",
       paste0(nah$Jahr, " (", nah$T, ")", collapse = ", "))
}

###############################################################################
# SAP 2 E2: Abweichung ggue. Klimanormalperioden R1, R2
###############################################################################
logl("")
logl("--- SAP 2 E2: R1 1961-1990, R2 1991-2020 ---")
E2 <- lapply(1:2, function(i)
  kennzahlen_rahmen(T2026, PM$genauigkeit, rahmen$von[i], rahmen$bis[i]))
for (i in 1:2) {
  logl(rahmen$Rahmen[i], ": Abweichung = ", fmt(E2[[i]]$abw, 2), " K, z = ",
       fmt(E2[[i]]$z, 2), ", Rang unter 31 = ",
       ifelse(is.na(E2[[i]]$rang), "ausstehend", E2[[i]]$rang),
       ", Einstufung: ", einstufung_z(E2[[i]]$z))
  if (z_grenznah(E2[[i]]$z)) logl("  SAP 8.4: z grenznah (+-0,1 um 1/2/3).")
}

###############################################################################
# SAP 2 E3 / 5.1: OLS T ~ Jahr, Fit 1971-2025, Prognose 2026 mit 95%-PI
###############################################################################
logl("")
logl("--- SAP 2 E3: OLS 1971-2025, 95%-Prognoseintervall 2026 ---")
trend_fit <- function(von, bis) {
  d <- hist_dat[hist_dat$Jahr >= von & hist_dat$Jahr <= bis, ]
  m <- lm(T ~ Jahr, data = d)
  p <- predict(m, newdata = data.frame(Jahr = 2026), interval = "prediction",
               level = 0.95, se.fit = TRUE)
  sigma2 <- summary(m)$sigma^2
  # Hebelwert h_2026 = se.fit^2 / sigma^2  -> Prognose-SD = sqrt(sigma2*(1+h))
  h <- as.numeric(p$se.fit^2 / sigma2)
  list(modell = m, daten = d, n = nrow(d), df = m$df.residual,
       yhat = p$fit[1, "fit"], lwr = p$fit[1, "lwr"], upr = p$fit[1, "upr"],
       sd_pred = sqrt(sigma2 * (1 + h)), h = h,
       steigung = coef(m)[["Jahr"]],
       p_steigung = summary(m)$coefficients["Jahr", 4])
}
bewertung <- function(tf, t26) {
  if (is.na(t26)) return(list(diff = NA, z = NA, im_pi = NA, urteil = "ausstehend",
                              grenznah = NA))
  diff <- t26 - tf$yhat
  z <- diff / tf$sd_pred
  im_pi <- (t26 >= tf$lwr) && (t26 <= tf$upr)          # Grenzwert = im PI
  urteil <- if (im_pi) "im Rahmen des Messtrends"
            else if (t26 > tf$upr) "Ausreisser ueber dem Trend"
            else "Ausreisser unter dem Trend"
  list(diff = diff, z = z, im_pi = im_pi, urteil = urteil,
       grenznah = min(abs(t26 - tf$lwr), abs(t26 - tf$upr)) <= 0.1 + 1e-9)
}

E3fit <- trend_fit(1971, 2025)
if (E3fit$n != 55 || E3fit$df != 53) stopp("E3-Fit: n != 55 oder df != 53.")
logl("n = ", E3fit$n, ", df = ", E3fit$df)
logl("Steigung = ", round(E3fit$steigung * 10, 3), " K/Dekade, p = ",
     signif(E3fit$p_steigung, 3), " (alpha = 0,05, zweiseitig)")
logl("yhat_2026 = ", round(E3fit$yhat, 3), " degC; 95%-PI [", round(E3fit$lwr, 3),
     "; ", round(E3fit$upr, 3), "]; h_2026 = ", round(E3fit$h, 4),
     "; Prognose-SD = ", round(E3fit$sd_pred, 3), " K")
E3 <- bewertung(E3fit, T2026)
logl("E3: T2026 - yhat = ", fmt(E3$diff, 2), " K, z = ", fmt(E3$z, 2),
     ", im PI: ", ifelse(is.na(E3$im_pi), "ausstehend", ifelse(E3$im_pi, "ja", "nein")),
     ", Urteil: ", E3$urteil, ", Einstufung z: ", einstufung_z(E3$z))
if (isTRUE(E3$grenznah)) logl("  SAP 8.4: T2026 innerhalb 0,1 K einer PI-Grenze.")
if (z_grenznah(E3$z)) logl("  SAP 8.4: z grenznah (+-0,1 um 1/2/3).")

###############################################################################
# SAP 5.2: Modellannahmen-Pruefung (E3-Modell)
###############################################################################
logl("")
logl("--- SAP 5.2: Diagnostik E3-Modell (OLS 1971-2025) ---")
m3 <- E3fit$modell; d3 <- E3fit$daten
res3 <- residuals(m3)

# Linearitaet: AIC linear vs. quadratisch (nur berichtet, kein Modellwechsel)
m3q <- lm(T ~ Jahr + I((Jahr - mean(Jahr))^2), data = d3)
aic_lin <- AIC(m3); aic_quad <- AIC(m3q)
logl("Linearitaet: AIC linear = ", round(aic_lin, 2), ", AIC quadratisch = ",
     round(aic_quad, 2), " (Differenz quad - lin = ", round(aic_quad - aic_lin, 2),
     "; nur berichtet, kein Modellwechsel)")

# Autokorrelation: Durbin-Watson
dw <- dwtest(m3, alternative = "two.sided")
logl("Durbin-Watson (zweiseitig): DW = ", round(dw$statistic, 3), ", p = ",
     signif(dw$p.value, 3), ifelse(dw$p.value < 0.05,
     " -> signifikant (alpha 0,05)", " -> nicht signifikant (alpha 0,05)"))
acf_v <- acf(res3, lag.max = 10, plot = FALSE)$acf[-1]
pacf_v <- pacf(res3, lag.max = 10, plot = FALSE)$acf
logl("ACF Residuen Lag 1-5: ", paste(round(acf_v[1:5], 3), collapse = ", "),
     " (95%-Grenze +-", round(1.96 / sqrt(length(res3)), 3), ")")
logl("PACF Residuen Lag 1-5: ", paste(round(pacf_v[1:5], 3), collapse = ", "))

# Normalitaet: Shapiro-Wilk
sw <- shapiro.test(res3)
logl("Shapiro-Wilk Residuen: W = ", round(sw$statistic, 4), ", p = ",
     signif(sw$p.value, 3), ifelse(sw$p.value < 0.05,
     " -> Normalitaet abgelehnt (alpha 0,05)", " -> nicht abgelehnt (alpha 0,05)"))

# Einfluss: Cook's Distance (Kennzeichnung D > 4/n, siehe P2)
cd <- cooks.distance(m3)
schwelle <- 4 / length(cd)
auff <- d3$Jahr[cd > schwelle]
logl("Cook's Distance: max = ", round(max(cd), 3), " (", d3$Jahr[which.max(cd)],
     "); Jahre mit D > 4/n = ", round(schwelle, 3), ": ",
     ifelse(length(auff) == 0, "keine", paste(auff, collapse = ", ")),
     " (nur Kennzeichnung, kein Ausschluss)")

# SAP 5.3: Korrektur bei Annahmenverletzung
logl("")
logl("--- SAP 5.3: Korrekturen ---")
nw_se <- sqrt(diag(NeweyWest(m3)))[["Jahr"]]
nw_ct <- coeftest(m3, vcov. = NeweyWest(m3))
ols_se <- summary(m3)$coefficients["Jahr", 2]
if (dw$p.value < 0.05) {
  logl("Autokorrelation signifikant -> Newey-West-HAC-SE fuer Steigung (berichtet):")
} else {
  logl("Autokorrelation nicht signifikant -> NW-SE nicht vorgeschrieben; zur ",
       "Vollstaendigkeit dokumentiert:")
}
logl("  Steigung ", round(E3fit$steigung * 10, 3), " K/Dekade; OLS-SE ",
     round(ols_se * 10, 4), " K/Dekade; NW-SE ", round(nw_se * 10, 4),
     " K/Dekade; NW-p = ", signif(nw_ct["Jahr", 4], 3))
NICHTNORMAL <- sw$p.value < 0.05
if (NICHTNORMAL) {
  logl("Nicht-Normalitaet: z-Einstufungen nur grobe Orientierung; empirischer ",
       "Rang von 2026 unter den Residuen 1971-2025 wird ergaenzt.")
} else {
  logl("Normalitaet nicht abgelehnt -> keine Korrektur nach SAP 5.3 erforderlich.")
}
# empirischer Rang (nur bei Nicht-Normalitaet vorgeschrieben)
rang_resid <- if (NICHTNORMAL && !is.na(T2026)) {
  r26 <- T2026 - E3fit$yhat
  rang_desc(c(res3, r26), length(res3) + 1)
} else NA
if (NICHTNORMAL) logl("Empirischer Rang Residuum 2026 unter 56: ",
                      ifelse(is.na(rang_resid), "ausstehend", rang_resid))

# Diagnostik als Datei
diag_tab <- data.frame(
  Test = c("AIC linear", "AIC quadratisch", "Durbin-Watson DW", "Durbin-Watson p",
           "Shapiro-Wilk W", "Shapiro-Wilk p", "Cook max", "Cook max Jahr",
           "Cook D>4/n Jahre", "Steigung K/Dekade", "OLS-SE K/Dekade",
           "Newey-West-SE K/Dekade", "Newey-West p", "ACF Lag1", "PACF Lag1"),
  Wert = c(round(aic_lin, 2), round(aic_quad, 2), round(dw$statistic, 3),
           signif(dw$p.value, 3), round(sw$statistic, 4), signif(sw$p.value, 3),
           round(max(cd), 3), d3$Jahr[which.max(cd)],
           ifelse(length(auff) == 0, "keine", paste(auff, collapse = " ")),
           round(E3fit$steigung * 10, 3), round(ols_se * 10, 4),
           round(nw_se * 10, 4), signif(nw_ct["Jahr", 4], 3),
           round(acf_v[1], 3), round(pacf_v[1], 3)))
write.csv(diag_tab, "output/diagnostik_E3.csv", row.names = FALSE)

# Diagnostik-Grafiken (SAP 5.2)
png("output/diagnostik_E3.png", width = 1600, height = 1200, res = 150)
op <- par(mfrow = c(2, 3))
plot(fitted(m3), res3, xlab = "Fitted (degC)", ylab = "Residuum (K)",
     main = "Residuen vs. Fitted (E3)"); abline(h = 0, lty = 2)
qqnorm(res3, main = "Q-Q-Plot Residuen (E3)"); qqline(res3)
acf(res3, lag.max = 15, main = "ACF Residuen (E3)")
pacf(res3, lag.max = 15, main = "PACF Residuen (E3)")
plot(d3$Jahr, cd, type = "h", xlab = "Jahr", ylab = "Cook's D",
     main = "Cook's Distance (E3)"); abline(h = schwelle, lty = 2)
plot(d3$Jahr, res3, type = "b", xlab = "Jahr", ylab = "Residuum (K)",
     main = "Residuen ueber Zeit (E3)"); abline(h = 0, lty = 2)
par(op); invisible(dev.off())

# SAP 5.2: Q-Q-Plot der Referenzjahre fuer E2 (R1, R2)
png("output/diagnostik_E2_qq_referenz.png", width = 1400, height = 700, res = 150)
op <- par(mfrow = c(1, 2))
for (i in 1:2) {
  r <- hist_dat$T[hist_dat$Jahr %in% rahmen$von[i]:rahmen$bis[i]]
  qqnorm(r, main = paste0("Q-Q ", rahmen$Rahmen[i], " ", rahmen$von[i], "-", rahmen$bis[i]))
  qqline(r)
  swr <- shapiro.test(r)
  logl("E2 Referenz ", rahmen$Rahmen[i], " Q-Q-Plot erstellt (ergaenzend Shapiro-Wilk ",
       "W = ", round(swr$statistic, 3), ", p = ", signif(swr$p.value, 3), ")")
}
par(op); invisible(dev.off())

###############################################################################
# SAP 6: Sensitivitaetsanalysen S1-S4
###############################################################################
logl("")
logl("--- SAP 6: Sensitivitaeten ---")
# S1: Trendfenster 1881-2025 und 1991-2025
S1a <- trend_fit(1881, 2025); S1b <- trend_fit(1991, 2025)
for (nm in c("S1a", "S1b")) {
  tf <- get(nm)
  logl(nm, " OLS ", min(tf$daten$Jahr), "-", max(tf$daten$Jahr), " (n = ", tf$n,
       ", df = ", tf$df, "): Steigung ", round(tf$steigung * 10, 3),
       " K/Dekade; yhat_2026 = ", round(tf$yhat, 3), "; 95%-PI [",
       round(tf$lwr, 3), "; ", round(tf$upr, 3), "]")
}
logl("Hinweis SAP 6: Trend 1881-2025 ist Robustheitsgrenze, keine gleichwertige ",
     "Trenderwartung (unabhaengig vom Ergebnis).")
S1a_b <- bewertung(S1a, T2026); S1b_b <- bewertung(S1b, T2026)

# S2: Referenzperiode R0 = 1881-1910
S2 <- kennzahlen_rahmen(T2026, PM$genauigkeit, 1881, 1910)
logl("S2 R0 1881-1910: Mittel ", round(rahmen$Mittel[3], 3), ", SD ",
     round(rahmen$SD[3], 3), "; Abweichung ", fmt(S2$abw, 2), " K, z = ",
     fmt(S2$z, 2), ", Rang unter 31 = ", ifelse(is.na(S2$rang), "ausstehend", S2$rang))

# S3: alternativer 2026-Wert (B = CDC-Datei; volle Dateigenauigkeit 0,01 K)
if (is.na(T2026_CDC)) {
  logl("S3 (CDC-Wert 2026): nicht verfuegbar - CDC-Datei endet mit 2025 ",
       "(Dateistand 03.12.2026). Wird nachgeholt, sobald enthalten.")
}
S3_E1 <- e1(T2026_CDC, NA)
S3_E2 <- lapply(1:2, function(i) kennzahlen_rahmen(T2026_CDC, NA, rahmen$von[i], rahmen$bis[i]))
S3_E3 <- bewertung(E3fit, T2026_CDC)

# S4: ARIMA mit Drift (forecast::auto.arima) auf 1971-2025
# P4 (Post-hoc-Klarstellung, entschieden Daniel Saure 29.12.2026, vor Kenntnis
# des Werts 2026): Ordnung aus auto.arima; Drift wird erzwungen, falls fehlend.
y_ts <- ts(d3$T, start = 1971, frequency = 1)
fit_auto <- auto.arima(y_ts)   # Standard: allowdrift = TRUE
auto_name <- trimws(capture.output(print(fit_auto))[2])
auto_drift <- "drift" %in% names(coef(fit_auto))
fc_auto <- forecast(fit_auto, h = 1, level = 95)
logl("S4 (nachrichtlich) auto.arima-Wahl 1971-2025: ", auto_name,
     "; Drift: ", ifelse(auto_drift, "ja", "nein"), "; Prognose 2026 = ",
     round(as.numeric(fc_auto$mean), 3), " degC; 95%-PI [",
     round(as.numeric(fc_auto$lower), 3), "; ", round(as.numeric(fc_auto$upper), 3),
     "] (nicht fuer S4-Bewertung verwendet, falls ohne Drift)")
if (auto_drift) {
  fit_ar <- fit_auto
} else {
  ord <- arimaorder(fit_auto)
  fit_ar <- Arima(y_ts, order = ord[1:3], include.drift = TRUE)
  logl("S4 P4: Drift erzwungen -> Arima(order = c(", paste(ord[1:3], collapse = ","),
       "), include.drift = TRUE) auf 1971-2025")
}
fc_ar <- forecast(fit_ar, h = 1, level = 95)
ar_name <- capture.output(print(fit_ar))[2]
hat_drift <- "drift" %in% names(coef(fit_ar))
logl("S4 Modell: ", trimws(ar_name), "; Drift im Modell: ",
     ifelse(hat_drift, "ja", "NEIN"))
logl("  Koeffizienten: ", paste(names(coef(fit_ar)), round(coef(fit_ar), 4),
                                sep = " = ", collapse = "; "))
S4 <- list(yhat = as.numeric(fc_ar$mean), lwr = as.numeric(fc_ar$lower),
           upr = as.numeric(fc_ar$upper))
S4$sd_pred <- (S4$upr - S4$yhat) / qnorm(0.975)
logl("S4 Prognose 2026 = ", round(S4$yhat, 3), " degC; 95%-PI [", round(S4$lwr, 3),
     "; ", round(S4$upr, 3), "]")
S4_b <- bewertung(S4, T2026)
# Ljung-Box der ARIMA-Residuen (Dokumentation)
lb <- Box.test(residuals(fit_ar), lag = 10, type = "Ljung-Box",
               fitdf = length(coef(fit_ar)) - as.integer(hat_drift))
logl("S4 Ljung-Box Residuen (lag 10): p = ", signif(lb$p.value, 3))

###############################################################################
# SAP 2: Ueberschriften-Regel
###############################################################################
logl("")
logl("--- SAP 2: Ueberschriften-Regel ---")
urteile <- c(E3 = E3$urteil, S1_1881 = S1a_b$urteil, S1_1991 = S1b_b$urteil,
             S4 = S4_b$urteil)
if (is.na(T2026)) {
  TITEL <- "ausstehend (Primaerwert 2026 fehlt)"
  logl("Titel: ", TITEL)
} else {
  teil_a <- if (E1$begriff %in% c("Rekord", "gleichauf mit dem bisherigen Rekord"))
    E1$begriff else paste0("Rang ", E1$rang, " seit 1881")
  robust <- length(unique(urteile)) == 1
  urteil_kurz <- c("im Rahmen des Messtrends" = "im Rahmen des Messtrends",
                   "Ausreisser ueber dem Trend" = "ueber dem Trend",
                   "Ausreisser unter dem Trend" = "unter dem Trend")
  TITEL <- if (robust) paste0("2026: ", teil_a, " - ", urteil_kurz[[E3$urteil]])
           else paste0("2026: ", teil_a)
  logl("Urteile E3/S1/S1/S4: ", paste(names(urteile), urteile, sep = ": ", collapse = "; "))
  logl("Trend-Urteil robust ueber S1 und S4: ", ifelse(robust, "ja", "NEIN -> nur (a) im Titel, Text nennt Modellabhaengigkeit"))
  logl("Titel nach Regel: ", TITEL)
  logl("P12 Titelentscheidung (Post-hoc, Daniel Saure 31.12.2026, nach Kenntnis ",
       "T2026): keine exakte Rangzahl im Titel; Titel: '2026: unter den sechs ",
       "waermsten Jahren seit 1881 - im Rahmen des Messtrends'. Grund: Rang 5 ",
       "oder 6 nicht aufloesbar, bis der CDC-Wert vorliegt (V-2).")
}

###############################################################################
# SAP 11: Tabellen
###############################################################################
r1 <- function(x) ifelse(is.na(x), NA, round(x, 1))
jn <- function(x) ifelse(is.na(x), "ausstehend", ifelse(x, "ja", "nein"))
tab1 <- data.frame(
  Estimand = c("E1", "E2 R1 1961-1990", "E2 R2 1991-2020", "E3 OLS 1971-2025"),
  T2026 = r1(T2026),
  Referenz_oder_yhat = c(r1(MAX_T), r1(rahmen$Mittel[1]), r1(rahmen$Mittel[2]), r1(E3fit$yhat)),
  PI_unten = c(NA, NA, NA, r1(E3fit$lwr)),
  PI_oben  = c(NA, NA, NA, r1(E3fit$upr)),
  Abweichung_K = c(r1(E1$delta), r1(E2[[1]]$abw), r1(E2[[2]]$abw), r1(E3$diff)),
  z = c(NA, r1(E2[[1]]$z), r1(E2[[2]]$z), r1(E3$z)),
  Rang = c(E1$rang, E2[[1]]$rang, E2[[2]]$rang, NA),
  Rang_von = c(146, 31, 31, NA),
  Einstufung_oder_Urteil = c(E1$begriff, einstufung_z(E2[[1]]$z),
                             einstufung_z(E2[[2]]$z),
                             paste0(E3$urteil, " | im PI: ", jn(E3$im_pi),
                                    " | z: ", einstufung_z(E3$z),
                                    if (NICHTNORMAL) paste0(" (z nur grobe Orientierung, SAP 5.3:",
                                      " Shapiro-Wilk p < 0,05; empirischer Residuenrang ",
                                      rang_resid, "/56)") else "")),
  Hinweis = c(paste0("bisheriger Hoechstwert ", MAX_JAHR,
                     if (!is.na(T2026)) paste0("; Rang ", r_lo, " oder ", r_hi, " (gleichauf mit 2020 bei ",
                       "kaufmaennischer Rundung; P10/V-1); DWD nennt keinen exakten Rang") else ""),
              "", "", "Prognose vor Kenntnis von T2026 berechnet"),
  stringsAsFactors = FALSE)
write.csv(tab1, "output/tabelle1_primaer.csv", row.names = FALSE, na = "")

zeile_s <- function(nr, var, yhat, lwr, upr, b) data.frame(
  Nr = nr, Variation = var, yhat_oder_Referenz = r1(yhat), PI_unten = r1(lwr),
  PI_oben = r1(upr), Abweichung_K = r1(b$diff), z = r1(b$z),
  Rang = NA, im_PI = jn(b$im_pi), Urteil = b$urteil, stringsAsFactors = FALSE)
tab2 <- rbind(
  zeile_s("S1", "OLS 1881-2025 (Robustheitsgrenze)", S1a$yhat, S1a$lwr, S1a$upr, S1a_b),
  zeile_s("S1", "OLS 1991-2025", S1b$yhat, S1b$lwr, S1b$upr, S1b_b),
  data.frame(Nr = "S2", Variation = "Referenz R0 1881-1910",
             yhat_oder_Referenz = r1(rahmen$Mittel[3]), PI_unten = NA, PI_oben = NA,
             Abweichung_K = r1(S2$abw), z = r1(S2$z), Rang = S2$rang, im_PI = "",
             Urteil = einstufung_z(S2$z), stringsAsFactors = FALSE),
  data.frame(Nr = "S3", Variation = "2026-Wert aus CDC-Datei (B): E1",
             yhat_oder_Referenz = r1(MAX_T), PI_unten = NA, PI_oben = NA,
             Abweichung_K = r1(S3_E1$delta), z = NA, Rang = S3_E1$rang, im_PI = "",
             Urteil = ifelse(is.na(T2026_CDC), "nicht verfuegbar (CDC ohne 2026)",
                             S3_E1$begriff), stringsAsFactors = FALSE),
  data.frame(Nr = "S3", Variation = c("2026-Wert CDC: E2 R1", "2026-Wert CDC: E2 R2"),
             yhat_oder_Referenz = r1(rahmen$Mittel[1:2]), PI_unten = NA, PI_oben = NA,
             Abweichung_K = r1(c(S3_E2[[1]]$abw, S3_E2[[2]]$abw)),
             z = r1(c(S3_E2[[1]]$z, S3_E2[[2]]$z)),
             Rang = c(S3_E2[[1]]$rang, S3_E2[[2]]$rang), im_PI = "",
             Urteil = if (is.na(T2026_CDC)) "nicht verfuegbar (CDC ohne 2026)"
                      else c(einstufung_z(S3_E2[[1]]$z), einstufung_z(S3_E2[[2]]$z)),
             stringsAsFactors = FALSE),
  zeile_s("S3", "2026-Wert CDC: E3 OLS 1971-2025", E3fit$yhat, E3fit$lwr, E3fit$upr, S3_E3),
  zeile_s("S4", paste0("ARIMA 1971-2025 (Ordnung auto.arima, mit Drift): ", trimws(ar_name)), S4$yhat, S4$lwr, S4$upr, S4_b)
)
if (is.na(T2026_CDC)) {
  tab2$Urteil[tab2$Nr == "S3"] <- "nicht verfuegbar (CDC ohne 2026)"
  tab2$im_PI[tab2$Nr == "S3"] <- ""
}
write.csv(tab2, "output/tabelle2_sensitivitaet.csv", row.names = FALSE, na = "")

###############################################################################
# SAP 11: Grafik 1
###############################################################################
band_j <- 1971:2026
band <- as.data.frame(predict(m3, newdata = data.frame(Jahr = band_j),
                              interval = "prediction", level = 0.95))
band$Jahr <- band_j
plot_dat <- hist_dat; plot_dat$typ <- "1881-2025"
if (!is.na(T2026)) plot_dat <- rbind(plot_dat, data.frame(Jahr = 2026, T = T2026,
                                                          typ = "2026 (vorlaeufig)"))
untertitel <- if (is.na(T2026)) {
  "VORBEREITUNG: Wert 2026 noch nicht veroeffentlicht - Trend 1971-2025 mit 95%-Prognoseband"
} else "OLS-Trend 1971\u20132025 mit 95-%-Prognoseband; 2026 vorl\u00e4ufig"
g <- ggplot() +
  geom_ribbon(data = band, aes(x = Jahr, ymin = lwr, ymax = upr),
              fill = "grey70", alpha = 0.5) +
  geom_line(data = band, aes(x = Jahr, y = fit), colour = "grey20", linewidth = 0.6) +
  geom_hline(yintercept = MAX_T, linewidth = 0.3, colour = "firebrick") +
  annotate("text", x = 1885, y = MAX_T + 0.12, hjust = 0, size = 3,
           colour = "firebrick",
           label = paste0("bisheriger H\u00f6chstwert ", MAX_JAHR, ": ",
                          fmt(MAX_T, 1), " \u00b0C")) +
  geom_line(data = hist_dat, aes(x = Jahr, y = T), colour = "steelblue", linewidth = 0.3) +
  geom_point(data = plot_dat[plot_dat$typ == "1881-2025", ], aes(x = Jahr, y = T),
             colour = "steelblue", size = 1) +
  labs(x = NULL, y = "Jahresmitteltemperatur Deutschland (\u00b0C)",
       title = "Jahresmittel der Lufttemperatur in Deutschland 1881\u20132026",
       subtitle = untertitel,
       caption = if (is.na(T2026)) "Quelle: Deutscher Wetterdienst (CDC, Gebietsmittel); 2026 vorlaeufig" else "Quelle: Deutscher Wetterdienst (CDC-Gebietsmittel 1881\u20132025; 2026 vorl\u00e4ufig, DWD-Pressemitteilung 30.12.2026)") +
  theme_minimal(base_size = 11)
if (!is.na(T2026)) g <- g + geom_point(data = plot_dat[plot_dat$typ != "1881-2025", ],
                                       aes(x = Jahr, y = T), colour = "darkorange",
                                       size = 3) +
  annotate("segment", x = 2026, xend = 2026, y = MAX_T + 0.38, yend = T2026 + 0.08,
           colour = "darkorange3", linewidth = 0.3) +
  annotate("text", x = 2026, y = MAX_T + 0.45, hjust = 1, size = 3.2,
           colour = "darkorange3",
           label = paste0("2026: ", fmt(T2026, 1), " \u00b0C (vorl\u00e4ufig)"))
ggsave(if (is.na(T2026)) "output/grafik1_vorbereitung.png" else "output/grafik1.png",
       g, width = 9, height = 5, dpi = 150)

###############################################################################
# Abschluss / run_log
###############################################################################
logl("")
logl("Modus: ", MODUS)
logl("Ausgaben: output/referenzwerte.csv, output/tabelle1_primaer.csv, ",
     "output/tabelle2_sensitivitaet.csv, output/diagnostik_E3.csv, ",
     "output/diagnostik_E3.png, output/diagnostik_E2_qq_referenz.png, ",
     ifelse(is.na(T2026), "output/grafik1_vorbereitung.png", "output/grafik1.png"))
logl("sessionInfo:")
for (s in capture.output(sessionInfo())) logl("  ", s)
logl("=== Lauf fehlerfrei beendet ===")
writeLines(LOG, "output/run_log.txt")
