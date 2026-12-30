# Scenariusz wystąpienia (10 minut)

Do wydania v20. Czas łączny: ~10 minut. W nawiasach kwadratowych wskazówki, nie do czytania. Slajdy mają po dwie strony, a slajd 5 trzy: strzałka w prawo przełącza stronę, potem slajd.

## 0:00–0:50 | Wprowadzenie (Slajd 1)

„Dzień dobry. Przedstawiam analizę makroekonomiczną rynku przedmiotów w Counter-Strike 2 w latach 2020–2026. Ten rynek przypomina małą gospodarkę: ma emitenta, opłaty działające jak podatek, kurs równoległy i szoki podażowe. Postawiłem trzy falsyfikowalne hipotezy: H1 – segregacja walutowa, H2 – szok podażowy, H3 – tarcie rozliczeniowe. Dwie są zgodne z danymi, trzecia potwierdza się częściowo.”

## 0:50–2:30 | Slajd 1: architektura, quasi-izba walutowa, klin podatkowy

- „Portfel Steam to quasi-izba walutowa: sztywny parytet 1:1 do fiat, ale tylko w jedną stronę – wpłacić można, wypłacić nie.”
- „Valve łączy rolę banku centralnego i fiskusa: [wskaż KPI] 15% opłaty obrotowej – 5% Steam i 10% CS2 – to asymptotycznie 13,04% ceny brutto.”
- „[wskaż drugi KPI] Na podłodze 0,03 USD klin sięga 66,67%: sprzedawca dostaje jednego centa, a dwa centy zabierają opłaty.”
- „Ta opłata jest regresywna: na najtańszych przedmiotach zabiera dwie trzecie ceny, najmniej – 11,61% – przy 1,12 zł, a dalej ok. 13%.”
- [Opcjonalnie jedno zdanie o Hongkongu/Argentynie z boxu „Świat rzeczywisty”.]

## 2:30–4:30 | Slajd 2: baza pieniężna M i szok T+7

- „Bez kreacji kredytu baza M zależy od wpłat, opłat i wydatków: Mₜ₊₁ = Mₜ + ΔFₜ − τTₜ − Gₜ. Wykres to symulacja: gdy wpłaty pokrywają tylko połowę opłat, po 12 okresach zostaje 52,6 ze 100.”
- „16 lipca 2025 Valve wprowadziło Trade Protection: przedmiotu po wymianie nie można przekazać dalej przez 7 dni, a wymianę można w tym czasie cofnąć.”
- „[wskaż Ryc. 2B] Handel poza Steam spadł w tydzień poniżej połowy, a po sześciu tygodniach był na poziomie 67–87%. Według badania NET Institute CSFloat stracił 52,5% transakcji względem tych samych tygodni 2024 roku.”
- „Ceny wróciły szybciej: kapitalizacja spadła o 13% i odrobiła to do 1 września 2025. Hipoteza H3 potwierdza się więc częściowo.”

## 4:30–6:30 | Slajd 3: cykl majątkowy i szok Covert

- „[wskaż wykres kapitalizacji] Szczyt to 10,41 mld USD, 16 października 2025.”
- „22 października Valve rozszerzyło trade-up: pięć skinów Covert można wymienić na nóż lub rękawice.”
- „[wskaż Ryc. 3B] Na próbie 1 670 noży mediana ceny była po miesiącu o 41% niższa, a w grudniu 2026 o 57%. Wsad Covert zyskał po miesiącu 26%. Dziś jest 10% poniżej ceny wyjściowej, ale skiny nieobjęte zmianą straciły 24%. H2 jest zgodna z danymi.”
- „Kapitalizacja spadła w cztery dni z 10,07 do 6,66 mld USD, o 34%, i do grudnia prawie to odrobiła. Noże i rękawice jednak nie odrobiły.”

## 6:30–8:30 | Slajd 4: H1 i model otwartej gospodarki

