# Scenariusz wystąpienia (10 minut)

Do obu edycji v18. Czas łączny: ~9:50. W nawiasach kwadratowych wskazówki, nie do czytania.

## 0:00–0:50 | Wprowadzenie (Slajd 1)

„Dzień dobry. Przedstawiam analizę makroekonomiczną rynku przedmiotów w Counter-Strike 2 w latach 2020–2026. Teza: to zamknięty system monetarny – z bankiem centralnym, podatkiem, kursem równoległym i szokami podażowymi – który można badać jak gospodarkę narodową. Postawiłem trzy falsyfikowalne hipotezy: H1 – segregacja walutowa, H2 – szok podażowy, H3 – tarcie rozliczeniowe.”

## 0:50–2:30 | Slajd 1: architektura, Currency Board, klin podatkowy

- „Portfel Steam to izba walutowa: sztywny parytet 1:1 do fiat, ale wymiana tylko w jedną stronę – wpłacić można, wypłacić nie.”
- „Valve łączy rolę banku centralnego i fiskusa: [wskaż KPI] 15% opłaty obrotowej – 5% Steam i 10% CS2 – to asymptotycznie 13,04% ceny brutto.”
- „[wskaż drugi KPI] Na podłodze 0,03 USD klin sięga 66,67%: sprzedawca dostaje jednego centa, a dwa centy zabierają opłaty.”
- „To podatek regresywny – jego ciężar spada wraz z ceną, dlatego najtańsze dobra praktycznie wypadają z rynku.”
- [Opcjonalnie jedno zdanie o Hongkongu/Argentynie z boxu „Świat rzeczywisty”.]

## 2:30–4:30 | Slajd 2: baza pieniężna M i szok T+7

- „Bez kreacji kredytu baza M to salda plus wpłaty fiat: Mₜ₊₁ = Mₜ + ΔFₜ − τTₜ. Podatek bezpowrotnie drenuje saldo – jak «studnia».”
- „16 lipca 2025 Valve wprowadziło Trade Protection: przedmiot po wymianie jest zablokowany na 7 dni, a poprzedni właściciel może ją odwrócić.”
- „[wskaż KPI] Koszyk noży i rękawic spadł do 93,14 pkt – minus 6,86% – ale już cztery dni później odbił do 105,01 pkt. To był szok frykcyjny, nie trwały.”
- „Niezależna analiza rynku potwierdza: sprzedaż −36%, obrót −32% w pierwszym tygodniu, kapitalizacja −13% w 11 dni i pełne odrobienie strat do września 2025.”

## 4:30–6:30 | Slajd 3: cykl majątkowy i szok Covert

- „[wskaż wykres kapitalizacji] Szczyt to około 10,40 mld USD w połowie października 2025 – po roku szybkiego wzrostu.”
- „22 października Valve rozszerzyło trade-up: pięć skinów Covert można wymienić na nóż lub rękawice.”
- „[wskaż KPI] W 72 godziny noże i rękawice spadły o 45,68%, do 54,32 pkt, a wsad produkcyjny Covert wystrzelił do 250,50 pkt. Relacja wynosi 2,42× – to trwała rewaluacja cen relatywnych.”
- „Kapitalizacja całego rynku spadła o 24,2% od szczytu, do 7,89 mld USD 31 października. Grupa kontrolna też spadła – to zarażenie płynnościowe, nie tylko mechanika kontraktu.”

## 6:30–8:30 | Slajd 4: H1 i model otwartej gospodarki

- „Hipoteza H1: skoro nie ma cash-outu, a podatek i opłaty są wysokie, saldo Steam musi być wyceniane taniej na rynkach równoległych.”
- „[wskaż KPI] Na próbie 13 663 płynnych aktywów mediana BUFF163/SCM wynosi 75,96%, CSFloat/SCM 75,73%, a w segmencie 100–1000 USD tylko 69,02%. To dyskonto 24–31%.”
- „Z tego 8,5–10,5 p.p. wyjaśniają różnice opłat, a pozostałe – czysta premia za wymienialność na fiat – to prawo Greshama w praktyce.”
- „Powyżej limitu oferty SCM 1 800 USD aż 98,7% aktywów handluje poza rynkiem oficjalnym.”
- „[wskaż model] W otwartym IS-LM-BP blokada T+7 obraca krzywą BP i podnosi wymaganą premię płynności z 5,85% do 6,57%.”

## 8:30–9:45 | Slajd 5: synteza i falsyfikacja

- „H1, H2 i H3 mają spójne dowody: przekrój rynku, szeregi dzienne i kapitalizację.”
- „[wskaż Tab. 5B] Każda hipoteza ma zapisany warunek obalenia – zgodnie z Popperem. Największe ograniczenie: H1 porównuje najniższe oferty, nie ceny transakcyjne, a H2 wymaga jeszcze estymacji DiD.”
- „Wynik dla teorii: zamknięty ekosystem bez reguły podażowej i bez wymienialności jednostki rozrachunkowej nieuchronnie wykształca równoległy rynek walutowy.”

## 9:45–10:00 | Zamknięcie

„Dziękuję – chętnie odpowiem na pytania o metodologię, dane albo model.”

---

## Pytania, które mogą paść (i krótkie odpowiedzi)

1. **Dlaczego dyskonto nie wynosi dokładnie tyle, ile różnica opłat?** Bo dochodzi premia za płynność i wymienialność na fiat – nie da się kupić dowolnego aktywa za saldo Steam.
2. **Skąd 0,12 zł podłogi?** To regionalna cena Valve: $0,03 przy kursie ~4,1 PLN/USD (NBP 11.12.2026: 4,1325). Przy kursie z 05.12.2025 (3,6313) byłoby ~0,11 zł.
3. **Jak udowodnić, że spadek noży to skutek aktualizacji?** Data (22.10.2025, oficjalne noty), kierunek (podaż wzrosła), kontrast z wsadem Covert (cena wzrosła) i grupa kontrolna. Pełne DiD to propozycja dalszych badań.
4. **Czy to naprawdę „makroekonomia"?** Tak – badamy agregaty: bazę monetarną, kurs, kapitalizację, cykl; nie pojedynczego gracza.
5. **Co z danymi Pricempire?** To estymacja podaży, nie audyt – dlatego podaję odczyt i datę, a nie jedną „prawdziwą" liczbę.
