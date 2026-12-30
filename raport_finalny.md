# Raport finalny: v18 → v20 okiem surowego nauczyciela

Data: 28.12.2026. Porównane pliki: `..._v18_macro.html` (pierwotny) i `..._v20_macro.html`. Numery linii dotyczą v20, chyba że zaznaczono inaczej.

Liczby własne przeliczyłem od zera z dwóch plików CSV własnym kodem, bez skryptów z folderu. Źródła zewnętrzne otworzyłem w internecie. Cztery wcześniejsze raporty traktowałem jako wskazówki, nie dowody. Niczego poza tym plikiem nie zmieniłem.

---

## 1. Werdykt

**v20 jest wyraźnie lepsza od v18, ale nie jest gotowa do obrony.** Rachunki się zgadzają. Problemem są trzy rzeczy, których nie wykrył żaden z czterech raportów:

1. **Slajd 2 źle opisuje, co zmieniło się 16.07.2025.** Siedmiodniowa blokada istniała już od 2.10.2024. Nowością była *odwracalność* wymian.
2. **Slajd 2 pomija niewygodny wynik z własnego źródła.** Według CSMarketCap wartość obrotu wróciła w tygodniu od 25.08.2025, czyli *przed* kapitalizacją. v20 twierdzi, że obrót spadł trwalej niż ceny.
3. **Slajd 3 przypisuje jednej zmianie cały spadek noży o 57%.** Od kwietnia do grudnia 2026 noże spadły o 29%, a grupa porównawcza o 36%. Ten późniejszy spadek to rynek, a nie efekt trade-upu.

| Hipoteza                     | v18                          | v20                    | Moja ocena                                                                                       |
| ---------------------------- | ---------------------------- | ---------------------- | ------------------------------------------------------------------------------------------------ |
| **H1:** dyskonto salda Steam | „jednoznacznie potwierdzona” | zgodna z danymi        | **Dyskonto: tak. Przyczyna: nieudowodniona.** Najmocniejsza część pracy                          |
| **H2:** szok Covert          | potwierdzona                 | zgodna z danymi        | **Kierunek: tak. Skala zawyżona.** Uczciwa liczba to −41 do −51% względem Classified, a nie −57% |
| **H3:** blokada T+7          | potwierdzona                 | potwierdzona częściowo | **Do przepisania.** Zła nazwa mechanizmu, sprzeczne źródła, własne kryterium niesprawdzone       |

---

## 2. Co było złe w v18, dlaczego i co jest teraz

| Temat                          | v18                                                     | Dlaczego źle                                                                                     | v20                                          | Naprawione?                                  |
| ------------------------------ | ------------------------------------------------------- | ------------------------------------------------------------------------------------------------ | -------------------------------------------- | -------------------------------------------- |
| Dowód H3                       | Noże −6,86%, „pełne odbicie w 13 dni”                   | Okno urwane 30.07; dzień później indeks spadł do 87,47. W 21 dni sprzedano 3 Karambity i 2 M9    | Dane spoza Steam: NET Institute, CSMarketCap | Częściowo: lepsze dane, nowe błędy (3.1–3.3) |
| Dowód H2                       | 3 noże i rękawice ze Steam                              | Limit oferty 1 800 USD ucinał ceny. Karambit w indeksie *zyskał* 10,8%, a na CSFloat stracił 46% | 3 285 przedmiotów z cs2.sh                   | Tak, poza interpretacją (3.4)                |
| Wzrost Covert                  | 206,44 po miesiącu                                      | Wynik ciągnął jeden skin: M4A4 Temukau (357), pozostałe dwa 139 i 123                            | Mediana 467 skinów: +26,3%                   | Tak                                          |
| Dołek kapitalizacji            | 7,89 mld USD, −24,2%                                    | To było już odbicie, a spadek liczono od szczytu, nie od dnia zmiany                             | 6,66 mld, −33,9% od 22.10                    | Tak                                          |
| Premia w H1                    | 13,7–15,7 p.p.                                          | Opłaty odjęto, choć działają mnożnikowo                                                          | 15,1–16,8%                                   | Tak                                          |
| Minimum klina                  | 12,22% przy 0,90 zł                                     | Sprawdzono wybrane punkty, nie wszystkie                                                         | 11,61% przy 1,12 zł                          | Tak, przy założonym zaokrąglaniu             |
| IS-LM-BP                       | „5,85% → 6,57%”                                         | Liczby z dobranych współczynników, a nie z danych                                                | Schemat bez liczb                            | Tak, ale patrz 3.8                           |
| Kontrola 4 pozycji             | 0,79–0,89 „zgodne z przekrojem”                         | Te same pozycje w CSV mają 0,64–0,74                                                             | Opisane jako niezgodne                       | Tak                                          |
| „Ucieczka 98,7%”               | Dowód H1                                                | To mechaniczny skutek limitu ceny                                                                | Opisane jako skutek limitu                   | Tak                                          |
| Currency Board, prawo Greshama | Użyte dosłownie                                         | Steam nie wymienia salda z powrotem, a kurs równoległy jest płynny                               | Quasi-izba, analogia                         | Tak                                          |
| Symulacja M                    | 47,6 po 12 okresach                                     | Niezgodna z własnymi założeniami                                                                 | 52,6, jawne założenia                        | Tak                                          |
| Ton                            | „Wszystkie trzy hipotezy znalazły spójne potwierdzenie” | Brak testów istotności                                                                           | Zastrzeżenia przy każdej hipotezie           | Tak                                          |

