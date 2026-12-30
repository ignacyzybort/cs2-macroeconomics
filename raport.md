# Raport z audytu: makroekonomia_wirtualnej_gospodarki_cs2_2020_2026_v18_macro.html

Data audytu: 27.12.2026. Numery linii odnoszą się do pliku HTML. Prezentacji, skryptów i danych nie zmieniano.

## 1. Podsumowanie

**Przepisanie danych jest poprawne, ale część wniosków z nich nie wynika.** Mediany, liczebności i indeksy zgadzają się z CSV, a wykresy event study z tabelami. Problemem są interpretacja, dobór okien i jakość danych o nożach.

| Hipoteza                 | Ocena                                                    | Dlaczego                                                                                                                           |
| ------------------------ | -------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| H1 – segregacja walutowa | **Dyskonto potwierdzone, dekompozycja do poprawy**       | Mediany są poprawne. Premia za wymienialność jest źle policzona, a prawo Greshama źle użyte.                                       |
| H2 – szok podażowy       | **Potwierdzona dla Covert, dla noży nie na tych danych** | Wzrost Covert jest wyraźny. W t+30 noże (85,26) stoją wyżej niż grupa kontrolna (82,56).                                           |
| H3 – tarcie T+7          | **Nieudowodniona na tych danych**                        | Wynik opiera się na pojedynczych transakcjach, okno urywa się dzień przed głębszym spadkiem, a −6,86% mieści się w zwykłym szumie. |

**Do poprawy przed wystąpieniem, w tej kolejności:** K1, K2, K3, K4, K5, K6, K7.

## 2. Błędy krytyczne

### K1. Okno T+7 kończy się dzień przed głębszym dołkiem
- **Miejsce:** linie 245, 431–443, 464, 521, 881, 1099–1128, 5981; Ryc. 2B; Tab. A2.1.
- **Jest:** dołek 93,14 (25.07), „pełne odbicie” 105,01 (29.07), „rynek absorbuje w 13 dni”. Kolumny Tab. A2.1 mają nagłówek „okno ±30 dni”.
- **Wychodzi:** 31.07 (t+15) koszyk noży ma **87,47 pkt (−12,53%)**, a 12–15.08 znowu 92–95 pkt. Dla T+7 tabela podaje okno 10–30.07, a nie ±30 dni.

| Koszyk, pełne okno 16.06–15.08.2025 | Min           | Max            | Koniec |
| ----------------------------------- | ------------- | -------------- | ------ |
| Noże i rękawice                     | 87,47 (31.07) | 106,56 (29.06) | 95,27  |
| Covert                              | 94,54 (22.07) | 101,47 (09.08) | 99,28  |
| Kontrola                            | 88,81 (19.06) | 103,45 (28.07) | 96,01  |

- **Sprzeczność na tym samym slajdzie:** linia 512 podaje, że kapitalizacja wróciła do poziomu sprzed zmiany dopiero 1.09.2025, czyli po ok. 6,5 tygodnia, a nie po 13 dniach.
- **Uwaga:** 87,47 to skutek jednej sprzedaży Karambita za 3303 zł. Nie dowodzi drugiego krachu, tylko tego, że indeks jest zbyt zaszumiony (K2).
- **Poprawka:** pokazać pełne ±30 dni, usunąć „absorbuje w 13 dni” i „pełne odbicie”. Propozycja: „Koszyk noży wahał się w przedziale 87–105 pkt; dane nie pozwalają wskazać momentu absorpcji. Szerszy rynek odrobił straty do 1.09.2025 (CSMarketCap)”.

### K2. Indeks noży wokół T+7 opiera się na kilku transakcjach
- **Miejsce:** linie 431–437, 464, 881; opis koszyków w A2 („aktywa o wysokiej płynności”).
- **Wychodzi:** w 21-dniowym oknie 10–30.07:

