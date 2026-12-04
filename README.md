# Liha barvanja ravninskih grafov brez sosednjih majhnih grafov
**Projekt 2, Finančni praktikum 2026/2027**

## Avtorji
- Špela Hriberšek
- Tom Štampohar
- Žiga Kozel

## Vsebina repozitorija

- [`odd_coloring.py`](odd_coloring.py): program za izračun lihega kromatičnega števila χₒ(G) povezanega grafa (vračanje).
- [`test_odd_osnovno.py`](test_odd_osnovno.py): testi (cikli, polni grafi, zvezde, groba sila na majhnih grafih).
- [`razlaga_kode.md`](razlaga_kode.md): razlaga glavne ideje in delovanja kode.
- [`porocilo.pdf`](porocilo.pdf): poročilo

## Zahteve

- SageMath (testirano z verzijo 10.10)
- `odd_coloring.py` deluje tudi brez Sagea.

## POGANJANJE FUNKCIJ
1. Osnovne teste v datoteki `test_odd_osnovno.py` poženemo tako, da v terminal napišemo: `sage python3 test_odd_osnovno.py` v mapi repozitorija.
