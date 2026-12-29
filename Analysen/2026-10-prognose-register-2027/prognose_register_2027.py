#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Klima Kompass, Evidenzcheck: Prognose-Register 2027, Rechenskript.

Grundlage: SAP_prognose-register-2027.md, v1.3 final (29.12.2026),
           mit Amendment-1_V3.md (freigegeben am 29.12.2026).
Aufruf:    python prognose_register_2027.py V3 [--fallback-november]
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
  oder c3s_anomalie_ref1991-2020.csv   Datendatei zum C3S-Bulletin (SAP 3.3, erster Weg)
  quellen.csv           Spalten datei,quelle,zugriff,datenstand (fuer das run_log)

Umsetzungsfestlegungen, wo der SAP Spielraum laesst (vom validator zu pruefen):
  U1 Anpassung an nicht gerundete Anomalien, sofern die Quelle sie liefert. Gerundet
     wird erst der Wert ueber vorindustriell (SAP 2.3, Schritt 3).
  U2 Exakte Maximum-Likelihood (statsmodels SARIMAX mit Konstante und Trend als
     Regressoren; Optimierer lbfgs, sonst nm, sonst powell). Zeit intern zentriert und in Dekaden, das aendert das Modell nicht.
  U3 log sigma: Kovarianz aus der von sigma^2 per Delta-Methode.
  U4 Startwert = Residuum bei den ML-Schaetzwerten, in allen Pfaden gleich (SAP 2.3, 2).
  U5 AR(2) und ARMA(1,1): Verwerfungsregel sinngemaess, nicht stationaere Ziehungen
     werden neu gezogen. ARMA(1,1) startet zusaetzlich mit der letzten Innovation.
  U6 Ljung-Box mit Abzug der Zahl der ARMA-Parameter von den Freiheitsgraden.
  U7 Der Ueberdeckungs-Rueckblick (SAP 5.2) zieht nach allen S3-Simulationen aus
     demselben Generator und veraendert deshalb keine Vorhersage.
