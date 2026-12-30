# UWAGA: wszystkie szeregi w tym skrypcie wpisano ręcznie, bez źródła w projekcie.
# To ilustracja, a nie pomiar – prezentacja z niej nie korzysta.
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# Panel A: Długoterminowy wskaźnik dyskonta płynnościowego (Kurs równoległy Offshore / Kurs oficjalny SCM, 2020–2026)
dates_fx = pd.date_range(start="2020-01-01", end="2026-11-01", freq="QS") # 28 kwartałów (2020 Q1 – 2026 Q4)
offshore_to_scm_ratio = [
    68.0, 70.5, 71.0, 72.5, # 2020 (wzrost płynności podczas lockdownu)
    73.0, 74.0, 72.5, 71.5, # 2021 (napływ kapitału portfelowego z BUFF163)
    71.0, 70.0, 71.5, 72.0, # 2022
    75.5, 74.0, 72.0, 70.5, # 2023 (szczyt popytu CS2 podbija kurs offshore do ~75.5%)
    71.0, 72.0, 72.5, 73.0, # 2024
    74.0, 73.5, 65.5, 63.0, # 2025 (Q3: wdrożenie T+7 Trade Protection; Q4: szok Trade-Up -> ucieczka do fiat)
    67.5, 68.5, 68.0, 69.0  # 2026 (nowa równowaga z wbudowanym kosztem T+7 escrow)
]

# Panel B: Szok płynnościowy w strefie Offshore po wdrożeniu T+7 Trade Protection (16 lipca 2025 r.)
weeks_t7 = [
    "T-4\n(VI 2025)", "T-3", "T-2", "T-1\n(przed T+7)",
    "T+1\n(16–23 VII)", "T+2", "T+3", "T+4\n(VIII 2025)",
    "T+6", "T+8\n(IX 2025)"
]
offshore_volume_idx = [96, 98, 102, 100, 78, 74, 81, 86, 91, 95]
cash_p2p_idx = [95, 99, 101, 100, 52, 58, 68, 76, 84, 89]

plt.style.use("seaborn-v0_8-whitegrid")
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12.5, 8.6), dpi=300)

# --- PANEL A: Reżim dwukursowy ---
ax1.axhline(100.0, color="#2b2d42", linestyle="--", linewidth=1.4,
            label="Kurs oficjalny SCM (Sztywny parytet 1:1 z walutą fiat, brak wypłaty)")
ax1.plot(dates_fx, offshore_to_scm_ratio, color="#0077b6", marker="o", markersize=4.5, linewidth=2.4,
         label="Kurs równoległy Offshore (Cena gotówkowa / Cena SCM, %)")
ax1.fill_between(dates_fx, offshore_to_scm_ratio, 100.0, color="#ef233c", alpha=0.08,
                 label="Dyskonto płynnościowe (premia za wypłatę fiat i koszt omijania kontroli kapitału)")

# Zaznaczenie szoku T+7 na osi długoterminowej
t7_dt = pd.to_datetime("2025-07-16")
ax1.axvline(t7_dt, color="#d62828", linestyle=":", linewidth=1.4)
ax1.annotate("Wdrożenie T+7 Trade Protection\n(16.07.2025): pogłębienie dyskonta",
             xy=(t7_dt, 65.5), xytext=(-175, -24), textcoords="offset points",
             fontsize=8.5, fontweight="bold", color="#d62828",
             arrowprops=dict(arrowstyle="->", color="#d62828", lw=1.1))

ax1.set_ylabel("Relacja ceny Offshore / SCM (%)", fontsize=10, fontweight="bold")
ax1.set_title("Panel A: Reżim dwukursowy w gospodarce CS2 (2020–2026) – Dyskonto płynnościowe strefy Offshore\nILUSTRACJA – wartości przykładowe, nie pomiar",
              fontsize=11, fontweight="bold")
ax1.set_ylim(55, 106)
ax1.xaxis.set_major_locator(mdates.YearLocator())
ax1.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
ax1.legend(loc="lower left", frameon=True, facecolor="white", framealpha=0.92, fontsize=8.5)

# --- PANEL B: Szok płynnościowy po wprowadzeniu T+7 ---
ax2.plot(weeks_t7, offshore_volume_idx, color="#0077b6", marker="o", linewidth=2.4,
         label="Zagregowany wolumen rynków Offshore (CSFloat / Skinport, T-1 = 100)")
ax2.plot(weeks_t7, cash_p2p_idx, color="#f77f00", marker="s", linestyle="--", linewidth=2.2,
         label="Segment transakcji gotówkowych P2P / Cash (BUFF163 / bezpośrednie, T-1 = 100)")

ax2.axvline(x=3.5, color="#d62828", linestyle=":", linewidth=1.5)
ax2.annotate("16.07.2025: Start ochrony T+7\n• Wolumen Offshore: -22%\n• Handel gotówkowy P2P: -48%\n• Zamrożenie środków w escrow na 7 dni",
             xy=(4.0, 52), xytext=(4.8, 46),
             fontsize=8.5, fontweight="bold", color="#d62828",
             arrowprops=dict(arrowstyle="->", color="#d62828", lw=1.1))

ax2.set_ylabel("Indeks wolumenu (T-1 = 100 pkt)", fontsize=10, fontweight="bold")
ax2.set_title("Panel B: Szok prędkości obiegu kapitału po wydłużeniu rozliczenia z T+0 do T+7 (lato 2025)\nILUSTRACJA – wartości przykładowe, nie pomiar",
              fontsize=11, fontweight="bold")
ax2.set_ylim(38, 112)
ax2.legend(loc="upper right", frameon=True, facecolor="white", framealpha=0.92, fontsize=8.5)

plt.tight_layout(pad=2.0)
plt.savefig("wykres_4_rezim_dwukursowy_i_szok_t7.png", dpi=300)
plt.show()
