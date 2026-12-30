# Raport v24: co poprawiają dane OpenSkin, a czego nie da się sprawdzić

Data: 30.12.2026. Punkt wyjścia: prezentacja v23. Raport podaje gotowe zdania do v24; **prezentacja v24 już powstała** według rozdziału 5. Wykresy mają w niej numery: Ryc. H1 = 4B, Ryc. H2 = 3D, Ryc. H3 = 2C. Numery linii dotyczą pliku `makroekonomia_wirtualnej_gospodarki_cs2_2020_2026_v23_macro.html`.

## 1. Najważniejsze

1. **H1 jest mocniejsza, ale trzeba zmienić liczbę.** Dyskonto salda Steam nie jest stałe. Od lipca do grudnia 2026 wynosiło na CSFloat od 19 do 31%. „Ok. 19%” to najniższy poziom z tego okresu, a nie typowy.
2. **H2 ma wreszcie test istotności, ale tylko dla wsadu.** Coverty, z których da się zrobić nóż lub rękawice, zdrożały po miesiącu 2,2 raza bardziej niż Classified (p = 0,0001). Dotyczy to tanich i średnich skinów. Powyżej 200 USD efektu nie widać.
3. **H3 zostaje nierozstrzygnięta.** Sami potwierdziliśmy jednak, że wartość handlu na Steam wzrosła o 17–21%, czyli podobnie jak w badaniu NET Institute (18–24%).
4. **Stary zrzut ma już datę: 17.11.2026.** v23 pisała „bez zapisanej daty”.
5. **Nie wszystko da się sprawdzić.** Listę luk zawiera rozdział 6. „100% poprawna” prezentacja to taka, która te luki nazywa.

| Hipoteza            | Ocena w v23                | Proponowana ocena w v24                    |
| ------------------- | -------------------------- | ------------------------------------------ |
| H1                  | zgodna z danymi            | **zgodna z danymi, w każdym z 6 miesięcy** |
| H2, wsad            | kierunek zgodny, bez testu | **zgodna z danymi, istotna statystycznie** |
| H2, noże i rękawice | kierunek zgodny, bez testu | bez zmian: tylko dane cs2.sh, bez testu    |
| H3                  | nierozstrzygnięta          | bez zmian                                  |

## 2. H1: dyskonto w czasie

![Ryc. H1](poprawki_v24/ryc_H1.svg)

Kurs to cena poza Steam podzielona przez cenę sprzedaży na Steam. Tabela pokazuje próbę A, czyli przedmioty z Aneksu A1. W nawiasach jest 95% przedział.

| 2026                                 | CSFloat             | Youpin              | BUFF163             |
| ------------------------------------ | ------------------- | ------------------- | ------------------- |
| VII                                  | 0,707 (0,698–0,721) | 0,716 (0,706–0,727) | 0,708 (0,700–0,721) |
| VIII                                 | 0,689 (0,682–0,700) | 0,689 (0,678–0,701) | 0,687 (0,679–0,694) |
| IX                                   | 0,739 (0,729–0,750) | 0,736 (0,725–0,747) | 0,731 (0,720–0,739) |
| X                                    | 0,773 (0,764–0,785) | 0,767 (0,754–0,782) | 0,761 (0,752–0,771) |
| XI                                   | 0,788 (0,775–0,801) | 0,791 (0,775–0,812) | 0,773 (0,758–0,791) |
| XII                                  | 0,807 (0,796–0,821) | 0,839 (0,817–0,855) | 0,825 (0,811–0,842) |
| **Próg z samych opłat**              | **0,892**           | **0,878**           | **0,892**           |
| **Premia ponad opłaty (obie próby)** | **9–23%**           | **4–22%**           | **7–23%**           |

- **Warunek obalenia nie zaszedł ani razu.** Żaden dzień nie sięgnął progu: 174 dni dla CSFloat, po 173 dla Youpin i BUFF163.
- **Druga próba daje to samo.** 500 innych przedmiotów: CSFloat 0,690–0,809, Youpin 0,690–0,847, BUFF163 0,685–0,829.
- **Ile przedmiotów naprawdę weszło:** tylko te, które mają obie ceny w co najmniej 120 dniach. Z 320 zostało 171 (Youpin i BUFF163: 165), a z 500 zostało 278 (269).
- **Skąd zmiana kursu?** Od sierpnia do końca grudnia ceny na Steam spadły o 28–29%, na CSFloat o 15–16%, na BUFF163 o 14%, a na Youpin o 12%. Dlaczego Steam spadł mocniej, nie wiemy.
- **Oba źródła się zgadzają.** 29.12 mediana ilorazu cen OpenSkin i cs2.sh wynosi 1,000 na CSFloat, Youpin i BUFF163.
- **Ceny sprzedaży CSFloat.** Na 6 659 pojedynczych sprzedażach kurs wynosi 0,801 wobec 0,805 w dotychczasowej metodzie. Bez egzemplarzy z naklejkami, brelokami i najniższym zużyciem spada do 0,789 (86 przedmiotów). Obawa z Aneksu A1, że nietypowe sztuki zawyżają cenę, jest słuszna, ale efekt to ok. 0,5%, a przedział sięga zera.

