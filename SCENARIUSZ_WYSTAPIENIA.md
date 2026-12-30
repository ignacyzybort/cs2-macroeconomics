# Scenariusz wystąpienia (10 minut)

Do wydania v23. Czas łączny: ~10 minut. W nawiasach kwadratowych wskazówki, nie do czytania. Każdy slajd ma dwie strony: strzałka w prawo przełącza stronę, potem slajd.

## 0:00–0:50 | Wprowadzenie (Slajd 1)

„Dzień dobry. Przedstawiamy analizę makroekonomiczną rynku przedmiotów w Counter-Strike 2 w latach 2020–2026. Ten rynek przypomina małą gospodarkę: ma emitenta, opłaty działające jak podatek, kurs równoległy i szoki podażowe. Postawiliśmy trzy falsyfikowalne hipotezy: H1 – segregacja walutowa, H2 – szok podażowy, H3 – tarcie rozliczeniowe. H1 jest zgodna z danymi, w H2 zgadza się kierunek, a H3 pozostaje nierozstrzygnięta.”

## 0:50–2:30 | Slajd 1: architektura, quasi-izba walutowa, klin podatkowy

- „Portfel Steam to quasi-izba walutowa: sztywny parytet 1:1 do fiat, ale tylko w jedną stronę – wpłacić można, wypłacić nie.”
- „Valve łączy rolę banku centralnego i fiskusa: [wskaż KPI] 15% opłaty obrotowej – 5% Steam i 10% CS2 – to asymptotycznie 13,04% ceny brutto.”
- „[wskaż drugi KPI] Na podłodze 0,03 USD klin sięga 66,67%: sprzedawca dostaje jednego centa, a dwa centy zabierają opłaty.”
- „Ta opłata jest regresywna: na najtańszych przedmiotach zabiera dwie trzecie ceny, najmniej – 11,61% – przy 1,12 zł, a dalej ok. 13%.”
- [Opcjonalnie jedno zdanie o Hongkongu/Argentynie z boxu „Świat rzeczywisty”.]

## 2:30–4:30 | Slajd 2: baza pieniężna M i szok T+7

- „Bez kreacji kredytu baza M zależy od wpłat, opłat i wydatków: Mₜ₊₁ = Mₜ + ΔFₜ − τTₜ − Gₜ. Wykres to symulacja: gdy wpłaty pokrywają tylko połowę opłat, po 12 okresach zostaje 52,6 ze 100. To uproszczenie, bo portfel Steam działa w całym sklepie, nie tylko w CS2.”
- „16 lipca 2025 Valve wprowadziło Trade Protection: przez 7 dni wymianę można cofnąć. Sama blokada dalszego obrotu działała już od października 2024. Nowa jest odwracalność, przez którą platformy zaczęły wstrzymywać wypłaty na ok. 8 dni.”
- „[wskaż Ryc. 2B] Handel poza Steam spadł w tydzień poniżej połowy, a po sześciu tygodniach był na poziomie 67–87%. Według NET Institute CSFloat stracił 52,5% transakcji względem scenariusza bez zmiany, a w liczbach surowych 36%. Nie ma tu BUFF163 i Youpin, bo te platformy nie publikują danych o sprzedaży.”
- „Źródła różnią się co do powrotu handlu: NET Institute nie widzi go w 7 tygodni, CSMarketCap widzi po 6–8. Kapitalizacja spadła o 13% i wróciła 1 września, ale to cena razy liczba sztuk. Hipoteza H3 pozostaje więc nierozstrzygnięta: potwierdziliśmy spadek wolumenu, ale cen nie zmierzyliśmy.”

## 4:30–6:30 | Slajd 3: cykl majątkowy i szok Covert

- „[wskaż wykres kapitalizacji] Szczyt według Pricempire to 10,41 mld USD, 16 października 2025.”
- „22 października Valve rozszerzyło trade-up: pięć skinów Covert można wymienić na nóż lub rękawice, ale tylko z kolekcji, które je zawierają.”
- „[wskaż Ryc. 3B] Noże potaniały w dwa dni o 63%, a w grudniu 2026 były o 57% tańsze niż przed zmianą. Względem skinów Classified straciły 43% i to jest nasza główna liczba. Reszta to spadek całego rynku. Mogła się do niego przyczynić utrata zaufania po trade-upie, ale tego nie zmierzyliśmy.”
- „Skiny Covert zyskały po miesiącu 26%. Ok. jedna czwarta z nich nie nadaje się na wsad, więc wzrost samego wsadu był prawdopodobnie większy. Kierunek H2 zgadza się z danymi, testu istotności nie wykonaliśmy.”
- [Opcjonalnie] „Rękawice taniały tak samo jak noże do 11 marca 2026, gdy weszły 22 nowe z kolekcji Dead Hand. Potem taniały wyraźnie mocniej.”

