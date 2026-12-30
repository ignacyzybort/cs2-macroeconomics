# Raport finalny 2: co jeszcze poprawić w v20, żeby powstała v21

Data: 29.12.2026. Zastępuje `raport_finalny.md`. Numery linii dotyczą `..._v20_macro.html`. Prezentacji nie zmieniałem.

---

## 1. Najważniejsze

**v20 nadal nie jest gotowa do obrony.** Twoje uwagi wykryły jeden błąd, który przeoczyły wszystkie raporty (skiny Covert), i dwa moje błędy.

**Trzy rzeczy do zrobienia najpierw:**
1. **Slajd 2:** nazwać zmianę z 16.07.2025 „odwracalnością wymian”, a nie „blokadą” (4.1–4.3).
2. **Slajd 3:** oddzielić efekt trade-upu od spadku całego rynku i zaznaczyć, że nie każdy Covert jest wsadem (2.1, 2.2).
3. **Wykresy 2B i 3B:** podmienić na wersje w stylu v18, które są gotowe (sekcja 3).

**Co wycofuję z poprzedniego raportu:**

| Napisałem                                           | Jest                                                             |
| --------------------------------------------------- | ---------------------------------------------------------------- |
| „Późniejszy spadek to rynek, a nie efekt trade-upu” | Za mocne. Tego nie da się rozstrzygnąć tymi danymi (2.1)         |
| Dead Hand to „druga podwyżka podaży rękawic”        | Źle. To nowe, konkurencyjne rękawice, a nie więcej starych (2.3) |

| Hipoteza                     | Ocena                                                                |
| ---------------------------- | -------------------------------------------------------------------- |
| **H1:** dyskonto salda Steam | Dyskonto: tak. Przyczyna: nieudowodniona                             |
| **H2:** szok Covert          | Kierunek: tak. Skala: −43% względem Classified, −57% łącznie         |
| **H3:** Trade Protection     | Spadek wolumenu poza Steam: tak. Czy ceny wróciły: nierozstrzygnięte |

---

## 2. Odpowiedzi na Twoje uwagi

### 2.1. „Rynek spadł, bo trade-up zniszczył zaufanie inwestorów”

**Częściowo masz rację. Dla października 2025 to dobrze pasuje do danych, dla spadku w 2026 r. to hipoteza.**

Za Twoją tezą:
- 24.10.2025 spadły też skiny, których zmiana nie dotyczyła: Classified o **21,5%**. To wygląda na panikę całego rynku.
- Kapitalizacja spadła w cztery dni o 33,9%.
- Trader RaCSGO mówi w EsportFire wprost, że Valve zniszczyło „people's confidence in buying and investing”, i jako początek podaje 23 października.

Przeciw przypisaniu jej *całego* spadku:
- Classified wróciły do poziomu wyjściowego już **6.11.2025**, a 10.03.2026 były **30% powyżej** niego.
- Kapitalizacja wróciła do 9,58 mld USD (5.12.2025).
- Mediana całego rynku miała w 2026 r. szczyt dopiero **11.03.2026**. Trwały spadek zaczął się więc ok. 4,5 miesiąca po trade-upie.
- W 2026 r. nałożyły się inne zdarzenia: pozew prokuratora Nowego Jorku (25.02), Dead Hand (11.03), souvenir trade-upy (22.05) i odpływ graczy (−23% r/r). Ten sam trader na pierwszym miejscu wymienia spadek liczby graczy.

**Zdanie na slajd 3:**
> „Noże są o 57% tańsze niż przed zmianą. Względem skinów Classified straciły 43%. Reszta to spadek całego rynku, do którego mogła się przyczynić utrata zaufania po trade-upie, ale tego nie zmierzyliśmy.”

### 2.2. „Nie każdy Covert może posłużyć do noża lub rękawic”

**Masz rację i to ważny błąd.** Nota Valve mówi, że nagroda pochodzi „from a collection of one of the items provided”. Skin z kolekcji bez noży i rękawic nie jest więc wsadem.

