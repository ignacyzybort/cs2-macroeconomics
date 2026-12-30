"""
Dane z cs2.sh, których brakuje w v20:
  1. tygodniowy wolumen Youpin+BUFF163 wokół 16.07.2025, z porównaniem do 2024 r. (Ryc. 2B),
  2. mediana cen Covert osobno dla skinów, które mogą dać nóż/rękawice, i tych, które nie mogą (H2).

Wymaga płatnego klucza Scale. Klucz demo nie wystarczy: ma 100 zapytań, 10 pozycji na zapytanie i 30 dni historii.
Uruchomienie: CS2SH_API_KEY=... python3 wolumen_chiny.py
Wyjście (katalog skryptu): wolumen_youpin_buff.csv, covert_podzial.csv. Tylko biblioteka standardowa.

Wolumen to SZACUNEK cs2.sh (aggregate.hourly_volume), łącznie dla Youpin i BUFF163. Platform nie da się rozdzielić.
"""
import csv
import datetime as dt
import gzip
import json
import os
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
BASE = os.environ.get("CS2SH_BASE", "https://api.cs2.sh")
KEY = os.environ.get("CS2SH_API_KEY", "")
TYGODNIE = range(-7, 7)
# tydzień 0 zaczyna się w środę: dzień zmiany w 2025 r. i ta sama środa w 2024 r.
START = {2024: dt.date(2024, 7, 17), 2025: dt.date(2025, 7, 16)}
BAZA = "2025-10-21"
DNI = ["2025-10-24", "2025-11-21", "2026-01-21", "2026-04-21", "2026-05-20", "2026-12-17"]


def zapytaj(sciezka, body=None):
    req = urllib.request.Request(BASE + sciezka, data=json.dumps(body).encode() if body else None, headers={
        "Authorization": f"Bearer {KEY}", "Accept-Encoding": "gzip", "Content-Type": "application/json"})
    for proba in range(6):
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                dane = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    dane = gzip.decompress(dane)
            time.sleep(0.12)  # limit: 10 zapytań na sekundę
            return json.loads(dane)
        except urllib.error.HTTPError as e:
            if e.code == 404 and body:  # żadna pozycja z paczki nie ma historii
                return {"items": {}}
            if e.code not in (429, 500, 502, 503, 504) or proba == 5:
                sys.exit(f"Błąd {e.code} dla {sciezka}: {e.read()[:300]!r}")
        except (urllib.error.URLError, TimeoutError) as e:
            if proba == 5:
                sys.exit(f"Brak połączenia: {e}")
        time.sleep(2 ** proba)


def historia(nazwy, start, end):
    """Dzienne dane aggregate; end nie wchodzi do zakresu."""
    for i in range(0, len(nazwy), 100):
        odp = zapytaj("/v1/archive/history", {"items": nazwy[i:i + 100], "start": start, "end": end, "interval": "1d"})
        for nazwa, x in odp["items"].items():
            yield nazwa, {b["bucket"][:10]: b["aggregate"] for b in x["data"] if b.get("aggregate")}
        print(f"\r  {min(i + 100, len(nazwy))}/{len(nazwy)}", end="", flush=True)
    print()


def podziel_covert(items):
    """Covert nadaje się na wsad, jeśli pochodzi ze skrzynki, w której są noże lub rękawice (★)."""
    zrodla = {c for n, x in items.items() if n.startswith("★") for c in x.get("containers") or []}
    grupy = {}
    for n, x in items.items():
        if x.get("category") != "skin" or n.startswith("★") or x.get("stattrak") or x.get("souvenir") or x.get("variant"):
            continue
        tier = (x.get("rarity") or {}).get("tier")
        if tier == 6:
            grupy[n] = "covert_nadaje_sie" if zrodla & set(x.get("containers") or []) else "covert_nie_nadaje_sie"
        elif tier == 5:
            grupy[n] = "classified"
    return grupy


