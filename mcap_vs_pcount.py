import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# 1. Dokładne odczyty z wykresu Pricempire dla początku 2020 r. (I – IV 2020)
early_2020_dates = [
    '2020-01-14', '2020-01-29', '2020-02-12', '2020-02-27',
    '2020-03-12', '2020-03-27', '2020-04-11', '2020-04-25'
]
early_2020_mcaps = [0.63, 0.55, 0.61, 0.64, 0.71, 0.69, 0.73, 0.72]

# 2. Mostek nad izolowaną anomalią w danych Pricempire (V – VIII 2020)
bridge_dates = ['2020-04-25', '2020-09-11']
bridge_mcaps = [0.72, 1.27]

# 3. Ciągły szereg Pricempire (IX 2020 – XI 2026)
pe_dates = [
    '2020-09-11', '2020-09-26', '2020-10-10', '2020-10-25', '2020-11-08',
    '2020-11-25', '2020-12-07', '2020-12-18', '2020-12-30',
    '2021-01-11', '2021-01-23', '2021-02-04', '2021-02-16', '2021-02-28', '2021-03-11',
    '2021-03-23', '2021-04-04', '2021-04-16', '2021-04-28', '2021-05-10', '2021-05-22',
    '2021-06-03', '2021-06-14', '2021-06-26', '2021-07-08', '2021-07-20', '2021-08-01',
    '2021-08-13', '2021-08-25', '2021-09-05', '2021-09-17', '2021-09-29', '2021-10-11',
    '2021-10-23', '2021-11-04', '2021-11-16', '2021-11-27', '2021-12-09', '2021-12-21',
    '2022-01-02', '2022-01-14', '2022-01-26', '2022-02-07', '2022-02-19', '2022-03-02',
    '2022-03-14', '2022-03-26', '2022-04-07', '2022-04-19', '2022-05-01', '2022-05-13',
    '2022-05-24', '2022-06-05', '2022-06-17', '2022-06-29', '2022-07-11', '2022-07-23',
    '2022-08-04', '2022-08-15', '2022-08-27', '2022-09-08', '2022-09-20', '2022-10-02',
    '2022-10-14', '2022-10-26', '2022-11-07', '2022-11-18', '2022-11-30', '2022-12-12',
    '2022-12-24', '2023-01-05', '2023-01-17', '2023-01-29', '2023-02-09', '2023-02-21',
    '2023-03-05', '2023-03-17', '2023-03-29', '2023-04-10', '2023-04-22', '2023-05-03',
    '2023-05-15', '2023-05-27', '2023-06-08', '2023-06-20', '2023-07-02', '2023-07-14',
    '2023-07-25', '2023-08-06', '2023-08-18', '2023-08-30', '2023-09-11', '2023-09-23',
    '2023-10-05', '2023-10-17', '2023-10-28', '2023-11-09', '2023-11-21', '2023-12-03',
    '2023-12-15', '2023-12-27', '2024-01-08', '2024-01-19', '2024-01-31', '2024-02-12',
    '2024-02-24', '2024-03-07', '2024-03-19', '2024-03-31', '2024-04-11', '2024-04-23',
    '2024-05-05', '2024-05-17', '2024-05-29', '2024-06-10', '2024-06-22', '2024-07-04',
    '2024-07-15', '2024-07-27', '2024-08-08', '2024-08-20', '2024-09-01', '2024-09-13',
    '2024-09-25', '2024-10-06', '2024-10-18', '2024-10-30', '2024-11-11', '2024-11-23',
    '2024-12-05', '2024-12-17', '2024-12-28', '2025-01-09', '2025-01-21', '2025-02-02',
    '2025-02-14', '2025-02-26', '2025-03-10', '2025-03-21', '2025-04-02', '2025-04-14',
    '2025-04-26', '2025-05-08', '2025-05-20', '2025-06-01', '2025-06-13', '2025-06-24',
    '2025-07-06', '2025-07-18', '2025-07-30', '2025-08-11', '2025-08-23', '2025-09-04',
    '2025-09-15', '2025-09-27', '2025-10-09', '2025-10-18', '2025-10-25', '2025-11-02',
    '2025-11-14', '2025-11-26', '2025-12-08', '2025-12-19', '2025-12-31', '2026-01-12',
    '2026-01-24', '2026-02-05', '2026-02-17', '2026-03-01', '2026-03-13', '2026-03-24',
    '2026-04-05', '2026-04-17', '2026-04-29', '2026-05-11', '2026-05-20', '2026-06-04',
    '2026-06-15', '2026-06-27', '2026-07-09', '2026-07-21', '2026-08-02', '2026-08-14',
    '2026-08-26', '2026-09-06', '2026-09-18', '2026-09-30', '2026-10-12', '2026-10-24',
    '2026-11-05', '2026-11-14'
]

