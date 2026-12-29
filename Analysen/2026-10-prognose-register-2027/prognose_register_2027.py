#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Klima Kompass, Evidenzcheck: Prognose-Register 2027, Rechenskript.

Grundlage: SAP_prognose-register-2027.md, v1.3 final (29.12.2026),
           mit Amendment-1_V3.md (freigegeben am 29.12.2026).
Aufruf:    python prognose_register_2027.py V3 [--fallback-november]
Fassung 3 (29.12.2026): Befunde B1 bis B17 und B19 sowie N1 bis N8 aus
Validierung-Skript_V3_vorab.md bearbeitet. B18 (Ablage der CDS-Dateien) ist offen.
Entwickelt und getestet mit Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pandas 3.0.5,
statsmodels 0.15.0, matplotlib 3.11.2, xarray 2026.12.0, netCDF4 (Version im run_log).
Teil V1_V2_V4 ist noch nicht umgesetzt (eigener Lauf, SAP 0.1 und 10).

Benoetigt: Python 3, numpy, scipy, pandas, statsmodels, matplotlib, xarray, netCDF4.
xarray/netCDF4 stehen nicht in der Paketliste von SAP 10. Sie werden nur zum
Einlesen der CDS-Dateien gebraucht (SAP 10 erlaubt das mit Vermerk im run_log).

Rohdateien (unveraendert, SAP 3.5) in rohdaten/V3/:
  c3s_offset.csv        Spalten monat,offset,fundstelle: Abstand 1991-2020 zu 1850-1900
                        je Kalendermonat, uebertragen aus der C3S-Methodikseite.
                        Zwoelf gleiche Werte entsprechen einem konstanten Abstand.
  era5_t2m_*.nc         CDS "ERA5 monthly averaged data on single levels", 2m temperature,
                        1979-01 bis 2026-12 (SAP 3.3, zweiter Weg)
  c3s_anomalie_ref1991-2020.csv   Datendatei zum C3S-Bulletin. Reicht sie bis Dezember 2026,
                        ist sie die Rechenreihe (SAP 3.3, erster Weg). Sonst ist sie Pflicht
                        fuer den Abgleich mit der CDS-Reihe (Amendment 1, A2.3).
  owid_monthly-temperature-anomalies.csv   Kreuzpruefung (SAP 3.3), Referenz 1991-2020
  quellen.csv           Spalten datei,quelle,zugriff,datenstand,lizenz,vorlaeufig

Umsetzungsfestlegungen, wo der SAP Spielraum laesst (vom validator zu pruefen):
  U1 Anpassung an nicht gerundete Anomalien, sofern die Quelle sie liefert. Gerundet
     wird erst der Wert ueber vorindustriell (SAP 2.3, Schritt 3).
  U2 Exakte Maximum-Likelihood (statsmodels SARIMAX mit Konstante und Trend als
     Regressoren; Optimierer lbfgs, sonst nm, sonst powell). Zeit intern zentriert und in Dekaden, das aendert das Modell nicht.
     Zweiter Lauf mit nm ab dem Optimum; es zaehlt der Punkt mit der hoeheren Likelihood.
     Kovarianz der Schaetzer: beobachtete Informationsmatrix (cov_type="oim").
  U3 log sigma: Kovarianz aus der von sigma^2 per Delta-Methode.
  U4 Startwert = Residuum bei den ML-Schaetzwerten, in allen Pfaden gleich (SAP 2.3, 2).
  U5 AR(2) und ARMA(1,1): Verwerfungsregel sinngemaess, nicht stationaere Ziehungen
     werden neu gezogen. ARMA(1,1) startet zusaetzlich mit der letzten Innovation.
  U6 Ljung-Box mit Abzug der Zahl der ARMA-Parameter von den Freiheitsgraden.
  U7 Der Ueberdeckungs-Rueckblick (SAP 5.2) zieht nach allen S3-Simulationen aus
     demselben Generator und veraendert deshalb keine Vorhersage.
  U8 Beobachtete Monate (naive Referenz, Rueckblick): veroeffentlichter Wert aus der
     Bulletin-Datei, sonst Anomalie plus Abstand. Auf vier Stellen gerundete Werte werden
     kaufmaennisch auf zwei Stellen gerundet (1,5050 wird 1,51).