**Ograniczenia:**
- To ceny ofert poza Steam i ceny sprzedaży na Steam. Tak liczony kurs był 29.12 o 0,03–0,05 wyższy niż z samych ofert, więc test jest dla H1 surowszy.
- Próby wybrano z przedmiotów płynnych w grudniu 2026 i często sprzedawanych na Steam.
- 31.07 Youpin i BUFF163 spadły na jeden dzień do ok. 0,64–0,65, a CSFloat nie. Przyczyny nie znamy, więc podajemy mediany miesięcy, a nie minimum dnia.
- Brakuje 8 dni danych Steam: 15–20, 25 i 28 grudnia, czyli także początku zimowej wyprzedaży.

## 3. H2: czy trade-up podniósł ceny wsadu

![Ryc. H2](poprawki_v24/ryc_H2.svg)

Zmiana ceny sprzedaży na Steam: tydzień przed 22.10.2025 wobec 18–24.11.2025.

| Grupa                      | Skiny | Zmiana    | 95% przedział |
| -------------------------- | ----- | --------- | ------------- |
| Covert, nadaje się na wsad | 79    | **+154%** | +86% do +299% |
| Covert, nie nadaje się     | 10    | −13%      | −18% do −7%   |
| Classified                 | 152   | +15%      | +3% do +32%   |

- **Wsad wobec Classified:** 2,21 raza więcej, p = 0,0001. Przy porównaniu skinów o podobnej cenie: 2,86 raza, p = 0,0001.
- **Okresy sprzed trade-upu:** ta sama miara dla 471 innych dni mieści się między −4,5% a +7,0%, choć w tym czasie weszły dwie inne zmiany Valve (2.10.2024 i 16.07.2025). Żaden okres nie zbliżył się do +121%.
- **Wsad wobec innych Covertów: wynik słabszy.** Bez podziału na ceny p = 0,03, w przedziałach ceny p = 0,11. Tych skinów jest tylko 10, więc nie opierajcie na nich wniosku.

**Efekt zależy od ceny:**

| Cena przed zmianą | Wsad    | Classified |
| ----------------- | ------- | ---------- |
| do 10 USD         | +1 750% | +68%       |
| 10–50 USD         | +206%   | 0%         |
| 50–200 USD        | +17%    | −13%       |
| powyżej 200 USD   | −11%    | −13%       |

To zgodne z teorią arbitrażu: do trade-upu nadaje się każdy taki Covert, więc gracze wykupują najtańsze, a drogie nie mają powodu drożeć.

**Dlaczego nie +26,3%, jak w v23?** Liczba z cs2.sh obejmuje wszystkie Coverty i ceny poza Steam. U nas brakuje 120 z 503 pozycji, głównie drogich (mediana 621 USD wobec 75 USD). To tłumaczy większość różnicy, ale nie całą: nawet gdyby wszystkie brakujące zdrożały słabo, nie wystarczyłoby to do +26,3%. Podajcie obie liczby i to zastrzeżenie.

**Później:** wsad względem Classified był 1,96 raza droższy w I 2026, 2,03 w IV i 2,30 w połowie XII. Efekt nie zniknął.

**Czego ten test nie obejmuje:** noży i rękawic. Na Steam zniekształca je limit ok. 1 800 USD, a poza Steam OpenSkin nie ma cen z 2025 r.

## 4. H3: czy handel przeszedł na Steam

![Ryc. H3](poprawki_v24/ryc_H3.svg)

Siedem tygodni po Trade Protection wobec siedmiu przed, w porównaniu z tymi samymi tygodniami 2024 r.

| Próba                            | Wartość sprzedaży   | Liczba transakcji                                     |
| -------------------------------- | ------------------- | ----------------------------------------------------- |
| 1 025 skinów Covert i Classified | **+21%** (18 do 25) | +10% (8 do 12)                                        |
| 661 losowych przedmiotów         | **+17%** (10 do 27) | +5% (−2 do 15), nieistotne                            |
| NET Institute                    | +18–24%             | bez istotnej zmiany w próbie wspólnej, −6,5% w pełnej |