def main():
    if not KEY:
        sys.exit("Ustaw zmienną CS2SH_API_KEY.")
    plan = str(zapytaj("/v1/account").get("plan", ""))
    if plan.lower() in ("demo", "developer"):
        sys.exit(f"Plan {plan} nie obejmuje potrzebnej historii. Potrzebny jest Scale.")
    items = zapytaj("/v1/schema")["items"]

    grupy = podziel_covert(items)
    print("1/2 Ceny Covert i Classified")
    zmiany = defaultdict(lambda: defaultdict(list))
    for nazwa, dni in historia(sorted(grupy), BAZA, "2026-12-18"):
        baza = (dni.get(BAZA) or {}).get("ask")
        if not baza:  # 0 oznacza brak ceny
            continue
        for d in DNI:
            ask = (dni.get(d) or {}).get("ask")
            if ask:
                for g in {grupy[nazwa], grupy[nazwa].split("_")[0]}:
                    zmiany[g][d].append((ask / baza - 1) * 100)
    with open(HERE / "covert_podzial.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["grupa", "dzien", "n", "mediana_zmiany_proc"])
        for g in sorted(zmiany):
            for d in DNI:
                v = zmiany[g][d]
                if v:
                    w.writerow([g, d, len(v), round(median(v), 1)])
                    print(f"  {g:24s} {d}  n={len(v):4d}  {median(v):+6.1f}%")
    print("  Kontrola: 21.11.2025 powinno być covert ok. +26,3 i classified ok. +0,2 (publikacja cs2.sh).")

    print("2/2 Wolumen Youpin+BUFF163")
    nazwy = sorted(n for n, x in items.items() if not x.get("variant") and x.get("category") in
                   ("skin", "vanilla_skin", "sticker", "container", "agent", "keychain", "patch", "music_kit"))
    suma = {r: defaultdict(float) for r in START}
    dzien_tyg = {str(s + dt.timedelta(days=7 * t + k)): (r, t) for r, s in START.items() for t in TYGODNIE for k in range(7)}
    dni_z_danymi = set()
    for rok, s in START.items():
        od, do = s + dt.timedelta(days=7 * TYGODNIE[0]), s + dt.timedelta(days=7 * (TYGODNIE[-1] + 1))
        for _, dni in historia(nazwy, str(od), str(do)):
            for d, a in dni.items():
                if a.get("hourly_volume") is not None and d in dzien_tyg:
                    suma[rok][dzien_tyg[d][1]] += a["hourly_volume"]
                    dni_z_danymi.add(d)
    braki = sorted(set(dzien_tyg) - dni_z_danymi)
    if braki:
        print("  UWAGA, dni bez żadnych danych (tygodnie są zaniżone):", braki)
    if not all(suma[r][t] for r in START for t in TYGODNIE):
        sys.exit("Brak wolumenu w części tygodni: nie liczę indeksu.")
    idx = {r: [round(suma[r][t] / suma[r][-1] * 100, 1) for t in TYGODNIE] for r in START}
    with open(HERE / "wolumen_youpin_buff.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["tydzien", "sprzedaz_2024", "sprzedaz_2025", "indeks_2024", "indeks_2025"])
        for i, t in enumerate(TYGODNIE):
            w.writerow([t, round(suma[2024][t]), round(suma[2025][t]), idx[2024][i], idx[2025][i]])
    print("  Do wykresu (youpinBuff):", idx[2025])
    zm = {r: sum(suma[r][t] for t in TYGODNIE if t >= 0) / sum(suma[r][t] for t in TYGODNIE if t < 0) for r in START}
    print(f"  7 tygodni po / 7 przed: 2025 {zm[2025] - 1:+.1%}, 2024 {zm[2024] - 1:+.1%}, "
          f"względem 2024: {zm[2025] / zm[2024] - 1:+.1%}")


if __name__ == "__main__":
    main()