- „Hipoteza H1: skoro nie ma cash-outu, a opłaty są wysokie, saldo Steam powinno być wyceniane taniej na rynkach równoległych.”
- „[wskaż KPI] Na próbie 13 663 płynnych aktywów mediana BUFF163/SCM wynosi 75,96%, CSFloat/SCM 75,73%, a w segmencie 100–1000 USD tylko 69,02%. To dyskonto 24–31%.”
- „Same opłaty uzasadniałyby kurs 89–91%. Kurs wynosi 76%, więc zostaje 15–17% premii: głównie za wymienialność na gotówkę, ale też za ryzyko i blokady.”
- „Powyżej ok. 1 800 USD 77 z 78 aktywów nie ma oferty na Steam. To skutek limitu, a nie wyboru sprzedających.”
- „[wskaż model] Model IS-LM-BP to schemat: blokada T+7 zmniejsza płynność i podnosi wymaganą premię. Osie nie mają zmierzonych wartości.”

## 8:30–9:45 | Slajd 5: synteza i falsyfikacja

- „H1 i H2 są zgodne z danymi, H3 potwierdza się częściowo: ceny wróciły, obrót poza Steam nie wrócił w ciągu 7 tygodni.”
- „[wskaż Tab. 5B] Każda hipoteza ma zapisany warunek obalenia – zgodnie z Popperem. Największe ograniczenie: H1 i H2 opierają się na cenach ofertowych, a H2 wymaga jeszcze formalnej estymacji DiD.”
- „Wniosek: dane są zgodne z tezą, że brak wymienialności sprzyja powstaniu rynku równoległego. Jedno studium przypadku nie dowodzi, że to nieuniknione.”

## 9:45–10:00 | Zamknięcie

„Dziękuję – chętnie odpowiem na pytania o metodologię, dane albo model.”

---

## Pytania, które mogą paść (i krótkie odpowiedzi)

1. **Dlaczego dyskonto nie wynosi dokładnie tyle, ile różnica opłat?** Opłaty tłumaczą 8,9–10,8% z 24,27%. Reszta to wymienialność na fiat, ryzyko kontrahenta, blokady czasowe i to, że porównujemy oferty, a nie transakcje.
2. **Skąd 0,12 zł podłogi?** To regionalna cena Valve: $0,03 przy kursie ~4,1 PLN/USD (NBP 11.12.2026: 4,1325). Przy kursie z 05.12.2025 (3,6313) byłoby ~0,11 zł.
3. **Jak udowodnić, że spadek noży to skutek aktualizacji?** Zgadza się data, kierunek i skala, a skiny Classified, których zmiana nie dotyczyła, wróciły po miesiącu do +0,2%. Podaż noży i rękawic przyspieszyła z 2 258 do 15 274 sztuk dziennie. Formalne DiD to dalsze badania.
4. **Czy to naprawdę „makroekonomia"?** Tak – badamy agregaty: bazę monetarną, kurs, kapitalizację, cykl; nie pojedynczego gracza.
5. **Co z danymi Pricempire?** To estymacja. Po październiku 2025 przeliczono historię: wtedy podawano szczyt 6,06 i dołek ok. 3,5 mld USD, dziś 10,41 i 6,66. Drugi tracker, CSMarketCap, ma jeszcze inne wartości.
6. **Dlaczego odczyt z grudnia 2026 w aneksie (0,79–0,89) różni się od 0,76?** To tylko 4 pozycje, które w zrzucie miały 0,64–0,74. Dyskonto mogło się zmniejszyć albo różni się pomiar; tego nie rozstrzygamy.
7. **Dlaczego nie używacie własnych cen noży ze Steam?** Steam nie przyjmuje ofert powyżej ok. 1 800 USD, więc przed zmianą trafiały tam tylko najtańsze egzemplarze. Nasz indeks Karambita wzrósł, choć na CSFloat jego cena spadła o 46%.
