# Liha barvanja ravninskih grafov brez sosednjih majhnih grafov
**Projekt 2, Finančni praktikum 2026/2027**

## Avtorji
- Špela Hriberšek
- Tom Štampohar
- Žiga Kozel

## Vsebina repozitorija

- [`odd_coloring.py`](odd_coloring.py): program za izračun lihega kromatičnega števila χₒ(G) povezanega grafa (vračanje).
- [`ilp_coloring.py`](ilp_coloring.py): barvanje s celoštevilskim linearnim programiranjem.
- [`test_odd_osnovno.py`](test_odd_osnovno.py): testi (cikli, polni grafi, zvezde, groba sila na majhnih grafih) in časovna primerjava med barvanjem s CLP in backtrackingom.
- [`razlaga_kode.md`](razlaga_kode.md): razlaga glavne ideje in delovanja kode.
- [`Grafi_po_razredih.ipynb`](Grafi_po_razredih.ipynb): Generira grafe za vse zahtevane razrede in preveri liho kromatično število.
- [`domneve_in_vecji_grafi.ipynb`](domneve_in_vecji_grafi.ipynb)
- [`grafi_domneva1.jsonl`](grafi_domneva1.jsonl)
- [`grafi_domneva2_disjunktni.jsonl`](grafi_domneva2_disjunktni.jsonl)
- [`rezultati_domneva2_disjunktni.json`](rezultati_domneva2_disjunktni.json)
- [`rezultati_domneva2_izcrpno.json`](rezultati_domneva2_izcrpno.json)
- [`porocilo.pdf`](porocilo.pdf): poročilo
- [`opis.pdf`](kratko_porocilo/opis.pdf): kratek opis projekta

## Zahteve

- SageMath (testirano z verzijo 10.10)
- `odd_coloring.py` deluje tudi brez Sagea.

## POGANJANJE FUNKCIJ
1. Osnovne teste v datoteki `test_odd_osnovno.py` poženemo tako, da v terminal napišemo: `sage python3 test_odd_osnovno.py` v mapi repozitorija.
2. Celice v <code>Grafi_po_razredih.ipynb</code> zaženi po vrsti. Ta datoteka mora biti v enaki mapi kot <code>odd_coloring.py</code>. V zadnji celici sledi navodilom za risanje željenega grafa.