| Covert (bez StatTrak i Souvenir) | Skiny                         | Pozycje (skin × stan zużycia) |
| -------------------------------- | ----------------------------- | ----------------------------- |
| Nadają się                       | 81 (65 → noże, 16 → rękawice) | 379                           |
| **Nie nadają się**               | **26**                        | **124 (25%)**                 |
| Razem                            | 107                           | 503                           |

Nie nadają się m.in. AWP Dragon Lore, Gungnir, Medusa, AK-47 Wild Lotus, X-Ray, M4A1-S Welcome to the Jungle, a także oba Coverty z terminala Genesis.

**Skutki:**
- Mediana **+26,3%** z v20 miesza wsad ze skinami, które wsadem nie są. cs2.sh też ich nie rozdziela. Prawdziwy wzrost wsadu był prawdopodobnie *większy*.
- W próbie 467 pozycji jest od 88 do 124 nienadających się (19–27%). Dokładnej liczby nie znam, bo cs2.sh nie podaje listy.
- Twój koszyk ze Steam jest pod tym względem dobry: AK-47 Asiimov daje noże, a M4A4 Temukau i USP-S Printstream rękawice.

**Korzyść:** nienadające się Coverty to druga grupa porównawcza. Mają tę samą rzadkość, ale nie są wsadem. Nadają się do porównań tylko do 21.05.2026, bo potem souvenir trade-upy zwiększyły podaż części z nich.

**Zdanie na slajd 3 (dopóki nie ma nowej mediany):**
> „Skiny Covert zyskały po miesiącu 26%. Próba obejmuje wszystkie Coverty, także ok. jedną czwartą, z której nie da się zrobić noża ani rękawic, więc wzrost samego wsadu był prawdopodobnie większy.”

Nową medianę policzy skrypt z sekcji 3.

### 2.3. „Dead Hand nie zwiększa podaży rękawic”

**Masz rację co do starych rękawic.** Nowe w ogóle nie wchodzą do mediany −66,5%, bo cs2.sh liczy tylko 359 pozycji, które miały cenę 21.10.2025.

Dead Hand i tak jest ważne, ale z innego powodu: **substytucji**. Kupujący dostał 22 nowe wzory, więc część popytu odeszła od starych.

| Rękawice względem noży, od 21.10.2025 | Różnica    |
| ------------------------------------- | ---------- |
| 10.03.2026 (dzień przed Dead Hand)    | **−0,5%**  |
| 21.04.2026                            | −9,5%      |
| 9.07.2026                             | −17,2%     |
| 17.12.2026                            | **−22,5%** |

Rękawice szły równo z nożami prawie pięć miesięcy i rozjechały się po 11.03.2026 (widać to na Ryc. 3C). cs2.sh liczy to osobno: stare rękawice straciły względem noży 10,1 p.p. po 60 dniach i 16,2 p.p. po 120. Typy, które dostały nową wersję, spadły po 60 dniach o 21,8%, pozostałe o 15,4%.

**Dwa zastrzeżenia do Twojego argumentu:**
- Zakup w terminalu to nowe pieniądze, ale trafiają one do Valve, a nie do posiadaczy starych rękawic. Mogą więc *zabierać* popyt z rynku wtórnego.
- Terminal nie jest jedyną drogą. Dwa poradniki (CSDelta, Winio) piszą, że pięć zwykłych Covertów z Dead Hand daje nowe rękawice w trade-upie. Jeden (SteamAnalyst) twierdzi, że się nie da. Sprawdź to w grze.

**Zdanie:**
> „Od 11.03.2026 stare rękawice konkurują z 22 nowymi z kolekcji Dead Hand. Do tego dnia taniały tak samo jak noże, potem wyraźnie mocniej.”

### 2.4. „Nie rozumiem, co tu jest napisane” (dawny punkt 3.6)

Chodziło o to, że **kapitalizacja to nie cena**:

> kapitalizacja = cena × liczba sztuk

