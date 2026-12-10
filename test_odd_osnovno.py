import itertools
import time
from odd_coloring import *
from ilp_coloring import ilp_odd_chromatic_number
from sage.all import *


# 1) CIKLI: kr.st. = 3 (3|n), 5 (n=5), sicer 4
for n in range(3, 31):
    exp = 3 if n % 3 == 0 else (5 if n == 5 else 4) # pravilo
    adj = G_to_adj(graphs.CycleGraph(n)) # cikel C_n iz Sagea, pretvorjen v slovar sosedov
    assert odd_chromatic_number(adj)[0] == exp, ("cikel", n) # preverimo, če velja pravilo
print("1) cikli C3..C30 OK")

# 2) POLNI GRAFI: kr.st.(K_n) = n
for n in range(2, 8):
    adj = G_to_adj(graphs.CompleteGraph(n)) # pretvorimo graf
    assert odd_chromatic_number(adj)[0] == n, ("K", n) # preverimo pravilo
print("2) polni grafi K2..K7 OK")


# 3) ZVEZDE: liho stevilo listov -> 2 barvi, sodo -> 3 barve
for n in range(1, 9):
    exp = 2 if n % 2 == 1 else 3
    adj = G_to_adj(graphs.StarGraph(n)) # StarGraph(n) ima sredisce in n listov
    assert odd_chromatic_number(adj)[0] == exp, ("zvezda", n) # preverimo pravilo
print("3) zvezde OK")


# 4) groba sila na VSEH POVEZANIH grafih do 5 vozlisc
def brute(adj):
    vs = list(adj) # seznam vseh vozlišč
    for k in range(1, len(vs) + 1): # zanka čez število barv
        for cols in itertools.product(range(k), repeat=len(vs)): # vse možne razporeditve barv
            if is_odd_coloring(adj, dict(zip(vs, cols))): # ali je to liho barvanje
                return k # prvi k, ki deluje, je najmanjši
    return 0

for n in range(1, 6):
    for G in graphs.nauty_geng(f"-c {n}"): # vsi povezani neizomorfni grafi z n vozlišči
        adj = G_to_adj(G)
        assert odd_chromatic_number(adj)[0] == brute(adj), G.graph6_string()
print("4) groba sila, vsi povezani grafi do 5 vozlisc OK")



# 5) ILP proti backtrackingu: cikli, polni grafi in zvezde
for n in range(3, 16):
    adj = G_to_adj(graphs.CycleGraph(n))
    assert ilp_odd_chromatic_number(adj)[0] == odd_chromatic_number(adj)[0], ("ILP cikel", n)
for n in range(2, 7):
    adj = G_to_adj(graphs.CompleteGraph(n))
    assert ilp_odd_chromatic_number(adj)[0] == odd_chromatic_number(adj)[0], ("ILP K", n)
for n in range(1, 8):
    adj = G_to_adj(graphs.StarGraph(n))
    assert ilp_odd_chromatic_number(adj)[0] == odd_chromatic_number(adj)[0], ("ILP zvezda", n)
print("5) ILP = backtracking na ciklih, polnih grafih in zvezdah OK")


# 6) ILP proti backtrackingu na VSEH POVEZANIH RAVNINSKIH grafih do 7 vozlisc
for n in range(1, 8):
    t_bt = t_ilp = 0.0
    stevilo = 0
    for G in graphs.nauty_geng(f"-c {n}"):
        if not G.is_planar():
            continue
        adj = G_to_adj(G)

        t0 = time.time()
        k_bt, col_bt = odd_chromatic_number(adj)
        t_bt += time.time() - t0

        t0 = time.time()
        k_ilp, col_ilp = ilp_odd_chromatic_number(adj)
        t_ilp += time.time() - t0

        assert k_bt == k_ilp, (G.graph6_string(), k_bt, k_ilp)
        stevilo += 1
    print(f"n={n}: {stevilo} grafov, backtracking {t_bt:.2f} s, ILP {t_ilp:.2f} s")
print("6) ILP = backtracking na vseh povezanih ravninskih grafih do 7 vozlisc OK")