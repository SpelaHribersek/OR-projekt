# Osnovna koda za iskanje lihega barvanja
Iščemo liho barvanje vozliša z najmanjšim številom barv. Uporabljamo backtracking, ker je 
CLP za tak problem neroden (ker dobim ogromno število spremenljivk). Koda deluje le za povezane grafe. 

Najprej graf iz sage pretvorimo v slovar (ključi so vozlišča, vrednosti so seznami sosednosti).

1. **Preverjanje barvanja (is_odd_coloring)**
Preveri, ali je določeno barvanje pravilno. Pogleda, ali imajo sosednja vozlišča različne barve in ali je izpolnjen pogoj lihega števila pojavitev barv med sosedi.
2. **Iskanje barv (odd_coloring)**
Poskuša različnim vozliščem dodeliti barve. Uporablja rekurzijo in backtracking (vračanje nazaj), da preizkuša možnosti in zavrže tiste, ki ne ustrezajo pravilom.
3. **Iskanje najmanjšega števila barv (odd_chromatic_number)**
Začne z eno barvo in postopoma povečuje število barv, dokler ne najde veljavnega barvanja. Vrne najmanjše število barv in barvanje.

## Iskanje lihega barvanja s CLP
Tukaj iščemo liho barvanje in kromatično število s CLP. 

1. **Iskanje barv(ilp_odd_coloring)**
Preveri, ali obstaja liho barvanje z največ k barvami.
2. **Iskanje najmanjšega števila barv (ilp_odd_chromatic_number)**
Začne z eno barvo in postopoma povečuje število barv, dokler ne najde veljavnega barvanja. Vrne najmanjše število barv in barvanje s pomočjo funkcije ilp_odd_coloring.

## Testiranje kode za iskanje lihega barvanja in primerjava s CLP
V splošnem velja, da je kromatično število enako 3, če je število vozlišč deljivo s 3. Cikel 5 ima kromatično število 5. Sicer
pa je kromatično število 4.

V datoteki test_odd_osnovno.py najprej preizkusimo, če naša funkcija deluje na osnovnih grafih.

Potem pa testiramo:
- Preverimo cikle s 3-30 vozlišči. Če zadovoljijo zgornje pogoje vrne `1) cikli C3..C30 OK`.
- Naprej testiramo polne grafe z 2-7 vozlišči. Pri polnem grafu mora vsako vozlišče imeti drugačno barvo kot vsa druga vozlišča.
Zato testiramo, da je `odd_chromatic_number(complete(n))[0] == n`. Če to drži za vsak graf, vrne `"2) polni grafi K2..K7 OK"`.
- Testiramo še zvezde z 1-8 listi. Pravilo je, da potrebujemo 2 barvi, če je listov liho (središče eno barvo in vsi listi drugo), in 3 barve, če je listov sodo (središče eno barvo in list dve, sicer ne bi imela nobena barva lihega števila vozlišč). če pravili držita, vrne `"3) zvezde OK"`.
- Na koncu lahko testiramo še z grobo silo. Najprej zapišemo funkcijo brute, ki preizkuša vse kombinacije barv vozlišč na grafu in preverja, če je to liho barvanje. Vrne najmanjše število barv, ki ga je lahko uporabil. Potem pa ustvarimo vse možne povezane neizomorfne grafe z največ 5 vozlišči in primerjamo rezultate med našo funkcijo in grobo silo.

Nato rezultate backtrackinga primerjamo še z neodvisnim ILP modelom (`ilp_odd_chromatic_number`). Tu ne preverjamo več znanih formul, ampak ali oba programa dasta enako število barv.
- Najprej primerjamo ILP in backtracking na ciklih s 3-15 vozlišči, polnih grafih z 2-6 vozlišči in zvezdah z 1-7 listi. Če se števili barv povsod ujemata, vrne `5) ILP = backtracking na ciklih, polnih grafih in zvezdah OK`.
- Nato primerjamo oba programa še na vseh povezanih ravninskih grafih z 1-7 vozlišči. Grafe ustvarimo z `geng`, neravninske izločimo z `is_planar()`. Barvanji se lahko razlikujeta, saj je lahko veljavnih več barvanj, zato primerjamo samo število barv. Za vsako število vozlišč izpišemo tudi število pregledanih grafov in skupni čas obeh metod. Če se števili ujemata pri vseh grafih, vrne `6) ILP = backtracking na vseh povezanih ravninskih grafih do 7 vozlisc OK`.

Testiramo tako, da v terminal napišemo: `sage python3 test_odd_osnovno.py` v mapi repozitorija. Sage je bil uporabljen za generiranje grafov pri testiranju. 

## Preverjanje domnev in testiranje na večjih grafih (`domneve_in_vecji_grafi.ipynb`)

### Domneva 1 ($\chi_o(G) \le 4$ v razredu (e), razen $C_5$)
1. **Filtriranje kratkih ciklov (`short_cycle_edge_sets`, `has_intersecting_cycles_at_most`, `filter_intersecting_cycles`)**
   Poišče vse enostavne cikle dolžine največ 5 in preveri, ali imata katera koli dva skupno vozlišče.
2. **Izčrpno preverjanje (`geng_planarg_class_e`, `run_conjecture1_exhaustive`)**
   Z `geng` in `planarg` generira vse neizomorfne povezane ravninske grafe za $n = 1, \dots, 10$, pri čemer za $n \ge 6$ uporabi zgornjo mejo povezav $m \le \lfloor 1,75n - 3 \rfloor$. Za vsak graf iz razreda (e) preveri obstoj lihega 4-barvanja in rezultate shrani v `rezultati_domneva1_exhaustive.json`.
3. **Vzorčenje gostih grafov (`random_planar_triangulation`, `sample_class_e_planar_graph`)**
   Zgradi naključno ravninsko triangulacijo, enkrat poišče kratke cikle ($\le 5$), sproti briše povezave s sekajočih se ciklov, nato pa izbrisane povezave v naključnem vrstnem redu poskusi vrniti nazaj v graf (če ne kršijo pogoja razreda), da grafi ostanejo gosti.
4. **Testiranje na večjih grafih (`has_odd_4_coloring`, `test_conjecture_1`)**
   Za večje rede ($n \in \{15, 20, 30, 50, 75\}$) preverja obstoj lihega 4-barvanja z `odd_coloring(adj, 4)` in testirane grafe sproti shranjuje v `grafi_domneva1.jsonl`.

### Domneva 2 ($\chi_o(G) \le 3$ za grafe z disjunktnimi $3k$-cikli)
1. **Preverjanje razreda (`simple_cycle_edge_sets`, `vertex_disjoint_3k_cycles`)**
   Preveri, ali so vsi cikli v grafu po vozliščih disjunktni in dolžine deljive s 3.
2. **Izčrpno preverjanje (`run_conjecture2_disjoint_exhaustive`)**
   Za $n = 1, \dots, 10$ izloči vse grafe iz tega razreda, izračuna natančno $\chi_o(G)$ in rezultate shrani v `rezultati_domneva2_disjunktni.json`.
3. **Konstruktivno vzorčenje in testiranje (`sample_disjoint_3k_graph`, `test_conjecture2_disjoint_large`)**
   Za večje rede ($n \in \{30, 50, 75, 100\}$) gradi povezane ravninske grafe z disjunktnimi cikli dolžin 3, 6 in 9 (brez čistih dreves), z `odd_coloring(adj, 3)` preveri obstoj lihega 3-barvanja in grafe shrani v `grafi_domneva2_disjunktni.jsonl`.