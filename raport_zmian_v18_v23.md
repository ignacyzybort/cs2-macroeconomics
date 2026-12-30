# Co się zmieniło między v18 a v23

Data: 29.12.2026. Porównane pliki (oba w tym folderze, v18 nietknięta):

- stara: `makroekonomia_wirtualnej_gospodarki_cs2_2020_2026_v18_macro.html`
- nowa: `makroekonomia_wirtualnej_gospodarki_cs2_2020_2026_v23_macro.html`

**Jak porównywać:** otwórz oba pliki obok siebie w przeglądarce i idź slajd po slajdzie, w kolejności z tego raportu. v18 potrzebuje internetu, bo inaczej traci układ. Kolumna „Od” mówi, w której wersji zmiana weszła.

## 1. Najważniejsze

1. **v18 twierdziła, że wszystkie trzy hipotezy są potwierdzone. v23 już tego nie mówi.** H1 i H2 są zgodne z danymi, a H3 jest nierozstrzygnięta.
2. **H1 ma nowe dane i poprawiony rachunek.** Dyskonto salda Steam wynosi ok. 19%, a nie 24%. Premia ponad opłaty na CSFloat to 9,1–11,0%.
3. **H2 opiera się na 3 285 przedmiotach, a nie na 9.** Po miesiącu noże były tańsze o 41%, a nie o 15%. Po 14 miesiącach są o 43% tańsze względem rynku (skinów Classified).
4. **H3 nie opiera się już na cenach ze Steam.** Trade Protection nie obejmuje zakupów na Steam, więc tamten wykres nie badał tej zmiany.
5. **Dołek rynku był głębszy:** 6,66 mld USD (−33,9%), a nie 7,89 mld (−24,2%).

### Wynik hipotez w kolejnych wersjach

| Hipoteza                 | v18          | v19                    | v20                    | v21 i v22                | v23                          |
| ------------------------ | ------------ | ---------------------- | ---------------------- | ------------------------ | ---------------------------- |
| H1: dyskonto salda Steam | potwierdzona | zgodna z danymi        | zgodna z danymi        | zgodna z danymi          | **zgodna z danymi**          |
| H2: trade-up Covert      | potwierdzona | potwierdzona częściowo | zgodna z danymi        | kierunek zgodny z danymi | **kierunek zgodny z danymi** |
| H3: Trade Protection     | potwierdzona | nierozstrzygnięta      | potwierdzona częściowo | potwierdzona częściowo   | **nierozstrzygnięta**        |

### Najważniejsze liczby

| Co                                           | v18                                 | v23                                                                     | Od                        |
| -------------------------------------------- | ----------------------------------- | ----------------------------------------------------------------------- | ------------------------- |
| Kurs BUFF163 / Steam (mediana)               | 75,96%                              | **81,15%**                                                              | v22                       |
| Kurs CSFloat / Steam (mediana)               | 75,73%                              | **81,08%**                                                              | v22                       |
| Kurs Youpin / Steam (mediana)                | 78,84% (tylko aneks)                | **84,60%** (slajd 4)                                                    | v22, na slajdzie od v23   |
| Kurs BUFF163 / Steam, przedmioty $100–$1 000 | 69,02%                              | **75,38%**                                                              | v22                       |
| Kurs CSFloat / Steam na cenach sprzedaży     | brak                                | **80,4%** (212 przedmiotów)                                             | v22                       |
| Premia ponad opłaty, CSFloat                 | 13,7–15,7 p.p.                      | **9,1–11,0%**                                                           | v19 metoda, v22 dane      |
| Premia ponad opłaty, Youpin                  | brak                                | **ok. 3,7%**                                                            | v23                       |
| Noże po trade-upie                           | −45,68% w 72 h, −14,74% po miesiącu | **−62,7%** w dołku, **−41,0%** po miesiącu, **−56,8%** po 14 miesiącach | v20                       |
| Noże względem rynku (skiny Classified)       | brak                                | **−43,3%** (17.12.2026)                                                 | v20, główna liczba od v21 |
| Covert po miesiącu                           | +106,44% (3 skiny)                  | **+26,3%** (467 skinów)                                                 | v20                       |
| Szczyt kapitalizacji                         | 10,40 mld, 17.10.2025               | **10,41 mld, 16.10.2025**                                               | v19                       |
| Dołek po trade-upie                          | 7,89 mld, 31.10 (−24,2%)            | **6,66 mld, 26.10 (−33,9%)**                                            | v19                       |
| Skutek Trade Protection                      | noże −6,86%, odbicie w 13 dni       | **wolumen CSFloat −52,5%** (surowo −36,3%)                              | v20, surowe od v21        |
| Najniższy klin opłat Steam                   | 12,22%                              | **11,61%**                                                              | v19                       |