|       | Cena noża | Liczba sztuk | Kapitalizacja |
| ----- | --------- | ------------ | ------------- |
| Przed | 100 USD   | 10           | 1 000 USD     |
| Po    | 90 USD    | 12           | **1 080 USD** |

Cena spadła o 10%, a kapitalizacja wzrosła. Gdy v20 pisze „ceny wróciły 1.09.2025”, pokazuje tylko, że wróciła *kapitalizacja*. Mogło tak być dlatego, że przybyło przedmiotów.

Jest też drugi problem. Rynek wtedy rósł: z 8,46 mld (15.07) do 10,41 mld USD (16.10). Bez zmiany Valve mógłby być jeszcze wyżej. Powrót do punktu wyjścia nie dowodzi więc, że szkoda zniknęła.

**Co zrobić:** wszędzie zamienić „ceny wróciły” na „kapitalizacja wróciła” i zapisać wynik H3 tak:
> „Wolumen handlu poza Steam spadł: potwierdzone. Czy spadek cen był przejściowy: nierozstrzygnięte, bo mierzyliśmy kapitalizację, a nie ceny.”

### 2.5. „Na Ryc. 2B brakuje Youpin albo BUFF163”

**Masz rację.** Autorzy NET Institute sami piszą, że BUFF163 to największa platforma zewnętrzna, ale nie mogli jej dodać, bo dane nie są publiczne.

- cs2.sh ma dzienny *szacunek* sprzedaży **Youpin i BUFF163 łącznie**. Według dokumentacji całe archiwum zaczyna się 25.12.2022, bez osobnej daty dla sprzedaży, więc powinno objąć lato 2024 i 2025. Zapytaj o to przed zakupem (wcześniej była tu data 8.05.2024, której w dokumentacji nie ma). Platform nie da się rozdzielić.
- **Klucz demo nie wystarczy. Źle Ci to podpowiedziałem.** Dokumentacja mówi: 30 dni historii, 100 zwykłych zapytań, 10 pozycji na zapytanie. Potrzebny jest plan **Scale za 200 USD miesięcznie**.
- **Najpierw napisz do cs2.sh na Discordzie.** Do Ryc. 2B potrzeba tylko 28 liczb (14 tygodni × 2 lata). Możesz poprosić o nie jako student, do pracy z podaniem źródła.
- Darmowego zamiennika nie znalazłem. Chiński tracker CSQAQ oznacza dane o sprzedaży jako „wstrzymane”, a w SteamDT nie znalazłem historii wolumenu.
- Nie cytuj liczby „BUFF −50%” z bloga CSMarketCap z 21.07.2025. Ten sam tekst podaje kapitalizację 416 mln USD, a nowszy artykuł tej firmy 6,92 mld.

**Podpis pod Ryc. 2B, dopóki nie ma danych:**
> „Bez BUFF163 i Youpin, największych platform: ich dane o sprzedaży nie są publiczne. Część handlu mogła się tam przenieść.”

### 2.6. „Wykresy w v18 były lepsze”

**Forma tak, dane nie.** v18 miała ciągłe linie, zaznaczony dzień zmiany i podpisane minimum. v20 zamieniła to na słupki i siedem nierówno rozstawionych punktów. Dane z v18 były jednak złe: koszyk noży zniekształcał limit oferty 1 800 USD.

Nowe wykresy łączą formę v18 z danymi v20.

---

## 3. Gotowe pliki (folder `poprawki_v21/`)

| Plik                  | Co to jest                                                                     |
| --------------------- | ------------------------------------------------------------------------------ |
| `ryc_2B.svg`          | Wolumen tydzień po tygodniu, od −7 do +6: CSFloat, MarketCSGO, Skinport, Steam |
| `ryc_3B.svg`          | Popyt i podaż oraz ceny dzień po dniu, 15.10–21.11.2025, okno jak w v18        |
| `ryc_3C.svg`          | Nowy, do aneksu: te same grupy do 17.12.2026 z zaznaczonymi zdarzeniami        |
| `wykresy_v18_styl.js` | Kod trzech wykresów do wklejenia, z dymkami                                    |
| `wolumen_chiny.py`    | Pobiera wolumen Youpin+BUFF i dzieli Covert na dwie grupy (wymaga Scale)       |