**Uwaga o v19:** ta wersja uznała, że noże nie potaniały trwale. To był błąd i v20 go cofnęła. Nie korzystaj z wniosków `raport_v19.md`.

---

## 3. Co nadal jest źle w v20

### Błędy krytyczne (popraw przed wystąpieniem)

#### 3.1. Siedmiodniowa blokada nie była nowością
- **Gdzie:** 261, 474, 527, 2541, 2547; scenariusz, slajd 2.
- **Jest:** 16.07.2025 wprowadzono „7-dniową blokadę obrotu i odwracalność wymian”.
- **Dowód:** nota Valve z **2.10.2024** mówi, że przedmioty ze sklepu, z wymian i ze Steam Market podlegają siedmiodniowemu ograniczeniu dalszej wymiany i sprzedaży. NET Institute, czyli główne źródło slajdu 2, pisze to samo (s. 6, tab. A2). Według autorów właśnie dlatego mogli zbadać samą *odwracalność*.
- **Skutek:** zdanie „blokada zamroziła kapitał” opisuje stan sprzed zmiany. v20 zna notę z 2.10.2024, bo cytuje ją przy Armory, ale pomija to ograniczenie.
- **Co można obronić:** po zmianie CSFloat i MarketCSGO wstrzymywały wypłaty na ok. 8 dni. To jest prawdziwe „T+7”, tylko dotyczy *pieniędzy sprzedawcy*.
- **Poprawka:** „16.07.2025 wymiany stały się odwracalne przez 7 dni (sama blokada dalszego obrotu działała od 2.10.2024). Platformy zewnętrzne zaczęły wstrzymywać wypłaty na ok. 8 dni, co podniosło koszt płynności.”
- **Przy okazji:** w wierszu „VI 2026” (2547) trade lock też nie był nowy. Według doniesień zmienił się tylko sposób liczenia czasu.

#### 3.2. Pominięty wynik sprzeczny z tezą
- **Gdzie:** 480, 484, 528, 900, 1033.
- **Jest:** „Obrót spadł trwalej niż ceny”. Z CSMarketCap podano powrót kapitalizacji (1.09) i liczby transakcji (od 8.09).
- **Dowód:** ten sam artykuł podaje, że **wartość obrotu wróciła w tygodniu od 25.08.2025** (406 mln USD wobec 378 mln przed zmianą). To wcześniej niż kapitalizacja.
- **Druga strona:** NET Institute pokazuje spadek wartości obrotu o 53,8% na CSFloat i 41,8% na MarketCSGO, bez powrotu na CSFloat. Źródła są więc sprzeczne, a v20 pokazuje tylko zgodną część.
- **Poprawka:** „Źródła się różnią. NET Institute: brak powrotu w 7 tygodni (CSFloat, MarketCSGO). CSMarketCap: wartość obrotu wróciła po 6 tygodniach, liczba transakcji po 8.”

