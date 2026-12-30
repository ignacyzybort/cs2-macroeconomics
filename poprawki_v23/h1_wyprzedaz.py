"""
Sprawdzenia H1 dodane w v23 (dane zapisane w poprawki_v21/demo_2026-12-29, bez internetu i klucza):
  1. premia na Youpin (prowizja 1%, wypłata bez opłaty),
  2. kurs CSFloat/Steam na cenach sprzedaży przed zimową wyprzedażą Steam (17.12.2026-4.01.2027) i w jej trakcie.
Dzień 17.12 pominięty, bo wyprzedaż zaczęła się w jego trakcie. To porównanie przed/po, a nie dowód przyczyny.
"""
import random
import sys
from pathlib import Path
from statistics import median

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "poprawki_v21"))
import demo_h1 as h

PRZED, W_TRAKCIE = ("2026-11-29", "2026-12-17"), ("2026-12-18", "2026-12-29")   # koniec nie wchodzi do zakresu
KURS_YOUPIN = (1 - 15 / 115) / (1 - 0.01)      # 0,878: kurs wynikający z samych opłat


def przedzial(r):
    los = random.Random(1)
    b = sorted(median(los.choices(r, k=len(r))) for _ in range(4000))
    return f"{median(r):.4f} (95% przedział {b[100]:.3f}-{b[3899]:.3f})"


def cena(dane, pole, okres):
    return h.mediana_wazona((x["price"], x["volume"]) for x in dane if okres[0] <= x[pole][:10] < okres[1])


def main():
    plynne = h.plynne(h.wczytaj("prices_latest.json.gz")["items"])
    y = [h.pole(x, "youpin", "ask") / h.pole(x, "steam", "ask") for x in plynne.values() if h.pole(x, "youpin", "ask")]
    m = median(y)
    print(f"1. Youpin/Steam: n={len(y)} mediana={m:.4f} premia ponad opłaty={1 - m / KURS_YOUPIN:.4f}; "
          f"kurs >= {KURS_YOUPIN:.3f}: {sum(i >= KURS_YOUPIN for i in y) / len(y):.1%}")

    steam, csf = (h.wczytaj(f"sprzedaz_{k}.json")["items"] for k in ("steam", "csfloat"))
    a, b, zs, zc = [], [], [], []
    for n in random.Random(h.ZIARNO).sample(sorted(plynne), h.ILE):
        s, c = steam.get(n, {}).get("data", []), csf.get(n, {}).get("data", [])
        s1, s2, c1, c2 = cena(s, "bucket", PRZED), cena(s, "bucket", W_TRAKCIE), cena(c, "date", PRZED), cena(c, "date", W_TRAKCIE)
        if min(s1[1], s2[1], c1[1], c2[1]) >= h.MIN_SPRZEDAZY:
            a.append(c1[0] / s1[0]); b.append(c2[0] / s2[0]); zs.append(s2[0] / s1[0]); zc.append(c2[0] / c1[0])
    print(f"2. CSFloat/Steam, sprzedaże, {len(a)} przedmiotów z co najmniej {h.MIN_SPRZEDAZY} sprzedażami w obu okresach i na obu rynkach")
    print("   przed wyprzedażą:", przedzial(a))
    print("   w trakcie:       ", przedzial(b))
    print("   zmiana kursu:    ", przedzial([j / i for i, j in zip(a, b)]))
    print("   zmiana ceny Steam:  ", przedzial(zs))
    print("   zmiana ceny CSFloat:", przedzial(zc))


if __name__ == "__main__":
    main()