![Ryc. 2B](poprawki_v21/ryc_2B.svg)

![Ryc. 3B](poprawki_v21/ryc_3B.svg)

![Ryc. 3C](poprawki_v21/ryc_3C.svg)

**Jak wstawić:**
1. W skrypcie v21 usuń stare `renderEventT7Chart` (od linii 3245) i `renderAdAsAndCovertChart` (od 3407).
2. Wklej w ich miejsce całą zawartość `wykresy_v18_styl.js`.
3. Dla Ryc. 3C dodaj w aneksie `<div id="svg-covert-long"></div>` i wywołanie `renderCovertLongChart()` obok pozostałych.
4. Zmień podpisy:
   - **2B:** „Liczba transakcji, tydzień przed zmianą = 100. Tydzień 0 zaczyna się 16.07.2025. Odczyt z rys. 3, Sabzizadeh i in. (2026)” oraz zdanie z 2.5.
   - **3B:** „Rynek noży i rękawic po 22.10.2025. Mediana cen ofertowych (Youpin/BUFF163), 21.10.2025 = 100. Źródło: cs2.sh”.
5. Gdy zdobędziesz dane chińskie, wpisz 14 liczb w `youpinBuff`. Piąta linia pojawi się sama.

---

## 4. Pozostałe poprawki

### Krytyczne

#### 4.1. Siedmiodniowa blokada nie była nowością
- **Gdzie:** 261, 474, 527, 2541, 2547; scenariusz, slajd 2.
- **Problem:** blokada dalszego obrotu działała już od **2.10.2024**. Nowa była *odwracalność* wymian.
- **Wstaw:** „16.07.2025 wymiany stały się odwracalne przez 7 dni (sama blokada dalszego obrotu działała od 2.10.2024). CSFloat i MarketCSGO zaczęły wstrzymywać wypłaty na ok. 8 dni, co podniosło koszt płynności.”

#### 4.2. Pominięty wynik sprzeczny z tezą
- **Gdzie:** 480, 484, 528, 900, 1033.
- **Problem:** v20 pisze „obrót spadł trwalej niż ceny”. CSMarketCap, które sama cytuje, podaje, że wartość obrotu wróciła w tygodniu od 25.08.2025, czyli *przed* kapitalizacją.
- **Wstaw:** „Źródła się różnią. NET Institute: brak powrotu w 7 tygodni (CSFloat, MarketCSGO). CSMarketCap: wartość obrotu wróciła po 6 tygodniach, liczba transakcji po 8.”

#### 4.3. „CSFloat stracił 52,5% transakcji”
- **Gdzie:** 261, 447–448, 538, 899, 1033; scenariusz, slajd 2.
- **Problem:** to wynik modelu względem 2024 r. Surowy spadek to 36,3%. Na Ryc. 2B widać 71 na 100, więc ktoś o to zapyta.
- **Wstaw:** „−52,5% względem scenariusza bez zmiany (model DiD); w liczbach surowych −36,3%.”
- **Słownictwo:** „obrót” to wartość, „wolumen” to liczba transakcji.

#### 4.4. Slajd 3: efekt trade-upu i spadek rynku
- **Gdzie:** 251, 607, 672, 905; scenariusz, slajd 3.
- **Wstaw:** zdania z 2.1–2.3. Główna liczba to −43% względem Classified, −57% podaj jako spadek łączny.

| Względem Classified | 21.11.2025 | 21.01.2026 | 21.04.2026 | 17.12.2026 |
| ------------------- | ---------- | ---------- | ---------- | ---------- |
| Noże                | −41,1%     | −50,8%     | −48,5%     | **−43,3%** |
| Rękawice            | −41,7%     | −50,4%     | −53,4%     | **−56,0%** |
| Covert (wszystkie)  | +26,0%     | +19,2%     | +7,9%      | **+18,1%** |

