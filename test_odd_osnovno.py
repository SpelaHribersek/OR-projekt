import itertools
from odd_coloring import *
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