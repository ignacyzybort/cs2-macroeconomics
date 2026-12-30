# Drugi audyt: prezentacja v19 sprawdzona od zera

Data: 27.12.2026. Badany plik: `makroekonomia_wirtualnej_gospodarki_cs2_2020_2026_v19_macro.html` oraz wszystkie skrypty, dane i dokumenty.
Niczego nie poprawiałem. Poprzednie raporty nie były dowodem: liczby policzyłem nowym kodem, a fakty sprawdziłem ponownie. Numery linii dotyczą pliku v19.

## 1. Najważniejsze

**Rachunki się zgadzają, ale wniosek H2 w v19 jest błędny. Wprowadziłem go sam w poprzedniej rundzie.** v19 mówi, że noże po miesiącu nie różnią się od reszty rynku. Szeroka próba 1 670 noży pokazuje, że były 41% tańsze i nadal takie są. Nasz koszyk tego nie widzi, bo ceny noży na Steam są ucięte limitem ok. 1 800 USD.

| Hipoteza           | Co mówi v19                                      | Co wynika z tego audytu                                                                                              |
| ------------------ | ------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------- |
| H1: dyskonto salda | zgodna z danymi                                  | **Utrzymana.** Do poprawy jedna premia i opis próby                                                                  |
| H2: szok Covert    | potwierdzona częściowo; noże bez trwałego efektu | **Odwrotnie.** Noże i rękawice trwale tańsze. Wsad drożeje względem rynku, ale nie „trwale” w cenie                  |
| H3: blokada T+7    | nierozstrzygnięta                                | **Złe narzędzie pomiaru.** Zakupów na SCM blokada nie objęła. Praca naukowa mierzy spadek obrotu poza Steam o połowę |

Znalezione: 3 błędy krytyczne, 7 istotnych, 9 drobnych, 6 wątpliwości.

**Przed poprawą nie używaj na wystąpieniu zdania „po miesiącu różnicy już nie było”.**

## 2. Błędy krytyczne

### A1. H2: trwały spadek noży istnieje
- **Gdzie:** linie 247–257 (hipotezy), 574, 606, 671 (notatki), 905, 946, Tab. A2.4; scenariusz (slajdy 3 i 5, pytanie 3), README, wiki.
- **Jest:** noże w t+30 1,03× kontroli, „trwałej przeceny próba nie pokazuje”.
- **Dowód:** opracowanie cs2.sh, czyli dostawcy Waszego zrzutu. Mediana zmiany ceny ofertowej od 21.10.2025 (niższa z ofert Youpin i BUFF):

| Grupa                   | Liczba | 24.10.2025 | 21.11.2025 | 21.04.2026 | 17.12.2026 |
| ----------------------- | ------ | ---------- | ---------- | ---------- | ---------- |
| Noże                    | 1 670  | −62,7%     | **−41,0%** | −38,9%     | **−56,8%** |
| Rękawice                | 359    | −66,8%     | **−41,6%** | −44,7%     | **−66,5%** |
| Covert (wsad)           | 467    | −18,7%     | +26,3%     | +28,1%     | **−10,0%** |
| Classified (porównanie) | 789    | −21,5%     | +0,2%      | +18,7%     | −23,8%     |

- Spadek potwierdzają też ceny sprzedaży na CSFloat: pięć badanych noży i rękawic było po miesiącu 34–46% tańszych.
- **Poprawka:** H2 w części o nożach uznać za potwierdzoną, z tą tabelą jako głównym dowodem. Własny koszyk przenieść do aneksu z opisem ograniczeń.

### A2. Dlaczego koszyk się pomylił: limit ceny SCM
- **Gdzie:** Ryc. 2B i 3B, Tab. A2.1, A2.4 i lista ograniczeń (linia 1108). Limit nie jest tam wymieniony.
- **Dowód z Waszego CSV:** od 1.03 do 15.07.2025 mediana sprzedaży Karambita to ok. 1 917 USD, a M9 ok. 1 920 USD. Steam podaje limit „ok. 1 800 USD”, a najwyższe sprzedaże w CSV sięgają ok. 2 300 USD (przeliczone z PLN po kursie NBP). Baza Karambita to jedna sztuka z 19.10.2025 za ok. 1 828 USD, gdy średnia na CSFloat wynosiła 4 099 USD. Na SCM trafiały więc tylko najtańsze egzemplarze.
- **Dowód z zewnątrz:**