| Aktywo                | Dni z transakcją | Sprzedane sztuki |
| --------------------- | ---------------- | ---------------- |
| Karambit Doppler FN   | 3 z 21           | 3                |
| M9 Bayonet Doppler FN | 2 z 21           | 2                |
| Sport Gloves Nocts FT | 17 z 21          | 33               |

- Pozostałe dni `steamapi.py` wypełnia ostatnią ceną (ffill), czego prezentacja nie ujawnia.
- „Baza 15.07” to dla Karambita cena z **22.06**, a dla M9 z **8.07**.
- Odbicie do 105,01 (29.07) wynika tego dnia z 2 sprzedanych par rękawic; ceny obu noży są przepisane.
- **Test placebo:** w 488 dniach startowych od III 2024 do 1.07.2025 koszyk spadał o co najmniej 6,86% w ciągu 10 dni w **25%** przypadków. To nie jest wyjątkowe zdarzenie.
- Dopplery mają różne fazy o różnych cenach, więc mediana dnia zależy też od tego, która faza się sprzedała.
- **Poprawka:** koszyk 20–50 noży i rękawic z codziennym obrotem, ceny ważone wolumenem w ujęciu tygodniowym, jawna informacja o ffill. Do tego czasu pisać: „dane są zgodne z przejściowym szokiem, ale go nie dowodzą”.

### K3. Spadek noży po trade-upach nie odróżnia się od grupy kontrolnej w t+30
- **Miejsce:** linie 231 i dalej (H2), 550–594, 655, 887, 926, 1011.
- **Jest:** „−14,74% trwałej erozji premii rzadkości”, H2 potwierdzona.
- **Wychodzi:** w t+30 noże 85,26, kontrola **82,56**. Kontrola spadła mocniej. W listopadzie 2026 (17.11) noże 65,8, a kontrola 42,2.
- Według własnego kryterium z linii 926 (brak rozbieżności z kontrolą) część H2 o nożach nie przechodzi testu. Zmiana noży względem kontroli po 30 dniach: +2,1 pkt log., p placebo ≈ 0,89.
- Skład koszyka jest niejednorodny. Karambit w t+30 ma **110,8** (wzrost), M9 73,7, rękawice 71,3.
- **Co się broni:** nagły spadek do 54,32 wobec 74,50 w kontroli (24.10) oraz wzrost Covert. Covert względem kontroli: +80,5 pkt log. przy zakresie placebo od −20,8 do +31,3.
- Kontrola może być skażona tym samym szokiem, więc brak różnicy nie obala H2. Zewnętrzne źródło (gamertweak, X 2026) podaje zwykłe noże 40–55% poniżej poziomu z X 2025.
- **Poprawka:** „Covert: silny, trwały efekt. Noże: gwałtowny spadek w pierwszych dniach; trwałego efektu względem kontroli ta próba nie wykazuje”. Zalecany większy koszyk i formalny DiD.

### K4. Minimum klina podatkowego jest podane błędnie
- **Miejsce:** linie 317, 5274, 5325, 5653; Ryc. 1B; Tab. A3.1.
- **Jest:** minimum lokalne 12,22% przy cenie 0,90 zł (0,79 zł netto).
- **Wychodzi:** przy tej samej regule (floor, min. 0,04 zł na składową) minimum to **11,61% przy 1,12 zł brutto** (0,99 netto + 0,04 + 0,09). Niższe od 12,22% są też m.in. 1,01 zł (11,88%) i 1,35 zł (11,85%), łącznie 20 poziomów ceny.
- Krzywa jest piłokształtna. Wykres ma 12 wybranych punktów i pokazuje gładkie dojście do 13,04%, którego nie ma.
- **Poprawka:** „minimum 11,61% przy 1,12 zł”; w tabeli dodać wiersz 0,99 zł: opłata 0,13, brutto 1,12, floor 11,61%, round 13,16% (0,15 / 1,14). Ryc. 1B narysować dla każdego grosza.

