# Dane i weryfikacja

## Źródła danych

| Źródło | Zawartość | Plik |
|---|---|---|
| API cs2.sh, 29.12.2026 | przekrój 42 003 pozycji; ceny sprzedaży i wolumen 320 losowych przedmiotów z 30 dni | `poprawki_v21/demo_2026-12-29/` |
| API cs2.sh, zrzut z 17.11.2026 (do v21; data ustalona z cen OpenSkin) | przekrój 40 404 pozycji (Steam / BUFF163 / CSFloat / Youpin) | `cs2sh_full_market_raw.csv` |
| OpenSkin (openskin.dev), 30.12.2026 | ceny poza Steam VII–XII 2026, historia sprzedaży na Steam 2024–2026, pojedyncze sprzedaże CSFloat; dostęp do płatnego API udostępniony bezpłatnie | wyniki: `poprawki_v24/*.csv`; surowych danych nie publikujemy |
| Steam Community Market | dzienne ceny i wolumeny 9 aktywów (2015–2026) | `steam_scm_daily_raw-2.csv` |
| Pricempire | kapitalizacja rynku CS2 (estymacja podaży) | pricempire.com/marketcap; punkty 2025–2026 za Steam Dashboard (steamdb.com) i Skin.Club |
| NBP | kurs USD/PLN | api.nbp.pl |
| cs2.sh, opracowanie z 19.12.2026 | mediany cen noży, rękawic, Covert i Classified po 22.10.2025 | cs2.sh/guides/cs2-knife-prices-trade-up-update |
| NET Institute WP 26-07 | wolumen poza Steam po Trade Protection | netinst.org/Pethig_26-07.pdf |

## Status fakt-checku twierdzeń zewnętrznych

Poniższe sprawdzono w źródłach; pozycje oparte tylko na doniesieniach są tak oznaczone:

- **Opłaty SCM:** 5% Steam + 10% CS2, min. $0,01 każda, zaokrąglanie w dół → klin brutto 13,04%; limit oferty ~$1 800, limit portfela $2 000, brak wypłaty fiat (Steam Support).
- **Podłoga cenowa:** powiązana z dolarem od 05.12.2025, $0,03 ($0,01 sprzedawcy + $0,02 opłat) – doniesienia użytkowników; **minimalna oferta SCM = 0,12 zł** (odczyt na żywym rynku), zgodnie z kursem NBP 4,1325 (11.12.2026).
- **Zmiany Valve 2024–2025:** 7-dniowe ograniczenie dalszego obrotu 2.10.2024; Trade Protection (odwracalność wymian) 16.07.2025; trade-up 5 × Covert 22.10.2025 (oficjalne noty Valve przez Steam News API).
- **Zmiany 2026:** kolekcja Dead Hand z 22 nowymi rękawicami 11.03.2026 (nota oficjalna); limit 1 000 przedmiotów na ofertę 22.04.2026 (nota oficjalna); souvenir trade-upy 22.05.2026 (nota oficjalna); wyzerowanie Rare Drop 17.12.2025 (datamining/trackery, bez potwierdzenia Valve); trade lock 168 h od zakupu w VI 2026 (doniesienia, różne daty, brak noty).
- **Platformy P2P:** CSFloat 2% + 0,5–2,5% wypłata; BUFF163 ~2,5%.
- **Kapitalizacja rynku:** szczyt $10,41 mld (16.10.2025), $6,66 mld (26.10.2025), $5,17–6,18 mld w grudniu 2026 (Pricempire).
- **Literatura:** wszystkie pozycje potwierdzone w Crossref/OpenAlex, m.in. Hicks 1937, Mundell 1963, Dornbusch i in. 1983, Kiguel–O'Connell 1995, Reichenbach 2025, Dobrynskaya–Strelnikov 2025.

## Czego nie da się zweryfikować zewnętrznie

Wielkości H1 i koszyki z Aneksu A2 (mediana e∥, indeksy koszyków) są własnymi pomiarami autorów na prywatnych danych i podlegają wyłącznie replikacji na tych samych danych. To samo dotyczy testu wsadu w H2 i sprzedaży na Steam w H3. Pełną listę luk zawiera Tab. A2.7 w prezentacji i rozdział 6 w `raport_v24.md`.
