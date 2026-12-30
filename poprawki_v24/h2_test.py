"""H2: czy trade-up z 22.10.2025 podniósł ceny wsadu. Ceny sprzedaży Steam (OpenSkin). Zasady: ZASADY.md. Bez internetu."""
import csv, datetime as dt, math, random, sys
from bisect import bisect
from collections import defaultdict
from statistics import median
import pobierz as p
sys.dont_write_bytecode = True
T0 = dt.date(2025, 10, 22)
W, N, C = "covert_nadaje_sie", "covert_nie_nadaje_sie", "classified"
PROGI = (10, 50, 200)
dzien = lambda s: dt.date.fromisoformat(s).toordinal()
R = {n: {dzien(d): c for d, c, _ in v if c} for n, v in p.wczytaj("h2_steam").items()}
G = p.GRUPY


def okno(x, a, b):
    v = [x[d] for d in range(a, b + 1) if d in x]
    return median(v) if len(v) >= 3 else None


def zmiany(t, a=27, b=33):
    """{(grupa, skin): (log zmiany, cena przed)}; skin = mediana ze zużyć."""
    S = defaultdict(list)
    for n, x in R.items():
        c0, c1 = okno(x, t - 7, t - 1), okno(x, t + a, t + b)
        if c0 and c1:
            S[G[n], n.rsplit(" (", 1)[0]].append((math.log(c1 / c0), c0))
    return {k: (median(z for z, _ in v), median(c for _, c in v)) for k, v in S.items()}, {g: sum(len(v) for k, v in S.items() if k[0] == g) for g in (W, N, C)}


def roznica(Z, g1, g2):
    a, b = [z for (g, _), (z, _) in Z.items() if g == g1], [z for (g, _), (z, _) in Z.items() if g == g2]
    return (median(a) - median(b), len(a), len(b)) if len(a) >= 5 and len(b) >= 5 else (None, len(a), len(b))


def permutacje(Z, g1, g2, warstwy, ile=10000):
    X = [(bisect(PROGI, c) if warstwy else 0, g == g1, z) for (g, _), (z, c) in Z.items() if g in (g1, g2)]
    H = defaultdict(list)
    for w, e, z in X:
        H[w].append((e, z))
    H = {w: v for w, v in H.items() if len({e for e, _ in v}) == 2}     # warstwa musi mieć obie grupy
    def miara(H):      # średnia różnic median w warstwach, ważona liczbą skinów wsadu
        s = [(median(z for e, z in v if e) - median(z for e, z in v if not e), sum(e for e, _ in v)) for v in H.values()]
        return sum(d * k for d, k in s) / sum(k for _, k in s)
    m, los, wiecej = miara(H), random.Random(1), 0
    for _ in range(ile):
        P = {}
        for w, v in H.items():
            e = [i for i, _ in v]; los.shuffle(e); P[w] = list(zip(e, (z for _, z in v)))
        wiecej += abs(miara(P)) >= abs(m) - 1e-12
    return m, (wiecej + 1) / (ile + 1), {w: (sum(e for e, _ in v), sum(not e for e, _ in v)) for w, v in H.items()}


def main():
    t = T0.toordinal(); pr = lambda z: f"{math.exp(z) - 1:+.1%}"
    Z, n = zmiany(t)
    print("1. Zmiana ceny po miesiącu (jednostka: skin)")
    for g in (W, N, C):
        v = sorted(z for (h, _), (z, _) in Z.items() if h == g); los = random.Random(1)
        b = sorted(median(los.choices(v, k=len(v))) for _ in range(4000))
        print(f"   {g:22s} skinów={len(v):3d} (pozycji {n[g]}) mediana={pr(median(v))} [{pr(b[100])}; {pr(b[3899])}]")
    print("   Covert na wsad wg ceny przed zmianą:")
    for i, l in enumerate(("0-10", "10-50", "50-200", ">200")):
        for g in (W, C, N):
            v = [z for (h, _), (z, c) in Z.items() if h == g and bisect(PROGI, c) == i]
            if v: print(f"     {l:7s} USD {g:22s} n={len(v):3d} {pr(median(v))}")
    print("2. Test permutacyjny")
    for g2 in (C, N):
        for w in (False, True):
            m, pv, k = permutacje(Z, W, g2, w)
            print(f"   wsad vs {g2:22s} {'w przedziałach ceny' if w else 'bez podziału       '} stosunek={math.exp(m):.2f} p={pv:.4f} {k if w else ''}")
    print("3. Placebo: ta sama miara dla dni T bez zmiany")
    wiersze = []
    for g2 in (C, N):
        obs = roznica(Z, W, g2)[0]; X = []
        for s in range(dt.date(2024, 6, 5).toordinal(), t - 33):
            d, a, b = roznica(ZP[s] if s in ZP else ZP.setdefault(s, zmiany(s)[0]), W, g2)
            if d is not None: X.append((d, s)); wiersze.append([g2, dt.date.fromordinal(s), round(d, 4), a, b])
        v = sorted(d for d, _ in X); osobne = [d for d, s in X if (s - X[0][1]) % 41 == 0]
        print(f"   vs {g2:22s} okresów={len(X)} zakres [{pr(v[0])}; {pr(v[-1])}] wynik {pr(obs)}; okresów z równie dużą zmianą: {sum(abs(d) >= abs(obs) for d in v)}; rozłącznych {len(osobne)}, z równie dużą {sum(abs(d) >= abs(obs) for d in osobne)}")
    with open(p.T / "h2_placebo.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["porownanie_z", "T", "roznica_log", "n_wsad", "n_porownanie"]); w.writerows(wiersze)
    print("4. Później: zmiana od tygodnia przed 22.10.2025")
    for l, a in (("I 2026", dt.date(2026, 1, 21)), ("IV 2026", dt.date(2026, 4, 21)), ("XII 2026", dt.date(2026, 12, 11))):
        k = a.toordinal() - t; Y, _ = zmiany(t, k - 3, k + 3)
        print(f"   {l:9s}", {g: opis([z for (h, _), (z, _) in Y.items() if h == g]) for g in (W, N, C)}, "wsad/Classified", f"{math.exp(roznica(Y, W, C)[0]):.2f}" if roznica(Y, W, C)[0] is not None else "brak")


def opis(v):
    return f"{math.exp(median(v)) - 1:+.1%} (n={len(v)})" if v else "brak danych"


ZP = {}
if __name__ == "__main__":
    main()