Dwa spadki kapitalizacji liczono od innych punktów: v18 od szczytu, v23 od dnia trade-upu (10,07 mld, 22.10).

## 2. Zmiany slajd po slajdzie

### Strona tytułowa (v18 linie 204–245, v23 linie 222–267)

| Element       | v18                                | v23                                               | Od      |
| ------------- | ---------------------------------- | ------------------------------------------------- | ------- |
| Układ         | tytuł i hipotezy nad slajdami      | osobna strona tytułowa                            | v19     |
| Tytuł         | „Currency Board”                   | „quasi-izba walutowa”                             | v19     |
| Karty hipotez | same tezy                          | teza i **wynik**                                  | v19     |
| H2            | „trwale obniżając ceny”            | „obniża ich ceny”, bez „trwale”                   | v19–v21 |
| H3            | „−6,86%, rynek absorbuje w 13 dni” | „szok przejściowy, a nie trwały”; liczba usunięta | v19–v20 |
| Autorzy       | brak                               | linia do uzupełnienia (linia 236)                 | v23     |

### Slajd 1: architektura i opłaty (v18 od linii 257, v23 od linii 279)

| Element                | v18                                | v23                                                                 | Dlaczego                                     | Od      |
| ---------------------- | ---------------------------------- | ------------------------------------------------------------------- | -------------------------------------------- | ------- |
| Nazwa ustroju          | Currency Board                     | quasi-izba walutowa, tylko w jedną stronę                           | prawdziwa izba wymienia walutę w obie strony | v19     |
| Najniższy klin         | 12,22% przy 0,90 zł                | **11,61% przy 1,12 zł**                                             | v18 sprawdzała tylko wybrane ceny            | v19     |
| Ryc. 1B                | wybrane progi cen                  | cena co grosz, skala logarytmiczna                                  | jw.                                          | v19     |
| Równanie salda         | Mₜ + ΔFₜ − τ·Tₜ                    | dodane **Gₜ**: gry i klucze                                         | saldo wydaje się też poza rynkiem Steam      | v19     |
| Koszt wyjścia 2,5–4,5% | cały rynek P2P                     | **tylko CSFloat**; Youpin 1%                                        | platformy mają różne opłaty                  | v23     |
| Ryc. 1A                | mediana 75,7–76,0%; klin od 13,04% | mediana ok. 81%; klin od 11,61%; strzałki nie zasłaniają napisu     | nowe dane i poprawka układu                  | v19–v23 |
| Podłoga $0,03          | podana jako fakt                   | dopisane, że Valve nie wydało noty                                  | źródłem są gracze i odpowiedź Steam Support  | v19–v20 |
| Teoria                 | Bułgaria i Zimbabwe skrótowo       | Bułgaria w strefie euro od 2026; Zimbabwe przywróciło walutę w 2019 | poprawka faktów                              | v19     |

### Slajd 2: drenaż salda i Trade Protection (v18 od linii 407, v23 od linii 429)

**To jeden z dwóch najmocniej zmienionych slajdów.**

| Element                  | v18                                      | v23                                                                     | Dlaczego                                    | Od                |
| ------------------------ | ---------------------------------------- | ----------------------------------------------------------------------- | ------------------------------------------- | ----------------- |
| Karta 1                  | ΔFₜ = τ·Tₜ                               | ΔFₜ = τTₜ + Gₜ                                                          | nowe równanie                               | v19               |
| Karta 2                  | dołek noży 93,14 pkt                     | **wolumen CSFloat −52,5%**                                              | koszyk miał za mało transakcji              | v20               |
| Karta 3                  | odbicie noży 105,01 pkt                  | **obrót na Steam +18–24%**                                              | część handlu mogła przejść na Steam         | v20               |
| Karta 4                  | Covert i kontrola 97,53 / 99,37          | **kapitalizacja −13%**, powrót 1.09.2025                                | dane całego rynku                           | v20               |
| Ryc. 2A                  | po 12 okresach 47,6 (ubytek 6% na okres) | **52,6** (ubytek 5,2% na okres)                                         | v18 liczyła niezgodnie z własnym założeniem | v19               |
| Ryc. 2B                  | ceny 3 koszyków ze Steam, dziennie       | **liczba transakcji: Steam, Skinport, MarketCSGO, CSFloat, tygodniowo** | zakupów na Steam zmiana nie obejmuje        | v20, Steam od v21 |
| Co zmieniła aktualizacja | „7-dniowa blokada”                       | **odwracalność wymian**; blokada działała już od 2.10.2024              | błąd rzeczowy                               | v21               |
| Wniosek H3               | „szok czysto frykcyjny”                  | **nierozstrzygnięta**: potwierdzony tylko spadek wolumenu               | nie zmierzono cen ani spreadu               | v23               |

