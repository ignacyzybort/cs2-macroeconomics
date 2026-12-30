# Replikacja

## Wymagania

```bash
pip install pandas numpy matplotlib requests
```

## Skrypty

| Skrypt | Co robi |
|---|---|
| `csapi.py` | kurs walut (tylko z kluczem API) + przekrój rynku: dyskonta P2P/SCM wg progów cenowych |
| `steamapi.py` | event study SCM: koszyki noży/rękawic, Covert i kontrola wokół T+7 i szoku Covert |
| `poprawki_v21/h1_tabela.py`, `poprawki_v21/demo_h1.py` | H1 na danych z 29.12.2026 (od v22) |
| `poprawki_v23/h1_wyprzedaz.py` | premia na Youpin; kurs przed zimową wyprzedażą Steam i w jej trakcie |
| `poprawki_v24/h1_w_czasie.py`, `h2_test.py`, `h3_steam.py`, `a1_sprzedaze.py`, `kontrola.py` | H1 od VII do XII 2026, test wsadu, sprzedaż na Steam, pojedyncze sprzedaże, przeliczenie drugą drogą. Wymagają surowych danych OpenSkin, których nie ma w repozytorium; darmową część pobiera `pobierz.py` |
| `testy_v20.py` | odtwarza pozostałe liczby własne i testy placebo; część H1 dotyczy starego zrzutu |
| `mcap_vs_pcount.py` | kapitalizacja Pricempire vs. gracze Steam Charts (2020–2026) |
| `taxratescm.py` | efektywna stopa podatkowa SCM (podłoga opłat) |
| `caseindex.py` | metoda indeksu łańcuchowego (wartości przykładowe) |
| `islm.py`, `adas.py`, `mundel_fleming.py` | diagramy modeli |
| `eco-fin-arch.py` | ilustracja reżimu dwukursowego (wartości przykładowe) |

```bash
python3 csapi.py            # wymaga cs2sh_full_market_raw.csv w katalogu roboczym
python3 steamapi.py         # wymaga steam_scm_daily_raw-2.csv
python3 taxratescm.py       # zapisuje wykres_1_podatek_regresywny_012pln.png
```

Skrypty zapisują wykresy do katalogu roboczego (`plt.savefig`).

## Odtworzenie prezentacji

Pliki HTML są samodzielne – wystarczy otworzyć je w przeglądarce. Tryb slajdów i eksport do PDF: przyciski w nagłówku dokumentu („Widok Slajdów”, „Drukuj / PDF”).
