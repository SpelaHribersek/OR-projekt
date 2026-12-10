from sage.all import *
from sage.numerical.mip import MixedIntegerLinearProgram, MIPSolverException
# MixedIntegerLinearProgram: reševanje CLP; MIPSolverException: izjema, če pride do napade oz. ne najde rešitve
from odd_coloring import is_odd_coloring


def ilp_odd_coloring(adj, k):
    # Poisce liho barvanje z najvec k barvami z ILP; vrne slovar ali None.
    # k = največje dovoljeno stevilo barv
    # sovler = resevalnik ILP
    # adj = seznam sosednosti grafa
    V = list(adj) # seznam vozlisc
    idx = {v: i for i, v in enumerate(V)} # slovar, ki vsakemu vozliscu iz V priredi indeks

    p = MixedIntegerLinearProgram(maximization=False, solver=None) # ustvarimo model
    # maximization=False, ker iscemo samo dopustno resitev
    x = p.new_variable(binary=True)                       # x[v,c] = 1, ce ima v barvo c
    y = p.new_variable(binary=True)                       # y[v,c] = parnost stevila sosedov barve c (1, ce je sosedov s to barvo liho, sicer 0)
    t = p.new_variable(integer=True, nonnegative=True)    # pomozna celostevilska nenegativna spremenljivka

    # vsako vozlisce ima natanko eno barvo
    for v in V:
        p.add_constraint(sum(x[v, c] for c in range(k)) == 1)

    # pravilno barvanje: sosednji vozlisci imata razlicni barvi
    for v in V:
        for u in adj[v]:
            if idx[v] < idx[u]:                           # vsako povezavo le enkrat
                for c in range(k): # pregledamo vse barve
                    p.add_constraint(x[v, c] + x[u, c] <= 1) # kvecjemu eno od teh dveh vozlisc ima barvo c

    # lihost: za vsako neizolirano vozlisce se vsaj ena barva pojavi liho mnogokrat med sosedi
    for v in V:
        if not adj[v]:                                    # izolirana vozlisca preskocimo
            continue
        for c in range(k): # za vsako neizolirano vozlisce pogledamo vse barve
            # stevilo sosedov barve c = 2*t + y, y je binarna, torej y = parnost
            p.add_constraint(sum(x[u, c] for u in adj[v]) == 2 * t[v, c] + y[v, c]) # vidimo, ce ima liho st. sosedov barvo c
        p.add_constraint(sum(y[v, c] for c in range(k)) >= 1) # pogoj, da mora imeti vsaj eno barvo liho stevilo sosedov

    p.set_objective(None)                                 # iscemo le dopustno resitev

    # Poskusamo resiti CLP. Ce resitve ne najde, ali pa pride do napake, vrne None.
    try:
        p.solve()
    except MIPSolverException:
        return None

    # Ce je model uspesno resen, pridobimo vrednosti spremenljiv x.
    xv = p.get_values(x)
    return {v: c for v in V for c in range(k) if xv[(v, c)] > 0.5} # slovar, ki vsakemu vozliscu priredi njegovo izbrano barvo



# Ta funkcija poisce kromaticno stevilo.
def ilp_odd_chromatic_number(adj):
    if not adj: # ce je graf prazen, vrnemo kromaticno stevilo 0 in barvanje kot prazen slovar
        return 0, {}
    k = 1 # sicer zacnemo z eno barvo
    while True: # neskoncna zanka
        col = ilp_odd_coloring(adj, k) # preverimo, ce obstaja liho barvanje s k barvami
        if col is not None: # ce obstaja
            assert is_odd_coloring(adj, col) # preverimo, ali je barvanje res liho
            return k, col # vrnemo stevilo barv (kromaticno stevilo) in barvanje
        k += 1 # ce nismo nasli barvanja, poskusimo zvisati stevilo dovoljenih barv