## 6:30–8:30 | Slajd 4: H1 i model otwartej gospodarki

- „Hipoteza H1: skoro nie ma cash-outu, a opłaty są wysokie, saldo Steam powinno być wyceniane taniej na rynkach równoległych.”
- „[wskaż KPI] Na płynnej części rynku, 13 495 pozycjach z 29 grudnia 2026, mediana BUFF163/SCM i CSFloat/SCM wynosi 81%, na Youpin 85%, a w segmencie 100–1000 USD 75%. To dyskonto 15–25%.”
- „Sprawdziliśmy to na cenach faktycznych sprzedaży z 30 dni: wychodzi 80%, czyli prawie tyle samo.”
- „Same opłaty uzasadniałyby kurs 89–91%. Kurs wynosi 81%, więc na CSFloat zostaje 9–11% premii, a na Youpin, gdzie opłaty są niższe, ok. 4%: prawdopodobnie głównie za wymienialność na gotówkę, ale też za ryzyko i blokady.”
- „[wskaż ostatni słupek Ryc. 4A] Powyżej ok. 1 800 USD 89 z 90 aktywów nie ma oferty na Steam. To skutek limitu, a nie wyboru sprzedających.”
- „[wskaż model] Model IS-LM-BP to schemat: Trade Protection nie zmienia sald, tylko podnosi wymaganą premię, więc przesuwa się sama krzywa BP. Tego kierunku nie zweryfikowaliśmy.”

## 8:30–9:45 | Slajd 5: synteza i falsyfikacja

- „H1 jest zgodna z danymi. W H2 zgadza się kierunek. H3 jest nierozstrzygnięta: wolumen poza Steam spadł, ale czy spadek cen był przejściowy, nie wiemy.”
- „[wskaż Tab. 5B] Każda hipoteza ma zapisany warunek obalenia – zgodnie z Popperem. Największe ograniczenie: H2 opiera się na cenach ofertowych, H1 sprawdziliśmy na sprzedażach tylko dla 212 przedmiotów, a dla H2 nie wykonaliśmy testu istotności.”
- „Wniosek: dane są zgodne z tezą, że brak wymienialności sprzyja powstaniu rynku równoległego. Jedno studium przypadku nie dowodzi, że to nieuniknione.”

## 9:45–10:00 | Zamknięcie

„Dziękuję – chętnie odpowiem na pytania o metodologię, dane albo model.”

---

## Pytania, które mogą paść (i krótkie odpowiedzi)