- **Co to daje:** niezależne potwierdzenie jednej liczby z v23 na innych danych.
- **Czego nie daje:** nie wiemy, skąd przyszedł ten handel, i nie znamy cen poza Steam. Część wzrostu wartości to wyższe ceny.
- **Uwaga:** w próbie losowej wartość rosła już przed zmianą, więc wynik dla Covert i Classified jest pewniejszy.

## 5. Co zmienić w prezentacji

| Linie v23           | Teraz                                                                                    | Tekst do v24                                                                                                                                                           |
| ------------------- | ---------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 247 (tytułowa, H1)  | „dyskontem salda Steam (e∥ ≈ 0,81…)”, „9,1–11,0% premii na CSFloat i ok. 3,7% na Youpin” | „W II połowie 2026 kurs na CSFloat wahał się od 0,69 do 0,81 (29.12: 0,81). **Wynik: zgodna z danymi** – w każdym miesiącu poniżej progu 0,89, który tłumaczą opłaty.” |
| 257 (tytułowa, H2)  | „kierunek zgodny z danymi… Testu istotności nie wykonano”                                | „**Wynik: zgodna z danymi dla wsadu** (2,2 raza względem Classified, p = 0,0001). Dla noży i rękawic kierunek jest zgodny, testu nie było.”                            |
| 459 (slajd 2)       | „+18–24%”                                                                                | dopisać: „Własne sprawdzenie na innych danych: +17% i +21%”                                                                                                            |
| 586, 617 (slajd 3)  | „Covert (467) +26,3%”, „Testu istotności nie wykonano”                                   | „Wsad na Steam: +154%, Classified: +15% (p = 0,0001). Zdrożały głównie skiny do 200 USD. Wszystkie Coverty poza Steam: +26,3% (cs2.sh).”                               |
| 825 (slajd 4)       | „wcześniejszy zrzut dawał 0,757”                                                         | „Poziom się zmienia: 0,69 w VIII, 0,81 w XII 2026 (Ryc. H1).”                                                                                                          |
| 853, 1041 (notatki) | „dyskontem ok. 19%”                                                                      | „dyskontem od 19 do 31% w II połowie 2026 r.”                                                                                                                          |
| 950 (Tab. 5B, H1)   | „Potrzebny dłuższy panel cen sprzedaży”                                                  | „Panel 6 miesięcy: żaden dzień nie osiągnął progu. Oferty poza Steam, sprzedaże na Steam.”                                                                             |
| 955 (Tab. 5B, H2)   | „formalnego testu istotności nie wykonano”                                               | „Wsad: różnica istotna (p = 0,0001; 0 z 471 okresów placebo sprzed trade-upu). Noże i rękawice: bez testu.”                                                            |
| 1085 (Aneks A1)     | średnie dzienne „mogą zawyżać egzemplarze z rzadkim zużyciem lub naklejkami”             | dopisać: „Sprawdzone na 6 659 pojedynczych sprzedażach: efekt ok. 0,5%.”                                                                                               |
| 1088 (Aneks A1)     | „bez zapisanej daty, prawdopodobnie z XI 2026”, „Przyczyny nie znamy”                    | „z 17.11.2026 (ustalone z cen OpenSkin). To część trendu: od VIII ceny na Steam spadły o 28–29%, na CSFloat o 15–16%.”                                                 |
| 1258 (Tab. A2.3)    | „+26,3% prawdopodobnie zaniża wzrost wsadu”                                              | „Na cenach Steam sam wsad zdrożał o 154%.”                                                                                                                             |
| Aneks A4            | brak                                                                                     | „OpenSkin (openskin.dev), dane z VII–XII 2026 i historia Steam. Dostęp do płatnego API udostępniony bezpłatnie na potrzeby pracy.”                                     |

**Nowe wykresy:** Ryc. H1 na slajd 4, Ryc. H2 na slajd 3 albo do Aneksu A2, Ryc. H3 do Aneksu A2.

**Pozostałe pliki:**
- `SCENARIUSZ_WYSTAPIENIA.md`, linie 35, 37, 63 i 68: nowy zakres dyskonta. Odpowiedź na pytanie 14 upraszcza się: „kurs rośnie od sierpnia, a stary zrzut był z 17 listopada”.
- `README.md`, linie 22, 60 i 62, oraz `wiki/Hipotezy-H1-H3.md` i `wiki/Home.md`: liczby H1 i H2.
- `VERIFICATION.md`, linia 112: zamknąć pytanie o zmianę kursu między zrzutami w części dotyczącej daty.

## 6. Czego OpenSkin nie pomoże zweryfikować

