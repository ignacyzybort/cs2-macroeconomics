"""Druga droga: najważniejsze liczby v24 policzone inaczej niż w skryptach głównych. Bez internetu."""
import csv, json, math, sys
from collections import defaultdict
from statistics import median, NormalDist
import pobierz as p, h1_w_czasie as h1, h2_test as h2, a1_sprzedaze as a1
sys.dont_write_bytecode = True

print("H1: najpierw mediana miesiąca dla przedmiotu, potem mediana przedmiotów; próby A i B razem")
for m in h1.PROG:
    X = defaultdict(list)
    for pr in "AB":
        for n, k in h1.kursy(h1.proba(pr), m).items():
            w = defaultdict(list)
            for d, r in k.items(): w[d[:7]].append(r)
            for q, v in w.items(): X[q].append(median(v))
    print("  ", m, {q: round(median(v), 3) for q, v in sorted(X.items())}, "n", len(X["2026-08"]))

print("H2: test Manna-Whitneya na poziomie skina (inny niż permutacja median)")
Z, _ = h2.zmiany(h2.T0.toordinal())
g = lambda k: [z for (q, _), (z, _) in Z.items() if q == k]
for b in (h2.C, h2.N):
    x, y = g(h2.W), g(b); U = sum((i > j) + .5 * (i == j) for i in x for j in y); n, k = len(x), len(y)
    zz = (U - n * k / 2) / math.sqrt(n * k * (n + k + 1) / 12)
    print(f"   wsad vs {b}: P(wsad zdrożał bardziej)={U / n / k:.2f} z={zz:.2f} p={2 * (1 - NormalDist().cdf(abs(zz))):.2g}")

print("A1: bez przedmiotów uciętych na 500 sprzedażach")
W = json.loads(a1.PLIK.read_text()); a = b = 0
for n in a1.N:
    r = W[n].get("rows") or []
    if len(r) < 500: a += len(r); b += a1.waz(a1.CF[n]["data"], "date", a1.OD, a1.DO)[1]
dni = sorted({x["sold_at"][:10] for v in W.values() for x in v.get("rows") or []})
print(f"   sprzedaży OpenSkin / cs2.sh = {a / b:.3f}; dni z danymi {len(dni)}: {dni[0]} - {dni[-1]}")

print("Data starego zrzutu cs2.sh (CSV): dzień, w którym ceny OpenSkin najmniej różnią się od CSV")
stary = {r["item"]: r for r in csv.DictReader(open(p.T.parent / "cs2sh_full_market_raw.csv", encoding="utf-8"))}
for m, kol in (("buff", "buff_ask"), ("youpin", "yp_ask"), ("csfloat", "csf_ask")):
    S = {**h1.proba("A")[m], **h1.proba("B")[m]}; E = defaultdict(list)
    for n, v in S.items():
        c = float(stary.get(n, {}).get(kol) or 0)
        if c:
            for d, x in v.items(): E[d].append(abs(math.log(x / c)))
    r = sorted((sum(sorted(v)[:int(.8 * len(v))]) / int(.8 * len(v)), d, sum(i < .002 for i in v) / len(v)) for d, v in E.items())
    print("  ", m, [(d, round(e, 4), f"zgodnych co do 0,2%: {z:.0%}") for e, d, z in r[:3]])

print("Zgodność OpenSkin z cs2.sh, 29.12.2026")
snap = p.h.wczytaj("prices_latest.json.gz")["items"]; q = p.h.pole
for pr in "AB":
    S = h1.proba(pr); d = "2026-12-29"
    print("  próba", pr, {m: round(median(S[m][n][d] / q(snap[n], m, "ask") for n in S[m] if d in S[m][n] and q(snap[n], m, "ask")), 4) for m in ("steam", *h1.PROG)})
    N = [n for n in S["steam"] if d in S["steam"][n] and d in S["csfloat"].get(n, {})]
    print("     CSFloat/Steam na tych samych", len(N), "przedmiotach: OpenSkin", round(median(S["csfloat"][n][d] / S["steam"][n][d] for n in N), 3), "cs2.sh", round(median(q(snap[n], "csfloat", "ask") / q(snap[n], "steam", "ask") for n in N), 3))
    def zm(m):
        r = []
        for v in S[m].values():
            a, b = [c for x, c in v.items() if x[:7] == "2026-08"], [c for x, c in v.items() if x >= "2026-12-20"]
            if a and b: r.append(median(b) / median(a) - 1)
        return round(median(r), 3)
    print("     zmiana ceny VIII -> 20-29.12:", {m: zm(m) for m in S})

print("H2: czy skład próby tłumaczy różnicę wobec +26,3% z cs2.sh (467 pozycji)")
import datetime as dt
t = h2.T0.toordinal(); cov = [n for n in h2.G if h2.G[n].startswith("covert")]; e = dt.date(2025, 11, 21).toordinal()
z = [b / a - 1 for n in cov for a, b in [(h2.okno(h2.R[n], t - 7, t - 1), h2.okno(h2.R[n], e - 3, e + 3))] if a and b]; k = sum(i < .263 for i in z)
br = [n for n in cov if not h2.okno(h2.R[n], t - 7, t - 1)]; cena = lambda N: round(median(c for c in (q(snap[n], "buff", "ask") for n in N if n in snap) if c))
print(f"   na Steam {len(z)} pozycji, mediana {median(z):+.1%}, poniżej +26,3%: {k}; brakuje {467 - len(z)}, a poniżej musiałoby być {233.5 - k:.0f}")
print(f"   bez ceny na Steam przed zmianą: {len(br)} z {len(cov)}, mediana ceny BUFF {cena(br)} USD wobec {cena(set(cov) - set(br))} USD")
