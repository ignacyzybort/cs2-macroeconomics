import numpy as np
import matplotlib.pyplot as plt

# Konfiguracja stylu i czcionek
plt.style.use("seaborn-v0_8-whitegrid")
fig, ax = plt.subplots(figsize=(10, 6.2), dpi=300)

Y = np.linspace(1.2, 9.2, 200)
IS0 = 10.55 - 0.7912 * Y
IS1 = 8.9 - 0.7912 * Y
LM0 = 0.801 + 0.85 * Y
LM1 = 2.2945 + 0.85 * Y

# Współrzędne punktów równowagi (E0 wspólny z modelem IS-LM-BP)
Y0, r0 = 5.94, 5.85
Y1, r1 = 4.03, 5.72

# Rysowanie krzywych IS i LM
ax.plot(Y, IS0, color="#0077b6", linewidth=2.4, label="IS_0 (Równowaga bazowa rynku dóbr i konsumpcji)")
ax.plot(Y, IS1, color="#0077b6", linestyle="--", linewidth=2.2, label="IS_1 (Zacieśnienie fiskalne: podatek 15% + min. 0,12 zł)")

ax.plot(Y, LM0, color="#f77f00", linewidth=2.4, label="LM_0 (Płynność bazowa przy rozliczeniu T+0)")
ax.plot(Y, LM1, color="#f77f00", linestyle="--", linewidth=2.2, label="LM_1 (Szok płynnościowy T+7: zamrożenie kapitału w escrow)")

# Linie pomocnicze dla punktów równowagi
ax.plot([Y0, Y0], [0, r0], color="gray", linestyle=":", linewidth=1.2)
ax.plot([0, Y0], [r0, r0], color="gray", linestyle=":", linewidth=1.2)
ax.plot([Y1, Y1], [0, r1], color="gray", linestyle=":", linewidth=1.2)

ax.scatter([Y0, Y1], [r0, r1], color="#d62828", s=65, zorder=6)
ax.annotate("E_0 (Stan wyjściowy)", xy=(Y0, r0), xytext=(Y0 + 0.25, r0 - 0.15), fontsize=10, fontweight="bold", color="#2b2d42")
ax.annotate("E_1 (Nowa równowaga:\nspadek wolumenu obrotu)", xy=(Y1, r1), xytext=(Y1 - 2.35, r1 + 0.35),
            fontsize=9.5, fontweight="bold", color="#d62828")

# Strzałki przesunięć
ax.annotate("", xy=(2.6, 7.0), xytext=(4.3, 7.0), arrowprops=dict(arrowstyle="->", color="#0077b6", lw=1.8))
ax.text(3.45, 7.25, "Szok fiskalny\n(IS w lewo)", color="#0077b6", fontsize=8.5, fontweight="bold", ha="center")

ax.annotate("", xy=(4.4, 6.5), xytext=(6.1, 6.5), arrowprops=dict(arrowstyle="->", color="#f77f00", lw=1.8))
ax.text(5.3, 6.75, "Szok T+7\n(LM w lewo)", color="#f77f00", fontsize=8.5, fontweight="bold", ha="center")

ax.annotate("", xy=(Y1, 0.6), xytext=(Y0, 0.6), arrowprops=dict(arrowstyle="->", color="#d62828", lw=2.0))
ax.text((Y0 + Y1) / 2, 0.85, "Spadek wolumenu obrotu (delta Y < 0)", color="#d62828", fontsize=9, fontweight="bold", ha="center")

ax.set_xlim(0, 10)
ax.set_ylim(0, 11)
ax.set_xticks([Y1, Y0])
ax.set_xticklabels(["Y_1", "Y_0"], fontsize=11, fontweight="bold")
ax.set_yticks([r0])
ax.set_yticklabels(["r*"], fontsize=11, fontweight="bold")

ax.set_xlabel("Zagregowany wolumen obrotu i aktywność w ekosystemie (Y)", fontsize=10.5, fontweight="bold")
ax.set_ylabel("Koszt alternatywny kapitału / wymagana stopa zwrotu (r)", fontsize=10.5, fontweight="bold")
ax.set_title("Model IS-LM w gospodarce CS2: Skutki polityki fiskalnej (0,14 zł) i regulacyjnej (T+7)", fontsize=11.5, fontweight="bold", pad=12)
ax.legend(loc="upper right", frameon=True, facecolor="white", framealpha=0.92, fontsize=8.5)

plt.tight_layout()
plt.savefig("model_1_is_lm_cs2.png", dpi=300)
plt.show()