"""
import argparse, glob, hashlib, os, platform, subprocess, sys, warnings
from datetime import date
import numpy as np
import pandas as pd

SEED, B = 20261022, 100_000                    # SAP 2.3, 5.4, 10
SCHWELLE = 150                                 # 1,50 Grad in Hundertsteln
BASIS = os.path.dirname(os.path.abspath(__file__))
ROH, OUT = os.path.join(BASIS, "rohdaten", "V3"), os.path.join(BASIS, "output")
LETZTER = pd.Period("2026-12", "M")
FALLBACK_AB = date(2027, 1, 12)                # SAP 0.1, Amendment 1 A2.5
C3S_CSV, OWID_CSV = "c3s_anomalie_ref1991-2020.csv", "owid_monthly-temperature-anomalies.csv"
OFFSET_A1 = [.96, .96, .95, .91, .87, .83, .80, .80, .81, .85, .89, .93]   # Amendment 1, A1
log = []


class Stopp(Exception):
    pass


def heute():
    return date.today()


def L(text):
    """Nur Inhalte, die SAP 0.1 fuer run_log.txt aufzaehlt. Nie Vorhersagewerte."""
    print(text)
    log.append(text)


def stopp(text):
    raise Stopp(text)


def log_schreiben():
    with open(os.path.join(BASIS, "run_log.txt"), "a", encoding="utf-8") as f:
        f.write(f"\n===== Teil V3, Lauf vom {heute():%d.%m.%Y} =====\n" + "\n".join(log) + "\n")


# ------------------------------------------------------------------ Daten (SAP 3.3)
def lies_csv(name):
    """Komma oder Semikolon, UTF-8 (mit/ohne BOM) oder cp1252, damit Excel-Dateien lesbar sind."""
    pfad = os.path.join(ROH, name)
    for kodierung in ("utf-8-sig", "cp1252"):
        try:
            with open(pfad, encoding=kodierung) as f:
                kopf = f.readline()
            return pd.read_csv(pfad, encoding=kodierung, sep=";" if ";" in kopf else ",",
                               dtype={"offset": str} if name == "c3s_offset.csv" else None)
        except UnicodeDecodeError:
            continue


def lade_offset():
    d = lies_csv("c3s_offset.csv")
    if not {"monat", "offset", "fundstelle"} <= set(d.columns):
        stopp("c3s_offset.csv braucht die Spalten monat, offset, fundstelle.")
    if sorted(d.monat) != list(range(1, 13)) or d.offset.isna().any():
        stopp("c3s_offset.csv braucht genau einen Wert je Kalendermonat.")
    d = d.sort_values("monat")
    d["offset"] = pd.to_numeric(d.offset.str.replace(",", "."), errors="coerce")
    if not np.allclose(d.offset.to_numpy(float), OFFSET_A1, atol=1e-9):
        stopp("c3s_offset.csv weicht von den Werten in Amendment 1 (A1) ab. Quelle und Datei pruefen.")
    L("C3S-Offset je Monat (Definitionsgroesse): "
      + ", ".join(f"{m}: {o:.2f}" for m, o in zip(d.monat, d.offset)))
    L(f"Fundstelle Offset: {d.fundstelle.iloc[0]}")
    return d.set_index("monat").offset


def lade_netcdf(dateien):
    import xarray as xr
    teile = []
    for f in dateien:
        with xr.open_dataset(f) as ds:
            zeit = "valid_time" if "valid_time" in ds.dims else "time"
            # Sperre 1: 2027 wird verworfen, bevor Werte gelesen werden
            ds = ds.isel({zeit: np.flatnonzero(ds[zeit].values < np.datetime64("2027-01-01"))})
            t = ds["t2m"]
            if "expver" in t.dims:             # ERA5 und ERA5T getrennt abgelegt: je Monat genau eine Fassung
                belegt = t.notnull().any(["latitude", "longitude"]).sum("expver")
                if int(belegt.max()) > 1:
                    stopp(f"{os.path.basename(f)}: Monate mit zwei expver-Fassungen.")
                t = t.max("expver")
            t = t.squeeze([k for k in t.dims if k not in (zeit, "latitude", "longitude") and t.sizes[k] == 1])
            if set(t.dims) != {zeit, "latitude", "longitude"}:
                stopp(f"{os.path.basename(f)}: unerwartete Dimensionen {t.dims}")
            if t.sizes["longitude"] * abs(float(t.longitude[1] - t.longitude[0])) < 359.9 \
                    or float(t.latitude.max()) < 89 or float(t.latitude.min()) > -89:
                stopp(f"{os.path.basename(f)} deckt nicht den ganzen Globus ab.")
            for i in range(t.sizes[zeit]):      # monatsweise, haelt den Speicherbedarf klein
                feld = t.isel({zeit: i}).astype("float64").load()
                if bool(feld.isnull().any()):
                    stopp(f"{os.path.basename(f)}: fehlende Gitterwerte in {pd.Period(t[zeit].values[i], 'M')}")
                m = feld.weighted(np.cos(np.deg2rad(feld.latitude))).mean(["latitude", "longitude"])
                teile.append((pd.Period(t[zeit].values[i], "M"), float(m) - 273.15))
    s = pd.Series(dict(teile)).sort_index()
    if len(s) != len(teile):
        stopp("Monate kommen in den CDS-Dateien doppelt vor.")
    ref = s[(s.index.year >= 1991) & (s.index.year <= 2020)]
    if len(ref) != 360:
        stopp("Referenzperiode 1991-2020 unvollstaendig.")
    return s - ref.groupby(ref.index.month).mean().reindex(s.index.month).to_numpy()


def lade_c3s_csv(pfad, offset):
    """Gibt Anomalie 1991-2020 und veroeffentlichten Wert ueber vorindustriell (oder None) zurueck."""
    d = pd.read_csv(pfad, comment="#")
    d.columns = [str(c).strip().lower() for c in d.columns]
    werte = [c for c in d.columns if c == "anom_1991_2020"]   # Spaltenname der Bulletin-Datei (Stand 11/2026)
    zeit = [c for c in d.columns if c in ("month", "date", "time")]
    if len(werte) != 1 or len(zeit) != 1:
        stopp(f"Spalten in {os.path.basename(pfad)} nicht eindeutig ({len(d.columns)} Spalten). Kopfzeile pruefen.")
    idx = pd.PeriodIndex(pd.to_datetime(d[zeit[0]]), freq="M")
    d.index = idx
    d = d[d.index <= LETZTER].sort_index()     # Sperre 1
    if d.index.duplicated().any():
        stopp(f"Monate in {os.path.basename(pfad)} doppelt.")
    o = d.offset_1850_1900.dropna() if "offset_1850_1900" in d.columns else []
    if len(o) == 0:
        L("Abstand je Monat gegen die C3S-Datendatei: nicht geprueft, Spalte offset_1850_1900 fehlt oder ist leer")
    else:
        if (abs(o.to_numpy(float) - offset.reindex(o.index.month).to_numpy()) > 0.0051).any():
            stopp("Abstand in der C3S-Datendatei weicht von Amendment 1 (A1) ab (Definitionswechsel?).")
        L("Abstand je Monat gegen Spalte offset_1850_1900 der C3S-Datendatei: bestanden")
    vi = d["anom_1850_1900"].astype(float) if "anom_1850_1900" in d.columns else None
    return d[werte[0]].astype(float), vi


def kreuzpruefung_owid(s):
    """SAP 3.3, 13 Nr. 7. Nur Vergleich, nie Rechengrundlage."""
    pfad = os.path.join(ROH, OWID_CSV)
    if not os.path.exists(pfad):
        L(f"Kreuzpruefung mit OWID: nicht durchgefuehrt, Grund: {OWID_CSV} fehlt")
        return
    d = pd.read_csv(pfad)
    d.columns = [str(c).strip().lower() for c in d.columns]
    zeit = [c for c in d.columns if c in ("day", "date", "month")]
    wert = [c for c in d.columns if "anomal" in c]
    if "entity" not in d.columns or len(zeit) != 1 or len(wert) != 1 or not (d.entity == "World").any():
        L(f"Kreuzpruefung mit OWID: nicht durchgefuehrt, Grund: Format unerwartet ({len(d.columns)} Spalten)")
        return
    d = d[d.entity == "World"]
    o = pd.Series(d[wert[0]].to_numpy(float), index=pd.PeriodIndex(pd.to_datetime(d[zeit[0]]), freq="M"))
    o = o[o.index <= LETZTER].dropna()
    if o.index.duplicated().any():
        L("Kreuzpruefung mit OWID: nicht durchgefuehrt, Grund: Monate doppelt")
        return
    if len(s.index.intersection(o.index)) < 432 - 24:
        L("Kreuzpruefung mit OWID: nicht durchgefuehrt, Grund: zu wenige gemeinsame Monate")
        return
    abgleich("Kreuzpruefung mit OWID", s, o)


def abgleich(name, s, anderer):
    g = s.index.intersection(anderer.dropna().index)
    ab = [str(m) for m in g if abs(s[m] - anderer[m]) > 0.02]
    L(f"{name} ({len(g)} Monate bis {g.max()}, Grenze 0,02): "
      + ("bestanden" if not ab else "nicht bestanden, Monate: " + ", ".join(ab)))


def lade_daten(fallback, offset):
    ende = LETZTER - 1 if fallback else LETZTER
    csv, nc = os.path.join(ROH, C3S_CSV), sorted(glob.glob(os.path.join(ROH, "era5_t2m_*.nc")))
    s_csv, vi = lade_c3s_csv(csv, offset) if os.path.exists(csv) else (None, None)
    s_nc = lade_netcdf(nc) if nc else None
    vorhanden = [x.dropna().index.max() for x in (s_csv, s_nc) if x is not None]
    if fallback and LETZTER in vorhanden:
        stopp("Dezember 2026 liegt vor, der Fallback ist nicht zulaessig (SAP 0.1).")
    if s_csv is not None and s_csv.dropna().index.max() >= ende:
        s, weg = s_csv, "Datendatei zum C3S-Monatsbulletin"
    elif s_nc is not None:
        if s_csv is None:
            stopp(f"{C3S_CSV} fehlt (Abgleich nach Amendment 1, A2.3).")
        if not pd.period_range("1979-01", LETZTER - 1, freq="M").isin(s_csv.dropna().index).all():
            stopp(f"{C3S_CSV} muss 1979-01 bis 2026-11 lueckenlos enthalten (Amendment 1, A2.3).")
        s, weg, vi = s_nc, "ERA5-Globalreihe aus dem Climate Data Store, umgerechnet (SAP 3.3, Amendment 1 A2)", vi
    else:
        stopp("Dezember 2026 fehlt (Sperre 2 c)." if vorhanden and not fallback
              else "Keine Rohdaten mit ausreichendem Datenstand gefunden.")
    L(f"Gewaehlter Datenweg: {weg}")
    if not fallback and s.dropna().index.max() < LETZTER:
        stopp("Dezember 2026 fehlt (Sperre 2 c). Fallback nur nach SAP 0.1 mit --fallback-november.")
    s = s[s.index <= ende]
    soll = pd.period_range("1979-01", ende, freq="M")
    fehlend = soll.difference(s.dropna().index)
    if len(fehlend):
        stopp(f"Fehlende Monate: {', '.join(map(str, fehlend[:12]))}")
    s = s.reindex(soll)
    L(f"Integritaet: lueckenlos {soll[0]} bis {ende}: bestanden")
    if weg.startswith("ERA5"):
        abgleich("Abgleich CDS gegen C3S-Datendatei", s, s_csv)
    kreuzpruefung_owid(s)
    beob = pd.DataFrame(dict(wert=s.to_numpy() + offset.reindex(s.index.month).to_numpy(), herkunft="berechnet"), index=s.index)
    if vi is not None:                         # U8
        da = vi.reindex(s.index).notna()
        beob.loc[da, "wert"], beob.loc[da, "herkunft"] = vi.reindex(s.index)[da], "C3S-Datendatei"
    return s, ende, beob


# ------------------------------------------------------------- Modell (SAP 2.3, 6)
def regressoren(idx, quadratisch):
    x = (np.asarray(idx.year * 12 + idx.month, float) - 2009 * 12) / 120.0
    return np.column_stack([np.ones_like(x), x] + ([x**2] if quadratisch else []))


def anpassen(s, start, p=1, q=0, quadratisch=False):
    from statsmodels.tsa.statespace.sarimax import SARIMAX
    y = s[s.index >= pd.Period(start, "M")]
    X = regressoren(y.index, quadratisch)
    modell, start_werte = SARIMAX(y.to_numpy(), exog=X, order=(p, 0, q), trend="n"), None
    def fit(verfahren, werte, **kw):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            return modell.fit(start_params=werte, disp=0, maxiter=5000, method=verfahren, cov_type="oim", **kw)
    for verfahren in ("lbfgs", "nm", "powell"):   # U2: feste Reihenfolge, erstes konvergiertes zaehlt
        r = fit(verfahren, start_werte)
        start_werte = r.params
        if r.mle_retvals["converged"]:
            break
    else:
        raise RuntimeError("Maximum Likelihood nicht konvergiert")
    r2 = fit("nm", r.params, xtol=1e-7, ftol=1e-9)
    if r2.mle_retvals["converged"] and r2.llf > r.llf:
        r, verfahren = r2, verfahren + "+nm"
    th, V = np.array(r.params, float), np.array(r.cov_params(), float)
    J = np.eye(len(th))
    J[-1, -1] = 1 / (2 * th[-1])               # U3
    s2 = th[-1]
    th[-1] = 0.5 * np.log(s2)
    k = X.shape[1]
    u = y.to_numpy() - X @ th[:k]
    if not np.all(np.isfinite(V)) or np.linalg.eigvalsh(J @ V @ J.T).min() <= 0:
        raise RuntimeError("Kovarianzmatrix der Schaetzer nicht positiv definit")
    return dict(th=th, V=J @ V @ J.T, k=k, p=p, q=q, quadratisch=quadratisch, u=u,
                e=np.asarray(r.resid)[1:], ende=y.index[-1], n=len(y), start=start, verfahren=verfahren)


def stationaer(ar):
    if ar.shape[1] == 1:
        return np.abs(ar[:, 0]) < 1
    a, b = ar[:, 0], ar[:, 1]
    return (np.abs(b) < 1) & (a + b < 1) & (b - a < 1)


def simulieren(m, offset, rng, jahr=2027, param_unsicher=True):
    k, p, q = m["k"], m["p"], m["q"]
    verworfen = 0
    if param_unsicher:
        P = rng.multivariate_normal(m["th"], m["V"], size=B, method="cholesky")
        gezogen = B
        while (schlecht := ~stationaer(P[:, k:k + p])).any():
            n = int(schlecht.sum())
            verworfen += n
            gezogen += n
            P[schlecht] = rng.multivariate_normal(m["th"], m["V"], size=n, method="cholesky")
        anteil = verworfen / gezogen
    else:
        P, anteil = np.tile(m["th"], (B, 1)), 0.0
    monate = pd.period_range(m["ende"] + 1, f"{jahr}-12", freq="M")
    X = regressoren(monate, m["quadratisch"])
    eps = rng.standard_normal((B, len(monate))) * np.exp(P[:, -1:])
    u1 = np.full(B, m["u"][-1])
    u2 = np.full(B, m["u"][-2])
    e1 = np.full(B, m["e"][-1])
    pfad = np.empty((B, len(monate)))
    for h in range(len(monate)):
        u = P[:, k] * u1 + eps[:, h]
        if p == 2:
            u = u + P[:, k + 1] * u2
        if q == 1:
            u = u + P[:, k + p] * e1
        pfad[:, h] = P[:, :k] @ X[h] + u
        u2, u1, e1 = u1, u, eps[:, h]
    zaehlt = monate.year == jahr               # im Fallback zaehlt Dezember 2026 nicht
    wert = np.rint((pfad[:, zaehlt] + offset.reindex(monate[zaehlt].month).to_numpy()) * 100)
    return wert, anteil


def auswerten(wert, streng=True):
    ueber = wert > SCHWELLE if streng else wert >= SCHWELLE
    K = ueber.sum(axis=1)
    pk = np.bincount(K, minlength=13) / len(K)
    F = np.cumsum(pk)
    qu = lambda a: int(np.argmax(F >= a - 1e-12))
    r = dict(punkt=qu(.5), l95=qu(.025), u95=qu(.975), l80=qu(.10), u80=qu(.90))
    r["ueberdeckung95"] = pk[r["l95"]:r["u95"] + 1].sum()
    r["ueberdeckung80"] = pk[r["l80"]:r["u80"] + 1].sum()
    return r, pk, ueber.mean(axis=0)


def anzahl(beob, jahr, streng=True):
    """Zaehlt beobachtete Monate (U8)."""
    y = np.rint(beob[beob.index.year == jahr].to_numpy() * 10000).astype(int)
    w = (y + 50) // 100
    return int((w > SCHWELLE).sum() if streng else (w >= SCHWELLE).sum())


# --------------------------------------------------------- Diagnostik (SAP 5.2, 5.3)
def diagnostik(m, s, offset, beob, rng, fallback):
    from scipy import stats
    from statsmodels.stats.diagnostic import acorr_ljungbox
    from statsmodels.tsa.stattools import acf, pacf
    e = m["e"]
    z = []
    lb = acorr_ljungbox(e, lags=[12, 24], model_df=1)
    for lag in (12, 24):
        z.append((f"Ljung-Box Lag {lag}, p-Wert", lb.lb_pvalue[lag]))
    z.append(("Shapiro-Wilk Innovationen, p-Wert", stats.shapiro(e).pvalue))
    z.append(("phi", m["th"][m["k"]]))
    z.append(("Abstand von phi zu 1", 1 - m["th"][m["k"]]))
    for i, (a, b) in enumerate(zip(acf(e, nlags=24)[1:], pacf(e, nlags=24)[1:]), 1):
        z += [(f"ACF Lag {i}", a), (f"PACF Lag {i}", b)]
    monat = s.index[s.index >= pd.Period(m["start"], "M")][1:].month
    for mo, v in pd.Series(e).groupby(np.asarray(monat)).mean().items():
        z.append((f"Mittlere Innovation Kalendermonat {mo}", v))
    for jahr in (2026, 2025):                  # Ueberdeckungs-Rueckblick, nur berichtet
        if jahr == 2026 and fallback:
            z.append(("Rueckblick 2026: nicht durchgefuehrt, Dezember 2026 fehlt", np.nan))
            continue
        try:
            mr = anpassen(s[s.index <= pd.Period(f"{jahr - 1}-12", "M")], "1991-01")
            r, _, _ = auswerten(simulieren(mr, offset, rng, jahr)[0])
        except (RuntimeError, np.linalg.LinAlgError) as fehler:
            z.append((f"Rueckblick {jahr}: nicht durchgefuehrt, Grund: {fehler}", np.nan))
            continue
        ist = anzahl(beob, jahr)
        z += [(f"Rueckblick {jahr}: beobachtet", ist), (f"Rueckblick {jahr}: L95", r["l95"]),
              (f"Rueckblick {jahr}: U95", r["u95"]),
              (f"Rueckblick {jahr}: im 95-%-Intervall (1 = ja)", int(r["l95"] <= ist <= r["u95"]))]
    verletzt = [t for t, p in (("Restautokorrelation (S3-c und S3-d daneben zeigen, SAP 5.3)", min(lb.lb_pvalue)),
                               ("Nicht-Normalitaet der Innovationen", z[2][1])) if p < 0.05]
    return pd.DataFrame(z, columns=["groesse", "wert"]), verletzt


def grafiken(beob, m, r, pk, fallback):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from scipy import stats
    from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
    from matplotlib.ticker import FuncFormatter
    komma = FuncFormatter(lambda x, _: f"{x:g}".replace(".", ","))

    def quelle(fig):
        fig.text(0.01, 0.01, "Quelle: Copernicus Climate Change Service (C3S), ERA5. Eigene Berechnung, Klima Kompass.",
                 fontsize=7, color="#475569")
        fig.tight_layout(rect=(0, 0.04, 1, 1))
    ziel = lambda n: os.path.join(OUT, n)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar(range(13), pk * 100, color="#2b6cb0")
    ax.set(xticks=range(13), xlabel="Anzahl Monate 2027 über 1,5 °C", ylabel="Wahrscheinlichkeit in %",
           title="Vorhersage 2027: Anzahl Monate über 1,5 °C über vorindustriell")
    ax.yaxis.set_major_formatter(komma)
    quelle(fig); fig.savefig(ziel("verteilung_V3.png"), dpi=150); plt.close(fig)

    jahre = range(1991, 2026 if fallback else 2027)
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.bar(jahre, [anzahl(beob, j) for j in jahre], color="#94a3b8", label="ERA5/C3S, gezählte Monate")
    ax.vlines(2027, r["l95"], r["u95"], color="#2b6cb0", lw=3, label="95-%-Intervall")
    ax.vlines(2027, r["l80"], r["u80"], color="#2b6cb0", lw=8, alpha=.5, label="80-%-Intervall")
    ax.plot(2027, r["punkt"], "o", color="#c2410c", label="Punktvorhersage")
    ax.set(ylim=(0, 12.5), ylabel="Anzahl Monate", title="Monate über 1,5 °C über vorindustriell: bisher gezählt und Vorhersage 2027")
    ax.legend(loc="upper left"); quelle(fig); fig.savefig(ziel("vorhersage_V3.png"), dpi=150); plt.close(fig)

    fig, ax = plt.subplots(1, 3, figsize=(13, 4))
    stats.probplot(m["e"], plot=ax[0]); plot_acf(m["e"], lags=24, ax=ax[1]); plot_pacf(m["e"], lags=24, ax=ax[2])
    ax[0].set(title="Q-Q-Diagramm der Innovationen", xlabel="Theoretische Quantile (Normalverteilung)", ylabel="Geordnete Werte in °C")
    ax[1].set(title="Autokorrelation der Innovationen", xlabel="Lag in Monaten")
    ax[2].set(title="Partielle Autokorrelation der Innovationen", xlabel="Lag in Monaten")
    for a in ax:
        a.xaxis.set_major_formatter(komma); a.yaxis.set_major_formatter(komma)
    quelle(fig); fig.savefig(ziel("diagnostik_V3.png"), dpi=150); plt.close(fig)


# --------------------------------------------------------------------- Ablauf Teil V3
def teil_v3(fallback):
    ziel = os.path.join(OUT, "register_2027_V3.csv")
    try:                                       # 0 = in Git erfasst, 1 = nicht erfasst, sonst keine Auskunft
        code = subprocess.run(["git", "ls-files", "--error-unmatch", "output/register_2027_V3.csv"],
                              cwd=BASIS, capture_output=True).returncode
    except OSError:
        code = None
    if code == 0:
        stopp("output/register_2027_V3.csv ist in Git erfasst und bleibt unveraendert (SAP 0.1).")
    if os.path.exists(ziel):
        if code != 1:
            stopp("output/register_2027_V3.csv existiert und Git gibt keine Auskunft, ob sie registriert ist.")
        if not os.environ.get("V3_NEU_RECHNEN"):
            stopp("output/register_2027_V3.csv existiert. Vor der Registrierung: V3_NEU_RECHNEN=1 setzen.")
        L("Wiederholter Lauf vor der Registrierung (V3_NEU_RECHNEN gesetzt), Ausgaben werden ersetzt.")
    elif code != 1:
        L("Hinweis: Git gibt keine Auskunft. Von Hand pruefen, dass V3 noch nicht registriert ist.")
    if fallback and heute() < FALLBACK_AB:
        stopp("Der Fallback ist erst ab dem 12.01.2027 zulaessig (SAP 0.1, Amendment 1 A2.5).")
    os.makedirs(OUT, exist_ok=True)
    import matplotlib, netCDF4, scipy, statsmodels, xarray
    versionen = (f"Python {platform.python_version()}, numpy {np.__version__}, scipy {scipy.__version__}, "
                 f"pandas {pd.__version__}, statsmodels {statsmodels.__version__}, matplotlib {matplotlib.__version__}, "
                 f"xarray {xarray.__version__}, netCDF4 {netCDF4.__version__}")
    L("SAP v1.3 final mit Amendment 1. " + versionen)
    L(f"Seed {SEED}, Generator numpy PCG64, B = {B}. Schaetzung: SARIMAX, exakte ML, lbfgs (Ersatz nm, powell), Nachlauf nm, "
      "Kovarianz aus der beobachteten Informationsmatrix (oim).")
    L("xarray und netCDF4 stehen nicht in SAP 10, sie dienen nur zum Einlesen der CDS-Dateien.")
    quellen = lies_csv("quellen.csv")
    pflicht = ["datei", "quelle", "zugriff", "datenstand", "lizenz", "vorlaeufig"]
    if not set(pflicht) <= set(quellen.columns) or quellen[pflicht].isna().any().any() or quellen.datei.duplicated().any():
        stopp("quellen.csv: jede Datei genau einmal, alle Felder ausgefuellt: " + ", ".join(pflicht))
    quellen = quellen.set_index("datei")
    summen = {}
    for f in sorted(os.listdir(ROH)):
        if f == "quellen.csv" or not os.path.isfile(os.path.join(ROH, f)):
            continue
        h = hashlib.sha256()
        with open(os.path.join(ROH, f), "rb") as fh:
            for block in iter(lambda: fh.read(1 << 20), b""):
                h.update(block)
        if f not in quellen.index:
            stopp(f"{f} fehlt in quellen.csv")
        q, summen[f] = quellen.loc[f], h.hexdigest()
        L(f"Rohdatei {f}: {q.quelle}; Zugriff {q.zugriff}; Datenstand {q.datenstand}; SHA-256 {summen[f]}")
    offset = lade_offset()
    s, ende, beob = lade_daten(fallback, offset)
    beob, herkunft = beob.wert, beob.herkunft
    L(f"Datenende: {ende}" + (" (Fallback nach SAP 0.1, Horizont 13 Monate)" if fallback else ""))

    rng = np.random.Generator(np.random.PCG64(SEED))
    m = anpassen(s, "1991-01")                 # Primaer. Scheitert sie, bricht der Lauf ab.
    L(f"Primaermodell konvergiert, Optimierer {m['verfahren']}")
    wert, verworfen = simulieren(m, offset, rng)
    r, pk, pm = auswerten(wert)
    zeilen = [dict(variante="Primaer", beschreibung="Trend 1991-01 bis Datenende, AR(1)", **r, anteil_verworfen=verworfen, status="ok")]
    varianten = [("S3-a", "Trendfenster ab 1979-01", dict(start="1979-01"), True),
                 ("S3-b", "Trendfenster ab 2001-01", dict(start="2001-01"), True),
                 ("S3-c", "AR(2)", dict(start="1991-01", p=2), True),
                 ("S3-d", "ARMA(1,1)", dict(start="1991-01", q=1), True),
                 ("S3-e", "quadratischer Trend", dict(start="1991-01", quadratisch=True), True),
                 ("S3-f", "ohne Parameterunsicherheit", dict(start="1991-01"), False)]
    for name, text, kw, unsicher in varianten:
        try:
            w, v = simulieren(anpassen(s, **kw), offset, rng, param_unsicher=unsicher)
            zeilen.append(dict(variante=name, beschreibung=text, **auswerten(w)[0], anteil_verworfen=v, status="ok"))
        except (RuntimeError, np.linalg.LinAlgError) as fehler:
            zeilen.append(dict(variante=name, beschreibung=text, status=f"nicht durchgefuehrt, Grund: {fehler}"))
    zeilen.append(dict(variante="S3-g", beschreibung="Schwelle >= 1,50", **auswerten(wert, False)[0],
                       anteil_verworfen=verworfen, status="ok"))
    diag, verletzt = diagnostik(m, s, offset, beob, rng, fallback)

    naiv = "nicht bestimmbar, Dezember 2026 fehlt" if fallback else anzahl(beob, 2026)
    register = dict(
        vorhersage="V3", registereintrag="#4",
        zielgroesse="Anzahl Monate 2027 mit globaler 2-m-Temperatur (ERA5, C3S) ueber 1,50 Grad C ueber 1850-1900",
        quelle="Copernicus Climate Change Service, ERA5", punktvorhersage=r["punkt"], L95=r["l95"], U95=r["u95"],
        L80=r["l80"], U80=r["u80"], ueberdeckung95=r["ueberdeckung95"], ueberdeckung80=r["ueberdeckung80"],
        naive_referenz=naiv, bewertungsregel="getroffen, wenn L95 <= Y <= U95", stichtag="31.01.2028",
        datenende=str(ende), rechendatum=f"{heute():%d.%m.%Y}",
        datenstand="; ".join(f"{i}: {q.datenstand}, Zugriff {q.zugriff}" for i, q in quellen.iterrows()),
        vorlaeufig="; ".join(f"{i}: {q.vorlaeufig}" for i, q in quellen.iterrows()),
        lizenz="; ".join(f"{i}: {q.lizenz}" for i, q in quellen.iterrows()),
        annahmenverletzung="; ".join(verletzt) or "keine",
        commit="Hash des Registrierungs-Commits, der diese Datei enthaelt",
        erste_beobachtung="C3S-Monatswert Januar 2027")
    register.update({f"sha256 {f}": h for f, h in summen.items()})
    register.update({f"P(K={k})": p for k, p in enumerate(pk)})
    register.update({f"P(Monat {i:02d}/2027 ueber 1,50)": p for i, p in enumerate(pm, 1)})
    if any("Restautokorrelation" in v for v in verletzt):
        register["neben_primaer_zu_zeigen"] = "S3-c, S3-d (SAP 5.3)"
    for v in zeilen[1:]:
        for feld in ("punkt", "l95", "u95", "l80", "u80", "status"):
            register[f"{v['variante']} {feld}"] = v.get(feld, "")
    schreibe = lambda d, n: d.to_csv(os.path.join(OUT, n), index=False, encoding="utf-8")
    schreibe(pd.DataFrame(zeilen), "sensitivitaeten_V3.csv")
    schreibe(pd.DataFrame(dict(k=range(13), wahrscheinlichkeit=pk)), "verteilung_V3.csv")
    schreibe(pd.DataFrame(dict(monat=range(1, 13), p_ueber=pm)), "monatswahrscheinlichkeiten_V3.csv")
    namen = ["alpha (Dezember 2008)", "beta je Dekade", "phi", "log sigma"]
    schreibe(pd.DataFrame(dict(parameter=namen, schaetzwert=m["th"], standardfehler=np.sqrt(np.diag(m["V"])))), "parameter_V3.csv")
    schreibe(diag, "diagnostik_V3.csv")
    schreibe(pd.DataFrame(dict(monat=s.index.astype(str), anomalie_1991_2020=s.to_numpy(),
                               ueber_1850_1900=beob.to_numpy(),
                               herkunft_ueber_1850_1900=herkunft.to_numpy())), "rechenreihe_V3.csv")
    grafiken(beob, m, r, pk, fallback)
    with open(os.path.join(OUT, "sitzung_V3.txt"), "w", encoding="utf-8") as f:
        f.write(versionen + "\n" + platform.platform() + "\n")
    pd.Series(register, name="wert", dtype=object).rename_axis("feld").to_csv(ziel, encoding="utf-8")
    L("Dateien unter output/: " + ", ".join(sorted(f for f in os.listdir(OUT) if "V3" in f)))
    L("Lauf ohne Abbruch beendet.")


def ausfuehren(fallback):
    """Schreibt das run_log auch bei Abbruch. Unerwartete Fehler nur mit Typ, damit keine Werte ins Log geraten."""
    try:
        teil_v3(fallback)
        return 0
    except Stopp as grund:
        L(f"STOPP: {grund}")
        return 1
    except Exception as fehler:
        L(f"ABBRUCH durch unerwarteten Fehler ({type(fehler).__name__}), Einzelheiten nur in der Konsole.")
        import traceback
        traceback.print_exc()
        return 2
    finally:
        log_schreiben()


if __name__ == "__main__":
    for strom in (sys.stdout, sys.stderr):
        if hasattr(strom, "reconfigure"):
            strom.reconfigure(encoding="utf-8", errors="replace")
    a = argparse.ArgumentParser()
    a.add_argument("teil", choices=["V3", "V1_V2_V4"])
    a.add_argument("--fallback-november", action="store_true", help="nur nach SAP 0.1, ab 12.01.2027")
    a = a.parse_args()
    if a.teil != "V3":
        sys.exit("Teil V1_V2_V4 ist noch nicht umgesetzt.")
    sys.exit(ausfuehren(a.fallback_november))