### K5. Liczby z modelu IS-LM-BP są założone, a nie zmierzone
- **Miejsce:** linie 725, 827, 6386; Ryc. 4A cz. II; scenariusz, linia 37.
- **Jest:** T+7 „podnosi wymaganą premię płynności z 5,85% do 6,57%”; „kompresja e∥: 75,7% → 65,0%”.
- **Wychodzi:** przecięcia policzono poprawnie, ale współczynniki krzywych są dowolne, więc wynik też. Dla **65,0% nie ma źródła** w danych. 75,7% to przekrój z końca okresu, a nie stan sprzed T+7.
- W `eco-fin-arch.py` cały szereg kursu 2020–2026 (w tym 65,5 i 63,0 w 2025 r.) jest wpisany ręcznie, bez podanego źródła.
- **Błąd konstrukcji:** obrót BP wokół Y ≈ 3,54 oznacza, że dla Y < 3,54 blokada *obniża* wymaganą premię (wyraz wolny spada z 3,77 do 1,29). Tarcie powinno przesuwać BP w górę także tam.
- **Poprawka:** usunąć procenty z osi i narracji, usunąć „75,7% → 65,0%”, dopisać „schemat jakościowy, wartości umowne”, a BP₁ poprowadzić nad BP₀ w całym zakresie.

### K6. Zła dekompozycja dyskonta 24,27%
- **Miejsce:** linie 786–799, 827, 949–950; scenariusz, linia 35.
- **Jest:** opłaty tłumaczą 8,5–10,5 p.p., czysta premia to 13,7–15,7 p.p.
- **Wychodzi:** odejmowanie jest arytmetycznie poprawne, ale opłaty działają mnożnikowo i od różnych cen. Porównując to, co sprzedawca dostaje na rękę:
  - premia = 1 − e∥ · (1 − f_P2P) / (1 − τ)
  - dla e∥ = 0,7573 i f = 2,5–4,5%: **15,1–16,8%**, a na opłaty przypada ok. 7,5–9,2 p.p.
  - dla segmentu $100–$1 000 (e∥ = 0,6902): **22,6–24,2%**.
- **Sprzeczność:** linia 321 mówi, że koszt P2P 2,5–4,5% to „górna granica premii”, a prezentacja szacuje premię na 13,7–15,7 p.p.
- „Czysta” premia obejmuje też ryzyko kontrahenta, blokady czasowe i różnicę ofert, więc jest to reszta, a nie czysty pomiar.
- **Poprawka:** podać wzór i nowe wartości, usunąć zdanie o górnej granicy, zmienić „czysta premia” na „premia rezydualna”.

### K7. Spot-check nie potwierdza przekroju, tylko mu przeczy
- **Miejsce:** linie 978, 1055.
- **Jest:** 4 pozycje dają 0,79–0,89, „zgodne z przekrojem”.
- **Wychodzi:** te same 4 pozycje w CSV mają CSFloat/SCM: Kilowatt Case 0,727, AK-47 Asiimov 0,744, USP-S Printstream 0,731, Karambit 0,637. Zakres **0,64–0,74 w ogóle nie nakłada się** na 0,79–0,89.
- Oznacza to zmianę kursu, inny sposób pomiaru albo błąd w jednym z odczytów.
- **Poprawka:** podać datę zrzutu CSV (dziś jej brak), powtórzyć odczyt na min. 50 pozycjach i usunąć słowo „zgodne”.

## 3. Błędy istotne

### I1. Spadek −24,2% liczony od szczytu sprzed szoku
- **Miejsce:** 569–580, 887, 1190, 6109, 6170.
- Szczyt 10,40 przypada na 17.10, a w dniu zmiany W = 10,10 (linia 5247). Od dnia szoku spadek wynosi **−21,9%**. Różnicy nie można przypisać trade-upom.
- **Poprawka:** „−21,9% od 22.10 (−24,2% od szczytu 17.10)”.