#### 3.3. „CSFloat stracił 52,5% transakcji” to nieprawda
- **Gdzie:** 447–448, 538, 261, 899, 1033; scenariusz, slajd 2.
- **Dowód:** −52,5% to wynik modelu względem *spodziewanego wzrostu* (w 2024 r. wolumen CSFloat w tych tygodniach urósł o 44%). Rzeczywisty spadek średnio w 7 tygodniach to **−36,3%** na CSFloat i **−35,4%** na MarketCSGO (tab. B1 w tej samej pracy).
- **Widać to na slajdzie:** karta mówi −52,5%, a Ryc. 2B obok pokazuje 71 na 100. Uważny słuchacz o to zapyta.
- **Poprawka:** „−52,5% względem scenariusza bez zmiany (oszacowanie DiD); w liczbach surowych −36,3%”.
- **Słownictwo:** „obrót” to wartość. Przy liczbie transakcji pisz „wolumen”.

#### 3.4. H2: cały spadek noży przypisany jednej zmianie
- **Gdzie:** 251, 607, 672, 905; scenariusz, slajd 3.
- **Jest:** „po 14 miesiącach noże są o 57% tańsze” jako wynik H2.
- **Dowód:** przeliczyłem dane z Tab. A2.3 względem Classified:

| Grupa względem Classified | 21.11.2025 | 21.01.2026 | 21.04.2026 | 17.12.2026 |
| ------------------------- | ---------- | ---------- | ---------- | ---------- |
| Noże                      | −41,1%     | −50,8%     | −48,5%     | **−43,3%** |
| Rękawice                  | −41,7%     | −50,4%     | −53,4%     | **−56,0%** |
| Covert                    | +26,0%     | +19,2%     | +7,9%      | **+18,1%** |

- Efekt względny dla noży pojawił się w ciągu trzech miesięcy i już się nie pogłębiał. To *mocniejszy* argument niż −57%, bo oddziela zmianę od spadku całego rynku.
- **Brakujący szok:** **11.03.2026** Valve dodało kolekcję Dead Hand z **22 nowymi rękawicami** (nota Valve). To druga podwyżka podaży rękawic. W v20 nie ma jej w tekście ani w kalendarium. Może tłumaczyć, dlaczego rękawice dalej traciły względem Classified, a noże nie.
- Autorzy cs2.sh sami zastrzegają, że późniejsze zdarzenia się nakładają i dane ich nie rozdzielają. v20 tego nie przytacza.
- **Poprawka:** „Noże straciły względem Classified 41% po miesiącu i 43% po 14 miesiącach. Pozostały spadek dotyczy całego rynku.” Dead Hand dopisać do Tab. A2.5.

### Błędy istotne

#### 3.5. Kryterium obalenia H2 złagodzono po poznaniu wyników
- **Gdzie:** 946 (w v18 linia 926).
- v18: brak „*statystycznie istotnej* rozbieżności”. v20: brak „*wyraźnej* rozbieżności”. Testu istotności nie wykonano, więc zmieniono warunek zamiast dodać test.
- Na slajdzie o Popperze to poważny zarzut. **Poprawka:** przywrócić „statystycznie istotnej” i dopisać „testu nie wykonano”.

#### 3.6. H3 nie przechodzi własnego kryterium
- **Gdzie:** 952.
- Hipotezę ma obalać brak zmiany spreadu spot vs T+7. Spreadu nie zmierzono, więc połowa warunku jest niesprawdzona.
- „Ceny wróciły” oznacza tu *kapitalizację* (cena × szacowana liczba sztuk), a nie ceny. Rynek w tym czasie rósł: 8,46 mld (15.07) → 10,41 mld (16.10). Powrót do poziomu sprzed zmiany nie dowodzi więc, że szok wygasł.
- **Poprawka:** wynik H3 = „wolumen poza Steam: potwierdzony spadek; przejściowość cen: nierozstrzygnięta”.

