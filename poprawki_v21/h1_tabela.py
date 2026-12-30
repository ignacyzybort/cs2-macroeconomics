"""Wszystkie liczby H1 z prezentacji, policzone tą samą metodą na starym (CSV) i nowym (29.12.2026) zrzucie cs2.sh."""
import csv
from pathlib import Path
from statistics import median, quantiles
import demo_h1 as h

T, F = 15 / 115, (0.025, 0.045)
f = lambda x: float(x or 0)


def stary():
    with open(Path(__file__).resolve().parent.parent / "cs2sh_full_market_raw.csv", encoding="utf-8") as p:
        return [dict(n=r["item"], s=f(r["steam_ask"]), sv=f(r["steam_vol"]), b=f(r["buff_ask"]), bv=f(r["buff_vol"]), c=f(r["csf_ask"]), y=f(r["yp_ask"])) for r in csv.DictReader(p)]


def nowy():
    p = h.pole
    return [dict(n=n, s=p(x, "steam", "ask"), sv=p(x, "steam", "ask_volume"), b=p(x, "buff", "ask"), bv=p(x, "buff", "ask_volume"), c=p(x, "csfloat", "ask"), y=p(x, "youpin", "ask"))
            for n, x in h.wczytaj("prices_latest.json.gz")["items"].items()]


def premia(k):
    return " / ".join(f"{1 - k / ((1 - T) / (1 - o)):.5f}" for o in F)


def licz(R):
    L = [r for r in R if r["s"] >= .5 and r["b"] >= .3 and r["c"] >= .3 and r["sv"] >= 5 and r["bv"] >= 10]
    A = [r for r in R if r["b"] > 0 and r["bv"] >= 5]
    print(f"wszystkie {len(R)}, aktywne {len(A)}, płynne {len(L)} = {len(L) / len(R):.1%}")
    for k in "bcy":
        x = [r[k] / r["s"] for r in L if r[k] > 0]; q = quantiles(x, n=4, method="inclusive"); m = median(x)
        print(f"  {k}: n={len(x)} mediana={m:.4f} IQR=[{q[0]:.4f};{q[2]:.4f}] premia fiat={1 / m - 1:.4f} premia ponad opłaty={premia(m)} >100%: {sum(i > 1 for i in x) / len(x):.4f}")
    x = [r["c"] / r["s"] for r in L]
    print(f"  CSFloat/SCM >= 0,892: {sum(i >= (1 - T) / .975 for i in x) / len(x):.4f}")
    for a, b in ((0, 10), (10, 100), (100, 1000), (1000, 1800), (1800, 1e12)):
        g = [r for r in A if a < r["b"] <= b]
        z = [r for r in g if r["s"] > 0]; m = median(r["b"] / r["s"] for r in z)
        print(f"  {a}-{b:g}: n={len(g)} na SCM={len(z)} ({len(z) / len(g):.4f}) mediana={m:.4f} 1/m-1={1 / m - 1:.4f}")
    g = [r for r in A if 100 < r["b"] <= 1000 and r["s"] > 0 and r["c"] > 0]; m = median(r["c"] / r["s"] for r in g)
    print(f"  segment 100-1000, CSFloat: {m:.4f} premia {premia(m)}; BUFF próba płynna: {median(r['b'] / r['s'] for r in L if 100 <= r['b'] < 1000):.4f}")
    d = sorted(r["s"] for r in R if r["s"] > 1800); print(f"  ofert SCM > 1800 USD: {len(d)}, maks. {d[-1] if d else 0}")
    for n in ("★ Karambit | Doppler (Factory New)", "Kilowatt Case", "USP-S | Printstream (Field-Tested)", "AK-47 | Asiimov (Field-Tested)"):
        r = next(r for r in R if r["n"] == n); print(f"  {n}: CSFloat/SCM {r['c'] / r['s']:.2f}" if r["s"] and r["c"] else f"  {n}: brak")


if __name__ == "__main__":
    print("STARY ZRZUT"); licz(stary()); print("NOWY ZRZUT"); licz(nowy())