### I2. „P₀→P₁ (−24,2% W)” na wykresie AD-AS
- **Miejsce:** 6170. W to kapitalizacja (cena × ilość całego rynku), a oś P to cena noży. To różne wielkości.
- **Poprawka:** usunąć liczbę albo podać zmianę ceny noży z zastrzeżeniem z K3.

### I3. Skala krachu zależy od przeliczonego szeregu Pricempire
- **Miejsce:** 580, 1150 i Ryc. 3A.
- Źródła z X 2025 r. mówią o ok. 6 mld USD i dołku 3,5 mld (26.10), czyli **ok. −41%**. Prezentacja pokazuje 10,40 → 7,89 mld i dołek 31.10. Przeliczenie zmienia więc poziom, datę i głębokość dołka.
- Ostrzeżenie jest tylko w aneksie. **Poprawka:** przenieść je na slajd 3 i podać obie wersje.

### I4. Koszyk Covert zdominowany przez jedno aktywo
- **Miejsce:** 556–590, 887.
- W szczycie (06.11) M4A4 Temukau ma 445 pkt, AK-47 Asiimov 158, USP-S Printstream 148. Bez Temukau szczyt to **ok. 153**, a t+30 **ok. 131** zamiast 206. Relacja 2,42× spada do **ok. 1,54×**.
- **Poprawka:** pokazać aktywa osobno albo medianę i dopisać zastrzeżenie.

### I5. Symulacja „studni” nie zgadza się z własnym założeniem
- **Miejsce:** 5857–5862, 521; Ryc. 2A.
- Założenia z komentarza (ΔF = 50% τT, T = 0,8M, τ = 13,04%) dają ubytek **5,2%**, a nie 6% na okres. Po 12 okresach M = **52,6 (−47,4%)**, a nie 47,6 (−52,4%).
- Założeń nie widać na slajdzie. Tooltip nazywa ubytek netto „skumulowanym drenażem podatkowym”, choć sam podatek jest dwa razy większy.
- Równanie pomija wydatki salda na gry i klucze do skrzynek, które także zmniejszają M.
- **Poprawka:** mnożnik 0,9478, założenia pod wykresem, w równaniu człon −Gₜ (zakupy poza SCM).

### I6. „Ucieczka” 98,7% to głównie skutek limitu, a nie decyzji
- **Miejsce:** 700–704, 894; scenariusz, linia 36.
- Przedmiot wart ponad 1 800 USD na BUFF kosztowałby na SCM ok. 2 500 USD, więc nie może być tam wystawiony. To mechaniczne odcięcie, a nie „empiryczny dowód H1”.
- CSV pokazuje obecność *oferty*, a nie to, gdzie aktywa się handluje. Jedyna obecna pozycja to Souvenir AWP Queen's Gambit: 169 USD na SCM wobec 2 827 USD na BUFF, najpewniej błędne dane.
- **Poprawka:** „77 z 78 aktywów nie ma oferty na SCM, bo przekracza limit”.

### I7. Limit 1 800 USD prawdopodobnie dotyczy kwoty netto
- W CSV jest 10 ofert SCM powyżej 1 800 USD (maks. 2 018), a ceny noży sięgają ok. 8 280 zł. Pasuje to do limitu 1 800 USD dla sprzedawcy, czyli ok. **2 070 USD brutto**. To mój wniosek z danych, bez potwierdzenia w dokumencie Valve.
- Ceny noży są blisko tego sufitu (M9 na bazie 21.10: 8 106 zł), więc wzrosty mogą być ucięte, a indeks zniekształcony.
- **Poprawka:** sprawdzić w Steam Support i dopisać „netto” lub „brutto”.

### I8. Prawo Greshama użyte wbrew własnej definicji
- **Miejsce:** 807 kontra 827, 894, 950.
- Linia 807 słusznie mówi, że prawo wymaga sztywnego kursu. Tu kurs równoległy jest płynny (≈ 0,76), więc gorszy pieniądz nie wypiera lepszego, tylko jest wyceniany z dyskontem.
- **Poprawka:** mówić o segmentacji rynku i premii za wymienialność, a Greshama podać jako luźną analogię.