### Istotne

| Nr   | Gdzie               | Problem                                                                                     | Poprawka                                                                                              |
| ---- | ------------------- | ------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| 4.5  | 946                 | Kryterium obalenia H2 złagodzono po poznaniu wyników: „statystycznie istotnej” → „wyraźnej” | Przywrócić „statystycznie istotnej” i dopisać „testu nie wykonano”                                    |
| 4.6  | 952                 | H3 ma obalać brak zmiany spreadu spot vs T+7, a spreadu nie zmierzono                       | Wynik H3 zapisać jak w 2.4                                                                            |
| 4.7  | 940                 | H1 obala dopiero kurs 1,00, a same opłaty dają 0,89–0,91                                    | „H1 obala mediana 0,89 lub wyższa, bo wtedy całe dyskonto tłumaczą opłaty”                            |
| 4.8  | 742, Ryc. 4A cz. II | Schemat przesuwa LM w lewo, choć Trade Protection nie zmienia sald                          | Zostawić LM, przesunąć tylko BP, dopisać „kierunku nie zweryfikowano”                                 |
| 4.9  | 652, 672            | AD-AS opisuje całą gospodarkę, a nie jeden segment                                          | „Popyt i podaż na rynku noży”. Nowa Ryc. 3B ma już D, S₀, S₁                                          |
| 4.10 | 251, 581, tab. 5B   | Classified raz są „nieobjęte zmianą”, a raz „służą do wytwarzania Covert”                   | „Nieobjęte *bezpośrednio*”. Jeśli ich popyt wzrósł, spadek noży jest zawyżony, a zysk Covert zaniżony |
| 4.11 | 689                 | „Cały rynek” to 13 663 z 40 404 pozycji, czyli 34%                                          | „Płynna część rynku (34% pozycji)”. Dodać, że 17,7% z nich nie ma premii ponad opłaty                 |

### Drobne

1. **611:** „15 274 dziennie” to szacunek cs2.sh dla 1 874 przedmiotów. Dopisać „szacunkowo”.
2. **454:** „bez istotnej zmiany” dotyczy próby wspólnej. W pełnej próbie jest istotny spadek o 6,5%.
3. **454:** część wzrostu wartości na Steam może wynikać z cen. Autorzy to zastrzegają.
4. **372:** „dolaryzacja podłogi” → „powiązanie podłogi z dolarem”.
5. **411:** bankowi centralnemu odpowiada emisja sald, a nie skrzynek.
6. **Baza M:** portfel Steam działa w całym sklepie, więc osobna „baza monetarna CS2” nie istnieje. Napisać to.
7. **2580:** kolumna USD używa innego kursu niż podłoga 0,12 zł. Stąd 0,033 zamiast 0,029 USD.
8. **Tytuł:** hipotezy dotyczą lat 2025–2026; z lat 2020–2024 jest tylko kapitalizacja.
9. **2722:** brak inicjałów autorów.
10. **Ryc. 3A:** etykiety „6,66 (26.10)” i „12.12.2026: 5,53” leżą daleko od punktów.
11. **Tab. 4A:** nagłówek zamienia symbol kursu na wielkie „E”.
12. **Czytelność:** 12 stron na 10 minut to za dużo. Zwiększyć podpisy i ukryć pasek „Pobierz / Drukuj” podczas pokazu.
13. **Żargon do przetłumaczenia:** „policy risk”, „mid-tier”, „forward guidance”, „offshore”, „lowest ask”.

### Kalendarium (Tab. A2.5)