#### 3.7. Kryterium obalenia H1 jest za łatwe
- **Gdzie:** 940.
- H1 obaliłby kurs ≈ 1,00. Same opłaty dają jednak 0,89–0,91, więc 1,00 nie wystąpiłoby nawet bez żadnej premii. Drugi warunek wymaga cash-outu, którego nie ma.
- **Poprawka:** „H1 obala mediana w przedziale 0,89–0,91 lub wyższa, bo wtedy całe dyskonto tłumaczą opłaty”. Wynik 0,757 przechodzi to kryterium.
- H1 łączy dwie przyczyny (podatek *i* brak wypłat). Dane pokazują ich wspólny skutek i nie rozdzielają udziałów.

#### 3.8. Model IS-LM-BP nie pasuje do danych ze slajdu 2
- **Gdzie:** 742, Ryc. 4A cz. II.
- Schemat przesuwa LM w lewo, czyli zakłada, że zmiana zmniejszyła płynność na Steam. Trade Protection nie zmienia sald. Według NET Institute wartość obrotu na Steam *wzrosła* o 18–24%.
- Oś pionowa to „premia płynności”, a nie stopa procentowa. Bez stopy procentowej krzywe IS i LM tracą zwykłe znaczenie.
- Kierunek zmiany dyskonta po T+7 nie jest sprawdzony, bo praca nie ma szeregu kursu w czasie.
- **Poprawka:** zostawić LM bez zmian, przesunąć tylko BP i dopisać „kierunku nie zweryfikowano”. Prościej: zastąpić model wykresem popytu i podaży na saldo Steam.

#### 3.9. AD-AS dla jednego segmentu to zwykły popyt i podaż
- **Gdzie:** 652, 672, Ryc. 3B.
- v20 przyznaje, że P to cena względna noży. W takim razie to nie jest model AD-AS, który opisuje *ogólny* poziom cen i produkt całej gospodarki.
- **Poprawka:** oznaczyć krzywe D i S₀ → S₁, a nazwę modelu zmienić na „rynek noży i rękawic”.

#### 3.10. Classified opisane sprzecznie
- **Gdzie:** 251 i 581 („nieobjęte zmianą”) kontra tabela 5B („służą do wytwarzania Covert”).
- Dziesięć Classified daje jeden Covert, więc zmiana mogła podnieść ich popyt. Wtedy względny spadek noży jest zawyżony, a zysk Covert zaniżony.
- **Poprawka:** wszędzie pisać „nieobjęte *bezpośrednio*” i podać kierunek błędu.

#### 3.11. „Analiza całego rynku” nie obejmuje całego rynku
- **Gdzie:** 689.
- 13 663 to **34%** z 40 404 pozycji w pliku. Jedna trzecia próby to naklejki (4 536), a ten sam skin w pięciu stanach zużycia może liczyć się do pięciu razy.
- **17,7%** pozycji ma kurs CSFloat/SCM co najmniej 0,892, czyli nie ma żadnej premii ponad opłaty. v20 tego nie podaje.
- **Poprawka:** „płynna część rynku (34% pozycji)” i dopisać te 17,7%.

### Błędy drobne

1. **Podaż noży (611).** „Przybywało 15 274 dziennie” to *szacunek* cs2.sh dla 1 874 przedmiotów, razem ze skrzynkami. Brakuje słowa „szacunkowo”.
2. **Steam, liczba transakcji (454).** „Bez istotnej zmiany” dotyczy próby wspólnej (−3,8%). W pełnej próbie jest istotny spadek o 6,5%.
3. **Steam, wartość (454).** Autorzy zastrzegają, że część wzrostu może wynikać z cen, a nie z przejęcia drogich przedmiotów.
4. **„Dolaryzacja podłogi” (372).** Cena minimalna przeliczana z dolara to nie dolaryzacja. Lepiej: „powiązanie podłogi z dolarem”.
5. **„Bank centralny (emisja skrzynek)” (411).** Skrzynki to towar. Bankowi centralnemu odpowiada emisja *sald*, a nie skrzynek.
6. **Baza M.** Portfel Steam służy do zakupów w całym sklepie, a nie tylko w CS2. „Baza monetarna CS2” nie istnieje jako osobna wielkość; trzeba to napisać.
7. **Tab. A3.1 (2580).** Podłoga 0,12 zł wynika z kursu ok. 4,13, a kolumna USD używa kursu 3,6313. Stąd 0,033 zamiast 0,029 USD.
8. **Tytuł „2020–2026”.** Hipotezy dotyczą lat 2025–2026. Z wcześniejszych lat jest tylko kapitalizacja.
9. **Bibliografia (2722).** Sabzizadeh i in. bez inicjałów, inaczej niż reszta.

