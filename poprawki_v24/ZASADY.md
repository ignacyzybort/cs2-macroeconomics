# Zasady testów v24 (zapisane przed liczeniem, 30.12.2026)

**Co było już znane:** wstępne wyniki H1 (kurs na CSFloat 0,68–0,85, 0 dni powyżej progu) i H2 (+138% / −14% / +11%). Test H2 nie jest więc w pełni „ślepy”: zasady spisano po zobaczeniu kierunku, ale przed testem istotności, okresami placebo i H3.

## H1: dyskonto w czasie
- Okres: 1.07–29.12.2026. Kurs = cena platformy (średnia dzienna ofert) / cena sprzedaży na Steam z tego dnia.
- Próba A: 320 przedmiotów z Aneksu A1 (ziarno 2026). Próba B, kontrolna: 500 innych płynnych przedmiotów (ziarno 24).
- Stały zestaw: przedmioty z oboma cenami w co najmniej 120 dniach. Dzień liczy się, gdy ma co najmniej 50 przedmiotów.
- Wynik: mediana dnia i miesiąca, 95% przedział z losowania całych przedmiotów (2 000 powtórzeń).
- H1 podważa każdy miesiąc z medianą na progu lub wyżej: CSFloat i BUFF163 0,892, Youpin 0,878.

## H2: czy trade-up podniósł ceny wsadu
- Grupy: Covert na wsad, Covert nie na wsad, Classified (podział z `wolumen_chiny.py`), bez StatTrak i Souvenir.
- Zmiana = mediana ceny z dni T+27…T+33 / mediana z dni T−7…T−1; co najmniej 3 dni z ceną w każdym oknie. T = 22.10.2025.
- Jednostka: skin, czyli mediana ze wszystkich jego zużyć, bo zużycia jednego skina nie są niezależne.
- Miara: różnica median logarytmów zmian. Porównania: wsad vs Classified (główne), wsad vs Covert nie na wsad.
- Test: 10 000 permutacji etykiet, dwustronny, próg 5%. Wersja ostrzejsza: permutacje wewnątrz przedziałów ceny (0–10, 10–50, 50–200, powyżej 200 USD).
- Placebo: ta sama miara dla każdego dnia T od 5.06.2024, dla którego całe okno kończy się przed 22.10.2025.

## H3: czy handel przeszedł na Steam
- Tygodnie −7…+6, tydzień 0 od 16.07.2025 i 17.07.2024. Liczba transakcji i wartość.
- Miara: (po / przed w 2025) / (po / przed w 2024) − 1, 95% przedział z losowania przedmiotów.
- Próby: 820 przedmiotów z H1 oraz wszystkie Covert i Classified. Tylko przedmioty ze sprzedażą przed zmianą w obu latach.
- To nie rozstrzyga H3: nie mówi nic o BUFF163, Youpin ani o cenach poza Steam.

## Aneks A1: czy nietypowe egzemplarze zawyżają ceny sprzedaży CSFloat (dopisane przed pobraniem, po zapytaniu próbnym o koszt)
- 100 przedmiotów losowo (ziarno 24) z tych 212, które w A1 mają co najmniej 5 sprzedaży na obu rynkach. Okres wspólny: 8–28.12.2026.
- Cena CSFloat liczona trzema sposobami: dotychczasowym (średnie dzienne cs2.sh), z pojedynczych sprzedaży (OpenSkin) i z pojedynczych sprzedaży po odrzuceniu egzemplarzy z naklejkami, brelokiem lub z 10% najniższych zużyć.
- Mianownik zawsze ten sam: mediana sprzedaży Steam ważona wolumenem (cs2.sh). Co najmniej 5 sprzedaży w każdym wariancie.
- Limit: 100 zapytań i 1 000 kredytów.