| Nóż                | Nasz indeks, 21.11.2025 | CSFloat: średnia sprzedaż przed → po |
| ------------------ | ----------------------- | ------------------------------------ |
| Karambit Doppler   | **110,8**               | 4 099 → 2 195 USD, czyli **−46%**    |
| M9 Bayonet Doppler | 73,7                    | 2 990 → 1 801 USD, czyli **−40%**    |

- Limit tłumaczy też, dlaczego przed aktualizacją noży prawie nie sprzedawano (5 sztuk w 21 dni), a po niej setki.
- **Poprawka:** nie używać Karambita i M9 z SCM do pomiaru ceny. Wziąć ceny z CSFloat, BUFF lub Youpin.

### A3. H3: koszyk SCM nie mierzy blokady T+7
- **Gdzie:** slajd 2, Ryc. 2B, linia 528, Tab. 5A i 5B.
- **Problem:** Trade Protection dotyczy wymian między graczami. Zakupy na SCM są z niej wyłączone, więc koszyk cen SCM nie jest grupą objętą zmianą.
- **Brakujące źródło:** Sabzizadeh, Laitenberger i Pethig, NET Institute Working Paper 26-07 (Tilburg University), badają dokładnie tę zmianę:
  - obrót w sztukach: CSFloat **−52,5%**, MarketCSGO **−45,9%** względem tych samych tygodni 2024 r.;
  - brak powrotu do poziomu sprzed zmiany do końca okna (7 tygodni);
  - liczba transakcji na Steam bez istotnej zmiany, ale ich wartość **+18 do +24%**.
- **Skutek dla tezy:** „szok przejściowy” pasuje do cen, nie do obrotu. CSMarketCap podaje powrót cen po 6,5 tygodnia, a liczby sprzedaży po 8 tygodniach, czyli już po oknie badania.
- **Poprawka:** rozdzielić H3 na ceny (efekt przejściowy) i obrót poza Steam (spadek o połowę, dłuższy). Dodać pracę do literatury. Dopisać, że część wartościowego handlu przeszła **na** Steam, a nie z niego.

## 3. Błędy istotne

| Nr  | Gdzie                     | Problem                                                                                                                                                                                     | Poprawka                                                                              |
| --- | ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| B1  | 606, 671, 905, scenariusz | „Wsad drożeje trwale”. Mediana 467 skinów Covert jest 17.12.2026 **10% poniżej** ceny sprzed zmiany. Nasz koszyk to 3 skiny, w tym Temukau                                                  | „Drożeje względem rynku: −10,0% wobec −23,8% dla Classified; szczyt +62,2% 4.12.2025” |
| B2  | 671                       | Indeksy po 13 miesiącach są w złotych, a dolar zdrożał z 3,65 do 4,00 zł. „116,61” bez Temukau to w USD tylko **106,3**; Covert 164,0 → 149,5; noże 65,8 → 60,0                             | Podać wartości w USD i walutę przy każdym indeksie                                    |
| B3  | 610, Tab. A2.1            | Grupa kontrolna zawiera dwie skrzynki. Ich cena zależy od noży i skinów Covert w środku, więc aktualizacja działa na nie bezpośrednio. Z samym Howl Pin noże w t+30 mają 0,87×, a nie 1,03× | Kontrola: skiny Classified lub inna szeroka grupa                                     |
| B4  | 815                       | W segmencie $100–$1 000 premia 22,6–24,2% łączy cenę z BUFF163 (0,6902) z opłatami CSFloat (2,5–4,5%)                                                                                       | CSFloat: kurs 0,6768, premia **24,1–25,7%**. BUFF163 (opłata 2,5%): **22,6%**         |
| B5  | Tab. A2.4, slajd 2        | „Wynik zwyczajny: 27%” zależy od długości okna. Dołek 87,47 jest 16 dni po bazie. Dla 16 dni: −12,53%, udział placebo **9%**; dla 30 dni 13%                                                | Podać wszystkie trzy okna albo usunąć test (patrz A3)                                 |
| B6  | Aneks A1, README          | Filtry opisane jako „wolumen” i „płynne aktywa”. Kilowatt Case ma `steam_vol` = 673 332 i `buff_vol` = 35 246: wygląda to na **liczbę ofert**, a nie sprzedaży                              | Napisać „liczba ofert” i sprawdzić definicję pól w dokumentacji cs2.sh                |
| B7  | 644 (notatki)             | „Aktualizacja z V 2026 (zmiany drop rate i nowe skrzynki – wg trackerów)”: nie znalazłem żadnego źródła zmiany szans w maju 2026, a noty Valve jej nie podają                               | Usunąć. Zostawić potwierdzone souvenir trade-upy                                      |