### Slajdy, wykresy i język

Obejrzałem 12 stron v20 w trybie slajdów, w oknie 1440 × 900.

- **Za dużo na 10 minut:** 5 slajdów to 12 stron z gęstym tekstem, czyli ok. 50 sekund na stronę.
- **Drobny druk:** podpisy pod wykresami, etykiety osi i karty na slajdzie 4 będą nieczytelne z końca sali.
- **Pasek narzędzi** z przyciskami „Pobierz” i „Drukuj” zostaje na ekranie podczas prezentacji.
- **Ryc. 3A:** etykiety „6,66 (26.10)” i „12.12.2026: 5,53” leżą daleko od swoich punktów, jedna pod drugą.
- **Ryc. 3B:** odstępy na osi czasu są nierówne (2 dni i 8 miesięcy wyglądają tak samo). Podpis to mówi, ale wykres nadal myli.
- **Tab. 4A:** nagłówek zamienia symbol kursu na wielkie „E”, a znak ∥ wygląda jak ramka tabeli.
- **Żargon:** „policy risk”, „mid-tier”, „forward guidance”, „offshore”, „lowest ask” warto przetłumaczyć.

---

## 4. Znak zapytania

| Twierdzenie                                        | Dlaczego niepewne                                                                                                               | Co by to rozstrzygnęło                |
| -------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------- |
| Poziom dyskonta 24%                                | Jeden zrzut bez daty; ceny ofertowe. Odczyt 4 pozycji z 13.12.2026 dał inny wynik                                               | Nowy zrzut z datą i ceny transakcyjne |
| Premia 15,1–16,8% „za wymienialność”               | To reszta: mieści też ryzyko, opóźnienia i ewentualne opłaty kupującego za wpłatę, których nie policzono                        | Pełne koszty kupującego i sprzedawcy  |
| Dołek 6,66 mld USD                                 | Jedno źródło. Tuż po krachu podawano ok. 3,5 mld, a CSMarketCap 4,81 mld                                                        | Eksport szeregu z Pricempire          |
| Kapitalizacja z końca 2026                         | Protos (27.11.2026) podaje dla Pricempire 4,6 mld USD. v20 ma 5,17 mld jako najniższy punkt, a Steam Dashboard 5,19 mld (23.11) | Jak wyżej                             |
| 7,89 mld przy VI 2026                              | Ta sama liczba co 31.10.2025; źródła nie znalazłem. Może to przypadek                                                           | Sprawdzić własną notatkę z odczytu    |
| Kapitalizacja 2020–2024                            | Odczyt z wykresu, bez drugiego źródła                                                                                           | Jak wyżej                             |
| Dane cs2.sh                                        | Sprzedawca danych, praca nierecenzowana, ceny ofertowe                                                                          | Powtórzenie z kluczem API             |
| Dane NET Institute                                 | Working paper, nie artykuł recenzowany; dwie platformy w głównym modelu                                                         | Publikacja, dłuższe okno              |
| Podłoga 0,12 zł i minimum 11,61%                   | FAQ Steam potwierdza 5%, 10% i minimum 0,01 USD. Zaokrąglania w dół i 0,04 zł na składową nie potwierdza                        | Zrzut ekranu z wystawiania przedmiotu |
| Limit 1 800 USD brutto czy netto                   | FAQ mówi o maksymalnej cenie oferty, bez rozróżnienia. Wniosek „netto” to domysł z danych                                       | Próba wystawienia przedmiotu          |
| Wyzerowanie Rare Drop, zmiana liczenia trade locka | Doniesienia, bez noty Valve; v20 to zaznacza                                                                                    | Nota Valve                            |

