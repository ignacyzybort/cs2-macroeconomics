# Raport z poprawek: prezentacja v20

Data: 27.12.2026. Podstawa: `raport_v19_audyt.md`. Nowy plik: `makroekonomia_wirtualnej_gospodarki_cs2_2020_2026_v20_macro.html`. Wersje v18 i v19 są nietknięte.

## 1. Najważniejsze

Poprawiłem wszystkie 3 błędy krytyczne, 7 istotnych i 9 drobnych; jeden drobny (małe ekrany) tylko częściowo. **Zmieniły się wyniki dwóch hipotez:**

| Hipoteza           | v19                    | v20                        | Dlaczego                                                                        |
| ------------------ | ---------------------- | -------------------------- | ------------------------------------------------------------------------------- |
| H1: dyskonto salda | zgodna z danymi        | **zgodna z danymi**        | Bez zmian; poprawiona premia dla $100–$1 000                                    |
| H2: szok Covert    | potwierdzona częściowo | **zgodna z danymi**        | Szeroka próba: noże po miesiącu −41,0%, po 14 miesiącach −56,8%                 |
| H3: blokada T+7    | nierozstrzygnięta      | **potwierdzona częściowo** | Ceny wróciły po ok. 6,5 tygodnia, obrót poza Steam nie wrócił w ciągu 7 tygodni |

## 2. Błędy krytyczne

| Nr  | Co było źle                                               | Co jest teraz                                                                                                   |
| --- | --------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| A1  | „Po miesiącu noże nie różnią się od kontroli”             | Slajd 3 opiera się na 3 285 przedmiotach z cs2.sh. Nowe karty, Ryc. 3B i Tab. A2.3                              |
| A2  | Koszyk noży ze Steam zniekształcony limitem ok. 1 800 USD | Usunięty ze slajdów. Został w Aneksie A2 z ostrzeżeniem i przykładem Karambita                                  |
| A3  | H3 mierzona cenami ze Steam, których T+7 nie obejmuje     | Slajd 2 opiera się na badaniu NET Institute i CSMarketCap. Nowa Ryc. 2B: wolumen CSFloat, MarketCSGO i Skinport |

## 3. Błędy istotne

| Nr  | Poprawka                                                                                                  |
| --- | --------------------------------------------------------------------------------------------------------- |
| B1  | „Wsad drożeje trwale” zastąpione: drożeje względem rynku (−10,0% wobec −23,8% dla Classified, 17.12.2026) |
| B2  | Roczne porównanie w złotych usunięte. Aneks podaje walutę, a `testy_v20.py` liczy wartości w USD          |
| B3  | Nowa grupa porównawcza: 789 skinów Classified zamiast dwóch skrzynek i przypinki                          |
| B4  | Premia $100–$1 000: CSFloat **24,1–25,7%**, BUFF163 **22,6%** (było łącznie 22,6–24,2%)                   |
| B5  | Test placebo pokazuje trzy długości okna: 27%, 9% i 13%                                                   |
| B6  | „Wolumen” w filtrach opisany jako liczba ofert. Potwierdza to dokumentacja cs2.sh                         |
| B7  | Usunięte zdanie o zmianie drop rate w maju 2026                                                           |

## 4. Błędy drobne

1. Argentyna: „średnio 160–170%” usunięte, zostaje szczyt ok. 200% w X 2023.
2. Trade-lock 168 h: „w czerwcu 2026, według doniesień”.
3. Podłoga 0,03 USD: dopisana odpowiedź Steam Support cytowana na forum.
4. Błędna cena M9 (11,55 zł): skrypty ją pomijają. **Plik CSV zostawiłem bez zmian**, bo to surowe dane.
5. Tabele w aneksie są po kolei.
6. Przecinki dziesiętne w dymkach.
7. Małe ekrany: slajd 5 ma teraz trzy strony. Przy 1280 × 720 skala rośnie na slajdzie 5 z 64% do 94%, a na slajdzie 1 z 62% do 72%. Najmniejsza jest teraz pierwsza strona slajdu 4: 70%.
8. Gamertweak usunięty, zastąpiony danymi cs2.sh.
9. Usunięta pozostałość w komentarzu kodu.

## 5. Skrypty i dokumenty

- `testy_v20.py` zastępuje `testy_v19.py` (przeniesiony do `archive/`). Dodane: okna T+7, wartości w USD, kontrola z samym Howl Pin, premia CSFloat.
- `steamapi.py` czyta CSV z folderu projektu, a nie z `~/Downloads`.
- `csapi.py` działa bez klucza API; klucz jest potrzebny tylko do kursu walut.
- `mcap_vs_pcount.py` czyta punkty z v20.
- Scenariusz, README, VERIFICATION i wiki mają nowe wyniki. Kopie sprzed zmian: `archive/kopia_przed_v20/`.

## 6. Co sprawdziłem po zmianach

| Test                                          | Wynik                               |
| --------------------------------------------- | ----------------------------------- |
| Wszystkie 10 skryptów na kopii                | działają; 7 obrazów PNG bez zmian   |
| Slajdy w 1280 × 720, 1440 × 900 i 1920 × 1080 | mieszczą się na ekranie, bez błędów |
| Praca bez internetu                           | działa, brak zapytań do sieci       |
| Dymki na Ryc. 2A, 2B i 3B                     | działają                            |
| Wydruk A4 pionowo                             | 19 stron, tyle samo co v19          |

## 7. Czego nadal nie da się rozstrzygnąć

1. **Dane H2 są cudze.** cs2.sh sprzedaje dane i nie jest recenzowany, ale publikuje kod. Z kluczem API można to powtórzyć samodzielnie.
2. **H2 to porównanie median cen ofertowych**, a nie formalny model DiD. Classified służą do wytwarzania Covert, więc nie są idealną kontrolą.
3. **Badanie H3 kończy się 7 tygodni po zmianie.** CSMarketCap podaje powrót liczby transakcji w tygodniu od 8.09.2025, na innej próbie. Spadek obrotu mógł więc nie być trwały.
4. **Dołek 6,66 mld USD** ma jedno źródło. Slajd 3 podaje obok wynik CSMarketCap (−44%).
5. **Odczyt 4 pozycji z 13.12.2026** został tylko w aneksie. Bez zapisanej metody nie wiadomo, skąd różnica.

## 8. Źródła nowych liczb

- [cs2.sh: ceny noży po zmianie trade-up](https://cs2.sh/guides/cs2-knife-prices-trade-up-update)
- [NET Institute Working Paper 26-07](https://www.netinst.org/Pethig_26-07.pdf)
- [CSMarketCap: skutki 7-dniowej blokady](https://csmarketcap.com/blog/market-insights/valves-7-day-trade-lock-cut-cs2-trading-by-a-third-in-one-week)
- [Dokumentacja cs2.sh](https://cs2.sh/docs)
