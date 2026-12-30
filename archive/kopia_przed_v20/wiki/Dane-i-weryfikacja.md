# Dane i weryfikacja

## Źródła danych

| Źródło | Zawartość | Plik |
|---|---|---|
| API cs2.sh | przekrój 40 404 pozycji (Steam / BUFF163 / CSFloat / Youpin) | `cs2sh_full_market_raw.csv` |
| Steam Community Market | dzienne ceny i wolumeny 9 aktywów (2015–2026) | `steam_scm_daily_raw-2.csv` |
| Pricempire | kapitalizacja rynku CS2 (estymacja podaży) | pricempire.com/marketcap; punkty 2025–2026 za Steam Dashboard (steamdb.com) i Skin.Club |
| NBP | kurs USD/PLN | api.nbp.pl |

## Status fakt-checku twierdzeń zewnętrznych

Poniższe sprawdzono w źródłach; pozycje oparte tylko na doniesieniach są tak oznaczone:

- **Opłaty SCM:** 5% Steam + 10% CS2, min. $0,01 każda, zaokrąglanie w dół → klin brutto 13,04%; limit oferty ~$1 800, limit portfela $2 000, brak wypłaty fiat (Steam Support).
- **Podłoga cenowa:** dolaryzacja 05.12.2025 do $0,03 ($0,01 sprzedawcy + $0,02 opłat) – doniesienia użytkowników; **minimalna oferta SCM = 0,12 zł** (odczyt na żywym rynku), zgodnie z kursem NBP 4,1325 (11.12.2026).
- **Zmiany Valve 2025:** Trade Protection 16.07.2025; trade-up 5 × Covert 22.10.2025 (oficjalne noty Valve przez Steam News API).
- **Zmiany 2026:** limit 1 000 przedmiotów na ofertę 22.04.2026 (nota oficjalna); souvenir trade-upy 22.05.2026 (nota oficjalna); wyzerowanie Rare Drop 17.12.2025 (datamining/trackery, bez potwierdzenia Valve); trade lock 168 h od zakupu 23.06.2026 (doniesienie rynkowe, brak noty).
- **Platformy P2P:** CSFloat 2% + 0,5–2,5% wypłata; BUFF163 ~2,5%.
- **Kapitalizacja rynku:** szczyt $10,41 mld (16.10.2025), $6,66 mld (26.10.2025), $5,17–6,18 mld w grudniu 2026 (Pricempire).
- **Literatura:** wszystkie pozycje potwierdzone w Crossref/OpenAlex, m.in. Hicks 1937, Mundell 1963, Dornbusch i in. 1983, Kiguel–O'Connell 1995, Reichenbach 2025, Dobrynskaya–Strelnikov 2025.

## Czego nie da się zweryfikować zewnętrznie

Wielkości H1–H3 (mediana e∥, indeksy koszyków, serie zdarzeń) są własnymi pomiarami autorów na prywatnych danych i podlegają wyłącznie replikacji na tych samych danych.