### I9. „Currency Board” to zbyt mocne określenie
- **Miejsce:** tytuł, 313, 5811.
- Istotą izby walutowej jest wymienialność w *obie* strony i pokrycie rezerwami. Portfel Steam nie ma wymiany zwrotnej. Bliżej mu do przedpłaconego bonu lub waluty niewymienialnej.
- **Poprawka:** „jednostronna quasi-izba walutowa (analogia)” już w tytule lub na slajdzie 1.

### I10. Za mocne wnioski
- **Miejsce:** 827 („jednoznacznie potwierdzają”), 1011 („wszystkie trzy hipotezy znalazły spójne potwierdzenie”).
- W prezentacji nie ma żadnego testu istotności, mimo że linia 926 go wymaga. Kryterium H3 „zmiana spreadu spot vs T+7” (931) nigdy nie zostało sprawdzone.
- H1: dyskonto jest zgodne z brakiem cash-outu, ale przekrój z jednego dnia nie wykazuje przyczyny.
- **Poprawka:** „H1 zgodna z danymi, H2 potwierdzona częściowo, H3 nierozstrzygnięta”.

### I11. Błędny opis Armory
- **Miejsce:** 624–627.
- Armory to nie tylko „wybrane skrzynki”. Oferuje też losowe skiny z kolekcji, naklejki, breloki i przedmioty limitowane. Gracz zwykle **nie** wybiera konkretnego skina, bo kolekcje są losowe.
- **Poprawka:** „gracz wybiera kategorię nagrody (skrzynka, kolekcja, naklejka, brelok); konkretny skin jest zwykle losowany”.

### I12. „Valve nigdy nie publikuje drop rate”
- **Miejsce:** 628. W 2017 r. operator CS:GO w Chinach, Perfect World, ujawnił szanse dla skrzynek (ok. 79,92 / 15,98 / 3,2 / 0,64 / 0,26%).
- **Poprawka:** „Valve nie publikuje szans cotygodniowych dropów; szanse w skrzynkach ujawniono w Chinach w 2017 r.”.

## 4. Błędy drobne

- **D1. Luka w danych 2020 (607, 1168, 6019+):** podpis mówi V–VIII, tabela III–VI, a wykres przerywa linię między II a IX. Ujednolicić.
- **D2. Ryc. 3A (607):** podpis obiecuje „wszystkie szoki regulacyjne”, a oznaczono CS2, szczyt, Covert i V 2026. Brakuje T+7, dolaryzacji i zmian z 2026 r. Szereg kończy się na XI 2026 (5,58), a nie na odczycie 12.12 (5,53).
- **D3. Maj 2026:** 7,81 (18.05) i 7,39 (22.05) to −5,4% w 4 dni. Jest to możliwe, ale etykieta „V 2026: 7,81” myli. Dodać dzień.
- **D4. „72 h” (550, 590, 887):** Valve opublikowało zmianę 22.10 ok. 23:00 UTC, więc 24.10 to drugi dzień po zmianie. 72 h liczy się od bazy 21.10. Dopisać „od bazy”.
- **D5. Gracze (629 i 973):** „utrzymująca się baza graczy” kłóci się ze średnią −23% r/r. Obie liczby są poprawne, zmienić sformułowanie.
- **D6. Segment $100–$1 000 (827):** 69,02% pochodzi z próby N = 25 032, a zdanie sugeruje N = 13 663. W próbie płynnej wychodzi 69,26% (n = 1 227).
- **D7. Bułgaria (385):** podano początek izby, ale nie koniec. Bułgaria przyjęła euro 1.01.2026.
- **D8. Argentyna (815):** „cepo od 2019” bez informacji, że 14.04.2025 zniesiono większość ograniczeń dla osób fizycznych (część przywrócono we IX 2025).
- **D9. Zimbabwe (386):** rezygnacja z własnej waluty nie była trwała; kraj wrócił do waluty krajowej w 2019 r. (z wiedzy ogólnej, nie sprawdzałem w sieci).
- **D10. Podatek Tobina (376):** Tobin proponował podatek od transakcji walutowych. Opłata SCM to raczej podatek obrotowy; zostawić jako analogię.
- **D11. Tytuł aneksu:** zapowiada „Python (A3)”, ale w tym wydaniu kodu nie ma.

