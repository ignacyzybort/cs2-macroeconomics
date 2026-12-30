import numpy as np
import matplotlib.pyplot as plt

plt.style.use("seaborn-v0_8-whitegrid")
fig, ax = plt.subplots(figsize=(10.5, 6.2), dpi=300)

Y = np.linspace(1.2, 9.2, 200)
IS0 = 10.55 - 0.7912 * Y
LM0 = 0.801 + 0.85 * Y
LM1 = 2.2945 + 0.85 * Y  # Spadek płynności offshore przez mrożenie środków w escrow T+7

BP0 = 3.77 + 0.35 * Y  # Wysoka mobilność kapitału offshore przed T+7 (przechodzi przez E0)
BP1 = 1.29 + 1.05 * Y  # Ograniczona mobilność kapitału po wdrożeniu bariery T+7 (przechodzi przez E1)

# Równowaga wyjściowa E_0 (przecięcie IS0, LM0 i BP0)
Y0 = (10.6 - 1.4) / (0.80 + 0.75)
r0 = 1.4 + 0.75 * Y0

# Nowa równowaga E_1 po szoku T+7 (przecięcie IS0, LM1 i bardziej stromej BP1)
Y1 = (10.6 - 2.8) / (0.80 + 0.75)
r1 = 2.8 + 0.75 * Y1

ax.plot(Y, IS0, color="#0077b6", linewidth=2.4, label="IS (Równowaga rynku dóbr i popytu zagregowanego)")
ax.plot(Y, LM0, color="#f77f00", linewidth=2.3, label="LM_0 (Płynność przed T+7)")
ax.plot(Y, LM1, color="#f77f00", linestyle="--", linewidth=2.1, label="LM_1 (Zamrożenie kapitału w 7-dniowym escrow)")

ax.plot(Y, BP0, color="#2a9d8f", linewidth=2.4, label="BP_0 = 0 (Wysoka mobilność kapitału Offshore przed T+7)")
ax.plot(Y, BP1, color="#2a9d8f", linestyle="--", linewidth=2.4, label="BP_1 = 0 (Bariera T+7: niższa mobilność kapitału między platformami)")

ax.scatter([Y0, Y1], [r0, r1], color="#d62828", s=65, zorder=6)
ax.plot([Y0, Y0], [0, r0], color="gray", linestyle=":", lw=1.1)
ax.plot([0, Y0], [r0, r0], color="gray", linestyle=":", lw=1.1)
ax.plot([Y1, Y1], [0, r1], color="gray", linestyle=":", lw=1.1)
ax.plot([0, Y1], [r1, r1], color="gray", linestyle=":", lw=1.1)

ax.annotate("E_0 (Równowaga przed T+7:\nkurs Offshore ~73,5% SCM)", xy=(Y0, r0), xytext=(Y0 + 0.25, r0 - 0.35),
            fontsize=9.5, fontweight="bold", color="#2b2d42")
ax.annotate("E_1 (Po szoku T+7:\nwyższa premia za płynność,\nkurs Offshore ~65% SCM)", xy=(Y1, r1), xytext=(Y1 - 2.85, r1 + 0.35),
            fontsize=9.5, fontweight="bold", color="#d62828")

# Strzałka nachylenia BP
ax.annotate("Wzrost tarcia regulacyjnego\n(strome BP_1)", xy=(7.3, 9.25), xytext=(5.2, 9.8),
            arrowprops=dict(arrowstyle="->", color="#2a9d8f", lw=1.5),
            fontsize=8.5, fontweight="bold", color="#2a9d8f")

ax.set_xlim(0, 10)
ax.set_ylim(0, 11.2)
ax.set_xticks([Y1, Y0])
ax.set_xticklabels(["Y_1", "Y_0"], fontsize=11, fontweight="bold")
ax.set_yticks([r0, r1])
ax.set_yticklabels(["r_0", "r_1"], fontsize=11, fontweight="bold")

ax.set_xlabel("Zagregowany wolumen obrotu w gospodarce otwartej (Y)", fontsize=10.5, fontweight="bold")
ax.set_ylabel("Wymagana premia za płynność fiat / koszt kapitału (r)", fontsize=10.5, fontweight="bold")
ax.set_title("Model Mundella-Fleminga (IS-LM-BP): Wpływ bariery T+7 na bilans płatniczy i strefę Offshore", fontsize=11, fontweight="bold", pad=12)
ax.legend(loc="lower right", frameon=True, facecolor="white", framealpha=0.92, fontsize=8.2)

plt.tight_layout()
plt.savefig("model_3_mundell_fleming_cs2.png", dpi=300)
plt.show()