Na Ryc. 2B nadal nie ma BUFF163 i Youpin. v23 mówi to wprost.

### Slajd 3: cykl i trade-up Covert (v18 od linii 533, v23 od linii 556)

**Drugi najmocniej zmieniony slajd.**

| Element                  | v18                                    | v23                                                   | Dlaczego                                             | Od      |
| ------------------------ | -------------------------------------- | ----------------------------------------------------- | ---------------------------------------------------- | ------- |
| Próba                    | 9 przedmiotów ze Steam                 | **3 285 przedmiotów** (cs2.sh, ceny Youpin i BUFF163) | limit ok. 1 800 USD zniekształcał ceny noży na Steam | v20     |
| Karta 1                  | noże 54,32 pkt                         | noże względem Classified **−43,3%**                   | oddziela trade-up od spadku całego rynku             | v21     |
| Karta 2                  | Covert 250,50 pkt                      | rękawice względem Classified **−56,0%**               | rękawice pokazane osobno                             | v21     |
| Karta 3                  | grupa kontrolna 74,50 pkt              | Covert po miesiącu **+26,3%**, dziś −10,0%            | szeroka próba                                        | v20     |
| Karta 4                  | „2,42x / −24,2%”                       | kapitalizacja **−33,9%**                              | zły dołek; mnożnik zależał od 6 przedmiotów          | v19     |
| Grupa porównawcza        | 2 skrzynki i przypinka                 | **789 skinów Classified**                             | wartość skrzynek zależy od noży w środku             | v20     |
| Ryc. 3A                  | 22 punkty, dołek 7,89                  | 34 punkty, dołek 6,66, więcej danych z 2026           | dokładniejszy szereg                                 | v19     |
| Ryc. 3B, lewa część      | model AD–AS                            | zwykły **popyt i podaż** (S₀ → S₁)                    | AD–AS opisuje całą gospodarkę, a tu jest jeden rynek | v21     |
| Ryc. 3B, prawa część     | 3 koszyki ze Steam                     | noże, rękawice, Covert, Classified                    | jw.                                                  | v20–v21 |
| Który Covert jest wsadem | każdy                                  | **ok. ¼ się nie nadaje**                              | Wasza uwaga                                          | v21     |
| Dead Hand                | brak                                   | 22 nowe rękawice od 11.03.2026                        | Wasza uwaga                                          | v21     |
| Utrata zaufania          | brak                                   | możliwa przyczyna, ale niezmierzona                   | Wasza uwaga                                          | v21     |
| Armory                   | „gracz wykupi dokładnie ten przedmiot” | wybiera rodzaj nagrody, skin zwykle losuje            | błąd rzeczowy                                        | v19     |
| Data szczytu             | jedna                                  | zależy od źródła: X 2025 albo III 2026                | trackery się różnią                                  | v23     |

### Slajd 4: dyskonto salda Steam (v18 od linii 667, v23 od linii 691)

