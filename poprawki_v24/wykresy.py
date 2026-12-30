"""Rysuje ryc_H1.svg, ryc_H2.svg i ryc_H3.svg z plików CSV w tym folderze. Tylko biblioteka standardowa."""
import csv, datetime as dt, math
from collections import defaultdict
from pathlib import Path
from statistics import median
T = Path(__file__).resolve().parent
SZARY, SIATKA, INK = "#64748b", "#e2e8f0", "#334155"
KOL = {"csfloat": ("CSFloat", "#2563eb"), "youpin": ("Youpin", "#b45309"), "buff": ("BUFF163", "#0d9488")}


def czytaj(n):
    with open(T / n, encoding="utf-8") as f: return list(csv.DictReader(f))


class Svg:
    def __init__(s, w, h, tytul):
        s.w, s.h, s.e = w, h, [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{2 * w}" height="{2 * h}" font-family="Inter, Arial, sans-serif" role="img"><title>{tytul}</title><rect width="{w}" height="{h}" fill="#fff"/>']
    def linia(s, x1, y1, x2, y2, k=SIATKA, g=1, d=""): s.e.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{k}" stroke-width="{g}"' + (f' stroke-dasharray="{d}"' if d else "") + "/>")
    def t(s, x, y, txt, a="start", r=10.5, k=SZARY, b=400): s.e.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{r}" font-weight="{b}" fill="{k}">{txt}</text>')
    def lamana(s, P, k, g=2, d=""): s.e.append(f'<polyline fill="none" stroke="{k}" stroke-width="{g}" stroke-linejoin="round" stroke-linecap="round" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}"' + (f' stroke-dasharray="{d}"' if d else "") + "/>")
    def kropka(s, x, y, k, r=4.5): s.e.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{k}" stroke="#fff" stroke-width="2"/>')
    def legenda(s, x, y, L, krok=95):
        for i, (n, k, d) in enumerate(L):
            s.linia(x + i * krok, y - 3.5, x + i * krok + 18, y - 3.5, k, 2.4, d); s.t(x + i * krok + 23, y, n, k=INK)
    def zapisz(s, n): (T / n).write_text("\n".join(s.e) + "\n</svg>\n", encoding="utf-8")


def h1():
    s = Svg(600, 310, "Kurs salda Steam na trzech platformach, VII-XII 2026"); L, P, G, D = 48, 585, 30, 250
    d0 = dt.date(2026, 7, 1); X = lambda d: L + (d - d0).days / 182 * (P - L); Y = lambda v: D - (v - .6) / .35 * (D - G)
    for v in (.6, .7, .8, .9): s.linia(L, Y(v), P, Y(v)); s.t(L - 7, Y(v) + 4, f"{v:.1f}".replace(".", ","), "end")
    for m, n in enumerate(("VII", "VIII", "IX", "X", "XI", "XII")): s.t(X(dt.date(2026, 7 + m, 15)), D + 17, n, "middle")
    for v, n, dy in ((.8919, "Próg z samych opłat: CSFloat i BUFF163 0,892", -14), (.8783, "Youpin 0,878", 13)):
        s.linia(L, Y(v), P, Y(v), SZARY, 1.4, "5,3"); s.t(L + 6, Y(v) + dy, n, k=INK, r=10)
    W = defaultdict(lambda: defaultdict(list))
    for r in czytaj("h1_dni.csv"):
        d = dt.date.fromisoformat(r["dzien"]); W[r["platforma"]][(d - d0).days // 7].append(float(r["kurs"]))
    for m, (n, k) in KOL.items():
        s.lamana([(X(d0 + dt.timedelta(days=7 * t + 3)), Y(median(v))) for t, v in sorted(W[m].items())], k)
    s.legenda(L, D + 42, [(n, k, "") for n, k in KOL.values()]); s.t(L, 16, "Cena poza Steam / cena sprzedaży na Steam (mediana tygodnia, próby A i B)", r=11, k=INK, b=600); s.zapisz("ryc_H1.svg")


def h2():
    s = Svg(600, 300, "H2: efekt trade-upu na tle okresów sprzed trade-upu"); L, P, G, D = 58, 585, 34, 250
    R = [r for r in czytaj("h2_placebo.csv") if r["porownanie_z"] == "classified"]; d0, d1 = dt.date(2024, 6, 1), dt.date(2025, 11, 15)
    X = lambda d: L + (d - d0).days / (d1 - d0).days * (P - L); Y = lambda v: D - (v + 20) / 160 * (D - G)
    for v in (0, 40, 80, 120): s.linia(L, Y(v), P, Y(v), SIATKA if v else "#94a3b8"); s.t(L - 7, Y(v) + 4, f"{v:+d}%" if v else "0%", "end")
    for a, m, n in ((2024, 7, "VII 2024"), (2024, 10, "X"), (2025, 1, "I 2025"), (2025, 4, "IV"), (2025, 7, "VII"), (2025, 10, "X")): s.t(X(dt.date(a, m, 1)), D + 17, n, "middle")
    s.lamana([(X(dt.date.fromisoformat(r["T"])), Y((math.exp(float(r["roznica_log"])) - 1) * 100)) for r in R], SZARY)
    s.t(X(dt.date(2024, 12, 20)), Y(10) - 4, f"{len(R)} okresów sprzed trade-upu: od −4,5% do +7,0%", "middle", k=INK)
    x = X(dt.date(2025, 10, 22)); s.linia(x, Y(0), x, Y(121.2), "#b45309", 1.2, "3,3"); s.kropka(x, Y(121.2), "#b45309", 5.5); s.t(x - 11, Y(121.2) + 17, "Trade-up 22.10.2025: +121%", "end", 11, INK, 700)
    s.t(L, 16, "O ile wsad (Covert) podrożał po miesiącu względem Classified, ceny Steam", r=11, k=INK, b=600); s.t(L, D + 38, "Każdy punkt linii to ten sam pomiar dla innego dnia początkowego.", r=10); s.zapisz("ryc_H2.svg")


def h3():
    s = Svg(640, 300, "H3: wartość sprzedaży na Steam wokół Trade Protection"); G, D = 52, 235; Y = lambda v: D - (v - 80) / 65 * (D - G)
    R = [r for r in czytaj("h3_steam_tygodnie.csv") if r["miara"] == "wartość"]
    for i, (p, n) in enumerate((("820 losowych płynnych", "661 losowych przedmiotów"), ("Covert i Classified", "1 025 skinów Covert i Classified"))):
        L = 44 + i * 306; P = L + 276; X = lambda t: L + (t + 7) / 13 * (P - L)
        for v in (80, 100, 120, 140): s.linia(L, Y(v), P, Y(v), "#94a3b8" if v == 100 else SIATKA); (i or s.t(L - 7, Y(v) + 4, v, "end"))
        for t in range(-6, 7, 2): s.t(X(t), D + 16, f"{t:+d}".replace("-", "−") if t else "0", "middle")
        s.linia(X(0), G - 4, X(0), D, SZARY, 1.2, "3,3"); s.t(X(0) + 4, G + 3, "16.07", r=10, k=INK); s.t(L, G - 14, n, k=INK, b=600)
        for a, k, d in ((2024, "#94a3b8", "4,3"), (2025, "#2563eb", "")):
            s.lamana([(X(int(r["tydzien"])), Y(float(r["indeks_tydzien_-1"]))) for r in R if r["proba"] == p and r["rok"] == str(a)], k, 2.2, d)
    s.t(44, 16, "Wartość sprzedaży na Steam, tydzień przed zmianą = 100", r=11, k=INK, b=600); s.t(44, D + 34, "Tydzień względem Trade Protection", r=10); s.legenda(44, D + 54, [("2025", "#2563eb", ""), ("2024 (porównanie)", "#94a3b8", "4,3")], 80); s.zapisz("ryc_H3.svg")


h1(); h2(); h3()