---

## 5. Co się nie zmieniło

### 5a. Bez zmian i na pewno dobrze

**Przeliczone przeze mnie z CSV (zgodność co do setnych):**
- mediany: BUFF163 **75,96%**, CSFloat **75,73%** (N = 13 663), Youpin **78,84%** (N = 13 658), wraz z rozstępami;
- tabela progów: 18 072 / 4 530 / 2 249 / 103 / 78 oraz mediany 74,45 / 78,36 / 69,02 / 70,67%;
- mediana jest odporna na filtry: przy sześciu innych zestawach progów cen i liczby ofert zostaje w zakresie ok. 73–78%;
- wartości koszyków po szoku Covert: 54,32 / 250,50 / 206,44 / 85,26 / 82,56. Rachunek jest dobry, ale koszyk nożowy nie nadaje się na dowód.

**Sprawdzone rachunkiem:** klin 13,04% dla drogich i 66,67% dla najtańszych przedmiotów.

**Sprawdzone w źródle:**
- opłaty 5% + 10%, limit portfela 2 000 USD, limit oferty 1 800 USD, brak wypłat (FAQ Steam);
- noty Valve z 16.07.2025, 22.10.2025, 22.04.2026 i 22.05.2026;
- kursy NBP 3,6313 i 4,1325;
- liczby graczy, w tym średnia −23% r/r (Steam Charts);
- 19 z 20 sprawdzonych artykułów naukowych: autorzy, rok, czasopismo i strony lub numer (Crossref).

### 5b. Nowe w v20 i też sprawdzone
- premia 15,1–16,8%, a dla $100–$1 000: 24,1–25,7% (CSFloat) i 22,6% (BUFF163);
- okna ±30 dni w Tab. A2.1 i wszystkie wyniki testu placebo w Tab. A2.4;
- symulacja bazy M: 52,6 po 12 okresach;
- wszystkie liczby z cs2.sh (Tab. A2.3) i wartości słupków na Ryc. 2B są przepisane poprawnie;
- szczyt 10,41, wartość 10,07 z 22.10 i dołek 6,66 mld USD zgadzają się z podanym źródłem.

### 5c. Bez zmian, ale niesprawdzone
- książki z bibliografii i Tobin (1978), którego nie ma w Crossref;
- przykłady historyczne (Hongkong, Argentyna, Herstatt, ropa, NFT). Nie widzę w nich błędu, ale nie sprawdzałem źródeł.

---

## 6. Pomyłki w poprzednich raportach

| Raport                | Co jest nie tak                                                                                             |
| --------------------- | ----------------------------------------------------------------------------------------------------------- |
| `raport.md`           | Proponował spadek kapitalizacji −21,9%; właściwa wartość to −33,9%. Sugerował brak trwałego efektu dla noży |
| `raport_v19.md`       | „Noże bez trwałej przeceny” i „wsad drożeje trwale”: oba wnioski błędne                                     |
| `raport_v19_audyt.md` | Najlepszy z czterech, ale przeoczył blokadę z 2.10.2024, powrót obrotu 25.08.2025 i kolekcję Dead Hand      |
| `raport_v20.md`       | Pisze, że poprawiono wszystkie błędy krytyczne. Poprawka H3 wprowadziła błędy 3.1–3.3                       |

---

## 7. Trudne pytania i krótkie odpowiedzi

1. **Przecież siedmiodniowa blokada była już w 2024 roku. Co więc badacie?**
   „Odwracalność wymian. Od 16.07.2025 kupujący mógł stracić przedmiot już po zapłacie, więc platformy wstrzymały wypłaty na ok. 8 dni.”