pe_mcaps = [
    1.27, 1.33, 1.31, 1.44, 1.43,
    1.35, 1.34, 1.33, 1.46, 1.44, 1.45, 1.44, 1.38, 1.35, 1.34,
    1.35, 1.39, 1.58, 1.71, 1.79, 1.82, 1.86, 1.90, 1.89, 2.00, 2.06, 2.02,
    2.03, 2.07, 2.04, 2.09, 2.35, 2.19, 1.93, 1.78, 1.82, 1.80, 1.85, 1.84,
    1.81, 2.02, 1.90, 1.83, 1.95, 2.04, 2.14, 2.12, 2.15, 2.17, 2.21, 2.28,
    2.28, 2.33, 2.38, 2.45, 2.54, 2.63, 2.56, 2.47, 2.43, 2.47, 2.45, 2.47,
    2.49, 2.52, 2.55, 2.68, 2.79, 2.96, 2.90, 2.96, 3.03, 3.10, 3.52, 3.67,
    3.52, 3.41, 3.52, 3.71, 3.78, 3.95, 4.01, 4.35, 4.77, 5.61, 5.98, 5.52,
    5.27, 5.30, 5.17, 4.81, 4.64, 4.60, 4.86, 4.97, 5.22, 5.34, 5.19, 4.97,
    4.71, 4.46, 4.17, 4.27, 4.41, 4.27, 4.30, 4.25, 4.34, 4.74, 5.04, 5.17,
    5.26, 5.27, 5.29, 5.33, 5.40, 5.28, 5.19, 5.16, 5.11, 4.98, 5.09, 5.19,
    5.30, 5.33, 5.45, 5.52, 5.95, 4.95, 5.03, 5.11, 5.10, 5.09, 5.19, 5.57,
    6.06, 6.27, 6.48, 6.68, 7.09, 7.03, 7.39, 7.61, 8.13, 7.74, 8.09, 8.17,
    8.36, 8.52, 8.10, 7.84, 7.86, 8.40, 9.12, 9.33, 9.82, 10.35, 7.85, 8.69,
    8.93, 9.53, 9.41, 9.31, 9.17, 8.84, 8.65, 9.02, 9.19, 9.45, 9.15, 8.93,
    8.56, 8.21, 7.52, 7.12, 7.62, 7.93, 7.91, 7.72, 7.53, 7.30, 6.96, 7.03,
    6.85, 6.60, 6.22, 5.91, 5.82, 5.71, 5.68, 5.67
]

# 4. Miesięczne szczyty graczy online SteamDB (I 2020 – XI 2026)
player_dates = pd.date_range(start="2020-01-01", end="2026-11-01", freq="MS")
peak_players_m = [
    0.82, 0.92, 1.15, 1.31, 1.25, 1.12, 1.05, 1.04, 1.03, 1.05, 1.12, 1.16, # 2020
    1.12, 1.19, 1.20, 1.15, 1.09, 0.98, 0.76, 0.81, 0.92, 0.95, 0.98, 0.96, # 2021
    0.99, 1.02, 1.03, 1.02, 1.03, 0.92, 0.95, 1.05, 1.07, 1.14, 1.13, 1.08, # 2022
    1.18, 1.32, 1.52, 1.51, 1.82, 1.65, 1.48, 1.56, 1.56, 1.41, 1.27, 1.24, # 2023
    1.28, 1.41, 1.57, 1.61, 1.58, 1.48, 1.42, 1.45, 1.51, 1.59, 1.66, 1.74, # 2024
    1.71, 1.78, 1.82, 1.86, 1.75, 1.58, 1.43, 1.51, 1.54, 1.59, 1.68, 1.62, # 2025
    1.61, 1.65, 1.72, 1.58, 1.49, 1.44, 1.38, 1.33, 1.41, 1.40, 1.36        # 2026
]
df_players = pd.DataFrame({"date": player_dates, "players_m": peak_players_m})
df_players["players_smooth"] = df_players["players_m"].rolling(window=3, min_periods=1, center=True).mean()

