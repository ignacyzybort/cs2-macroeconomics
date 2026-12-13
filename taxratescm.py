import math
import matplotlib.pyplot as plt

# Zakres od aktualnej ceny minimalnej 0,14 zł (0,03 USD) do 57,50 zł
buyer_pln = [0.14]
effective_tax = [71.43]  # 0,10 zł prowizji / 0,14 zł ceny brutto (0,02 USD / 0,03 USD)

seller_grosze = list(range(15, 200)) + list(range(200, 5001, 25))
for s in seller_grosze:
    valve_fee = max(1, math.floor(s * 0.05))
    game_fee = max(1, math.floor(s * 0.10))
    total_fee = valve_fee + game_fee
    b = s + total_fee
    buyer_pln.append(b / 100)
    effective_tax.append((total_fee / b) * 100)

plt.figure(figsize=(10.5, 5.5), dpi=300)

# Strefa zablokowana (0,03 zł - 0,14 zł) po dolaryzacji minimum w XII 2025 r.
plt.axvspan(0.03, 0.14, color="#ff4d4d", alpha=0.12, label="Strefa zablokowana (< 0,14 zł / 0,03 USD po XII 2025)")
plt.axvline(0.14, color="#ff4d4d", linestyle=":", linewidth=1.4)

plt.plot(buyer_pln, effective_tax, color="#0077b6", linewidth=2.3, label="Efektywna stopa podatkowa (% ceny brutto)")
plt.axhline(13.04, color="#2b2d42", linestyle="--", linewidth=1.2, label="Poziom równowagi: 13,04% (narzut 15%)")

plt.scatter([0.14], [71.43], color="#d62828", s=40, zorder=5)
plt.annotate("Cena minimalna: 0,14 zł\n(Podatek efektywny: ~64%–71%)",
             xy=(0.14, 71.43), xytext=(0.24, 63.0),
             arrowprops=dict(arrowstyle="->", color="#d62828", lw=1.1),
             fontsize=8.5, fontweight="bold", color="#d62828")

plt.xscale("log")
plt.xlim(0.03, 60.0)
plt.xticks([0.03, 0.14, 0.21, 0.50, 1.15, 5.0, 50.0],
           ["0,03 zł\n(stare min.)", "0,14 zł\n(min. SCM)", "0,21 zł", "0,50 zł", "1,15 zł", "5 zł", "50 zł"])
plt.xlabel("Cena brutto na Rynku Społeczności Steam (skala logarytmiczna)")
plt.ylabel("Efektywna stopa opodatkowania (%)")
plt.title("Podatek regresywny i sztywna cena minimalna (0,14 zł) na Rynku Społeczności Steam")
plt.grid(True, which="both", linestyle=":", alpha=0.4)
plt.legend(loc="upper right", fontsize=8.5)
plt.tight_layout()
plt.savefig("wykres_1_podatek_regresywny_014pln.png", dpi=300)
plt.show()
