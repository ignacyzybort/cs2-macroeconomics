"""H3: czy po Trade Protection (16.07.2025) handel przeszedł na Steam. Liczba i wartość transakcji Steam (OpenSkin), 2025 wobec 2024. Zasady: ZASADY.md."""
import csv, datetime as dt, random, sys
from statistics import median
import pobierz as p
sys.dont_write_bytecode = True
START = {2024: dt.date(2024, 7, 17), 2025: dt.date(2025, 7, 16)}


def tygodnie(H, rok):
    out = {}
    for n, v in H.items():
        w = {}
        for d, c, k in v:
            t = (dt.date.fromisoformat(d) - START[rok]).days // 7
            if -7 <= t <= 6 and c and k:
                a = w.setdefault(t, [0, 0]); a[0] += k; a[1] += k * c
        out[n] = w
    return out


def suma(T, nazwy, t, i):
    return sum(T[n].get(t, (0, 0))[i] for n in nazwy)


def did(T, nazwy, i):
    r = {a: sum(suma(T[a], nazwy, t, i) for t in range(7)) / sum(suma(T[a], nazwy, t, i) for t in range(-7, 0)) for a in START}
    return r[2025] / r[2024] - 1, r[2025] - 1, r[2024] - 1


def main():
    H2 = p.wczytaj("h2_steam"); wiersze = []
    for nazwa, T in (("820 losowych płynnych", {a: tygodnie(p.wczytaj(f"h3_{a}"), a) for a in START}), ("Covert i Classified", {a: tygodnie(H2, a) for a in START})):
        N = sorted(n for n in T[2024] if all(any(t < 0 for t in T[a].get(n, {})) for a in START))
        print(f"{nazwa}: {len(N)} przedmiotów ze sprzedażą w obu latach")
        for i, l in ((0, "liczba transakcji"), (1, "wartość")):
            d, r25, r24 = did(T, N, i); los = random.Random(1)
            b = sorted(did(T, los.choices(N, k=len(N)), i)[0] for _ in range(1000))
            top = max(suma(T[2025], [n], t, i) and sum(suma(T[2025], [n], u, i) for u in range(-7, 7)) for n in N for t in (0,)) / sum(suma(T[2025], N, u, i) for u in range(-7, 7))
            m = median(x for x in ((sum(suma(T[2025], [n], t, i) for t in range(7)) / max(1e-9, sum(suma(T[2025], [n], t, i) for t in range(-7, 0)))) / (max(1e-9, sum(suma(T[2024], [n], t, i) for t in range(7))) / sum(suma(T[2024], [n], t, i) for t in range(-7, 0))) for n in N)) - 1
            print(f"  {l:18s} 2025 {r25:+.1%}, 2024 {r24:+.1%}, względem 2024: {d:+.1%} [{b[25]:+.1%}; {b[974]:+.1%}]; mediana przedmiotu {m:+.1%}; największy przedmiot = {top:.0%} sumy")
            for a in START:
                for t in range(-7, 7): wiersze.append([nazwa, l, a, t, round(suma(T[a], N, t, i) / suma(T[a], N, -1, i) * 100, 1)])
    with open(p.T / "h3_steam_tygodnie.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["proba", "miara", "rok", "tydzien", "indeks_tydzien_-1"]); w.writerows(wiersze)


if __name__ == "__main__":
    main()
