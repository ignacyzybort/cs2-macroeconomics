import numpy as np
import matplotlib.pyplot as plt

plt.style.use("seaborn-v0_8-whitegrid")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.8), dpi=300)

# --- PANEL A: Skrzynki wycofane (Pionowa AS / malejąca podaż) ---
Q_a = np.linspace(1.5, 8.5, 200)
AD0_a = 10.5 - 0.95 * Q_a
AD1_a = 12.8 - 0.95 * Q_a

ax1.axvline(4.5, color="#2b2d42", linewidth=2.6, label="LRAS_0 (Zamrożona podaż wycofanych skrzynek)")
ax1.axvline(3.8, color="#2b2d42", linestyle=":", linewidth=2.0, label="LRAS_1 (Redukcja podaży przez otwieranie/spalanie)")
ax1.plot(Q_a, AD0_a, color="#0077b6", linewidth=2.3, label="AD_0 (Popyt bazowy)")
ax1.plot(Q_a, AD1_a, color="#0077b6", linestyle="--", linewidth=2.3, label="AD_1 (Szok popytowy: Momentum / FOMO)")

P0_a = 10.5 - 0.95 * 4.5
P1_a = 12.8 - 0.95 * 3.8

ax1.scatter([4.5, 3.8], [P0_a, P1_a], color="#d62828", s=60, zorder=6)
ax1.plot([0, 4.5], [P0_a, P0_a], color="gray", linestyle=":", lw=1.1)
ax1.plot([0, 3.8], [P1_a, P1_a], color="gray", linestyle=":", lw=1.1)

ax1.annotate("E_0", xy=(4.5, P0_a), xytext=(4.75, P0_a - 0.2), fontsize=10, fontweight="bold")
ax1.annotate("E_1 (Silny wzrost cen)", xy=(3.8, P1_a), xytext=(4.05, P1_a + 0.1), fontsize=9.5, fontweight="bold", color="#d62828")
ax1.annotate("", xy=(0.6, P1_a), xytext=(0.6, P0_a), arrowprops=dict(arrowstyle="->", color="#d62828", lw=2.0))
ax1.text(0.85, (P0_a + P1_a) / 2, "delta P >> 0", color="#d62828", fontsize=9.5, fontweight="bold", va="center")

ax1.set_xlim(0, 9.5)
ax1.set_ylim(0, 11.5)
ax1.set_xticks([3.8, 4.5])
ax1.set_xticklabels(["Q_1", "Q_0"], fontsize=10.5, fontweight="bold")
ax1.set_yticks([P0_a, P1_a])
ax1.set_yticklabels(["P_0", "P_1"], fontsize=10.5, fontweight="bold")
ax1.set_xlabel("Zasób / wolumen w obiegu (Q)", fontsize=10, fontweight="bold")
ax1.set_ylabel("Cena względna w segmencie (P)", fontsize=10, fontweight="bold")
ax1.set_title("Panel A: Malejąca podaż (wycofane skrzynki) – schemat", fontsize=11, fontweight="bold")
ax1.legend(loc="lower left", frameon=True, facecolor="white", framealpha=0.92, fontsize=8)

# --- PANEL B: Szok podażowy AS (22.10.2025: 5 Covert -> Nóż/Rękawice) ---
Q_b = np.linspace(1.2, 9.0, 200)
AD_b = 11.2 - 0.85 * Q_b
AS0_b = 1.8 + 0.80 * Q_b
AS1_b = -0.5 + 0.80 * Q_b

Q0_b = (11.2 - 1.8) / (0.85 + 0.80)
P0_b = 1.8 + 0.80 * Q0_b

Q2_b = (11.2 - (-0.5)) / (0.85 + 0.80)
P2_b = -0.5 + 0.80 * Q2_b

ax2.plot(Q_b, AD_b, color="#0077b6", linewidth=2.4, label="AD (Zagregowany popyt)")
ax2.plot(Q_b, AS0_b, color="#f77f00", linewidth=2.4, label="AS_0 (Podaż przed 22.10.2025 – drop ze skrzynek)")
ax2.plot(Q_b, AS1_b, color="#f77f00", linestyle="--", linewidth=2.4, label="AS_1 (Szok podażowy: kontrakty Trade-Up 5 Covert)")

ax2.scatter([Q0_b, Q2_b], [P0_b, P2_b], color="#d62828", s=60, zorder=6)
ax2.plot([0, Q0_b], [P0_b, P0_b], color="gray", linestyle=":", lw=1.1)
ax2.plot([0, Q2_b], [P2_b, P2_b], color="gray", linestyle=":", lw=1.1)
ax2.plot([Q0_b, Q0_b], [0, P0_b], color="gray", linestyle=":", lw=1.1)
ax2.plot([Q2_b, Q2_b], [0, P2_b], color="gray", linestyle=":", lw=1.1)

ax2.annotate("E_0", xy=(Q0_b, P0_b), xytext=(Q0_b - 0.3, P0_b + 0.45), fontsize=10, fontweight="bold")
ax2.annotate("E_2 (Niższa cena)", xy=(Q2_b, P2_b), xytext=(Q2_b + 0.25, P2_b - 0.15), fontsize=9.5, fontweight="bold", color="#d62828")

ax2.annotate("", xy=(0.6, P2_b), xytext=(0.6, P0_b), arrowprops=dict(arrowstyle="->", color="#d62828", lw=2.0))
ax2.text(0.85, (P0_b + P2_b) / 2, "delta P < 0", color="#d62828", fontsize=9.5, fontweight="bold", va="center")

ax2.annotate("", xy=(7.5, 5.5), xytext=(5.6, 6.3), arrowprops=dict(arrowstyle="->", color="#f77f00", lw=1.8))
ax2.text(7.1, 6.4, "Szok AS\n(w prawo)", color="#f77f00", fontsize=8.5, fontweight="bold", ha="center")

ax2.set_xlim(0, 9.5)
ax2.set_ylim(0, 11.5)
ax2.set_xticks([Q0_b, Q2_b])
ax2.set_xticklabels(["Q_0", "Q_2"], fontsize=10.5, fontweight="bold")
ax2.set_yticks([P2_b, P0_b])
ax2.set_yticklabels(["P_2", "P_0"], fontsize=10.5, fontweight="bold")
ax2.set_xlabel("Zagregowana podaż i wolumen transakcji (Q)", fontsize=10, fontweight="bold")
ax2.set_ylabel("Cena względna w segmencie (P)", fontsize=10, fontweight="bold")
ax2.set_title("Panel B: Szok podażowy AS z 22.10.2025 (Noże i rękawice) – schemat", fontsize=11, fontweight="bold")
ax2.legend(loc="lower left", frameon=True, facecolor="white", framealpha=0.92, fontsize=8)

plt.tight_layout(pad=2.0)
plt.savefig("model_2_ad_as_cs2.png", dpi=300)
plt.show()
