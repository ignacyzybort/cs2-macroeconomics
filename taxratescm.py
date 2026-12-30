import matplotlib.pyplot as plt

# Podłoga SCM po dolaryzacji (05.12.2025): 0,04 zł netto + 0,04 zł + 0,04 zł opłat = 0,12 zł brutto
MIN_FEE_GR = 4  # 0,04 zł minimalnej opłaty od każdej składowej (Steam i CS2)

seller_grosze = list(range(MIN_FEE_GR, 5001))
buyer_pln, effective_tax = [], []
for s in seller_grosze:
    valve_fee = max(MIN_FEE_GR, s * 5 // 100)
    game_fee = max(MIN_FEE_GR, s * 10 // 100)
    total_fee = valve_fee + game_fee
    b = s + total_fee
    buyer_pln.append(b / 100)
    effective_tax.append((total_fee / b) * 100)

plt.figure(figsize=(10.5, 5.5), dpi=300)

# Strefa zablokowana poniżej podłogi 0,12 zł
plt.axvspan(0.03, 0.12, color="#ff4d4d", alpha=0.12, label="Strefa zablokowana (< 0,12 zł / 0,03 USD po 05.12.2025)")
plt.axvline(0.12, color="#ff4d4d", linestyle=":", linewidth=1.4)

plt.plot(buyer_pln, effective_tax, color="#0077b6", linewidth=2.3, label="Efektywna stopa podatkowa (% ceny brutto)")
plt.axhline(13.04, color="#2b2d42", linestyle="--", linewidth=1.2, label="Granica: 15/115 = 13,04%")

plt.scatter([0.12], [66.67], color="#d62828", s=40, zorder=5)
plt.annotate("Cena minimalna: 0,12 zł\n(Podatek efektywny: 66,67%)",
             xy=(0.12, 66.67), xytext=(0.22, 58.0),
             arrowprops=dict(arrowstyle="->", color="#d62828", lw=1.1),
             fontsize=8.5, fontweight="bold", color="#d62828")

i_min = min(range(len(effective_tax)), key=effective_tax.__getitem__)
plt.scatter([buyer_pln[i_min]], [effective_tax[i_min]], color="#b45309", s=40, zorder=5)
plt.annotate(f"Minimum: {effective_tax[i_min]:.2f}% ({buyer_pln[i_min]:.2f} zł)".replace(".", ","),
             xy=(buyer_pln[i_min], effective_tax[i_min]), xytext=(1.0, 4.0), fontsize=8.5, fontweight="bold", color="#b45309")
plt.ylim(0, 72)

plt.xscale("log")
plt.xlim(0.03, 60.0)
plt.xticks([0.03, 0.12, 0.21, 0.50, 1.15, 5.0, 50.0],
           ["0,03 zł\n(stara min.)", "0,12 zł\n(min. SCM)", "0,21 zł", "0,50 zł", "1,15 zł", "5 zł", "50 zł"])
plt.xlabel("Cena brutto na Rynku Społeczności Steam (skala logarytmiczna)")
plt.ylabel("Efektywna stopa opodatkowania (%)")
plt.title("Podatek regresywny i sztywna cena minimalna (0,12 zł) na Rynku Społeczności Steam")
plt.grid(True, which="both", linestyle=":", alpha=0.4)
plt.legend(loc="upper right", fontsize=8.5)
plt.tight_layout()
plt.savefig("wykres_1_podatek_regresywny_012pln.png", dpi=300)
plt.show()