| Element                               | v18                               | v23                                       | Dlaczego                                       | Od                      |
| ------------------------------------- | --------------------------------- | ----------------------------------------- | ---------------------------------------------- | ----------------------- |
| Dane                                  | zrzut bez daty, N = 13 663        | **29.12.2026, 16:25 UTC, N = 13 495**     | wiadomo, kiedy je pobrano                      | v22                     |
| Karta „98,7% ucieczka powyżej limitu” | jest                              | **usunięta**, w jej miejscu Youpin 84,60% | to skutek limitu ceny, a nie ucieczka kapitału | v19 opis, v23 usunięcie |
| Rachunek premii                       | odejmowanie punktów procentowych  | porównanie kwoty „na rękę” w obu kanałach | poprzedni sposób był błędny                    | v19                     |
| Nazwa premii                          | „czysta premia płynności”         | **premia rezydualna**                     | mieści też ryzyko i blokady                    | v19                     |
| Ceny sprzedaży                        | brak                              | 80,4%, czyli prawie tyle co oferty        | v18 używała samych ofert                       | v22                     |
| Zimowa wyprzedaż Steam                | brak                              | 80% przed nią, 82% w trakcie              | dane pobrano w jej trakcie                     | v23                     |
| Pozycje bez premii                    | brak                              | 28,3% na CSFloat, 42,2% na Youpin         | mediana nie opisuje wszystkich                 | v22–v23                 |
| Ryc. 4A, część II                     | liczby na osiach, „75,7% → 65,0%” | **schemat bez liczb**                     | liczb nie dało się uzasadnić                   | v19                     |
| Krzywa LM                             | przesuwa się                      | **stoi w miejscu**, przesuwa się tylko BP | Trade Protection nie zmienia sald              | v21                     |
| Prawo Greshama                        | wyjaśnienie wyniku                | tylko analogia                            | wymaga sztywnego kursu, a ten jest płynny      | v19                     |

**Tab. 4A: ta sama metoda, nowe dane (od v22)**

| Cena na BUFF163 | Liczba v18 → v23 | Obecność na Steam v18 → v23 | Kurs v18 → v23  |
| --------------- | ---------------- | --------------------------- | --------------- |
| poniżej $10     | 18 072 → 18 322  | 100,0% → 100,0%             | 74,45% → 79,82% |
| $10–$100        | 4 530 → 4 614    | 99,8% → 99,7%               | 78,36% → 83,21% |
| $100–$1 000     | 2 249 → 2 215    | 95,5% → 96,7%               | 69,02% → 75,38% |
| $1 000–$1 800   | 103 → 120        | 27,2% → 44,2%               | 70,67% → 77,57% |
| powyżej $1 800  | 78 → 90          | 1,3% → 1,1%                 | brak → brak     |

**Skąd spadek premii?** Są dwie przyczyny. Poprawny rachunek na starych danych daje 15,1–16,8%, a dopiero nowe dane dają 9,1–11,0%. Ceny na CSFloat się nie zmieniły, a oferty na Steam spadły o 5,5%. Przyczyny nie znamy.

### Slajd 5: synteza (v18 od linii 839, v23 od linii 865)

| Element            | v18                                           | v23                                                         | Od      |
| ------------------ | --------------------------------------------- | ----------------------------------------------------------- | ------- |
| Tab. 5A            | stare liczby H1–H3                            | nowe liczby, słabsze sformułowania                          | v19–v23 |
| Tab. 5B            | bez wyników                                   | nowa kolumna **„Wynik w tej pracy”**                        | v19     |
| Co obaliłoby H1    | kurs ok. 1,00                                 | kurs **0,89 lub wyższy**                                    | v21     |
| Wniosek końcowy    | „nieuchronnie prowadzą do rynku równoległego” | dane są zgodne z tezą, ale jeden przypadek tego nie dowodzi | v19     |
| Ryzyko regulacyjne | „generują premię”                             | „według teorii mogą”; niezmierzone                          | v23     |
| Kapitalizacja      | −46,8% od szczytu                             | −46,9%; dopisane 6,18 mld z 27.12.2026                      | v19     |

Próg obalenia H1 zmienił się w v21, czyli **po** obejrzeniu pierwszych danych (kurs 0,76), ale przed pobraniem nowych (0,81). Nowy próg jest ostrzejszy: hipotezę łatwiej obalić. Jeśli ktoś porówna wersje, warto powiedzieć to samemu.

### Aneks (v18 od linii 1023, v23 od linii 1053)