1. **Siedmiodniowa blokada była już w 2024 roku. Co więc badacie?** Odwracalność. Od 16.07.2025 wymianę można cofnąć już po zapłacie, więc platformy wstrzymały wypłaty na ok. 8 dni.
2. **−52,5% czy 71 na 100?** Oba. Surowy spadek to średnio 36%. 52,5% liczy się względem wzrostu, którego spodziewano się na podstawie 2024 roku.
3. **Gdzie jest BUFF163, największa platforma?** Nie publikuje danych o sprzedaży i autorzy badania też ich nie mają. Szacunek sprzedaje cs2.sh, ale nie mieliśmy do niego dostępu dla 2025 roku. To duży brak: w grudniu 2026 BUFF163 i Youpin miały razem ok. 6 razy więcej sprzedaży niż CSFloat (szacunek cs2.sh, próba 320 przedmiotów). Część handlu mogła się tam przenieść, więc nie twierdzimy, że handel zniknął.
4. **Czy trade-up zniszczył zaufanie do całego rynku?** W październiku tak to wygląda: spadło wszystko. Potem rynek odrobił straty, a trwały spadek zaczął się dopiero w marcu 2026. Zaufanie to możliwa przyczyna, ale jej nie zmierzyliśmy.
5. **Jak udowodnić, że spadek noży to skutek aktualizacji?** Zgadza się data, kierunek i skala: względem Classified −43%. Podaż noży i rękawic przyspieszyła szacunkowo z 2 258 do 15 274 sztuk dziennie. Formalnego testu istotności nie wykonaliśmy. Opisowy test placebo na koszykach ze Steam (Tab. A2.4) pokazuje wyraźny spadek noży 24.10 i wyraźny wzrost Covert po miesiącu. Dla noży po miesiącu efektu nie widać, ale ten koszyk zniekształca limit ceny Steam.
6. **Czy każdy Covert to wsad?** Nie, ok. jedna czwarta pozycji nie daje noża ani rękawic. Nasza mediana obejmuje wszystkie, więc prawdopodobnie zaniża wzrost wsadu.
7. **Dlaczego rękawice spadły mocniej niż noże?** Do marca 2026 spadały tak samo. Rozjechały się po wejściu 22 nowych rękawic Dead Hand, które z nimi konkurują (Ryc. 3C).
8. **Czy Classified to dobra grupa porównawcza?** Nie idealna, bo służą do wytwarzania Covert. Jeśli ich popyt przez to wzrósł, spadek noży jest zawyżony, a zysk Covert zaniżony. Lepszą drugą grupą byłyby Coverty, które nie dają noży.
9. **Co obaliłoby H1?** Kurs 0,89 lub wyższy, bo wtedy całe dyskonto tłumaczą opłaty. Zmierzyliśmy 0,81 na ofertach i 0,80 na sprzedażach. 28% pozycji ma jednak kurs co najmniej 0,89.
10. **Dlaczego dyskonto nie wynosi dokładnie tyle, ile różnica opłat?** Opłaty tłumaczą 8,9–10,8% z 18,92%. Reszta to wymienialność na fiat, ryzyko kontrahenta i blokady czasowe.
11. **Po co IS-LM-BP bez stopy procentowej?** To schemat kierunku zmian. Żadna liczba się na nim nie opiera.
12. **Skąd 0,12 zł podłogi?** To $0,03 przy kursie ~4,1 PLN/USD (NBP 11.12.2026: 4,1325). Przy kursie z 05.12.2025 (3,6313) byłoby ~0,11 zł.
13. **Co z danymi Pricempire?** To estymacja. Po październiku 2025 przeliczono historię: wtedy podawano szczyt 6,06 i dołek ok. 3,5 mld USD, dziś 10,41 i 6,66. Drugi tracker, CSMarketCap, ma inne wartości, a jego szczyt przypada dopiero na marzec 2026 (8,71 mld).
14. **Wcześniejsza wersja podawała dyskonto 24%, a teraz 19%. Dlaczego?** Poprzedni zrzut nie miał daty. Nowy jest z 29.12.2026 i zgadza się z cenami sprzedaży. Na tych samych 12 527 przedmiotach kurs wzrósł z 0,76 do 0,81, bo oferty na Steam staniały o ok. 5,5%, a na CSFloat nie. Przyczyny nie znamy. Oba wyniki są poniżej progu 0,89.
15. **Dlaczego nie używacie własnych cen noży ze Steam?** Steam nie przyjmuje ofert powyżej ok. 1 800 USD, więc przed zmianą trafiały tam tylko najtańsze egzemplarze. Nasz indeks Karambita wzrósł, choć na CSFloat jego cena spadła o 46%.
16. **Czy to naprawdę „makroekonomia”?** Tak – badamy agregaty: bazę monetarną, kurs, kapitalizację i cykl, a nie pojedynczego gracza.
17. **Dlaczego H3 jest nierozstrzygnięta, skoro wolumen spadł?** Zapisaliśmy, że H3 obala trwały spadek cen albo brak zmiany spreadu spot vs T+7. Żadnej z tych rzeczy nie zmierzyliśmy. Spadek wolumenu pasuje do hipotezy, ale jej nie sprawdza.
18. **Dlaczego na Youpin dyskonto jest mniejsze?** Nie wiemy. Kurs wynosi tam 0,85. Youpin pobiera tylko 1%, więc jego próg to 0,88, a premia ok. 3,7%. Wynik nadal jest zgodny z H1, ale margines jest mały.
19. **Dane są z zimowej wyprzedaży Steam. Czy to nie zniekształca wyniku?** Sprawdziliśmy to na cenach sprzedaży 152 przedmiotów: kurs wynosił 0,80 przed wyprzedażą i 0,82 w jej trakcie. Oba wyniki są poniżej progu 0,89.
