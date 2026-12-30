# Makroekonomia wirtualnej gospodarki CS2 (2020–2026)

Studium przypadku zamkniętego obiegu monetarnego Steam Wallet oraz równoległego rynku P2P (BUFF163, CSFloat) w ujęciu makroekonomicznym.

> **EN (abstract):** A macroeconomics study of the Counter-Strike 2 item economy as a closed monetary system: a one-way quasi-currency board (Steam Wallet), a regressive transaction tax with a nominal price floor, a 2025 supply shock (Covert trade-ups), settlement frictions (7-day Trade Protection) and a parallel offshore market. The project tests three falsifiable hypotheses with event studies and a cross-section of the liquid part of the market, embeds the results in IS-LM / supply-demand / IS-LM-BP models, and relates them to the parallel-exchange-rate, currency-board and dollarization literature.

## Wersje prezentacji

| Plik | Opis |
|---|---|
| `makroekonomia_wirtualnej_gospodarki_cs2_2020_2026_v24_macro.html` | **Wydanie aktualne** – dyskonto od VII do XII 2026, test istotności dla wsadu (H2), sprzedaż na Steam po Trade Protection (H3), lista luk; działa bez internetu. Skąd zmiany: `raport_v24.md` |
| `makroekonomia_wirtualnej_gospodarki_cs2_2020_2026_v23_macro.html` | Wydanie poprzednie; H1 tylko z jednego dnia, H2 bez testu istotności |
| `makroekonomia_wirtualnej_gospodarki_cs2_2020_2026_v22_macro.html` | Starsze wydanie; te same liczby H1 co w v23, ale H3 oceniona za wysoko |
| `makroekonomia_wirtualnej_gospodarki_cs2_2020_2026_v21_macro.html` | Starsze wydanie; H1 na zrzucie z 17.11.2026 (kurs 0,76) |
| `makroekonomia_wirtualnej_gospodarki_cs2_2020_2026_v20_macro.html` | Starsze wydanie; nie rozdziela efektu trade-upu i spadku rynku, myli kapitalizację z ceną |
| `makroekonomia_wirtualnej_gospodarki_cs2_2020_2026_v19_macro.html` | Starsze wydanie; błędne wnioski o H2 i H3 |
| `makroekonomia_wirtualnej_gospodarki_cs2_2020_2026_v18_macro.html` | Starsze wydanie, zawiera błędy opisane w `raport.md`; porównanie z v23: `raport_zmian_v18_v23.md` |

Prezentacje są samodzielnymi plikami HTML (otwierane w przeglądarce, z trybem slajdów, notatkami prelegenta i eksportem do PDF). Wcześniejsze iteracje (v2–v17, PDF-y, konspekty) znajdują się w `archive/`.

## Hipotezy badawcze

- **H1 – Segregacja walutowa:** brak oficjalnego cash-outu i 15% podatek obrotowy tworzą reżim dwukursowy z dyskontem salda Steam (`e∥` na CSFloat od 0,69 w VIII do 0,81 w XII 2026). Wynik: zgodna z danymi w każdym z 6 miesięcy.
- **H2 – Szok podażowy:** trade-up 5 × Covert → nóż/rękawice (22.10.2025) obniża ceny noży i rękawic i podnosi ceny wsadu. Wynik: zgodna z danymi dla wsadu (p = 0,0001); dla noży i rękawic zgodny kierunek, bez testu.
- **H3 – Tarcie rozliczeniowe:** 7-dniowa odwracalność wymian (Trade Protection, 16.07.2025) podniosła koszt płynności i wywołała szok przejściowy. Wynik: nierozstrzygnięta (potwierdzony tylko spadek wolumenu poza Steam; cen i spreadu spot vs T+7 nie zmierzono).

## Dane

| Plik | Zawartość |
|---|---|
| `poprawki_v21/demo_2026-12-29/` | Dane H1 od v22: przekrój z API cs2.sh z 29.12.2026, 16:25 UTC (42 003 pozycje; 25 361 aktywnych, 13 495 płynnych) oraz ceny sprzedaży i wolumen 320 losowych przedmiotów z 29.11–28.12.2026. |
| `cs2sh_full_market_raw.csv` | Wcześniejszy przekrój z 17.11.2026 (data ustalona z cen OpenSkin), używany do v21: 40 404 pozycji, 25 032 aktywne, 13 663 płynne. |
| `steam_scm_daily_raw-2.csv` | Dzienne ceny i wolumeny z SCM dla 9 aktywów (2015–2026) – koszyki pomocnicze do Aneksu A2. Zawiera jeden błędny wpis (M9 Bayonet, 9.09.2026, 11,55 zł), który skrypty pomijają. |
| `poprawki_v24/*.csv` | Wyniki policzone z danych OpenSkin: kurs dzienny i miesięczny (H1), okresy placebo (H2), tygodnie sprzedaży na Steam (H3). Surowych danych OpenSkin nie publikujemy; darmową część pobiera `poprawki_v24/pobierz.py`. |