### Wygląd i technika
- **W1. Internet:** style ładują się z cdn.tailwindcss.com. Bez sieci strona traci cały układ, choć README nazywa plik samodzielnym. **Ważne przed wystąpieniem:** osadzić CSS w pliku lub mieć PDF.
- **W2. Slajdy nie mieszczą się na ekranie:** przy 1440×900 mają 2 356–4 638 px wysokości. Blok tytułowy z hipotezami powtarza się na każdym slajdzie.
- **W3. Nakładające się napisy:** Ryc. 3A („Covert: 7,89…” i „V 2026: 7,81”), Ryc. 1B („13,04%” na „Asymptota…”, sklejone 11,50 i 115,00 zł, etykieta ucięta), Ryc. 2A (wynik przecięty linią), Ryc. 4A cz. II (E₀ i E₁ na liniach).
- **W4. Osie:** Ryc. 1B ma równe odstępy między nierównymi cenami; Ryc. 2B zaczyna się od 90, co powiększa wahania. Zaznaczyć w podpisie.
- **W5. Druk:** PDF ma ok. 25 stron, część prawie pustych.
- **W6. Stopka:** „wszystkie wykresy z interaktywnym podglądem” jest nieprawdą dla Ryc. 1A, 4A cz. II, A1 i A2.

### Skrypty i pliki towarzyszące
- **S1.** `mcap_vs_pcount.py` wymaga `v18_mixed.html`, którego nie ma, więc się nie uruchomi. README też go wymienia.
- **S2.** `islm.py:54` ma w tytule wykresu starą podłogę 0,14 zł zamiast 0,12 zł.
- **S3.** `caseindex.py` rysuje indeks z wpisanych ręcznie wartości; funkcja licząca go z danych nie jest wywoływana. Tego wykresu nie ma w audytowanym HTML.
- **S4.** Scenariusz wystąpienia powtarza K1, K5, K6 i I6 oraz „trwałą rewaluację” (linie 21, 28, 35–37). Poprawić razem z prezentacją.

## 5. Wątpliwości i prawdopodobne pytania recenzenta

1. **Dlaczego tylko 3 aktywa w koszyku i dlaczego te?** Nie podano reguły wyboru, więc grozi zarzut selekcji.
2. **Czy skrzynki i Howl Pin to dobra kontrola?** Kilowatt Case stracił do XI 2026 ok. 80% z własnych powodów podażowych.
3. **Oferty zamiast transakcji:** H1 porównuje najniższe oferty. Prezentacja to przyznaje (922), ale wnioski tego nie uwzględniają.
4. **Data zrzutu cs2.sh** nie jest nigdzie podana, a przekrój z jednego dnia nie opisuje lat 2020–2026.
5. **Skład próby:** 7,9% płynnych aktywów ma BUFF/SCM powyżej 100%. Warto wyjaśnić, czy to błędy danych.
6. **Kapitalizacja 23.06.2026 = 7,89 mld** jest identyczna z dołkiem z 31.10.2025 i wyższa niż 22.05 (7,39). Sprawdzić, czy to nie pomyłka przy przepisywaniu.

## 6. Czego nie udało się zweryfikować

