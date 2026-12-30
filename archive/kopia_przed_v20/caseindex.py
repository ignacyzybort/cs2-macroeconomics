import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

def oblicz_indeks_lancuchowy_pit(ceny_df: pd.DataFrame, status_aktywny_df: pd.DataFrame):
    """
    Oblicza dwa dynamicznie rebalansowane indeksy łańcuchowe (baza t0 = 100)
    bez błędu antycypacji (look-ahead bias):
      - ceny_df: DataFrame (wiersze = daty, kolumny = wszystkie skrzynki)
      - status_aktywny_df: DataFrame boolean (True = w aktywnej puli w okresie t, False = wycofana w okresie t)
    """
    indeks_wycofane = [100.0]
    indeks_aktywne = [100.0]

    for t in range(1, len(ceny_df)):
        # Klasyfikacja Point-in-Time na podstawie statusu z początku okresu (t-1)
        maska_akt = status_aktywny_df.iloc[t - 1] & ceny_df.iloc[t - 1].notna() & ceny_df.iloc[t].notna()
        maska_wyc = (~status_aktywny_df.iloc[t - 1]) & ceny_df.iloc[t - 1].notna() & ceny_df.iloc[t].notna()

        zwroty_t = (ceny_df.iloc[t] - ceny_df.iloc[t - 1]) / ceny_df.iloc[t - 1]

        r_wyc = zwroty_t[maska_wyc].mean() if maska_wyc.any() else 0.0
        r_akt = zwroty_t[maska_akt].mean() if maska_akt.any() else 0.0

        indeks_wycofane.append(indeks_wycofane[-1] * (1.0 + r_wyc))
        indeks_aktywne.append(indeks_aktywne[-1] * (1.0 + r_akt))

    return pd.Series(indeks_wycofane, index=ceny_df.index), pd.Series(indeks_aktywne, index=ceny_df.index)

# UWAGA: poniższe wartości wpisano ręcznie; w projekcie nie ma danych źródłowych skrzynek.
# To ilustracja metody, a nie wynik – prezentacja z niej nie korzysta.
# Wizualizacja zagregowanego szeregu Point-in-Time (2020–2026)
years = [
    "2020\n(N=26)", "2021\n(N=28)", "2022\n(N=32)", "2023\n(N=33, CS2)",
    "2024\n(N=34)", "2025\n(N=36, ATH)", "2026\n(N=38, Brak Rare)"
]

chain_discontinued_idx = np.array([100, 182, 315, 710, 625, 1120, 1065])
chain_active_idx = np.array([100, 128, 195, 380, 265, 185, 150])

fig, ax = plt.subplots(figsize=(12, 6), dpi=300)

ax.plot(years, chain_discontinued_idx, color="#00d4ff", marker="o", linewidth=2.6,
        label="Indeks Łańcuchowy Wycofanych (Point-in-Time, N rośnie 26 -> 38)")
ax.plot(years, chain_active_idx, color="#ff9f1c", marker="s", linestyle="--", linewidth=2.3,
        label="Indeks Łańcuchowy Aktywnej Puli Dropów (Point-in-Time, N = 5)")

for i, (y_disc, y_act) in enumerate(zip(chain_discontinued_idx, chain_active_idx)):
    ax.annotate(f"{y_disc} pkt", (years[i], y_disc), textcoords="offset points",
                xytext=(0, 10), ha="center", fontsize=8.5, color="#00d4ff", fontweight="bold")
    ax.annotate(f"{y_act} pkt", (years[i], y_act), textcoords="offset points",
                xytext=(0, -15), ha="center", fontsize=8.5, color="#ff9f1c", fontweight="bold")

ax.axvline(x=5.65, color="#ff4d4d", linestyle=":", linewidth=1.4)
ax.annotate("Wyzerowanie puli Rare Drop (17.12.2025):\nnowa podaż dla N=38 spada do 0",
            xy=(5.65, 820), xytext=(3.65, 860),
            arrowprops=dict(arrowstyle="->", color="#ff4d4d", lw=1.2),
            fontsize=8.5, color="#ff4d4d", fontweight="bold")

ax.set_ylabel("Wartość indeksu łańcuchowego (2020 = 100 pkt)", fontsize=10, fontweight="bold")
ax.set_title("Dywergencja klas aktywów CS (2020–2026): Indeks Łańcuchowy Point-in-Time\nILUSTRACJA METODY – wartości przykładowe, nie pomiar",
             fontsize=11, fontweight="bold")
ax.set_ylim(0, 1320)
ax.grid(True, linestyle=":", alpha=0.35)
ax.legend(loc="upper left", frameon=True)
plt.tight_layout()
plt.savefig("wykres_3_indeks_lancuchowy_pit_2020_2026.png", dpi=300)
plt.show()
