"""Aneks A1: kontrola cen sprzedaży CSFloat na pojedynczych transakcjach (płatne API OpenSkin, 10 kredytów za przedmiot). Zasady: ZASADY.md.
Pobranie: OPENSKIN_KEY_FILE=/ścieżka/do/klucza python3 a1_sprzedaze.py pobierz. Samo liczenie nie wymaga klucza ani internetu."""
import json, os, random, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
from statistics import median
import pobierz as p
sys.dont_write_bytecode = True
h = p.h; PLIK = p.D / "a1_csfloat.json"; OD, DO = "2026-12-08", "2026-12-28"
ST, CF = (h.wczytaj(f"sprzedaz_{k}.json")["items"] for k in ("steam", "csfloat"))
waz = lambda dane, pole, od, do: h.mediana_wazona((x["price"], x["volume"]) for x in dane if od <= x[pole][:10] <= do)
P212 = [n for n in p.A if all(waz(X.get(n, {}).get("data", []), q, "2026-11-29", DO)[1] >= h.MIN_SPRZEDAZY for X, q in ((ST, "bucket"), (CF, "date")))]
N = random.Random(24).sample(sorted(P212), 100)


def pobierz():
    klucz = Path(os.environ["OPENSKIN_KEY_FILE"]).read_text(encoding="utf-8-sig").strip()
    W = json.loads(PLIK.read_text()) if PLIK.exists() else {}
    for n in N:
        if n in W:
            continue
        u = f"https://api-v2.openskin.dev/v2/prices/{urllib.parse.quote(n, safe='')}/sales?" + urllib.parse.urlencode({"granularity": "individual", "market": "csfloat", "from": OD, "to": DO, "limit": 500})
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"X-API-Key": klucz, "User-Agent": "curl/8"}), timeout=60) as r:
                W[n] = json.loads(r.read())["data"]
        except urllib.error.HTTPError as e:
            PLIK.write_text(json.dumps(W)); sys.exit(f"HTTP {e.code} dla {n}: {e.read()[:200]!r}")     # nie ponawiamy, żeby nie tracić kredytów
        PLIK.write_text(json.dumps(W)); time.sleep(.3)
        if len(W) == 1: print("pierwsza odpowiedź, pola:", {k: (v if not isinstance(v, (list, dict)) else f"{type(v).__name__} {len(v)}") for k, v in W[n].items()})
    print("pobrane:", len(W))


def licz():
    W = json.loads(PLIK.read_text()); ile = nietyp = 0; wynik = {k: [] for k in ("cs2.sh, średnie dzienne", "OpenSkin, wszystkie", "OpenSkin, bez nietypowych")}; para = []; dni = []
    for n in N:
        R = W[n].get("rows") or []
        st, ks = waz(ST[n]["data"], "bucket", OD, DO); a, ka = waz(CF[n]["data"], "date", OD, DO)
        f = sorted(float(x["float_value"]) for x in R if x.get("float_value")); prog = f[len(f) // 10] if len(f) >= 10 else -1
        c = [float(x["price"]) for x in R]
        z = [float(x["price"]) for x in R if x["stickers"] in ("[]", "", None, []) and not x.get("charm") and not (x.get("float_value") and float(x["float_value"]) < prog)]
        ile += len(c); nietyp += len(c) - len(z); dni.append((len(c), ka))
        if min(ks, ka, len(c), len(z)) < h.MIN_SPRZEDAZY:
            continue
        for k, v in zip(wynik, (a, median(c), median(z))): wynik[k].append(v / st)
        para.append(median(z) / a - 1)
    print(f"przedmiotów {len(para)}, sprzedaży {ile}, odrzucone jako nietypowe {nietyp / ile:.0%}")
    print("liczba sprzedaży OpenSkin / cs2.sh dla tych samych przedmiotów:", round(sum(a for a, _ in dni) / sum(b for _, b in dni), 3))
    for k, r in list(wynik.items()) + [("różnica: bez nietypowych / cs2.sh", para)]:
        los = random.Random(1); b = sorted(median(los.choices(r, k=len(r))) for _ in range(4000))
        print(f"  {k:36s} mediana={median(r):.4f} [{b[100]:.3f}; {b[3899]:.3f}]" + ("" if r is para else f" premia ponad opłaty={1 - median(r) / .8919:.1%} do {1 - median(r) / .9106:.1%}"))


if __name__ == "__main__":
    print("z ≥5 sprzedaży na obu rynkach:", len(P212), "| wylosowane:", len(N))
    if sys.argv[1:] == ["pobierz"]:
        pobierz()
    if PLIK.exists():
        licz()