"""
import argparse, glob, hashlib, os, platform, sys, warnings
from datetime import date
import numpy as np
import pandas as pd

SEED, B = 20261022, 100_000                    # SAP 2.3, 5.4, 10
SCHWELLE = 150                                 # 1,50 Grad in Hundertsteln
BASIS = os.path.dirname(os.path.abspath(__file__))
ROH, OUT = os.path.join(BASIS, "rohdaten", "V3"), os.path.join(BASIS, "output")
LETZTER = pd.Period("2026-12", "M")
log = []


def L(text):
    """Nur Inhalte, die SAP 0.1 fuer run_log.txt aufzaehlt. Nie Vorhersagewerte."""
    print(text)
    log.append(text)


def stopp(text):
    L("STOPP: " + text)
    log_schreiben()
    sys.exit(1)


def log_schreiben():
    with open(os.path.join(BASIS, "run_log.txt"), "a", encoding="utf-8") as f:
        f.write(f"\n===== Teil V3, Lauf vom {date.today():%d.%m.%Y} =====\n" + "\n".join(log) + "\n")


# ------------------------------------------------------------------ Daten (SAP 3.3)
def lade_offset():
    d = pd.read_csv(os.path.join(ROH, "c3s_offset.csv"))
    if sorted(d.monat) != list(range(1, 13)) or d.offset.isna().any():
        stopp("c3s_offset.csv braucht genau einen Wert je Kalendermonat.")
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
            if t.sizes["longitude"] * abs(float(t.longitude[1] - t.longitude[0])) < 359.9 \
                    or float(t.latitude.max()) < 89 or float(t.latitude.min()) > -89:
                stopp(f"{os.path.basename(f)} deckt nicht den ganzen Globus ab.")
            for i in range(t.sizes[zeit]):      # monatsweise, haelt den Speicherbedarf klein
                feld = t.isel({zeit: i}).astype("float64")
                m = feld.weighted(np.cos(np.deg2rad(feld.latitude))).mean(["latitude", "longitude"])
                teile.append((pd.Period(t[zeit].values[i], "M"), float(m) - 273.15))
    s = pd.Series(dict(teile)).sort_index()
    if len(s) != len(teile):
        stopp("Monate kommen in den CDS-Dateien doppelt vor.")
    ref = s[(s.index.year >= 1991) & (s.index.year <= 2020)]
    if len(ref) != 360:
        stopp("Referenzperiode 1991-2020 unvollstaendig.")
    return s - ref.groupby(ref.index.month).mean().reindex(s.index.month).to_numpy()


def lade_c3s_csv(pfad):
    d = pd.read_csv(pfad, comment="#")
    d.columns = [str(c).strip().lower() for c in d.columns]
    werte = [c for c in d.columns if c == "anom_1991_2020"]   # Spaltenname der Bulletin-Datei (Stand 11/2026)
    zeit = [c for c in d.columns if c in ("month", "date", "time")]
    if len(werte) != 1 or len(zeit) != 1:
        stopp(f"Spalten in {os.path.basename(pfad)} nicht eindeutig: {list(d.columns)}")
    idx = pd.PeriodIndex(pd.to_datetime(d[zeit[0]]), freq="M")
    s = pd.Series(d[werte[0]].to_numpy(float), index=idx)
    return s[s.index <= LETZTER].sort_index()  # Sperre 1


def lade_daten(fallback):
    ende = LETZTER - 1 if fallback else LETZTER
    csv, nc = os.path.join(ROH, "c3s_anomalie_ref1991-2020.csv"), sorted(glob.glob(os.path.join(ROH, "era5_t2m_*.nc")))
    s_csv = lade_c3s_csv(csv) if os.path.exists(csv) else None
    if s_csv is not None and s_csv.index.max() >= ende:
        s, weg = s_csv, "Datendatei zum C3S-Monatsbulletin"
    elif nc:
        s, weg = lade_netcdf(nc), "ERA5-Globalreihe aus dem Climate Data Store, umgerechnet (SAP 3.3)"
    else:
        stopp("Keine Rohdaten mit ausreichendem Datenstand gefunden.")
    L(f"Gewaehlter Datenweg: {weg}")
    if not fallback and s.index.max() < LETZTER:
        stopp("Dezember 2026 fehlt (Sperre 2 c). Fallback nur nach SAP 0.1 mit --fallback-november.")
    s = s[s.index <= ende]
    soll = pd.period_range("1979-01", ende, freq="M")
    fehlend = soll.difference(s.dropna().index)
    if len(fehlend):
        stopp(f"Fehlende Monate: {', '.join(map(str, fehlend[:12]))}")
    s = s.reindex(soll)
    L(f"Integritaet: lueckenlos {soll[0]} bis {ende}: bestanden")
    if s_csv is not None and weg.startswith("ERA5"):
        g = s.index.intersection(s_csv.index)
        ab = [str(m) for m in g if abs(s[m] - s_csv[m]) > 0.02]
        L(f"Abgleich CDS gegen C3S-Datendatei ({len(g)} Monate, Grenze 0,02): "
          + ("bestanden" if not ab else "nicht bestanden, Monate: " + ", ".join(ab)))
    return s, ende


# ------------------------------------------------------------- Modell (SAP 2.3, 6)
def regressoren(idx, quadratisch):
    x = (np.asarray(idx.year * 12 + idx.month, float) - 2009 * 12) / 120.0
    return np.column_stack([np.ones_like(x), x] + ([x**2] if quadratisch else []))


def anpassen(s, start, p=1, q=0, quadratisch=False):
    from statsmodels.tsa.statespace.sarimax import SARIMAX
    y = s[s.index >= pd.Period(start, "M")]
    X = regressoren(y.index, quadratisch)
    modell, start_werte = SARIMAX(y.to_numpy(), exog=X, order=(p, 0, q), trend="n"), None
    for verfahren in ("lbfgs", "nm", "powell"):   # U2: feste Reihenfolge, erstes konvergiertes zaehlt
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            r = modell.fit(start_params=start_werte, disp=0, maxiter=5000, method=verfahren)
        start_werte = r.params
        if r.mle_retvals["converged"]:
            break
    else:
        raise RuntimeError("Maximum Likelihood nicht konvergiert")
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
                e=np.asarray(r.resid)[1:], ende=y.index[-1], n=len(y), start=start)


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


def anzahl(s, offset, jahr, streng=True):
    y = s[s.index.year == jahr]
    w = np.rint((y.to_numpy() + offset.reindex(y.index.month).to_numpy()) * 100)
    return int((w > SCHWELLE).sum() if streng else (w >= SCHWELLE).sum())


# --------------------------------------------------------- Diagnostik (SAP 5.2, 5.3)
def diagnostik(m, s, offset, rng, fallback):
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
        mr = anpassen(s[s.index <= pd.Period(f"{jahr - 1}-12", "M")], "1991-01")
        r, _, _ = auswerten(simulieren(mr, offset, rng, jahr)[0])
        ist = anzahl(s, offset, jahr)
        z += [(f"Rueckblick {jahr}: beobachtet", ist), (f"Rueckblick {jahr}: L95", r["l95"]),
              (f"Rueckblick {jahr}: U95", r["u95"]),
              (f"Rueckblick {jahr}: im 95-%-Intervall (1 = ja)", int(r["l95"] <= ist <= r["u95"]))]
    verletzt = [t for t, p in (("Restautokorrelation (S3-c und S3-d daneben zeigen, SAP 5.3)", min(lb.lb_pvalue)),
                               ("Nicht-Normalitaet der Innovationen", z[2][1])) if p < 0.05]
    return pd.DataFrame(z, columns=["groesse", "wert"]), verletzt


def grafiken(s, offset, m, r, pk, fallback):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from scipy import stats
    from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
    ziel = lambda n: os.path.join(OUT, n)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar(range(13), pk * 100, color="#2b6cb0")
    ax.set(xticks=range(13), xlabel="Anzahl Monate 2027 über 1,5 °C", ylabel="Wahrscheinlichkeit in %")
    fig.tight_layout(); fig.savefig(ziel("verteilung_V3.png"), dpi=150); plt.close(fig)

    jahre = range(1991, 2026 if fallback else 2027)
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.bar(jahre, [anzahl(s, offset, j) for j in jahre], color="#94a3b8", label="ERA5/C3S, gezählte Monate")
    ax.vlines(2027, r["l95"], r["u95"], color="#2b6cb0", lw=3, label="95-%-Intervall")
    ax.vlines(2027, r["l80"], r["u80"], color="#2b6cb0", lw=8, alpha=.5, label="80-%-Intervall")
    ax.plot(2027, r["punkt"], "o", color="#c2410c", label="Punktvorhersage")
    ax.set(ylim=(0, 12.5), ylabel="Monate über 1,5 °C über vorindustriell")
    ax.legend(loc="upper left"); fig.tight_layout(); fig.savefig(ziel("vorhersage_V3.png"), dpi=150); plt.close(fig)

    fig, ax = plt.subplots(1, 3, figsize=(13, 4))
    stats.probplot(m["e"], plot=ax[0]); plot_acf(m["e"], lags=24, ax=ax[1]); plot_pacf(m["e"], lags=24, ax=ax[2])
    fig.tight_layout(); fig.savefig(ziel("diagnostik_V3.png"), dpi=150); plt.close(fig)


# --------------------------------------------------------------------- Ablauf Teil V3
def teil_v3(fallback):
    if os.path.exists(os.path.join(OUT, "register_2027_V3.csv")) and not os.environ.get("V3_NEU_RECHNEN"):
        sys.exit("output/register_2027_V3.csv existiert bereits. Nach der Registrierung bleibt sie unveraendert "
                 "(SAP 0.1). Vor der Registrierung: V3_NEU_RECHNEN=1 setzen.")
    os.makedirs(OUT, exist_ok=True)
    import matplotlib, scipy, statsmodels
    versionen = (f"Python {platform.python_version()}, numpy {np.__version__}, scipy {scipy.__version__}, "
                 f"pandas {pd.__version__}, statsmodels {statsmodels.__version__}, matplotlib {matplotlib.__version__}")
    L("SAP v1.3 final mit Amendment 1. " + versionen)
    L(f"Seed {SEED}, Generator numpy PCG64, B = {B}. Schaetzung: SARIMAX, exakte ML, lbfgs (Ersatz nm, powell).")
    quellen = pd.read_csv(os.path.join(ROH, "quellen.csv")).set_index("datei")
    for f in sorted(os.listdir(ROH)):
        if f == "quellen.csv":
            continue
        h = hashlib.sha256()
        with open(os.path.join(ROH, f), "rb") as fh:
            for block in iter(lambda: fh.read(1 << 20), b""):
                h.update(block)
        if f not in quellen.index:
            stopp(f"{f} fehlt in quellen.csv")
        q = quellen.loc[f]
        L(f"Rohdatei {f}: {q.quelle}; Zugriff {q.zugriff}; Datenstand {q.datenstand}; SHA-256 {h.hexdigest()}")
    offset = lade_offset()
    s, ende = lade_daten(fallback)
    L(f"Datenende: {ende}" + (" (Fallback nach SAP 0.1, Horizont 13 Monate)" if fallback else ""))

    rng = np.random.Generator(np.random.PCG64(SEED))
    m = anpassen(s, "1991-01")                 # Primaer. Scheitert sie, bricht der Lauf ab.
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
    diag, verletzt = diagnostik(m, s, offset, rng, fallback)

    naiv = "nicht bestimmbar, Dezember 2026 fehlt" if fallback else anzahl(s, offset, 2026)
    pd.DataFrame([dict(
        vorhersage="V3", registereintrag="#4",
        zielgroesse="Anzahl Monate 2027 mit globaler 2-m-Temperatur (ERA5, C3S) ueber 1,50 Grad C ueber 1850-1900",
        quelle="Copernicus Climate Change Service, ERA5", punktvorhersage=r["punkt"], L95=r["l95"], U95=r["u95"],
        L80=r["l80"], U80=r["u80"], ueberdeckung95=r["ueberdeckung95"], ueberdeckung80=r["ueberdeckung80"],
        naive_referenz=naiv, bewertungsregel="getroffen, wenn L95 <= Y <= U95", stichtag="31.01.2028",
        datenende=str(ende), rechendatum=f"{date.today():%d.%m.%Y}",
        datenstand="; ".join(f"{i}: {q.datenstand}, Zugriff {q.zugriff}" for i, q in quellen.iterrows()),
        pruefsummen="siehe run_log.txt, Abschnitt Teil V3",
        annahmenverletzung="; ".join(verletzt) or "keine",
        commit="Hash des Registrierungs-Commits, der diese Datei enthaelt",
        erste_beobachtung="C3S-Monatswert Januar 2027")]).T.rename_axis("feld").to_csv(
            os.path.join(OUT, "register_2027_V3.csv"), header=["wert"], encoding="utf-8")
    schreibe = lambda d, n: d.to_csv(os.path.join(OUT, n), index=False, encoding="utf-8")
    schreibe(pd.DataFrame(zeilen), "sensitivitaeten_V3.csv")
    schreibe(pd.DataFrame(dict(k=range(13), wahrscheinlichkeit=pk)), "verteilung_V3.csv")
    schreibe(pd.DataFrame(dict(monat=range(1, 13), p_ueber=pm)), "monatswahrscheinlichkeiten_V3.csv")
    namen = ["alpha (Jan 2009)", "beta je Dekade", "phi", "log sigma"]
    schreibe(pd.DataFrame(dict(parameter=namen, schaetzwert=m["th"], standardfehler=np.sqrt(np.diag(m["V"])))), "parameter_V3.csv")
    schreibe(diag, "diagnostik_V3.csv")
    grafiken(s, offset, m, r, pk, fallback)
    with open(os.path.join(OUT, "sitzung_V3.txt"), "w", encoding="utf-8") as f:
        f.write(versionen + "\n" + platform.platform() + "\n")
    L("Dateien unter output/: " + ", ".join(sorted(f for f in os.listdir(OUT) if "V3" in f)))
    L("Lauf ohne Abbruch beendet.")
    log_schreiben()


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("teil", choices=["V3", "V1_V2_V4"])
    a.add_argument("--fallback-november", action="store_true", help="nur nach SAP 0.1, frühestens am 12.01.2027")
    a = a.parse_args()
    if a.teil != "V3":
        sys.exit("Teil V1_V2_V4 ist noch nicht umgesetzt.")
    teil_v3(a.fallback_november)
