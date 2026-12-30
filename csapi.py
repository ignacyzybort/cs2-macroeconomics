import os
import pandas as pd
import numpy as np

API_KEY = os.environ.get("CS2SH_API_KEY", "")
if API_KEY:
    import requests
    fx = requests.get("https://api.cs2.sh/v1/fx", headers={"Authorization": f"Bearer {API_KEY}"}, timeout=20).json()
    print("=== 1. KURS WALUT (GET /v1/fx) ===")
    print("USD/PLN:", (fx.get("rates") or fx).get("PLN"))
else:
    print("Brak CS2SH_API_KEY: pomijam kurs walut, liczę przekrój z pliku CSV.")

df = pd.read_csv("cs2sh_full_market_raw.csv")
# pola *_vol to liczba aktywnych ofert (dokumentacja cs2.sh), a nie sprzedaży
liq = df[
    (df["steam_ask"] >= 0.50) &
    (df["buff_ask"] >= 0.30) &
    (df["csf_ask"] >= 0.30) &
    (df["steam_vol"] >= 5) &
    (df["buff_vol"] >= 10)
].copy()

liq["buff_scm_%"] = liq["buff_ask"] / liq["steam_ask"] * 100
liq["csf_scm_%"] = liq["csf_ask"] / liq["steam_ask"] * 100
liq["yp_scm_%"] = liq["yp_ask"] / liq["steam_ask"] * 100

print(f"\n=== 2. CAŁY PŁYNNY RYNEK CS2 (N = {len(liq)} aktywów) ===")
for col in ["buff_scm_%", "csf_scm_%", "yp_scm_%"]:
    s = liq[col].dropna()
    med = s.median()
    q25, q75 = s.quantile([0.25, 0.75])
    print(f"{col:11s} | N={len(s):4d} | Mediana: {med:.2f}% | IQR: [{q25:.2f}%, {q75:.2f}%] | Dyskonto: {100-med:.2f}% | Premia fiat: +{(100/med - 1)*100:.2f}%")

bins = [0, 10, 100, 1000, 1800, 1e6]
labels = ["<$10", "$10–$100", "$100–$1000", "$1000–$1800", ">$1800 (limit SCM)"]
active = df[(df["buff_ask"] > 0) & (df["buff_vol"] >= 5)].copy()
active["tier"] = pd.cut(active["buff_ask"], bins=bins, labels=labels)
active["on_scm"] = active["steam_ask"].notna() & (active["steam_ask"] > 0)
active["buff_scm_%"] = np.where(active["on_scm"], active["buff_ask"] / active["steam_ask"] * 100, np.nan)

print("\n=== 3. PODZIAŁ WG PROGÓW CENOWYCH BUFF I ODCIĘCIE LIMITU SCM ===")
print(active.groupby("tier", observed=False).agg(
    n_offshore=("item", "count"),
    pct_present_on_scm=("on_scm", lambda x: round(x.mean() * 100, 1)),
    median_buff_to_scm=("buff_scm_%", lambda x: round(x.median(), 2)),
).to_string())
