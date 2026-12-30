# Raport z napraw: v18 → v19

Data: 27.12.2026. Poprawiony plik: `makroekonomia_wirtualnej_gospodarki_cs2_2020_2026_v19_macro.html`.
Wydanie v18 zostało bez zmian. Numery błędów (K, I, D, W, S) pochodzą z `raport.md`.

## 1. Co się zmieniło w wnioskach

| Hipoteza                | v18          | v19                                                                                       |
| ----------------------- | ------------ | ----------------------------------------------------------------------------------------- |
| H1: segregacja walutowa | potwierdzona | **zgodna z danymi**; premia ponad opłaty 15,1–16,8%                                       |
| H2: szok Covert         | potwierdzona | **potwierdzona częściowo**: wsad drożeje trwale, trwałej przeceny noży próba nie pokazuje |
| H3: blokada T+7         | potwierdzona | **nierozstrzygnięta**: za mało transakcji nożami                                          |

To najważniejsza zmiana przed wystąpieniem. Scenariusz jest do niej dostosowany.

## 2. Etap 1: błędy krytyczne K1–K3

| Nr  | Było                                                       | Jest                                                                                                                                                                      |
| --- | ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| K1  | Dołek noży −6,86% i „pełne odbicie w 13 dni” jako dowód H3 | W 21 dni sprzedano 5 obserwowanych noży; spadek tej wielkości miało 27% zwykłych dni startowych. Odbicie wspierają tylko dane całego rynku (−13%, odrobione do 1.09.2025) |
| K2  | Tabela „±30 dni” liczona z krótszego okna                  | Prawdziwe ±30 dni: noże 87,47–106,56, Covert 94,54–101,47, kontrola 88,81–103,45. Ryc. 2B pokazuje całe okno i dni z transakcją                                           |
| K3  | Relacja 2,42× jako dowód trwałej przeceny noży             | Porównanie z kontrolą w t+30: Covert 2,50× (bez Temukau 1,59×), noże 1,03×. Dodana linia bez Temukau i Tab. A2.4 z testem placebo                                         |

## 3. Nowy błąd, którego nie było w pierwszym raporcie

**N1. Zły dołek kapitalizacji.** v18 podawało 7,89 mld USD (31.10.2025). Według danych wykresu Pricempire opisanych przez Steam Dashboard (steamdb.com, 23.11.2026) dołek to **6,66 mld USD 26.10.2025**, a wartość 7,89 to już okres po odbiciu.
- Szczyt: 10,41 mld (16.10), a nie 10,40 (17.10). W dniu 22.10: 10,07, a nie 10,10.
- Spadek po aktualizacji: **−33,9%**, a nie −24,2%. To zastępuje też propozycję −21,9% z `raport.md` (I1).
- Dodane punkty z 2026 r. (Skin.Club): 9,50 (16.03), 6,77 (21.08), 5,17 (04.12), 6,18 (27.12).

## 4. Etap 2: pozostałe błędy

| Nr         | Poprawka                                                                                                             |
| ---------- | -------------------------------------------------------------------------------------------------------------------- |
| K4         | Minimum klina to 11,61% przy 1,12 zł, a nie 12,22%. Ryc. 1B liczona co grosz                                         |
| K5         | IS-LM-BP jest schematem bez procentów na osiach; usunięte „75,7% → 65,0%” i „5,85 → 6,57”. BP₁ leży nad BP₀          |
| K6         | Same opłaty dają kurs 0,892–0,911; premia rezydualna 15,1–16,8%, w segmencie $100–$1 000: 22,6–24,2%                 |
| K7         | Odczyt 4 pozycji (0,79–0,89) opisany jako niezgodny ze zrzutem (0,64–0,74), a nie jako potwierdzenie                 |
| I1, I2     | Spadek W według N1; usunięty z modelu AD-AS, który jest schematem                                                    |
| I3         | Podane też ówczesne wartości trackerów (6,06 → 3,5–3,6 mld)                                                          |
| I4         | Opisane możliwe zarażenie grupy kontrolnej                                                                           |
| I5         | Symulacja M: jawne założenia, dodane wydatki Gₜ, wynik 52,6 po 12 okresach                                           |
| I6         | 98,7% powyżej limitu to skutek limitu ceny, a nie „ucieczka”                                                         |
| I7         | Limit 1 800 USD prawdopodobnie dotyczy kwoty netto (wniosek z danych)                                                |
| I8, I9     | Gresham tylko jako analogia; „quasi-izba walutowa” zamiast Currency Board                                            |
| I10        | Konkluzje osłabione do tego, co pokazują dane; kolumna „Wynik” w Tab. 5B                                             |
| I11, I12   | Poprawiony opis Armory i zdanie o ujawnianiu szans                                                                   |
| D1–D11     | Daty, podpisy, liczba graczy, Bułgaria, Argentyna, Zimbabwe, Tobin, tytuł aneksu                                     |
| W1         | Style i czcionki w pliku: działa bez internetu                                                                       |
| W2         | Slajdy podzielone na strony i dopasowane do ekranu 1440 × 900; osobny slajd tytułowy; przyciski „Teoria” i „Notatki” |
| W3, W4, W6 | Nachodzące etykiety, opisy osi, stopka                                                                               |
| W5         | Druk: 15 stron zamiast 25, bez uciętych tabel, z hipotezami                                                          |
| S1–S4      | Poprawione skrypty, odświeżone obrazy PNG i SVG, README, wiki, scenariusz, `VERIFICATION.md`                         |

## 5. Co sprawdziłem

- Tablice Ryc. 3B zgadzają się z CSV (różnica poniżej 0,01 pkt); szeregi Ryc. 2B pochodzą wprost z `testy_v19.py`.
- Plik otwarty bez sieci: brak błędów JavaScript i brak zapytań do internetu.
- Dymki na 6 wykresach, strzałki, przyciski teorii i notatek oraz pobieranie pliku działają (Chromium).
- Wszystkie slajdy mieszczą się na ekranie 1440 × 900; aneks się przewija.

## 6. Czego nadal nie da się potwierdzić

1. **Wartości Pricempire.** Strona blokuje odczyt automatyczny. Szczyt i dołek pochodzą z jednej publikacji (steamdb.com, to nie jest steamdb.info). Skin.Club podaje szczyt 10,4 mld dzień wcześniej (15.10). Punkty sprzed X 2025 to odczyt autorów.
2. **Data zrzutu cs2.sh.** Nie ma jej w pliku. Jeśli ją znasz, dopisz ją w Aneksie A1.
3. **Dyskonto dziś.** Odczyt z 13.12.2026 sugeruje mniejsze niż 24%. Rozstrzygnie to tylko nowy zrzut.
4. **Małe koszyki.** Po 3 aktywa, dobrane celowo. Wynik „noże bez trwałego efektu” dotyczy tej próby; prasa podaje spadki zwykłych noży o 40–55% po roku.
5. **Pula Rare Drop i trade-lock 168 h.** Tylko doniesienia, bez noty Valve. Tak są oznaczone.
6. **`caseindex.py` i `eco-fin-arch.py`.** Wartości wpisane ręcznie, bez źródła. Obrazy mają teraz napis „ilustracja”; prezentacja ich nie używa.
7. **Wydanie `v18_mixed`.** Pliku nie ma w folderze, więc nie zostało poprawione.

## 7. Pliki

- Odtworzenie liczb: `python3 testy_v19.py`
- Kopie zmienionych plików sprzed poprawek: `archive/kopia_przed_v19/` (poza obrazami PNG, które można odtworzyć starymi skryptami)