| Data                   | Jak ma być                                                                 |
| ---------------------- | -------------------------------------------------------------------------- |
| **2.10.2024** (dodać)  | 7-dniowe ograniczenie dalszej wymiany i sprzedaży; start Armory            |
| 16.07.2025 (zmienić)   | Trade Protection: wymiany odwracalne przez 7 dni                           |
| 22.10.2025 (zmienić)   | Trade-up 5 × Covert → nóż/rękawice, *tylko z kolekcji, które je zawierają* |
| **25.02.2026** (dodać) | Pozew prokuratora generalnego stanu Nowy Jork przeciw Valve                |
| **11.03.2026** (dodać) | Kolekcja Dead Hand: 22 nowe rękawice, sprzedawane przez terminal           |
| VI 2026 (zmienić)      | Inny sposób liczenia czasu blokady (doniesienia, bez noty Valve)           |

---

## 5. Co zostaje bez zmian

Tych liczb nie ruszaj, zostały sprawdzone w poprzednim raporcie:
- **H1:** 75,96% (BUFF163), 75,73% (CSFloat), 78,84% (Youpin); premia 15,1–16,8%;
- **klin podatkowy:** 13,04% i 66,67%;
- **symulacja M:** 52,6 po 12 okresach;
- **kapitalizacja:** 10,41 → 10,07 → 6,66 mld USD, zgodnie z podanym źródłem;
- **zmiany cen z cs2.sh:** −41,0 / −56,8 / +26,3 / −10,0%. Liczby są dobre, zmienia się tylko ich opis.

---

## 6. Czego nadal nie wiadomo

| Pytanie                                       | Co by to rozstrzygnęło                                   |
| --------------------------------------------- | -------------------------------------------------------- |
| Czy handel przeniósł się na BUFF163 i Youpin? | Szacunek z cs2.sh (2.5)                                  |
| O ile zdrożał prawdziwy wsad?                 | `wolumen_chiny.py` z kluczem Scale                       |
| Ile spadku w 2026 r. to utrata zaufania?      | Tymi danymi się nie da. Zdarzenia nakładają się w czasie |
| Czy Coverty z Dead Hand dają nowe rękawice?   | Sprawdzenie w grze                                       |
| Poziom dyskonta H1                            | Nowy zrzut z datą i ceny transakcyjne zamiast ofert      |
| Dołek 6,66 mld USD                            | Eksport z Pricempire; dziś jest jedno źródło             |
| Podłoga 0,12 zł i minimum klina 11,61%        | Zrzut ekranu z wystawiania przedmiotu                    |

---

## 7. Pytania na obronie

1. **Siedmiodniowa blokada była już w 2024 roku. Co więc badacie?**
   „Odwracalność. Od 16.07.2025 sprzedający mógł cofnąć wymianę już po otrzymaniu pieniędzy, więc platformy wstrzymały wypłaty na ok. 8 dni.”
2. **−52,5% czy 71 na 100?**
   „Oba. Surowy spadek to średnio 36%. 52,5% liczy się względem wzrostu, którego spodziewano się na podstawie 2024 roku.”
3. **Gdzie jest BUFF163, największa platforma?**
   „Jej dane nie są publiczne, autorzy badania też jej nie mają. Część handlu mogła się tam przenieść, więc nie twierdzimy, że handel zniknął.”
4. **Czy trade-up zniszczył zaufanie do całego rynku?**
   „W październiku tak to wygląda: spadło wszystko. Potem jednak rynek odrobił straty i spadał dopiero od marca 2026. Zaufanie to możliwa przyczyna, ale jej nie zmierzyliśmy.”
5. **Czy każdy Covert to wsad?**
   „Nie, ok. jedna czwarta pozycji nie daje noża ani rękawic. Nasza mediana obejmuje wszystkie, więc prawdopodobnie zaniża wzrost wsadu.”
6. **Dlaczego rękawice spadły mocniej niż noże?**
   „Do marca 2026 spadały tak samo. Rozjechały się po wejściu 22 nowych rękawic Dead Hand, które z nimi konkurują.”
7. **Czy Classified to dobra grupa porównawcza?**
   „Nie idealna, bo służą do wytwarzania Covert. Lepszą drugą grupą byłyby Coverty, które nie dają noży.”
