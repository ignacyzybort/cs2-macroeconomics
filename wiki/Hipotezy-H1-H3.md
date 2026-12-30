# Hipotezy H1–H3

## H1 – Segregacja walutowa
**Twierdzenie:** podatek obrotowy (τ ≈ 13,04% asymptotycznie, do 66,67% na podłodze) oraz brak oficjalnego cash-outu tworzą reżim dwukursowy z dyskontem salda Steam.

**Miara:** relacja najniższej oferty na rynkach P2P do najniższej oferty na SCM.
**Wynik – zgodna z danymi w każdym z 6 miesięcy (VII–XII 2026):** mediana miesiąca CSFloat 0,69–0,81, BUFF163 0,69–0,83, Youpin 0,69–0,85. Żaden dzień nie sięgnął progu z samych opłat. Premia ponad opłaty: CSFloat 9–23%, BUFF163 7–23%, Youpin 4–22%. Kurs rósł od sierpnia, bo ceny na Steam spadły o 28–29%, a na CSFloat o 15–16%; przyczyny nie znamy.

**Przekrój z 29.12.2026:** mediana 81,15% (BUFF163), 81,08% (CSFloat), 84,60% (Youpin); segment $100–$1 000: 75,38% (BUFF163). Ceny sprzedaży CSFloat/SCM: 80,41% (212 przedmiotów). Premia ponad opłaty: 9,1–11,0% (CSFloat), ok. 3,7% (Youpin, opłata 1%); w segmencie $100–$1 000 17,3–19,0% (CSFloat). Zrzut z 17.11.2026 dawał 75,96% i 75,73%. Przekrój pochodzi z zimowej wyprzedaży Steam; na cenach sprzedaży kurs wynosił 0,804 przed nią i 0,822 w trakcie.

**Falsyfikacja:** mediana 0,89 lub wyższa (Youpin: 0,88), bo wtedy całe dyskonto tłumaczą opłaty.

## H2 – Szok podażowy
**Twierdzenie:** trade-up 5 × Covert → nóż/rękawice (22.10.2025) przesunął podaż noży i rękawic w prawo: obniża ich ceny i podnosi ceny wsadu.

**Wynik dla wsadu – zgodna z danymi, istotna statystycznie:** na Steam wsad zdrożał po miesiącu o 154% (79 skinów), a Classified o 15% (152 skiny); p = 0,0001, a 0 z 471 okresów sprzed trade-upu dało podobny wynik. Powyżej 200 USD efektu nie widać. Wobec 10 Covertów, które nie są wsadem, wynik jest słabszy (p = 0,03, przy podobnych cenach 0,11).

**Wynik dla noży i rękawic – kierunek zgodny z danymi, bez testu istotności (cs2.sh):** 17.12.2026 względem Classified noże −43,3%, rękawice −56,0%, Covert +18,1%. Łącznie od 21.10.2025: noże −56,8%, rękawice −66,5%, Covert −10,0%, Classified −23,8%. Po miesiącu: −41,0%, −41,6%, +26,3%, +0,2%. Reszta spadku to cały rynek; udziału utraty zaufania nie zmierzono. +26,3% obejmuje wszystkie Coverty, także ok. ¼ tych, które nie są wsadem, i drogie skiny, których na Steam nie ma.

**Falsyfikacja:** brak statystycznie istotnej rozbieżności między koszykiem objętym kontraktem a grupą kontrolną po 22.10.2025.

## H3 – Tarcie rozliczeniowe T+7
**Twierdzenie:** odwracalność wymian przez 7 dni (Trade Protection, 16.07.2025; sama blokada dalszego obrotu działała od 2.10.2024) podniosła koszt płynności na rynku równoległym i wywołała szok przejściowy.

**Wynik – nierozstrzygnięta, potwierdzony tylko spadek wolumenu:** wolumen poza Steam spadł: CSFloat −52,5%, MarketCSGO −45,9% względem scenariusza bez zmiany (surowo −36,3% i −35,4%; NET Institute WP 26-07). Źródła różnią się co do powrotu: brak w 7 tygodni (NET Institute) albo po 6–8 tygodniach (CSMarketCap). Czy spadek cen był przejściowy, nie rozstrzygnięto, bo mierzono kapitalizację (−13%, powrót 1.09.2025). Spreadu spot vs T+7 nie zmierzono. Wartość sprzedaży na Steam wzrosła według własnego sprawdzenia o 17–21%, a według NET Institute o 18–24%.

**Falsyfikacja:** trwałe załamanie wycen lub brak zmiany spreadu terminowego (spot vs T+7).

## Ważne zastrzeżenie
Wartości H1, test wsadu w H2, sprzedaż na Steam w H3 i koszyki w Aneksie A2 to **własne pomiary autorów** (API cs2.sh, OpenSkin, dzienne szeregi SCM). Zasady testów zapisano przed liczeniem, ale kierunek H1 i H2 był już znany. Ceny noży i rękawic pochodzą z opracowania cs2.sh, a wolumen i kapitalizacja w H3 z NET Institute i CSMarketCap. Listę luk zawiera Tab. A2.7 w prezentacji.
