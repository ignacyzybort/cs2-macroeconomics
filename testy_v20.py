"""
Replikacja wszystkich liczb własnych użytych w prezentacji v20_macro (H1, klin, symulacja M i koszyki pomocnicze z Aneksu A2).
Liczby H2 z szerokiej próby pochodzą z cs2.sh, a H3 z NET Institute i CSMarketCap – nie z tego skryptu.

Wejście: cs2sh_full_market_raw.csv, steam_scm_daily_raw-2.csv (katalog skryptu).
Wyjście: wydruk na ekran; z opcją --json zapis szeregów wykresów do podanego pliku.
Uruchomienie: python3 testy_v20.py [--json szeregi.json]
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
KOSZYKI = {
    "noze": ["★ Karambit | Doppler (Factory New)", "★ M9 Bayonet | Doppler (Factory New)",
             "★ Sport Gloves | Nocts (Field-Tested)"],
    "covert": ["AK-47 | Asiimov (Field-Tested)", "M4A4 | Temukau (Field-Tested)",
               "USP-S | Printstream (Field-Tested)"],
    "kontrola": ["Kilowatt Case", "Operation Riptide Case", "Howl Pin"],
}
TEMUKAU = "M4A4 | Temukau (Field-Tested)"

d = pd.read_csv(HERE / "steam_scm_daily_raw-2.csv", parse_dates=["date"])
# błędny wpis w źródle: M9 Bayonet 9.09.2026 po 11,55 zł (dzień wcześniej ok. 5,5 tys. zł)
zly = d["item"].str.contains("M9 Bayonet") & (d["price"] < 100) & (d["date"] >= "2025-01-01")
print("Pominięte błędne wpisy:", d.loc[zly, ["date", "price"]].astype(str).values.tolist())
d = d[~zly]
surowe = d.pivot_table(index="date", columns="item", values="price", aggfunc="median").asfreq("D")
wolumen = d.pivot_table(index="date", columns="item", values="volume", aggfunc="sum").asfreq("D")
ceny = surowe.ffill()  # dni bez transakcji: ostatnia znana cena
K = dict(KOSZYKI, covert_bez_temukau=[i for i in KOSZYKI["covert"] if i != TEMUKAU])


def indeks(baza):
    return pd.DataFrame({k: (ceny[i] / ceny.loc[baza, i] * 100).mean(axis=1) for k, i in K.items()})


t7, cov = indeks("2025-07-15"), indeks("2025-10-21")
okna = {"T+7": t7.loc["2025-06-16":"2025-08-15"], "Covert": cov.loc["2025-09-22":"2025-11-21"]}
for nazwa, w in okna.items():
    print(f"\n== {nazwa}: ekstrema w oknie ±30 dni ({w.index[0].date()} – {w.index[-1].date()})")
    for k in w:
        print(f"{k:20s} min {w[k].min():6.2f} ({w[k].idxmin().date()})  max {w[k].max():6.2f} "
              f"({w[k].idxmax().date()})  koniec {w[k].iloc[-1]:6.2f}")

print("\n== Gęstość obserwacji koszyka noży")
for a, b in (("2025-07-10", "2025-07-30"), ("2025-06-16", "2025-08-15"), ("2025-10-23", "2025-11-21")):
    s = surowe.loc[a:b, K["noze"]].notna().sum()
    print(a, b, "dni:", len(surowe.loc[a:b]), "| dni z transakcją:", s.tolist(),
          "| sztuki:", wolumen.loc[a:b, K["noze"]].sum().astype(int).tolist())
for baza in ("2025-07-15", "2025-10-21"):
    print("baza", baza, "→ ostatnia transakcja:",
          [str(surowe[i].loc[:baza].last_valid_index().date()) for i in K["noze"]])

print("\n== Aktywa osobno (21.10.2025 = 100)")
x = ceny.loc[["2025-10-24", "2025-11-06", "2025-11-21", "2026-11-17"]] / ceny.loc["2025-10-21"] * 100
print(x.T.round(1).to_string())
print(cov.loc[["2025-10-24", "2025-11-06", "2025-11-21", "2026-11-17"]].round(2).to_string())

print("\n== Testy placebo (dni startowe 1.03.2024 – 1.06.2025, okna nakładające się – wynik opisowy)")
ln = pd.DataFrame({k: np.log(ceny[i]).mean(axis=1) for k, i in K.items()}).loc["2024-03-01":]
P = ceny[K["noze"]].loc["2024-03-01":]
minima = pd.Series({q: (P.loc[q:q + pd.Timedelta(days=10)] / P.loc[q]).mean(axis=1).min() * 100 - 100
                    for q in P.loc[:"2025-07-15"].index})
pl = minima.loc[:"2025-06-01"]
print(f"T+7: najniższy poziom w 10 dni {minima['2025-07-15']:.2f}% | udział placebo <= : "
      f"{(pl <= minima['2025-07-15']).mean():.1%} (n={len(pl)})")
for k, h, baza, op in (("noze", 3, "2025-10-21", "noże–kontrola, 24.10"),
                       ("noze", 31, "2025-10-21", "noże–kontrola, t+30"),
                       ("covert", 31, "2025-10-21", "Covert–kontrola, t+30"),
                       ("covert_bez_temukau", 31, "2025-10-21", "Covert bez Temukau–kontrola, t+30")):
    z = ln[k] - ln["kontrola"]
    s = (z.shift(-h) - z) * 100
    pp = s.loc[:"2025-06-01"].dropna()
    print(f"{op:36s} {s[baza]:+6.1f} pkt log. | placebo [{pp.min():.1f}; {pp.max():.1f}] | "
          f"udział |placebo| >= : {(pp.abs() >= abs(s[baza])).mean():.1%} (n={len(pp)})")

print("\n== T+7: wrażliwość na długość okna")
for dni in (10, 16, 30):
    m = pd.Series({q: (P.loc[q:q + pd.Timedelta(days=dni)] / P.loc[q]).mean(axis=1).min() * 100 - 100
                   for q in P.loc[:"2025-07-15"].index})
    b = m.loc[:"2025-06-01"]
    print(f"{dni} dni: {m['2025-07-15']:.2f}% | udział placebo {(b <= m['2025-07-15']).mean():.1%}")

print("\n== Sam Howl Pin jako kontrola (bez skrzynek)")
z = ln["noze"] - np.log(ceny["Howl Pin"]).loc["2024-03-01":]
s = (z.shift(-31) - z) * 100
pp = s.loc[:"2025-06-01"].dropna()
print(f"noże–Howl Pin, t+30: {s['2025-10-21']:+.1f} pkt log. | udział |placebo| >= : {(pp.abs() >= abs(s['2025-10-21'])).mean():.1%}")

print("\n== Indeksy w USD (kursy NBP: 21.10.2025 3,6479; 21.11.2025 3,6868; 17.11.2026 4,0022)")
for dt, fx in (("2025-11-21", 3.6868), ("2026-11-17", 4.0022)):
    print(dt, (cov.loc[dt] * 3.6479 / fx).round(1).to_dict())

print("\n== Klin podatkowy SCM (floor, min. 4 gr na składową)")
def klin(s):
    f = max(4, s * 5 // 100) + max(4, s * 10 // 100)
    return f / (s + f) * 100, s, f, s + f
wsz = sorted(klin(s) for s in range(4, 100001))
print("minimum:", wsz[0], "| maksimum:", wsz[-1], "| netto >= 1 zł, max:", max(klin(s) for s in range(100, 100001))[0])

print("\n== H1: przekrój cs2.sh")
q = pd.read_csv(HERE / "cs2sh_full_market_raw.csv")
liq = q[(q.steam_ask >= .5) & (q.buff_ask >= .3) & (q.csf_ask >= .3) & (q.steam_vol >= 5) & (q.buff_vol >= 10)]
for c in ("buff_ask", "csf_ask", "yp_ask"):
    r = (liq[c] / liq.steam_ask * 100).dropna()
    print(c, len(r), r.quantile([.25, .5, .75]).round(2).tolist(), f"powyżej 100%: {(r > 100).mean():.1%}")
akt = q[(q.buff_ask > 0) & (q.buff_vol >= 5)].copy()
akt["prog"] = pd.cut(akt.buff_ask, [0, 10, 100, 1000, 1800, 1e6])
akt["r"] = akt.buff_ask / akt.steam_ask * 100
print(akt.groupby("prog", observed=False).agg(n=("item", "size"), oferta_scm=("steam_ask", "count"), mediana=("r", "median")).round(2))
l2 = liq[(liq.buff_ask > 100) & (liq.buff_ask <= 1000)]
print("segment $100–1000 w próbie płynnej:", len(l2), round((l2.buff_ask / l2.steam_ask).median() * 100, 2))
for i in ("AK-47 | Asiimov (Field-Tested)", "USP-S | Printstream (Field-Tested)", "★ Karambit | Doppler (Factory New)", "Kilowatt Case"):
    r = q[q.item == i].iloc[0]
    print("CSFloat/SCM", i, round(r.csf_ask / r.steam_ask, 3))
print("oferty SCM > 1800 USD:", (q.steam_ask > 1800).sum(), "max", q.steam_ask.max())
seg = akt[(akt.buff_ask > 100) & (akt.buff_ask <= 1000)]
e_csf = (seg.csf_ask / seg.steam_ask).median()
print("segment $100–1000, CSFloat/SCM:", round(e_csf, 4), "n =", (seg.csf_ask / seg.steam_ask).count())
tau = 15 / 115
print("premia CSFloat w segmencie:", [round(float(1 - e_csf * (1 - f) / (1 - tau)) * 100, 1) for f in (.025, .045)],
      "| BUFF163 (2,5%):", round((1 - .6902 * .975 / (1 - tau)) * 100, 1))
for e in (.7573,):
    print(f"e={e}:", [(f, "kurs neutralny", round((1 - tau) / (1 - f), 4), "premia rezydualna %",
                       round((1 - e * (1 - f) / (1 - tau)) * 100, 1)) for f in (.025, .045)])

print("\n== Symulacja M: ΔF = 50% τT, T = 0,8 M, G = 0")
m = 1 - .5 * .8 * tau
print("mnożnik", round(m, 4), "| M po 12 okresach", round(100 * m ** 12, 1))

if "--json" in sys.argv:
    out = {"t7_dates": [i.strftime("%d.%m") for i in okna["T+7"].index]}
    for k in ("noze", "covert", "kontrola"):
        out["t7_" + k] = okna["T+7"][k].round(2).tolist()
    out["t7_n"] = surowe.loc["2025-06-16":"2025-08-15", K["noze"]].notna().sum(axis=1).astype(int).tolist()
    out["bez"] = cov.loc["2025-10-15":"2025-11-21", "covert_bez_temukau"].round(2).tolist()
    Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps(out))