| Element                      | v18                             | v23                                                                                 | Od      |
| ---------------------------- | ------------------------------- | ----------------------------------------------------------------------------------- | ------- |
| A1, próba                    | krótki opis                     | data danych, ceny sprzedaży, wyprzedaż, jakość danych, porównanie ze starym zrzutem | v19–v23 |
| Odczyt 4 pozycji (0,79–0,89) | „zgodny z przekrojem”           | już nie jako potwierdzenie; metody nie zapisano, więc różnicy nie wyjaśniamy        | v19     |
| Tab. A2.1, okno T+7          | podpis „±30 dni”, dane z 21 dni | prawdziwe ±30 dni: noże 87,47–106,56                                                | v19     |
| Koszyki ze Steam             | główny dowód                    | materiał pomocniczy z ostrzeżeniem                                                  | v20     |
| Tab. A2.3                    | kalendarium                     | **szeroka próba** 3 285 przedmiotów                                                 | v20     |
| Ryc. 3C                      | brak                            | ceny czterech grup do 17.12.2026                                                    | v21     |
| Tab. A2.4                    | brak                            | test placebo na własnych koszykach                                                  | v19     |
| Tab. A2.5                    | kalendarium jako Tab. A2.3      | dodane: 2.10.2024, pozew Nowego Jorku, Dead Hand                                    | v20–v21 |
| Tab. A3.1                    | kurs 3,6313, minimum 12,22%     | kurs 4,1325, dodany wiersz 11,61%                                                   | v19–v21 |
| A4, literatura               | bez źródeł nowych danych        | dodane: badanie NET Institute, cs2.sh, Steam Dashboard, Skin.Club, CSMarketCap      | v19–v21 |

## 3. Wygląd i działanie

| Co                           | v18                            | v23                                                         | Od      |
| ---------------------------- | ------------------------------ | ----------------------------------------------------------- | ------- |
| Internet                     | potrzebny do stylów i czcionek | **niepotrzebny**                                            | v19     |
| Tryb slajdów                 | slajdy wyższe niż ekran        | 11 stron, które mieszczą się na ekranie; aneks się przewija | v19–v20 |
| Panele teorii                | zawsze widoczne                | przycisk „Teoria”, domyślnie wyłączony                      | v19     |
| Styl wykresów                | oryginalny                     | ten sam styl; w v21 przywrócony na Waszą prośbę             | v21     |
| Wydruk (ustawienia domyślne) | 26 stron                       | 20 stron                                                    | v19     |

## 4. Co zostało bez zmian

- Pięć slajdów, ich kolejność i trzy hipotezy.
- Opłaty Steam: 15%, granica 13,04%, maksimum 66,67%, najniższa cena 0,12 zł.
- Ryc. A1 (zamknięty model IS-LM) i większość literatury.
- Własne koszyki dla trade-upu: 54,32 / 250,50 / 85,26 / 206,44 są policzone poprawnie. Zmieniło się to, czego dowodzą.

## 5. Słabe miejsca, które zostały w v23

1. **H2 nie ma formalnego testu istotności.** W teście placebo na koszykach ze Steam po miesiącu nie widać spadku noży względem kontroli (+2,1 pkt log.). Ten koszyk zniekształca limit ceny Steam.
2. **H3 jest nierozstrzygnięta.** Brakuje cen, spreadu spot vs T+7 oraz wolumenu BUFF163 i Youpin z 2025 r.
3. **Margines H1 na Youpin jest mały:** kurs 0,85 przy progu 0,88.
4. **Opłata BUFF163 jest niepewna.** Większość źródeł podaje 2,5%, ale są też 1,5% i 3%.
5. **Dołek 6,66 mld USD** ma jedno źródło.
6. **Strona tytułowa** czeka na współautorów, uczelnię, przedmiot i datę (linia 236).

## 6. Gdzie szukać szczegółów

| Plik                                   | Co opisuje                  |
| -------------------------------------- | --------------------------- |
| `raport.md`                            | błędy znalezione w v18      |
| `raport_v19.md`                        | v18 → v19                   |
| `raport_v19_audyt.md`, `raport_v20.md` | v19 → v20                   |
| `raport_finalny_v2.md`                 | v20 → v21                   |
| `VERIFICATION.md`                      | źródła poszczególnych liczb |

Dla v22 i v23 nie było osobnych raportów; ich zmiany są tylko tutaj i w `README.md`.

**Jak powstał ten raport:** porównałem pełny tekst i kod wykresów obu plików, a kolumnę „Od” ustaliłem, sprawdzając wybrane liczby i sformułowania w plikach v18–v23 oraz raporty z poprawek. Zakres, np. „v19–v21”, oznacza zmianę robioną etapami.
