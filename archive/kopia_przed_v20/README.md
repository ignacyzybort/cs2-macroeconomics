# Makroekonomia wirtualnej gospodarki CS2 (2020–2026)

Studium przypadku zamkniętego obiegu monetarnego Steam Wallet oraz równoległego rynku P2P (BUFF163, CSFloat) w ujęciu makroekonomicznym.

> **EN (abstract):** A macroeconomics study of the Counter-Strike 2 item economy as a closed monetary system: a one-way quasi-currency board (Steam Wallet), a regressive transaction tax with a nominal price floor, a 2025 supply shock (Covert trade-ups), settlement frictions (7-day Trade Protection) and a parallel offshore market. The project tests three falsifiable hypotheses with event studies and a cross-section of the whole liquid market, embeds the results in IS-LM / AD-AS / IS-LM-BP models, and relates them to the parallel-exchange-rate, currency-board and dollarization literature.

## Wersje prezentacji

| Plik | Opis |
|---|---|
| `makroekonomia_wirtualnej_gospodarki_cs2_2020_2026_v19_macro.html` | **Wydanie aktualne** – poprawione po audycie (`raport.md`, `raport_v19.md`); działa bez internetu |
| `makroekonomia_wirtualnej_gospodarki_cs2_2020_2026_v18_macro.html` | Wydanie poprzednie, zawiera błędy opisane w `raport.md` |

Prezentacje są samodzielnymi plikami HTML (otwierane w przeglądarce, z trybem slajdów, notatkami prelegenta i eksportem do PDF). Wcześniejsze iteracje (v2–v17, PDF-y, konspekty) znajdują się w `archive/`.

## Hipotezy badawcze

- **H1 – Segregacja walutowa:** brak oficjalnego cash-outu i 15% podatek obrotowy tworzą reżim dwukursowy z dyskontem salda Steam (`e∥ ≈ 0,76`; ≈ 0,69 w segmencie $100–$1 000).
- **H2 – Szok podażowy AS:** trade-up 5 × Covert → nóż/rękawice (22.10.2025) obniża ceny dóbr finalnych i podnosi ceny wsadu. Wynik: potwierdzona częściowo.
- **H3 – Tarcie rozliczeniowe:** 7-dniowa Trade Protection (16.07.2025) podniosła koszt płynności i wywołała szok przejściowy. Wynik: nierozstrzygnięta.

## Dane

| Plik | Zawartość |
|---|---|
| `cs2sh_full_market_raw.csv` | Przekrój rynku z API cs2.sh: 40 404 pozycji (Steam / BUFF163 / CSFloat / Youpin, ceny i wolumeny). Po filtrach: 25 032 aktywne, 13 663 płynne. |
| `steam_scm_daily_raw-2.csv` | Dzienne ceny i wolumeny z SCM dla 9 aktywów (2015–2026) – koszyki noży/rękawic, Covert i grupa kontrolna. |

Szereg kapitalizacji Pricempire nie jest przechowywany jako plik. Główne punkty z lat 2025–2026 pochodzą z publikacji Steam Dashboard (steamdb.com) i Skin.Club, pozostałe z wykresu [pricempire.com/marketcap](https://pricempire.com/marketcap). Wartości są w tablicy `postGap` w prezentacji, skąd czyta je `mcap_vs_pcount.py`.

## Skrypty

| Skrypt | Funkcja |
|---|---|
| `csapi.py` | Kurs walut z API cs2.sh + przekrój rynku: dyskonta BUFF/SCM, CSFloat/SCM, Youpin/SCM, podział progów cenowych. |
| `steamapi.py` | Event study na szeregach SCM: koszyki (noże/rękawice, Covert, kontrola) wokół T+7 i szoku Covert. |
| `testy_v19.py` | Odtwarza wszystkie liczby własne z v19, w tym testy placebo. |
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

## Kluczowe wyniki (v19)

- **Przekrój N = 13 663:** mediana BUFF163/SCM = 75,96%, CSFloat/SCM = 75,73%, Youpin/SCM = 78,84%; segment $100–$1 000: 69,02%.
- **Powyżej limitu SCM (>$1 800):** 77 z 78 aktywów nie ma oferty na SCM – to skutek limitu ceny.
- **Premia ponad opłaty:** 15,1–16,8% (opłaty uzasadniałyby kurs 0,892–0,911).
- **Szok Covert (22.10.2025):** noże/rękawice 54,32 pkt 24.10 (−45,68%), w t+30 85,26 wobec 82,56 w kontroli; Covert 206,44 w t+30 (bez Temukau 131,16).
- **Kapitalizacja W (Pricempire):** szczyt 10,41 mld USD (16.10.2025) → 6,66 mld (26.10.2025) → 5,53 mld (12.12.2026).
- **T+7:** cały rynek −13%, odrobione do 1.09.2025 (CSMarketCap); własny koszyk noży ma za mało transakcji do wniosków.

## Weryfikacja

Twierdzenia zewnętrzne sprawdzono u źródeł; wyjątki (m.in. pula Rare Drop, trade-lock 168 h, część punktów Pricempire) opisuje `VERIFICATION.md`. Własne pomiary H1–H3 odtwarza `testy_v19.py`.

## Autor

Ignacy Żybort