- **Wartości Pricempire:** strona blokuje automatyczny dostęp. Poziomów W nie potwierdzono.
- **Zrzut cs2.sh:** bez klucza API sprawdzono obliczenia na CSV, a nie samo pobranie.
- **Limity 1 800 i 2 000 USD:** potwierdzają je wyniki wyszukiwania (FAQ, wpisy na forum), ale bieżącej strony Steam Support nie udało się odczytać.
- **Podłoga $0,03 (05.12.2025):** potwierdzają ją doniesienia prasowe, bez noty Valve. Reguły minimum 0,04 zł na każdą składową nie potwierdzono u źródła; K4 zakłada ją za prezentacją.
- **Trade lock 168 h:** źródła mówią o dniach przed 24.06.2026; dokładnej daty 23.06 i noty Valve brak.
- **Rare Drop 17.12.2025, daty złożenia wniosku Valve (18.05.2026) i numerów paragrafów skargi** nie potwierdzono.
- **Opłata za wypłatę z BUFF163:** źródła podają 0–1%, prowizja 2,5% (jedno źródło 3%).
- **Pozostałe analogie historyczne** (Hongkong, Estonia, dolaryzacje, Herstatt/CLS, T+1, ropa, SAFE, Kuba, Wenezuela, Nigeria, luka kursowa 2023–24): nie widzę w nich błędów, ale nie sprawdzałem każdej u źródła, choć przewidywał to plan.
- **Książki oraz Tobin 1978:** nie sprawdzono w bazach bibliograficznych.

## 7. Metoda i źródła

- Przeliczono oba CSV od zera i porównano z tablicami JS (różnice do 0,012 pkt, czyli zaokrąglenia). Stronę wyrenderowano w Chromium: dokument, slajdy, druk i tryb offline. Tooltipów nie testowano ręcznie.
- Potwierdzone u źródła: noty Valve z 16.07.2025, 22.10.2025, 22.04.2026 i 22.05.2026 (Steam News API), kursy NBP 3,6313 i 4,1325, liczby graczy (Steam Charts), data pozwu 25.02.2026 (ag.ny.gov), wszystkie artykuły naukowe poza Tobinem 1978 (Crossref), dane CSMarketCap −36%, −32%, −13% i 1.09.2025.

Źródła:
- [CSMarketCap: wpływ Trade Protection](https://csmarketcap.com/blog/market-insights/valves-7-day-trade-lock-cut-cs2-trading-by-a-third-in-one-week)
- [Gamertweak: rok po trade-upach](https://gamertweak.com/one-year-after-valves-trade-up-update-where-the-cs2-skin-market-stands-now/)
- [Esports.net: krach X 2025](https://www.esports.net/wiki/guides/cs2-knives-skin-market-crash/)
- [Steam Charts](https://steamcharts.com/app/730)
- [Prokurator Generalny NY: pozew](https://ag.ny.gov/press-release/2026/attorney-general-james-sues-game-developer-promoting-illegal-gambling-through)
- [Respawn: podłoga cenowa SCM](https://respawn.media/gaming/8qd3c-v-steam-podniali-minimalnyi-porog-tsen-dlia-vsekh-tovarov-na-torgovoi-ploshchadke)
- [Steam: FAQ rynku](https://help.steampowered.com/faqs/view/61F0-72B7-9A18-C70B)
- [Forum Steam: limit oferty 1 800 USD](https://steamcommunity.com/discussions/forum/1/1319962417039454764)
- [Bo3.gg: Armory Pass](https://bo3.gg/articles/cs2-armory-battle-pass-full-guide)
- [Dot Esports: szanse ujawnione w Chinach](https://dotesports.com/news/dota-2-csgo-rare-item-drop-rates-china-valve-14423)
- [Talk Esport: trade lock](https://www.talkesport.com/news/cs2/cs2-trading-update-trade-lock-overhaul-2026/)
- [SteamDB: BUFF163](https://www.steamdb.com/en/markets/buff163) i [CSFloat](https://steamdb.com/en/markets/csfloat)
- [Komisja Europejska: euro w Bułgarii](https://trade.ec.europa.eu/access-to-markets/en/news/bulgaria-adopts-euro-1-january-2026)
- [Trade.gov: zniesienie cepo](https://trade.gov/market-intelligence/argentina-eliminates-capital-controls-and-payment-timelines)