Szereg kapitalizacji Pricempire nie jest przechowywany jako plik. Główne punkty z lat 2025–2026 pochodzą z publikacji Steam Dashboard (steamdb.com) i Skin.Club, pozostałe z wykresu [pricempire.com/marketcap](https://pricempire.com/marketcap). Wartości są w tablicy `postGap` w prezentacji, skąd czyta je `mcap_vs_pcount.py`.

## Skrypty

| Skrypt | Funkcja |
|---|---|
| `csapi.py` | Kurs walut z API cs2.sh (opcjonalnie, z kluczem) + przekrój rynku: dyskonta BUFF/SCM, CSFloat/SCM, Youpin/SCM, podział progów cenowych. |
| `steamapi.py` | Event study na szeregach SCM: koszyki (noże/rękawice, Covert, kontrola) wokół T+7 i szoku Covert. |
| `poprawki_v21/h1_tabela.py`, `poprawki_v21/demo_h1.py` | Liczą H1 na nowych danych (i na starych, do porównania). Tylko biblioteka standardowa. |
| `poprawki_v23/h1_wyprzedaz.py` | Premia na Youpin i kurs przed zimową wyprzedażą Steam oraz w jej trakcie. Tylko biblioteka standardowa. |
| `poprawki_v24/` | `h1_w_czasie.py` (H1 w 6 miesiącach), `h2_test.py` (test wsadu), `h3_steam.py` (sprzedaż na Steam), `a1_sprzedaze.py` (pojedyncze sprzedaże), `kontrola.py` (przeliczenie drugą drogą), `wykresy.py`. Zasady testów: `ZASADY.md`. Tylko biblioteka standardowa. |
| `testy_v20.py` | Odtwarza pozostałe liczby własne: klin, symulację M, koszyki i testy placebo. Część H1 dotyczy starego zrzutu (v20–v21). |
| `mcap_vs_pcount.py` | Wykres kapitalizacji Pricempire vs. szczytów graczy ze Steam Charts (2020–2026). |
| `taxratescm.py` | Efektywna stopa podatkowa SCM (podłoga opłat, regresja). |
| `caseindex.py` | Metoda indeksu łańcuchowego skrzynek; wartości na wykresie są przykładowe, nie zmierzone. |
| `islm.py`, `adas.py`, `mundel_fleming.py` | Generatory diagramów IS-LM, AD-AS i IS-LM-BP. |
| `eco-fin-arch.py` | Ilustracja reżimu dwukursowego i T+7; wartości przykładowe, nie zmierzone. |

Wymagania: Python 3, `pandas`, `numpy`, `matplotlib`, `requests`.

```bash
pip install pandas numpy matplotlib requests
python3 mcap_vs_pcount.py   # przykładowo: wykres kapitalizacji
```

## Kluczowe wyniki (v24)

- **H1 w czasie (VII–XII 2026, OpenSkin):** mediana miesiąca CSFloat/SCM 0,69–0,81, BUFF163/SCM 0,69–0,83, Youpin/SCM 0,69–0,85; żaden dzień nie sięgnął progu z samych opłat (0,892; Youpin 0,878). Premia ponad opłaty: CSFloat 9–23%, BUFF163 7–23%, Youpin 4–22%.
- **H2, wsad na Steam po miesiącu:** +154% (79 skinów) wobec +15% dla Classified (152), p = 0,0001; 0 z 471 okresów sprzed trade-upu dało podobny wynik. Powyżej 200 USD efektu nie widać.
- **H3, wartość sprzedaży na Steam po Trade Protection:** +21% (Covert i Classified) i +17% (próba losowa) względem 2024 r.; NET Institute: +18–24%.
- **Przekrój N = 13 495 (29.12.2026):** mediana BUFF163/SCM = 81,15%, CSFloat/SCM = 81,08%, Youpin/SCM = 84,60%; segment $100–$1 000: 75,38%. Ceny sprzedaży CSFloat/SCM: 80,41% (212 przedmiotów, 95% przedział 78,3–82,3%). Zrzut z 17.11.2026: 75,96% / 75,73%.
- **Powyżej limitu SCM (>$1 800):** 89 z 90 aktywów nie ma oferty na SCM – to skutek limitu ceny.
- **Premia ponad opłaty (29.12.2026):** CSFloat 9,1–11,0%, Youpin ok. 3,7% (same opłaty dałyby kurs 0,892–0,911 na CSFloat i 0,878 na Youpin); 28,3% pozycji na CSFloat takiej premii nie ma.
- **Zimowa wyprzedaż Steam:** kurs CSFloat/SCM na cenach sprzedaży 0,804 przed nią i 0,822 w trakcie (152 przedmioty).
- **Szok Covert (22.10.2025), mediany cs2.sh, 17.12.2026:** względem Classified noże −43,3%, rękawice −56,0%, Covert +18,1%; łącznie −56,8%, −66,5%, −10,0%, Classified −23,8%. Po miesiącu: −41,0%, −41,6%, +26,3%, +0,2%.
- **Kapitalizacja W (Pricempire):** szczyt 10,41 mld USD (16.10.2025) → 6,66 mld (26.10.2025) → 5,53 mld (12.12.2026).
- **T+7:** wolumen CSFloat −52,5% względem scenariusza bez zmiany (surowo −36,3%), MarketCSGO −45,9% (surowo −35,4%; NET Institute WP 26-07); kapitalizacja −13%, powrót 1.09.2025 (CSMarketCap). Bez danych BUFF163 i Youpin.

## Weryfikacja

Twierdzenia zewnętrzne sprawdzono u źródeł; wyjątki (m.in. pula Rare Drop, trade-lock 168 h, część punktów Pricempire) opisuje `VERIFICATION.md`. Własne pomiary odtwarzają `testy_v20.py` i (H1) `poprawki_v21/h1_tabela.py` oraz `poprawki_v23/h1_wyprzedaz.py`. Test wsadu w H2 i sprzedaż na Steam w H3 liczą skrypty z `poprawki_v24/`. Ceny noży i rękawic (H2) oraz wolumen poza Steam (H3) pochodzą ze źródeł zewnętrznych. Dostęp do płatnego API OpenSkin (openskin.dev) udostępniono bezpłatnie na potrzeby tej pracy.

## Autor

Ignacy Żybort