2. **Karta mówi −52,5%, a wykres 71 na 100. Co jest prawdą?**
   „Oba. Surowy spadek to średnio 36%, a 52,5% liczy się względem wzrostu, którego spodziewano się na podstawie 2024 roku.”
3. **Skąd wiadomo, że noże potaniały przez trade-up, a nie z całym rynkiem?**
   „Względem Classified spadły o 41% już po miesiącu, a po 14 miesiącach różnica wynosi 43%. Późniejsze spadki to rynek. Formalnego testu nie zrobiliśmy.”
4. **Czy Classified to dobra grupa kontrolna?**
   „Nie idealna. Służą do wytwarzania Covert, więc ich popyt mógł wzrosnąć, a wtedy zawyżamy spadek noży.”
5. **Co obaliłoby H1?**
   „Kurs 0,89–0,91 lub wyższy, bo wtedy całe dyskonto tłumaczą opłaty. Zmierzyliśmy 0,76.”
6. **Czy to premia za gotówkę, czy za ryzyko?**
   „Nie umiemy tego rozdzielić. Podajemy resztę po opłatach i tak ją nazywamy.”
7. **Po co IS-LM-BP, skoro nie ma stopy procentowej?**
   „To schemat kierunku zmian, a nie model oszacowany. Żaden wniosek liczbowy się na nim nie opiera.”
8. **Kto zebrał dane do H2 i H3?**
   „H2: cs2.sh, sprzedawca danych, który publikuje kod. H3: badacze z Tilburg University i CSMarketCap. Własny pomiar to H1.”

---

## 8. Kolejność poprawek do v21

1. Slajd 2: nazwać zmianę „odwracalnością” (3.1), dodać powrót obrotu 25.08 (3.2), rozdzielić −52,5% i −36,3% (3.3).
2. Slajd 3: główna liczba względem Classified, dodać Dead Hand 11.03.2026 (3.4).
3. Slajd 5: przywrócić kryterium H2 (3.5), poprawić H3 (3.6) i H1 (3.7).
4. Strona tytułowa, podsumowanie i scenariusz: dopasować do punktów 1–3.
5. Modele: LM bez przesunięcia (3.8), popyt i podaż zamiast AD-AS (3.9).
6. Pozostałe punkty z sekcji 3 i czytelność slajdów.

Jeśli masz czas tylko na jedno, popraw slajd 2.

---

## 9. Metoda i źródła

**Zakres:** porównałem pełny tekst obu plików i kod głównych wykresów v20. Wygląd oceniłem na zrzutach v20 w jednej rozdzielczości. Nie sprawdzałem ręcznie dymków, wydruku ani wyglądu v18.

- [Valve: nota z 2.10.2024 i pozostałe noty (Steam News API)](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=730&count=500&maxlength=0&feeds=steam_community_announcements)
- [NET Institute WP 26-07: Safety as Strategy](https://www.netinst.org/Pethig_26-07.pdf)
- [CSMarketCap: skutki Trade Protection](https://csmarketcap.com/blog/market-insights/valves-7-day-trade-lock-cut-cs2-trading-by-a-third-in-one-week)
- [cs2.sh: ceny noży po zmianie trade-up](https://cs2.sh/guides/cs2-knife-prices-trade-up-update)
- [Steam Dashboard: kapitalizacja](https://steamdb.com/en/cs2/cs2-skin-market-below-crash-bottom)
- [Rarest Skins: historia załamań](https://rarestskins.com/blog/cs2-skin-market-crash-october-2025/)
- [Protos: rok spadków CS2](https://protos.com/cs2-item-market-cap-falls-by-almost-half-in-a-year/)
- [Steam Support: FAQ rynku](https://help.steampowered.com/en/faqs/view/61F0-72B7-9A18-C70B) i [Trade Protection](https://help.steampowered.com/en/faqs/view/365F-4BEE-2AE2-7BDD)
- [All Things How: zmiana liczenia trade locka](https://allthings.how/cs2-steam-market-trade-cooldown-change-explained/)
- [Steam Charts](https://steamcharts.com/app/730), [NBP API](https://api.nbp.pl/), [Crossref](https://www.crossref.org/)
