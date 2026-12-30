"""
Kapitalizacja rynku CS2 (Pricempire) vs. szczyt graczy online (Steam Charts), 2020-2026.

Punkty kapitalizacji są odczytywane z prezentacji v19 (tablica postGap): szereg Pricempire,
częściowo za publikacjami Steam Dashboard (steamdb.com) i Skin.Club. Miesięczne szczyty graczy
pochodzą z publicznej tabeli steamcharts.com/app/730.

Wyjście: wykres_2_marketcap_vs_gracze_2020_2026.png oraz .svg
"""
import re
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# --- 1. Kotwice kapitalizacji W [mld USD] z v19 (szereg Pricempire) ---
html = open("makroekonomia_wirtualnej_gospodarki_cs2_2020_2026_v19_macro.html", encoding="utf-8").read()
block = re.search(r"const postGap = \[(.*?)\];", html, re.S).group(1)
anchors = re.findall(r"\{ t: ([\d.]+), v: ([\d.]+), lbl: '[^']*' \}", block)
anchors = [(float(t), float(v)) for t, v in anchors]
anchors.sort()
ta = np.array([a[0] for a in anchors])
va = np.array([a[1] for a in anchors])

# --- 2. Miesięczne szczyty graczy online [mln] (Steam Charts) ---
peaks = {
    2020: [0.817, 0.917, 1.146, 1.306, 1.193, 1.009, 0.858, 0.925, 0.978, 0.944, 1.037, 1.164],
    2021: [1.125, 1.123, 1.199, 1.148, 1.087, 0.930, 0.764, 0.803, 0.943, 0.865, 0.936, 0.951],
    2022: [0.992, 0.995, 0.988, 1.013, 0.924, 0.907, 0.928, 1.040, 1.100, 1.079, 1.129, 1.065],
    2023: [1.200, 1.354, 1.519, 1.510, 1.803, 1.666, 1.223, 1.370, 1.556, 1.365, 1.161, 1.248],
    2024: [1.278, 1.348, 1.522, 1.619, 1.615, 1.511, 1.342, 1.426, 1.473, 1.484, 1.557, 1.740],
    2025: [1.594, 1.783, 1.818, 1.812, 1.712, 1.726, 1.427, 1.502, 1.571, 1.588, 1.597, 1.620],
    2026: [1.654, 1.628, 1.718, 1.565, 1.489, 1.574, 1.421, 1.331, 1.451, 1.402, 1.300],
}
months = pd.date_range("2020-01-01", "2026-11-01", freq="MS")
players = np.array([p for y in sorted(peaks) for p in peaks[y]])[: len(months)]

# --- 3. Daty punktów (bez próbkowania miesięcznego, które gubiło dołek z 26.10.2025) ---
def to_date(t):
    y = int(t)
    return pd.Timestamp(y, 1, 1) + pd.Timedelta(days=(t - y) * (366 if y % 4 == 0 else 365))
dates = [to_date(t) for t in ta]

# --- 4. Wykres ---
plt.style.use("seaborn-v0_8-whitegrid")
plt.rcParams["svg.fonttype"] = "none"
fig, ax1 = plt.subplots(figsize=(13, 5.6), dpi=200)
ax2 = ax1.twinx()
ax2.grid(False)

color_m, color_p = "#0077b6", "#f77f00"

ax2.bar(months, players, width=22, color=color_p, alpha=0.18, label="Szczyt graczy online (miesięcznie, mln, Steam Charts)")
ax2.set_ylabel("Szczyt graczy online [mln]", color=color_p, fontsize=10, fontweight="bold")
ax2.tick_params(axis="y", labelcolor=color_p)
ax2.set_ylim(0, 2.4)

ax1.plot(dates, va, color=color_m, linewidth=2.2, marker="o", markersize=3, label="Kapitalizacja rynku W [mld USD] (Pricempire, odczytane punkty)")
ax1.fill_between(dates, va, color=color_m, alpha=0.10)
ax1.set_ylabel("Kapitalizacja rynku W [mld USD]", color=color_m, fontsize=10, fontweight="bold")
ax1.tick_params(axis="y", labelcolor=color_m)
ax1.set_ylim(0, 12)

notes = [
    ("2020-01-15", 0.72, "I 2020: 0,72 mld", (10, -18)),
    ("2023-09-27", 5.24, "Premiera CS2: 5,24 mld", (-10, 18)),
    ("2025-07-16", 8.46, "T+7: 8,46 mld", (-80, -22)),
    ("2025-10-16", 10.41, "Szczyt: 10,41 mld (16.10.2025)", (-190, 8)),
    ("2025-10-26", 6.66, "Po trade-upie: 6,66 mld (26.10.2025)", (-150, -45)),
    ("2026-12-12", 5.53, "12.12.2026: 5,53 mld", (-95, -28)),
]
for d, v, txt, off in notes:
    dt = pd.Timestamp(d)
    ax1.scatter([dt], [v], color="#d62828", s=30, zorder=6)
    ax1.annotate(txt, xy=(dt, v), xytext=off, textcoords="offset points",
                 fontsize=8.2, fontweight="bold", color="#d62828",
                 arrowprops=dict(arrowstyle="->", color="#d62828", lw=0.9))

ax1.xaxis.set_major_locator(mdates.YearLocator())
ax1.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
ax1.set_xlim(pd.Timestamp("2019-12-01"), pd.Timestamp("2027-02-01"))

h1, l1 = ax1.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
ax1.legend(h1 + h2, l1 + l2, loc="upper left", frameon=True, facecolor="white",
           framealpha=0.92, fontsize=8.6)

plt.title("Kapitalizacja rynku CS2 (Pricempire) vs. szczyt graczy online (Steam Charts), 2020–2026",
          fontsize=12, fontweight="bold", pad=12)
plt.tight_layout()
plt.savefig("wykres_2_marketcap_vs_gracze_2020_2026.png", dpi=200)
plt.savefig("wykres_2_marketcap_vs_gracze_2020_2026.svg")
print("saved: wykres_2_marketcap_vs_gracze_2020_2026.png/.svg")
print("anchor n =", len(anchors), "| months =", len(months))