## 4. Błędy drobne

1. **Luka kursowa Argentyny (slajd 4).** „Średnio 160–170% w XI 2023” bez potwierdzenia; źródła podają szczyt 200% w X 2023. Wartości z IV 2024 (ok. 12–20%) się zgadzają.
2. **Trade-lock 23.06.2026 (linie 1021 i 2532).** Źródła różnią się co do daty; jedno podaje luty 2026. Lepiej: „w czerwcu 2026, według doniesień”.
3. **Podłoga 0,03 USD (linia 372).** „Tylko doniesienia użytkowników” to za mało: użytkownik cytuje odpowiedź Steam Support, że zmiana jest zamierzona. Wasz zrzut to wspiera: 1 341 pozycji kosztuje dokładnie 0,03 USD i żadna mniej.
4. **Błędna cena w CSV.** M9 Bayonet 9.09.2026: 11,55 zł przy 5 514 zł dzień wcześniej. Nie wpływa na żadną liczbę w prezentacji, ale plik trzeba oczyścić.
5. **Kolejność tabel w aneksie.** A2.4 stoi przed A2.3.
6. **Dymki.** Część liczb ma kropkę zamiast przecinka (Ryc. 2A i 3B).
7. **Małe ekrany.** Przy 1280 × 720 pierwsza strona slajdów 1 i 5 zmniejsza się do 62–64%; z sali będzie nieczytelna. Przy 1920 × 1080 jest dobrze. Na telefonie slajdy wymagają przewijania.
8. **Gamertweak (linia 947).** Nie odnalazłem ponownie źródła liczby „40–55% tańsze”. Zastąpić ją danymi cs2.sh z A1.
9. **Pozostałość w kodzie.** Komentarz „+ PYTHON” w linii 2542 (niewidoczny na stronie).

## 5. Skrypty

Każdy uruchomiłem na kopii. Obrazy PNG są identyczne z tymi w folderze.

| Skrypt                                    | Wynik                                    | Uwagi                                                                                                                                                     |
| ----------------------------------------- | ---------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `testy_v19.py`                            | działa, liczby zgodne z moim nowym kodem | Nie uwzględnia limitu SCM, walut ani błędnej ceny z 9.09.2026                                                                                             |
| `steamapi.py`                             | działa, zgodny                           | **Najpierw czyta plik z `~/Downloads`**, jeśli tam jest. Może policzyć inne dane niż w projekcie                                                          |
| `csapi.py`                                | nieuruchomiony w całości                 | Brak klucza API i biblioteki `requests` w moim środowisku. Bez klucza kończy się przed obliczeniami, choć do H1 wystarcza CSV. Logikę odtworzyłem: zgodna |
| `mcap_vs_pcount.py`                       | działa                                   | Liczby graczy zgodne ze Steam Charts, 0 różnic                                                                                                            |
| `taxratescm.py`                           | działa, zgodny                           | Minimum 11,61% potwierdzone                                                                                                                               |
| `islm.py`, `mundel_fleming.py`, `adas.py` | działają                                 | Punkty przecięcia poprawne; to schematy, nie pomiary                                                                                                      |
| `caseindex.py`, `eco-fin-arch.py`         | działają                                 | Wartości wpisane ręcznie, bez źródła; oznaczone jako ilustracja                                                                                           |

## 6. Co się potwierdziło

| Obszar | Status |
|---|---|
| H1: mediany 75,96 / 75,73 / 78,84%, IQR, liczebności i progi | zgodne |
| Tablice Ryc. 2B i 3B względem CSV | zgodne (różnica poniżej 0,01) |
| Tab. A2.1, klin opłat, symulacja M, Tab. A3.1 | rachunkowo zgodne |
| Opłaty Steam 5% + 10%, min. 0,01 USD, limit ok. 1 800 USD | zgodne (Steam Support, odczyt bezpośredni) |
| Noty Valve: 2.10.2024, 16.07.2025, 22.10.2025, 22.04.2026, 22.05.2026 | zgodne (Steam News) |
| Kursy NBP, gracze online | zgodne |
| Kapitalizacja 15–22.07.2025: 8,46 → 7,76 mld | **nowe potwierdzenie**: NET Institute podaje 8,47 → 7,74 mld według Pricempire |
| Dołek po szoku 6,66 mld | niepotwierdzony niezależnie: jedna publikacja (Steam Dashboard) |
| Pozew NY z 25.02.2026, par. 7 i 150 | zgodne (tekst skargi, z poprzedniej rundy) |
| Bułgaria, Argentyna 2025, T+1 w Europie | zgodne |
| Literatura | Artykuły zgodne z Crossref; Tobin 1978 potwierdzony w EconPapers. Dla części książek Crossref pokazuje tylko recenzje lub inne wydania |
| Dymki, nawigacja, praca bez internetu, druk | sprawdzone w poprzedniej rundzie na tym samym pliku; teraz ponownie slajdy w 4 rozdzielczościach, bez błędów |

