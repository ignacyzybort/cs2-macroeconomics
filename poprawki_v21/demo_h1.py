"""
H1 na nowych danych z klucza demo cs2.sh (29.12.2026):
  1. przekrój ofert z całego rynku, te same filtry co w prezentacji (N = 13 663),
  2. ceny FAKTYCZNYCH sprzedaży z ok. 30 dni dla losowej próby 320 płynnych przedmiotów (Steam i CSFloat),
     do tego szacowana liczba sprzedaży Youpin+BUFF163.

CS2SH_API_KEY=... python3 demo_h1.py pobierz   (96 zapytań, limit klucza demo: 100)
python3 demo_h1.py                             (samo liczenie z zapisanych plików)
"""
import gzip, json, os, random, sys, time, urllib.error, urllib.request
from pathlib import Path
from statistics import median, quantiles

D = Path(__file__).resolve().parent / "demo_2026-12-29"
OD, DO = "2026-11-29", "2026-12-29"
ZIARNO, ILE, MIN_SPRZEDAZY = 2026, 320, 5   # ustalone przed obejrzeniem wyników
E_NISKI = (1 - 15 / 115) / (1 - 0.025)      # 0,892: kurs wynikający z samych opłat
ZRODLA = {"steam": ("/v1/archive/steam", {"interval": "1h"}), "csfloat": ("/v1/archive/csfloat", {}),
          "yp_buff": ("/v1/archive/history", {"interval": "1d"})}


def wczytaj(nazwa):
    b = (D / nazwa).read_bytes()
    return json.loads(gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b)


def pole(x, rynek, p):
    return (x.get(rynek) or {}).get(p) or 0


def plynne(items):
    return {n: x for n, x in items.items() if pole(x, "steam", "ask") >= .5 and pole(x, "buff", "ask") >= .3
            and pole(x, "csfloat", "ask") >= .3 and pole(x, "steam", "ask_volume") >= 5 and pole(x, "buff", "ask_volume") >= 10}


def pobierz(proba):
    klucz = os.environ["CS2SH_API_KEY"]
    for nazwa, (sciezka, extra) in ZRODLA.items():
        plik = D / f"sprzedaz_{nazwa}.json"
        wynik = json.loads(plik.read_text()) if plik.exists() else {"items": {}, "zrobione": []}
        for i in range(0, len(proba), 10):
            if i in wynik["zrobione"]:
                continue
            body = json.dumps({"items": proba[i:i + 10], "start": OD, "end": DO, **extra}).encode()
            req = urllib.request.Request("https://api.cs2.sh" + sciezka, data=body, headers={
                "Authorization": f"Bearer {klucz}", "Accept-Encoding": "gzip", "Content-Type": "application/json", "User-Agent": "curl/8"})
            try:
                b = urllib.request.urlopen(req, timeout=60).read()
                odp = json.loads(gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b)
            except urllib.error.HTTPError as e:
                if e.code != 404:
                    sys.exit(f"{nazwa} {i}: HTTP {e.code} {e.read()[:300]!r}")
                odp = {"items": {}}   # 404: żadna z 10 pozycji nie ma historii
            wynik["items"].update(odp["items"]); wynik["zrobione"].append(i)
            plik.write_text(json.dumps(wynik))
            time.sleep(0.3)
        print(nazwa, len(wynik["items"]))


def mediana_wazona(pary):
    pary = sorted((c, w) for c, w in pary if c and w)
    suma, s = sum(w for _, w in pary), 0
    for c, w in pary:
        s += w
        if s >= suma / 2:
            return c, suma
    return None, 0


def opis(nazwa, r):
    q = quantiles(r, n=4)
    print(f"  {nazwa:34s} n={len(r):6d}  mediana={median(r):.4f}  IQR=[{q[0]:.4f}; {q[2]:.4f}]")


def main():
    snap = wczytaj("prices_latest.json.gz")
    items = snap["items"]; L = plynne(items)
    print(f"1. OFERTY, {snap['response_time'][:16]} UTC: {len(items)} pozycji, płynnych {len(L)} ({len(L) / len(items):.1%})")
    for rynek in ("buff", "csfloat", "youpin"):
        opis(rynek + " / Steam", [pole(x, rynek, "ask") / pole(x, "steam", "ask") for x in L.values() if pole(x, rynek, "ask")])
    cf = [pole(x, "csfloat", "ask") / pole(x, "steam", "ask") for x in L.values()]
    print(f"  bez premii ponad opłaty (kurs >= {E_NISKI:.3f}): {sum(r >= E_NISKI for r in cf) / len(cf):.1%}")
    seg = [pole(x, "buff", "ask") / pole(x, "steam", "ask") for x in items.values()
           if 100 <= pole(x, "buff", "ask") < 1000 and pole(x, "buff", "ask_volume") >= 5 and pole(x, "steam", "ask")]
    opis("buff / Steam, 100-1000 USD", seg)

    proba = random.Random(ZIARNO).sample(sorted(L), ILE)
    if sys.argv[1:] == ["pobierz"]:
        pobierz(proba)
    if not (D / "sprzedaz_yp_buff.json").exists():
        return
    S = {k: wczytaj(f"sprzedaz_{k}.json")["items"] for k in ZRODLA}
    print(f"2. SPRZEDAŻE {OD} - {DO}, losowa próba {ILE} z {len(L)}")
    r, oferty = [], []
    for n in proba:
        s, vs = mediana_wazona((b["price"], b["volume"]) for b in S["steam"].get(n, {}).get("data", []))
        c, vc = mediana_wazona((b["price"], b["volume"]) for b in S["csfloat"].get(n, {}).get("data", []))
        if vs >= MIN_SPRZEDAZY and vc >= MIN_SPRZEDAZY:
            r.append(c / s); oferty.append(pole(L[n], "csfloat", "ask") / pole(L[n], "steam", "ask"))
    opis("CSFloat / Steam, sprzedaże", r)
    opis("te same pozycje, oferty", oferty)
    los = random.Random(1); boot = sorted(median(los.choices(r, k=len(r))) for _ in range(4000))
    print(f"  95% przedział mediany (bootstrap): {boot[100]:.3f} - {boot[3899]:.3f}; kurs >= {E_NISKI:.3f}: {sum(x >= E_NISKI for x in r) / len(r):.1%}")
    v = {k: sum((b.get("volume") or 0) if k != "yp_buff" else ((b.get("aggregate") or {}).get("hourly_volume") or 0)
                for n in proba for b in S[k].get(n, {}).get("data", [])) for k in ZRODLA}
    print("  liczba sprzedaży w próbie:", {k: round(x) for k, x in v.items()}, "| Youpin+BUFF / CSFloat =", round(v["yp_buff"] / v["csfloat"], 1))


if __name__ == "__main__":
    main()
