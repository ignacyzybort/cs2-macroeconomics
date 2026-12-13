# Makroekonomia wirtualnej gospodarki CS2 (2020–2026)

Studium przypadku zamkniętego obiegu monetarnego Steam Wallet oraz równoległego rynku P2P (BUFF163, CSFloat) w ujęciu makroekonomicznym.

> **EN (abstract):** A macroeconomics study of the Counter-Strike 2 item economy as a closed monetary system: a one-way currency board (Steam Wallet), a regressive transaction tax with a nominal price floor, a 2025 supply shock (Covert trade-ups), settlement frictions (7-day Trade Protection) and a parallel offshore market. The project tests three falsifiable hypotheses with event studies and a cross-section of the whole liquid market, embeds the results in IS-LM / AD-AS / IS-LM-BP models, and relates them to the parallel-exchange-rate, currency-board and dollarization literature.

## Wersje prezentacji

| Plik | Opis |
|---|---|
| `makroekonomia_wirtualnej_gospodarki_cs2_2020_2026_v18_mixed.html` | **Wydanie mieszane** – pełny materiał: makro + mikrostruktura rynku + kontekst światowy |
| `makroekonomia_wirtualnej_gospodarki_cs2_2020_2026_v18_macro.html` | **Wydanie czysto makroekonomiczne** – bez mechaniki platform i kodu replikacyjnego |

Obie wersje są samodzielnymi plikami HTML (otwierane w przeglądarce, z trybem slajdów, notatkami prelegenta i eksportem do PDF). Wcześniejsze iteracje (v2–v17, PDF-y, konspekty) znajdują się w `archive/`.

## Hipotezy badawcze

- **H1 – Segregacja walutowa:** brak oficjalnego cash-outu i 15% podatek obrotowy tworzą reżim dwukursowy z dyskontem salda Steam (`e∥ ≈ 0,76`; ≈ 0,69 w segmencie $100–$1 000).
- **H2 – Szok podażowy AS:** egzogeniczny szok technologiczno-podażowy (trade-up 5 × Covert → nóż/rękawice, 22.10.2025) trwale obniżył ceny dóbr finalnych i przewartościował wsad produkcyjny.
- **H3 – Tarcie rozliczeniowe:** 7-dniowa Trade Protection (16.07.2025) obróciła krzywą BP i wywołała przejściowy szok płynnościowy, który rynek zaabsorbował.

## Dane

| Plik | Zawartość |
|---|---|
| `cs2sh_full_market_raw.csv` | Przekrój rynku z API cs2.sh: 40 404 pozycji (Steam / BUFF163 / CSFloat / Youpin, ceny i wolumeny). Po filtrach: 25 032 aktywne, 13 663 płynne. |
| `steam_scm_daily_raw-2.csv` | Dzienne ceny i wolumeny z SCM dla 9 aktywów (2015–2026) – koszyki noży/rękawic, Covert i grupa kontrolna. |
| `steam_scm_daily_raw.csv` | Pusty nagłówek (zapasowy plik ścieżki w `steamapi.py`). |
| `cs2sh_raw_history.csv` | Pusty nagłówek (surowy eksport historyczny). |

Szereg kapitalizacji Pricempire nie jest przechowywany jako plik – pochodzi z publicznego wykresu [pricempire.com/marketcap](https://pricempire.com/marketcap) (estymacja podaży przez Pricempire), a jego wartości dla kluczowych dat są wpisane w `mcap_vs_pcount.py` i w Aneksie A2 prezentacji.

## Skrypty

| Skrypt | Funkcja |
|---|---|
| `csapi.py` | Kurs walut z API cs2.sh + przekrój rynku: dyskonta BUFF/SCM, CSFloat/SCM, Youpin/SCM, podział progów cenowych. |
| `steamapi.py` | Event study na szeregach SCM: koszyki (noże/rękawice, Covert, kontrola) wokół T+7 i szoku Covert. |
| `mcap_vs_pcount.py` | Wykres kapitalizacji Pricempire vs. szczytów graczy SteamDB (2020–2026). |
| `taxratescm.py` | Efektywna stopa podatkowa SCM (podłoga opłat, regresja). |
| `caseindex.py` | Dynamiczny indeks łańcuchowy Point-in-Time dla skrzynek wycofanych vs. aktywnej puli. |
| `islm.py`, `adas.py`, `mundel_fleming.py` | Generatory diagramów IS-LM, AD-AS i IS-LM-BP. |
| `eco-fin-arch.py` | Reżim dwukursowy i szok płynności T+7. |

Wymagania: Python 3, `pandas`, `numpy`, `matplotlib`, `requests`.

```bash
pip install pandas numpy matplotlib requests
python3 mcap_vs_pcount.py   # przykładowo: wykres kapitalizacji
```

## Kluczowe wyniki (v18)

- **Przekrój N = 13 663:** mediana BUFF163/SCM = 75,96%, CSFloat/SCM = 75,73%, Youpin/SCM = 78,84%; segment $100–$1 000: 69,02%.
- **Ucieczka ponad sufit SCM (>$1 800):** 98,7% aktywów (77/78) poza oficjalnym rynkiem.
- **Szok Covert (22.10.2025):** noże/rękawice −45,68% w 72 h (t+30: 85,26 pkt), wsad Covert +150,50% (szczyt), relacja 2,42×.
- **Kapitalizacja W (Pricempire):** szczyt ≈10,40 mld USD (17.10.2025) → dołek po szoku 7,89 mld (31.10.2025) → 5,53 mld USD (12.12.2026).
- **T+7:** dołek koszyka noży −6,86% (25.07.2025), odbicie w t+13; niezależne analizy rynku potwierdzają przejściowy charakter szoku.

## Weryfikacja

Wszystkie zewnętrzne twierdzenia były fakt-checkowane u źródeł: Valve (oficjalne noty przez Steam News API), Steam Support, Pricempire, NBP, BIS, SEC/DTCC, HKMA, SAFE oraz Crossref/OpenAlex dla literatury. Własne pomiary H1–H3 (indeksy koszyków, przekrój) nie są weryfikowalne z publicznych źródeł – opisano to w nocie pod Tab. 5B w prezentacji.

## Autor

Ignacy Żybort
