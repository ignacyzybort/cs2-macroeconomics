import os
import pandas as pd

BASKETS = {
    "knives_gloves": [
        "★ Karambit | Doppler (Factory New)",
        "★ M9 Bayonet | Doppler (Factory New)",
        "★ Sport Gloves | Nocts (Field-Tested)",
    ],
    "covert_inputs": [
        "AK-47 | Asiimov (Field-Tested)",
        "M4A4 | Temukau (Field-Tested)",
        "USP-S | Printstream (Field-Tested)",
    ],
    "control_group": [
        "Kilowatt Case",
        "Operation Riptide Case",
        "Howl Pin",
    ],
}

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "steam_scm_daily_raw-2.csv")

df_all = pd.read_csv(path)
# błędny wpis w źródle: M9 Bayonet 9.09.2026 po 11,55 zł
df_all = df_all[~(df_all["item"].str.contains("M9 Bayonet") & (df_all["price"] < 100) & (df_all["date"] >= "2025-01-01"))]
print("Uwaga: koszyk noży z SCM jest zniekształcony limitem ceny ok. 1 800 USD; wnioski o H2 opieramy na szerokiej próbie cs2.sh.")
print("=== DIAGNOSTYKA POBRANEGO PLIKU CSV ===")
diag = df_all.groupby("item").agg(
    dni=("date", "count"),
    od=("date", "min"),
    do=("date", "max"),
)
print(diag.to_string())

# Pełny kalendarz dzienny z forward-fill na całym szeregu historycznym
full_piv = (
    df_all.pivot_table(index="date", columns="item", values="price", aggfunc="median")
    .sort_index()
)
full_idx = pd.date_range(full_piv.index.min(), full_piv.index.max(), freq="D").strftime("%Y-%m-%d")
full_piv = full_piv.reindex(full_idx).ffill()


def event_window(ev_date: str, base_date: str, days: int = 30) -> pd.DataFrame:
    t0 = pd.to_datetime(ev_date)
    d_start = (t0 - pd.Timedelta(days=days)).strftime("%Y-%m-%d")
    d_end = (t0 + pd.Timedelta(days=days)).strftime("%Y-%m-%d")

    out = {}
    for g, items in BASKETS.items():
        avail = [it for it in items if it in full_piv.columns]
        if not avail:
            print(f"[WARN] Brak przedmiotów w koszyku: {g}")
            continue
        if base_date not in full_piv.index:
            print(f"[WARN] Data bazowa {base_date} poza zakresem ({full_piv.index.min()} .. {full_piv.index.max()})")
            continue
        sub = full_piv.loc[d_start:d_end, avail]
        base = full_piv.loc[base_date, avail]
        out[f"{g}_idx"] = (sub.div(base) * 100).mean(axis=1)
    return pd.DataFrame(out).round(2)


es_cov = event_window("2025-10-22", "2025-10-21")
if not es_cov.empty:
    print("\n=== 5. EVENT STUDY COVERT (2025-10-21 = 100) ===")
    print(es_cov.loc["2025-10-15":"2025-11-05"].to_string())

    print("\n=== 6. EKSTREMA ±30 DNI OD 22.10.2025 ===")
    for col in es_cov.columns:
        print(f"{col:18s} | Min: {es_cov[col].min():6.2f} ({es_cov[col].idxmin()}) | Max: {es_cov[col].max():6.2f} ({es_cov[col].idxmax()}) | Dzień +30: {es_cov[col].iloc[-1]:6.2f}")

es_t7 = event_window("2025-07-16", "2025-07-15")
if not es_t7.empty:
    print("\n=== 7. EVENT STUDY T+7 (2025-07-15 = 100) ===")
    print(es_t7.loc["2025-07-10":"2025-07-30"].to_string())
