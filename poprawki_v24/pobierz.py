"""Pobiera dane z darmowego API OpenSkin (bez klucza) do dane_surowe/. Zapisane pliki pomija. Surowych danych nie publikujemy."""
import gzip, json, random, sys, time, urllib.request
from pathlib import Path
sys.dont_write_bytecode = True
T = Path(__file__).resolve().parent; D = T / "dane_surowe"
sys.path.insert(0, str(T.parent / "poprawki_v21"))
import demo_h1 as h
from wolumen_chiny import podziel_covert

L = sorted(h.plynne(h.wczytaj("prices_latest.json.gz")["items"]))
A = random.Random(h.ZIARNO).sample(L, h.ILE)
B = random.Random(24).sample(sorted(set(L) - set(A)), 500)
GRUPY = podziel_covert(h.wczytaj("schema.json.gz")["items"])


def pobierz(plik, nazwy, rynek, od, do, paczka=500):
    for i in range(0, len(nazwy), paczka):
        p = D / f"{plik}_{i // paczka}.json.gz"
        if p.exists():
            continue
        body = json.dumps({"items": nazwy[i:i + paczka], "marketplace": rynek, "interval": "daily", "from": od, "to": do}).encode()
        r = urllib.request.Request("https://api.openskin.dev/v1/history/batch", data=body, headers={
            "Content-Type": "application/json", "Accept-Encoding": "gzip", "User-Agent": "curl/8"})
        with urllib.request.urlopen(r, timeout=300) as x:
            b = x.read()
        b = gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b
        d = json.loads(b)["data"]
        p.write_bytes(gzip.compress(json.dumps({n: [[q["timestamp"][:10], q.get("price"), q.get("volume")] for q in v or []] for n, v in d.items()}).encode()))
        print(p.name, len(d), "przedmiotów,", sum(len(v or []) for v in d.values()), "punktów", flush=True); time.sleep(3)


def wczytaj(plik):
    out = {}
    for p in sorted(D.glob(f"{plik}_[0-9]*.json.gz")):
        out.update(json.loads(gzip.decompress(p.read_bytes())))
    return out


if __name__ == "__main__":
    for m in ("steam", "csfloat", "youpin", "buff"):
        pobierz(f"h1b_{m}", B, m, "2026-07-01", "2026-12-29")
    pobierz("h2_steam", sorted(GRUPY), "steam", "2024-05-29", "2026-12-29", 280)
    for r, od, do in ((2024, "2024-05-29", "2024-09-03"), (2025, "2025-05-28", "2025-09-02")):
        pobierz(f"h3_{r}", A + B, "steam", od, do)