plt.style.use("seaborn-v0_8-whitegrid")
fig, ax1 = plt.subplots(figsize=(13.5, 6.2), dpi=300)

color_mcap = "#0077b6"
color_players = "#f77f00"

ax2 = ax1.twinx()
ax2.grid(False)
ax2.bar(df_players["date"], df_players["players_m"], width=22, color=color_players, alpha=0.16,
        label="Szczyt graczy online (miesięczny, mln)")
line_p = ax2.plot(df_players["date"], df_players["players_smooth"], color=color_players, linestyle="--",
                  linewidth=1.8, alpha=0.9, label="Trend liczby graczy (3M MA, mln)")
ax2.set_ylabel("Liczba graczy online (mln – SteamDB)", color=color_players, fontsize=10.5, fontweight="bold")
ax2.tick_params(axis="y", labelcolor=color_players)
ax2.set_ylim(0.0, 2.35)

# Rysowanie serii Pricempire (I-IV 2020 + mostek V-VIII 2020 + ciągła linia IX 2020-XI 2026)
ax1.plot(pd.to_datetime(early_2020_dates), early_2020_mcaps, color=color_mcap, linewidth=2.3, zorder=5)
ax1.fill_between(pd.to_datetime(early_2020_dates), early_2020_mcaps, color=color_mcap, alpha=0.11)

line_br = ax1.plot(pd.to_datetime(bridge_dates), bridge_mcaps, color=color_mcap, linestyle=":", linewidth=1.8, zorder=5,
                   label="Interpolacja nad luką w danych Pricempire (V–VIII 2020)")

line_m = ax1.plot(pd.to_datetime(pe_dates), pe_mcaps, color=color_mcap, linewidth=2.3, zorder=5,
                  label="Kapitalizacja rynku CS (mld USD – Pricempire)")
ax1.fill_between(pd.to_datetime(pe_dates), pe_mcaps, color=color_mcap, alpha=0.11)

ax1.set_ylabel("Kapitalizacja rynku CS (mld USD)", color=color_mcap, fontsize=10.5, fontweight="bold")
ax1.tick_params(axis="y", labelcolor=color_mcap)
ax1.set_ylim(0.0, 11.8)

adnotacje = [
    ("2020-04-11", 0.73, "Interpolacja nad awarią serwerów\n ekwipunku Steam (V–VIII 2020)", (-15, 28)),
    ("2023-07-02", 5.98, "Szczyt Hype'u CS2:\n~6,0 mld USD", (-65, 16)),
    ("2025-10-18", 10.35, "ATH: ~10,4 mld USD\n(X 2025)", (-85, 8)),
    ("2025-10-25", 7.85, "Szok AS (Trade-Up):\nV-dołek ~7,85 mld USD", (12, -26)),
    ("2026-11-14", 5.67, "XI 2026:\n5,67 mld USD", (-68, -22)),
]
for d_str, y_val, tekst, offset in adnotacje:
    dt = pd.to_datetime(d_str)
    ax1.scatter([dt], [y_val], color="#d62828", s=34, zorder=6)
    ax1.annotate(tekst, xy=(dt, y_val), xytext=offset, textcoords="offset points",
                 fontsize=8.5, fontweight="bold", color="#d62828",
                 arrowprops=dict(arrowstyle="->", color="#d62828", lw=1.0))

ax1.xaxis.set_major_locator(mdates.YearLocator())
ax1.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
ax1.xaxis.set_minor_locator(mdates.MonthLocator(bymonth=[4, 7, 10]))
ax1.set_xlim(pd.to_datetime("2019-12-01"), pd.to_datetime("2027-01-15"))
ax1.grid(True, which="major", linestyle="-", alpha=0.35)
ax1.grid(True, which="minor", linestyle=":", alpha=0.2)

handles = line_m + line_br + line_p
labels = [h.get_label() for h in handles]
ax1.legend(handles, labels, loc="upper left", frameon=True, facecolor="white", framealpha=0.92, fontsize=8.8)

plt.title("Kapitalizacja rynku CS (Pricempire) vs. Podaż pracy (SteamDB) w latach 2020–2026",
          fontsize=12, fontweight="bold", pad=12)
plt.tight_layout()
plt.savefig("wykres_2_zweryfikowany_2020_2026.png", dpi=300)
plt.show()