## 7. Wątpliwości

1. **cs2.sh jako dowód.** To sprzedawca danych, nie recenzowane badanie. Publikuje jednak kod, a jego wynik ma ten sam kierunek co ceny sprzedaży na CSFloat i Steam. Z kluczem API można go powtórzyć.
2. **Classified nie jest idealną kontrolą.** Dziesięć takich skinów wymienia się na jeden Covert, więc aktualizacja mogła podnieść ich popyt.
3. **Data zrzutu.** Nadal nieznana, ale ceny Steam w zrzucie są bliskie sprzedaży z 17.11.2026 (Kilowatt 0,11 i 0,11 USD; Riptide 7,89 i 7,88). To wskazuje na listopad lub grudzień 2026. Wniosek pośredni.
4. **Odczyt 4 pozycji z 13.12.2026.** Skoro zrzut jest prawdopodobnie z podobnego okresu, różnica 0,64–0,74 wobec 0,79–0,89 bardziej wygląda na inny sposób pomiaru niż na zmianę rynku. Bez zapisu metody lepiej ten odczyt usunąć.
5. **CSMarketCap.** Drugi tracker pokazuje po 22.10 spadek z 8,63 do 4,81 mld (−44%), a nie −33,9%. Warto podać oba.
6. **Kapitalizacja sprzed V 2025.** Nie znalazłem drugiego źródła dla obecnego szeregu.

## 8. Różnice względem poprzednich raportów

- **Do odwołania:** „noże bez trwałej różnicy” (`raport_v19.md`, sekcja 1 i K3) oraz „wsad drożeje trwale”.
- **Przeoczone wcześniej:** limit SCM w koszyku noży, wyłączenie SCM z T+7, praca NET Institute, złoty zamiast dolara w porównaniu rocznym, skrzynki w grupie kontrolnej, mieszanie BUFF163 z CSFloat.
- **Utrzymane:** minimum klina 11,61%, premia 15,1–16,8% dla całej próby, schematyczny charakter modeli.

## 9. Kolejność poprawek

1. A1, A2 i B1–B3: przebudować slajd 3 na szerokiej próbie cs2.sh, a własny koszyk przenieść do aneksu.
2. A3 i B5: przebudować slajd 2 na podstawie pracy NET Institute i CSMarketCap.
3. B4, B6, B7: poprawić liczby i opisy.
4. Dostosować konkluzje, Tab. 5A i 5B, scenariusz, README i wiki.
5. Drobne poprawki z sekcji 4 i skrypty.

## 10. Źródła

- [cs2.sh: ceny noży po zmianie trade-up](https://cs2.sh/guides/cs2-knife-prices-trade-up-update)
- [NET Institute Working Paper 26-07](https://www.netinst.org/Pethig_26-07.pdf)
- [CSMarketCap: skutki 7-dniowej blokady](https://csmarketcap.com/blog/market-insights/valves-7-day-trade-lock-cut-cs2-trading-by-a-third-in-one-week)
- [Steam Support: Community Market FAQ](https://help.steampowered.com/en/faqs/view/61F0-72B7-9A18-C70B)
- [Forum Steam: nowa cena minimalna](https://steamcommunity.com/groups/community_market/discussions/0/682987562005039832/)
- [Steam Dashboard: kapitalizacja](https://steamdb.com/en/cs2/cs2-skin-market-below-crash-bottom)
- [Rarest Skins: historia załamań rynku](https://rarestskins.com/blog/cs2-skin-market-crash-october-2025/)
- [CGMagazine: rok po aktualizacji](https://www.cgmagonline.com/articles/valves-update-cs2-gloves-and-knives/)
- [Chequeado: luka kursowa](https://chequeado.com/el-explicador/dolar-que-es-la-brecha-cambiaria-y-por-que-aumento-esta-semana/)
- [ESMA: T+1](https://www.esma.europa.eu/esmas-activities/markets-and-infrastructure/shortening-settlement-cycle-t1-eu)
- [Steam Charts](https://steamcharts.com/app/730), NBP API, Crossref, Steam News API
