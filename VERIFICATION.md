# Dziennik weryfikacji (stan: 30.12.2026, dla v24)

Legenda statusów:

| Status | Znaczenie                                                                                                 |
| ------ | --------------------------------------------------------------------------------------------------------- |
| ✅      | Potwierdzone przez źródło pierwotne lub kilka niezależnych źródeł                                         |
| 🟡     | Potwierdzone tylko doniesieniem rynkowym / dataminingiem / społecznością – brak oficjalnego potwierdzenia |
| ⚪      | Pomiar własny autorów – nie da się zweryfikować z zewnętrznych, publicznych źródeł                        |
| ❌      | Znaleziono błąd i skorygowano w prezentacji                                                               |

## 1. Platforma, opłaty i limity

| Twierdzenie                                                                                                                           | Status | Źródło / uwaga                                                                                                                            |
| ------------------------------------------------------------------------------------------------------------------------------------- | ------ | ----------------------------------------------------------------------------------------------------------------------------------------- |
| Opłata SCM: 5% Steam + 10% CS2 od kwoty sprzedawcy                                                                                    | ✅      | Steam Support FAQ (Community Market)                                                                                                      |
| Minimalna opłata 0,01 USD od każdej z dwóch składowych                                                                                | ✅      | Steam Support FAQ; zachowanie rynku przy cenie 0,03 USD                                                                                   |
| Klin brutto 13,04% = 15/115                                                                                                           | ✅      | Arytmetyka; zgodne z FAQ (opłaty liczone od ceny netto sprzedawcy)                                                                        |
| Maks. klin 66,67% przy podłodze 0,03 USD (0,01 netto + 0,02 opłat)                                                                    | ✅      | 2/3; potwierdzone przez użytkowników rynku                                                                                                |
| Limit oferty SCM ~1 800 USD                                                                                                           | ✅      | Steam Support FAQ / przewodniki rynkowe                                                                                                   |
| Limit portfela Steam 2 000 USD                                                                                                        | ✅      | Steam Support FAQ                                                                                                                         |
| Brak oficjalnej wypłaty środków (cash-out)                                                                                            | ✅      | Steam Support FAQ: funds cannot be withdrawn                                                                                              |
| Podłoga powiązana z USD 05.12.2025                                                                                                      | 🟡     | Forum Steam, w tym cytowana odpowiedź Steam Support; Valve bez oficjalnej noty                                                            |
| Podłoga w PLN = 0,12 zł                                                                                                               | ✅      | Odczyt na żywym rynku SCM (potwierdzenie właściciela projektu, 13.12.2026); zgodne z $0,03 × NBP 4,1325 ≈ 0,124 zł                        |
| CSFloat: 2% sprzedaż + 0,5–2,5% wypłata                                                                                               | ✅      | Przeglądy marketplace 2026 (CS2Locker, CS2 Central, csdb.gg)                                                                              |
| BUFF163: ~2,5% prowizji                                                                                                               | ✅      | Przeglądy 2026 (csdb.gg, SteamAnalyst, SkinScanner); jedna wzmianka o możliwej obniżce do 1,5%                                            |
| Youpin: 1% prowizji, wypłata bez opłaty | ✅ | steamdb.com (sprawdzone 1.07.2026), CS2Cap; regulaminu Youpin nie sprawdzono |
| Kurs USD/PLN                                                                                                                          | ✅      | NBP API: 3,6313 (05.12.2025), 4,1325 (11.12.2026)                                                                                         |
| Status prawny Portfela Steam: „ani konto bankowe, ani instrument płatniczy", środki bezzwrotne i niezbywalne, bez wartości gotówkowej | ✅      | Steam Subscriber Agreement §3.C; sąd paryski odmówił kwalifikacji jako pieniądza elektronicznego (bez zbywalności na rzecz osób trzecich) |

## 2. Zmiany Valve