| Czego brakuje                                                | Dlaczego                                                                              | Kto mógłby pomóc           |
| ------------------------------------------------------------ | ------------------------------------------------------------------------------------- | -------------------------- |
| Sprzedaż na BUFF163 i Youpin w 2024 i 2025 r. (H3)           | sprzedaż w OpenSkin zaczyna się 8.12.2026, a dla BUFF163 i Youpin jej nie znaleźliśmy | cs2.sh                     |
| Spadek noży po 22.10.2025 (−62,7%, −41,0%, −56,8%)           | ceny poza Steam zaczynają się 27.06.2026                                              | tylko cs2.sh, już cytowane |
| Ceny poza Steam wokół 16.07.2025 (H3)                        | jw.                                                                                   | cs2.sh                     |
| Spread spot vs T+7 (H3)                                      | żadne znane nam źródło go nie podaje                                                  | brak                       |
| −52,5% na CSFloat i −45,9% na MarketCSGO                     | brak sprzedaży z 2025 r.                                                              | tylko NET Institute        |
| Kapitalizacja, w tym dołek 6,66 mld USD                      | indeks OpenSkin zaczyna się 30.12.2025 i nie mierzy wartości w dolarach               | Pricempire                 |
| Opłata BUFF163 (1,5%, 2,5% czy 3%)                           | to regulamin, a nie dane rynkowe                                                      | konto na BUFF163           |
| Podłoga 0,12 zł, pula Rare Drop, blokada 168 h               | brak not Valve                                                                        | zrzut ekranu, test w grze  |
| Czy Coverty z Dead Hand dają nowe rękawice                   | źródła są sprzeczne                                                                   | test w grze                |
| Salda M i prędkość V                                         | prywatne dane Valve                                                                   | brak                       |
| Z czego składa się premia H1 i ile spadku to utrata zaufania | ceny pokazują wielkość, a nie przyczynę                                               | brak                       |

**Model IS-LM nie wypełni tych luk.** Może pokazać kierunek, ale liczby z modelu nie są pomiarem.

## 7. Jak to sprawdzono

- **Zasady przed liczeniem:** `poprawki_v24/ZASADY.md`. Kierunek H1 i H2 znaliśmy wcześniej ze wstępnego sprawdzenia, więc test nie był w pełni „ślepy”. Powiedzcie to, jeśli ktoś zapyta.
- **Druga droga** (`kontrola.py`): H1 policzone w innej kolejności daje różnice do ok. 0,015. H2 innym testem (Manna-Whitneya) daje p = 2 × 10⁻⁹ wobec Classified.
- **Odstępstwa od zasad:**
  - odczytów H2 z 2026 r. nie było w zasadach, a grudniowy jest z 11.12, bo w dniach 15–20.12 prawie nie ma danych Steam;
  - w Aneksie A1 sprzedaże zaczynają się 10.12, a nie 8.12;
  - w A1 cztery przedmioty ucięto na limicie 500 sprzedaży, a warunki spełniło 86 ze 100.
- **Zgodność liczby sprzedaży:** bez uciętych przedmiotów OpenSkin ma ich o ok. 10% mniej niż cs2.sh. To prawie dokładnie tyle, ile wynika z dwóch brakujących dni (19 zamiast 21).
- **Zużycie:** ok. 1 055 z 10 000 kredytów (wyliczone z cennika zapytań).

| Plik w `poprawki_v24/`                                           | Co robi                                                        |
| ---------------------------------------------------------------- | -------------------------------------------------------------- |
| `pobierz.py`                                                     | pobiera darmowe dane, zapisane pomija                          |
| `h1_w_czasie.py`, `h2_test.py`, `h3_steam.py`, `a1_sprzedaze.py` | liczą wyniki z rozdziałów 2–4                                  |
| `kontrola.py`                                                    | przeliczenie drugą drogą, data starego zrzutu, zgodność źródeł |
| `wykresy.py`                                                     | rysuje trzy wykresy z plików CSV                               |

Surowe dane leżą w `poprawki_v24/dane_surowe/` i są w `.gitignore`. Bez nich skryptów nie da się odtworzyć po sklonowaniu repozytorium; darmową część pobierze `pobierz.py`, poza plikiem `h1_probe.json` (próba A).

## 8. Do decyzji

1. ~~Czy robić prezentację v24 w HTML według rozdziału 5?~~ Zrobione 30.12.2026.
2. Kto pyta cs2.sh o 28 liczb do H3?
3. Czy ktoś sprawdzi opłatę BUFF163, podłogę 0,12 zł i Dead Hand?
4. Współautorzy, uczelnia, przedmiot i data na stronę tytułową (linia 236).
5. Czy uczelnia wymaga informacji o użyciu AI?
6. Czy warunki cs2.sh pozwalają trzymać ich surowe dane w publicznym repozytorium? Są tam już dwa zrzuty: `cs2sh_full_market_raw.csv` i `poprawki_v21/demo_2026-12-29/`. Tego nie sprawdzałem.