8. **Co obaliłoby H1?**
   „Kurs 0,89 lub wyższy, bo wtedy całe dyskonto tłumaczą opłaty. Zmierzyliśmy 0,76.”
9. **Po co IS-LM-BP bez stopy procentowej?**
   „To schemat kierunku zmian. Żadna liczba się na nim nie opiera.”

---

## 8. Kolejność prac

1. Slajd 2: 4.1–4.3 i nowa Ryc. 2B.
2. Slajd 3: 4.4 i nowa Ryc. 3B.
3. Slajd 5: 4.5–4.7.
4. Strona tytułowa, podsumowanie i scenariusz: te same zdania co na slajdach.
5. Kalendarium i Ryc. 3C w aneksie.
6. Modele (4.8, 4.9), reszta istotnych i drobne.
7. Równolegle: wiadomość do cs2.sh w sprawie danych Youpin+BUFF.

---

## 9. Jak to sprawdziłem

- **Ryc. 3B i 3C:** linie odczytane z wektorowego wykresu cs2.sh. We wszystkich 24 punktach z tabeli źródła różnica wynosi 0,0. Między zapisanymi punktami linii wartości są interpolowane.
- **Ryc. 2B:** odczyt z rysunku 3 w PDF. Zgadza się z tekstem pracy (44 / 47 / 48 i 71 / 67 / 87) z dokładnością do 1 punktu.
- **Podział Covert:** policzony na dwa sposoby na `cs2sh_full_market_raw.csv` i liście skrzynek z projektu CSGO-API; oba dały 379 i 124. Oba korzystają z tej samej listy skrzynek.
- **Wykresy w prezentacji:** podmienione w tymczasowej kopii v20, wyświetlają się poprawnie w Chromium. Dymków nie sprawdzałem ręcznie.
- **`wolumen_chiny.py`:** przetestowany tylko na sztucznych danych. Z prawdziwym API jeszcze nie działał.
- **Punkty 4.1–4.3, 4.5–4.11 i drobne:** przeniesione z poprzedniego raportu. Ponownie sprawdziłem źródła do 4.1–4.3 oraz treść Tab. 5B i A2.5.

### Źródła

- [Valve: noty aktualizacji (Steam News API)](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=730&count=500&maxlength=0&feeds=steam_community_announcements)
- [NET Institute WP 26-07: Safety as Strategy](https://www.netinst.org/Pethig_26-07.pdf)
- cs2.sh: [noże po trade-upie](https://cs2.sh/guides/cs2-knife-prices-trade-up-update), [nowe rękawice a stare](https://cs2.sh/guides/cs2-glove-prices-new-gloves), [spadek rynku w 2026](https://cs2.sh/guides/cs2-market-crash-2026), [zakres danych](https://cs2.sh/docs/archive-history), [limity klucza demo](https://cs2.sh/docs/using-the-api), [cennik](https://cs2.sh/pricing)
- [CSMarketCap: skutki Trade Protection](https://csmarketcap.com/blog/market-insights/valves-7-day-trade-lock-cut-cs2-trading-by-a-third-in-one-week) i [starszy tekst, którego nie cytować](https://csmarketcap.com/blog/market-insights/from-boom-to-bust-cs2s-trade-protection-impact)
- [EsportFire: dlaczego skiny tanieją](https://esportfire.com/article/why-are-cs2-skins-going-down-16102026)
- [CSGO-API: lista skrzynek i skinów](https://github.com/ByMykel/CSGO-API)
- [CSQAQ: dokumentacja danych o sprzedaży](https://docs.csqaq.com/api-187131821)
- Dead Hand w trade-upie: za ([CSDelta](https://csdelta.com/blog/5-profitable-cs2-knife-trade-ups-2026), [Winio](https://winio.ai/blog/articles/dead-hand-collection-in-cs2-all-skins-gloves-and-terminal-mechanics)), [przeciw](https://www.steamanalyst.com/guides/dead-hand-gloves)