| Data       | Zmiana                                                                | Status | Źródło                                                                                                                        |
| ---------- | --------------------------------------------------------------------- | ------ | ----------------------------------------------------------------------------------------------------------------------------- |
| 02.10.2024 | 7-dniowe ograniczenie dalszej wymiany i sprzedaży; start Armory | ✅ | Oficjalne noty Valve (Steam News API), sprawdzone 29.12.2026 |
| 16.07.2025 | Trade Protection: wymiany odwracalne przez 7 dni | ✅ | Oficjalne noty Valve (Steam News API, „Season Two: Episode One") |
| 22.10.2025 | Trade-up 5 × Covert → nóż/rękawice, tylko z kolekcji, które je zawierają | ✅ | Oficjalne noty Valve (Steam News API): „from a collection of one of the items provided" |
| 11.03.2026 | Kolekcja Dead Hand: 22 nowe rękawice, przez terminal | ✅ | Oficjalne noty Valve (Steam News API), sprawdzone 29.12.2026 |
| 22.04.2026 | Limit 1 000 przedmiotów CS2 na ofertę wymiany                         | ✅      | Oficjalne noty Valve (Steam News API)                                                                                         |
| 22.05.2026 | Souvenir trade-upy, Souvenir-O-Matic, koniec pakietów souvenir        | ✅      | Oficjalne noty Valve + wpis IEM Cologne 2026                                                                                  |
| 17.12.2025 | Wyzerowanie puli Rare Drop                                            | 🟡     | Datamining i trackery dropów (escorenews, csdrop, csgostocks); Valve nie potwierdziło                                         |
| VI 2026    | Trade lock 168 h liczone od zakupu                                    | 🟡     | Doniesienia rynkowe (talkesport, PatinaAI, Swap.gg); źródła podają różne daty; bez noty Valve                                 |
| 25.02.2026 | Pozew NY AG przeciw Valve o loot boxy jako hazard (Index 450952/2026) | ✅      | Biuro Prokuratora Generalnego NY (komunikat + skarga), Reuters, AP, CBS; wniosek Valve o oddalenie – Courthouse News (V 2026) |

## 3. Kapitalizacja rynku (Pricempire)

Punkty z lat 2025–2026 częściowo za Steam Dashboard (steamdb.com) i Skin.Club; wcześniejsze to odczyt autorów z wykresu pricempire.com/marketcap (12.12.2026), którego w audycie nie dało się powtórzyć.

| Pozycja                            | Wartość w v24                     | Status                                                                                                                    |
| ---------------------------------- | --------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| Szczyt                             | 10,41 mld USD, 16.10.2025         | ✅ Steam Dashboard (steamdb.com) (dane wykresu Pricempire, 23.11.2026); Skin.Club: 10,4 mld, 15.10 (v18: 10,40, 17.10 – ❌) |
| Dołek po trade-upach               | 6,66 mld USD, 26.10.2025          | 🟡 jedno źródło: Steam Dashboard (steamdb.com) (v18 podawało 7,89 z 31.10 jako dołek – ❌; to już początek odbicia)        |
| 22.10.2025                         | 10,07 mld USD                     | ✅ Steam Dashboard (steamdb.com) (v18: 10,10 – ❌)                                                                          |
| 16.03 / 21.08 / 04.12 / 27.12.2026 | 9,50 / 6,77 / 5,17 / 6,18 mld USD | ✅ Skin.Club za Pricempire                                                                                                 |
| 12.2026                            | 5,53 mld USD, 12.12.2026          | ✅ odczyt                                                                                                                  |
| I 2020                             | 0,72 mld USD                      | ✅ odczyt (dawniej 1,15 – ❌)                                                                                               |
| 09.2023 (premiera CS2)             | 5,24 mld USD                      | ✅ odczyt (dawniej 4,35 – ❌)                                                                                               |
| 15.07 / 22.07.2025                 | 8,46 → 7,76 mld USD (−8,3%)       | ✅ odczyt (dawniej 8,36 → 7,84, −6,2% – ❌)                                                                                 |
| 05.12.2025                         | 9,58 mld USD                      | ✅ odczyt (dawniej 7,42 – ❌)                                                                                               |
| 05.2026                            | 7,81 mld USD                      | ✅ odczyt (dawniej 5,67, które należy do XI 2026 – ❌)                                                                      |

Uwaga: Pricempire podaje **estymację** podaży (ceny × modelowana liczba sztuk); różne trackery różnią się o setki milionów USD. Wartości to odczyt, nie audyt.

## 4. Gracze online

| Twierdzenie                                  | Status | Źródło                                     |
| -------------------------------------------- | ------ | ------------------------------------------ |
| Miesięczne szczyty 2020–2026 (0,76–1,82 mln) | ✅      | steamcharts.com/app/730 (publiczna tabela) |

Szeregu nie ma w samych prezentacjach; użyty w Ryc. A2 i skrypcie `mcap_vs_pcount.py`.

## 5. Pomiar własny (⚪)

| Kategoria | Uwaga |
|---|---|
| Mediana BUFF/SCM 81,15%, CSFloat/SCM 81,08%, Youpin/SCM 84,60% (N = 13 495) | Zrzut API cs2.sh z 29.12.2026 + filtry płynności; odtwarza `poprawki_v21/h1_tabela.py`. Ta sama metoda odtwarza liczby v21 na starym zrzucie (75,96 / 75,73 / 78,84%) |
| CSFloat/SCM na cenach sprzedaży 80,41% (n = 212) | API cs2.sh, sprzedaże 29.11–28.12.2026, losowa próba 320 (ziarno 2026); odtwarza `poprawki_v21/demo_h1.py` |
| Premia na Youpin ok. 3,7% (f = 1%); kurs CSFloat/SCM na sprzedażach 0,804 przed wyprzedażą i 0,822 w trakcie (n = 152) | Odtwarza `poprawki_v23/h1_wyprzedaz.py`. Daty wyprzedaży (17.12.2026–4.01.2027): SteamDB i prasa; strony Steamworks nie sprawdzono |
| H1 w czasie: mediany miesięcy VII–XII 2026 (CSFloat 0,69–0,81; BUFF163 0,69–0,83; Youpin 0,69–0,85), 0 dni na progu | OpenSkin; próby 320 i 500 przedmiotów, warunek 120 dni z oboma cenami spełnia 449 (CSFloat) i 434 (Youpin, BUFF163); odtwarza `poprawki_v24/h1_w_czasie.py`. 29.12 ceny OpenSkin i cs2.sh są zgodne (mediana ilorazu 1,000) |
| H2: wsad na Steam +154%, Classified +15%, p = 0,0001; 0 z 471 okresów placebo sprzed trade-upu | OpenSkin (ceny sprzedaży Steam); `poprawki_v24/h2_test.py`, druga metoda w `kontrola.py` (p = 2 × 10⁻⁹). Kierunek był znany przed zapisaniem zasad |
| H3: wartość sprzedaży na Steam +21% i +17% względem 2024 r. | OpenSkin; `poprawki_v24/h3_steam.py`. Zgodne z NET Institute (+18–24%); liczba transakcji już nie (+10% i +5% wobec braku istotnej zmiany) |
| Nietypowe egzemplarze zawyżają ceny sprzedaży CSFloat o ok. 0,5% (przedział od −1,7% do 0) | 6 659 sprzedaży 86 przedmiotów; `poprawki_v24/a1_sprzedaze.py` |
| Youpin+BUFF163: ok. 6 razy więcej sprzedaży niż CSFloat | Ta sama próba; wolumen Youpin+BUFF to szacunek cs2.sh; 95% przedział 5–9 |
| Tabela progów cenowych (18 322 / 4 614 / 2 215 / 120 / 90) | j.w. |
| Koszyki SCM (Aneks A2, materiał pomocniczy) | Odtwarza `testy_v20.py`; koszyk noży zniekształca limit SCM ok. 1 800 USD |
| H2: mediany cen po 22.10.2025 | Źródło zewnętrzne: cs2.sh (3 285 przedmiotów, publikuje kod); sprzedawca danych, praca nierecenzowana. Wartości „względem Classified" to własny iloraz median. Ryc. 3B i 3C: odczyt z wykresu cs2.sh, zgodny z tabelą w 24 z 24 punktów |
| Podział Covert: 379 pozycji nadaje się na wsad, 124 nie | Własne zliczenie na `cs2sh_full_market_raw.csv` i liście skrzynek ByMykel/CSGO-API |
| H3: skutki T+7 | Źródła zewnętrzne: NET Institute WP 26-07 (model DiD: CSFloat −52,5%, MarketCSGO −45,9%; surowo −36,3% i −35,4%), CSMarketCap (pierwszy tydzień: sprzedaż −36%, obrót −32%; kapitalizacja −13%). Ryc. 2B: odczyt z rys. 3, zgodny z tekstem pracy do 1 pkt |
| Model Mₜ₊₁ = Mₜ + ΔFₜ − τTₜ − Gₜ, IS-LM, popyt i podaż, IS-LM-BP | Ilustracja teoretyczna, nie pomiar |

## 6. Literatura

Wszystkie pozycje potwierdzone w Crossref/OpenAlex (autorzy, rok, tytuł, czasopismo): Hicks 1937; Fleming 1962; Mundell 1963; Kydland–Prescott 1977; Dornbusch i in. 1983; Kiguel–O'Connell 1995; Castronova 2005; Fisher 1911, 1933; Friedman 1956; Baumol 1952; Tobin 1956, 1978; Pigou 1943; Godley–Lavoie 2007; Kahn–Roberds 2009; Lucas 1976; Minsky 1986; Kindleberger 1978; Shiller 2000; Reinhart–Rogoff 2009; Popper; Hanke–Schuler 1994; Rolnick–Weber 1986; Calvo–Reinhart 2002; Aizenman–Chinn–Ito 2010; Dornbusch 1986; Obstfeld–Rogoff 1996 (potwierdzone przez MIT Press / Internet Archive); Lehdonvirta–Castronova 2014; Reichenbach 2025; Guede-Fernández i in. 2025; Dobrynskaya–Strelnikov 2025.

## 7. Wydarzenia historyczne i analogie

| Twierdzenie | Status | Źródło |
|---|---|---|
| Hongkong: izba walutowa od 17.10.1983, pasmo 7,75–7,85 od 2005 | ✅ | HKMA, SCMP |
| Argentyna 1991–2001 parytet 1:1 | ✅ | IMF IEO, Yale |
| Bułgaria 1997–2025 (euro od 1.01.2026), Estonia 1992–2010 | ✅ | IMF, BTA, Springer |
| Dolaryzacja: Panama 1904, Ekwador 2000, Salwador 2001, Zimbabwe 2009–2019 | ✅ | MIT Press, Britannica, Bloomberg (powrót waluty 24.06.2019) |
| USA T+1 od 28.05.2024; UE/UK/CH 11.10.2027 | ✅ | SEC, DTCC, SIFMA, ICMA |
| T+5 → T+3 (1995) → T+2 (2017) | ✅ | SEC, DTCC |
| Herstatt 26.06.1974 → CLS 2002 (rozliczenie PvP) | ✅ | BIS Quarterly Review XII 2002 |
| Szok łupkowy 2014–16: ropa −~70% | ✅ | St. Louis Fed, Bank of Canada (pierwotnie w decku −60% – ❌ poprawione) |
| Chiny: roczna kwota 50 000 USD na osobę (SAFE) | ✅ | SAFE, Bank of China |
| Dolar blue: luka szczytowo ~200% w X 2023, ~12–20% IV 2024 | ✅ | Chequeado, Ámbito |
| Kuba: unifikacja CUC/CUP 01.01.2021 | ✅ | LSE, Reuters, Cambridge Core |
| Wenezuela: hiperinflacja od XI 2017 | ✅ | PIIE (pierwotnie „2018–20" – ❌ poprawione) |
| NFT 2021–22: OpenSea −90% od szczytu I 2022 | ✅ | Bloomberg, Reuters, CoinTelegraph |
| 1929: Dow −89% (1929–32); dot-com: Nasdaq −78% (2000–02) | ✅ | Federal Reserve History, dane rynkowe |

## 8. Otwarte pozycje

- Data starego zrzutu: **zamknięte**, 17.11.2026 (zgodne z cenami OpenSkin na trzech platformach). Wzrost CSFloat/SCM z 0,757 do 0,811 to część trendu od VIII 2026: ceny na Steam −28 do −29%, na CSFloat −15 do −16%. Dlaczego Steam spadł mocniej, nadal nie wiadomo.
- Wolumen BUFF163 i Youpin w 2025 r.: danych brak, Ryc. 2B ich nie zawiera (skrypt `poprawki_v21/wolumen_chiny.py` wymaga płatnego klucza cs2.sh).
- Mediana samego wsadu Covert: **zamknięte** dla cen Steam (+154% po miesiącu). Cen wsadu poza Steam z X 2025 nadal brak.
- Noże i rękawice: brak testu istotności i drugiego źródła cen poza Steam z X 2025.
- Opłata BUFF163 (1,5%, 2,5% czy 3%): nie sprawdzono w regulaminie. Przy 1,5% próg H1 to 0,883, a najwyższy dzień 0,863, więc wniosek się nie zmienia.
- Czy Coverty z Dead Hand dają nowe rękawice w trade-upie: źródła są sprzeczne, do sprawdzenia w grze.
- W Tab. A3.1 kolumna USD używa od v21 kursu NBP 4,1325 (11.12.2026).

> Uwaga: Pricempire (i inne trackery) przeliczyły historyczny szereg po aktualizacji Covert z X 2025 r. – doniesienia z X 2025 r. cytowały szczyt ≈6,06 mld USD, a obecny wykres (odczyt 12.12.2026) pokazuje ≈10,4 mld USD. Trackery nadal różnią się o setki mln USD (CSMarketCap vs Pricempire).

> Uwaga metodologiczna: Valve nie publikuje szans cotygodniowych dropów – te dane pochodzą z dataminingu. Szanse w skrzynkach ujawniono w 2017 r. w Chinach. Brak oficjalnej noty nie jest dowodem braku zmiany (dotyczy m.in. Rare Drop 17.12.2025 i ewentualnych zmian w 2026 r.).
