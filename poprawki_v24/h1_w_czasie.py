"""H1 w czasie: dzienny kurs CSFloat, Youpin i BUFF163 względem Steam (OpenSkin, 1.07-29.12.2026). Zasady: ZASADY.md. Bez internetu."""
import csv, json, random, sys
from collections import defaultdict
from statistics import median
import pobierz as p
sys.dont_write_bytecode = True
PROG = {"csfloat": 0.8919, "youpin": 0.8783, "buff": 0.8919}
OD, DO = "2026-07-01", "2026-12-29"


def proba(nazwa):
    if nazwa == "A":
        S = json.loads((p.D / "h1_probe.json").read_text())
    else:
        S = {m: {n: {d: c for d, c, _ in v if c} for n, v in p.wczytaj(f"h1b_{m}").items()} for m in ("steam", *PROG)}
    return {m: {n: {d: c for d, c in v.items() if OD <= d <= DO} for n, v in x.items()} for m, x in S.items()}


def kursy(S, m):
    """{przedmiot: {dzień: kurs}} dla stałego zestawu."""
    K = {n: {d: S[m][n][d] / c for d, c in v.items() if d in S[m].get(n, {})} for n, v in S["steam"].items()}
    return {n: k for n, k in K.items() if len(k) >= 120}


def mediany(K, nazwy=None):
    dni = defaultdict(list)
    for n in nazwy or K:
        for d, r in K[n].items():
            dni[d].append(r)
    D = {d: median(v) for d, v in dni.items() if len(v) >= 50}
    M = defaultdict(list)
    for d, r in D.items():
        M[d[:7]].append(r)
    return D, {k: median(v) for k, v in M.items()}


def main():
    wynik, szereg = [], {}
    for pr in "AB":
        S = proba(pr)
        for m, prog in PROG.items():
            K = kursy(S, m); D, M = mediany(K); szereg[pr, m] = D
            los = random.Random(1); N = sorted(K)
            B = [mediany(K, los.choices(N, k=len(N)))[1] for _ in range(2000 if "--szybko" not in sys.argv else 200)]
            lo, hi = min(D, key=D.get), max(D, key=D.get)
            print(f"próba {pr} {m:8s} n={len(K)} dni={len(D)} min={D[lo]:.3f} ({lo}) max={D[hi]:.3f} ({hi}) dni >= {prog:.3f}: {sum(r >= prog for r in D.values())}")
            for k in sorted(M):
                b = sorted(x[k] for x in B if k in x); a, z = b[int(.025 * len(b))], b[int(.975 * len(b)) - 1]
                wynik.append([pr, m, k, len(K), round(M[k], 4), round(a, 4), round(z, 4), round(1 - M[k] / prog, 4)])
                print(f"   {k} kurs={M[k]:.3f} [{a:.3f}; {z:.3f}] premia ponad opłaty={1 - M[k] / prog:+.1%}")
    with open(p.T / "h1_miesiace.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["proba", "platforma", "miesiac", "n", "kurs", "ci_dol", "ci_gora", "premia_ponad_oplaty"]); w.writerows(wynik)
    with open(p.T / "h1_dni.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["proba", "platforma", "dzien", "kurs"])
        w.writerows([pr, m, d, round(r, 4)] for (pr, m), D in szereg.items() for d, r in sorted(D.items()))


if __name__ == "__main__":
    main()
