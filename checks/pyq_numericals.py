"""Every numerical question from the collected past papers (see pyq/README.md),
solved and checked in code."""
from dmlib import *
import math

# =============================================================== WBUT 2013-14 CS-704C Q9(b)
header("WBUT CS-704C (2013-14) Q9(b): Apriori, min support 0.2, min confidence 50%")
T = [
    ["Computer", "Anti-Virus"],
    ["Computer", "Anti-Virus", "Pen drive"],
    ["Data card", "Anti-Virus"],
    ["Computer", "Data card", "Web camera"],
    ["Pen drive", "Web camera"],
]
mc = math.ceil(0.2 * len(T))
print("min support count = 0.2 x 5 =", mc)
F = apriori(T, mc)
print("\nAll association rules (strong = confidence >= 50%):")
R = rules(F, len(T), Fraction(1, 2))
strong = [x for x in R if x[3] >= Fraction(1, 2)]
print("number of frequent itemsets:", len(F), " strong rules:", len(strong))
assert len(F) == 15 and len(strong) == 20

# =============================================================== GCECT 2016-17 Q10(b)
header("GCECT PE(IT)701A (2016-17) Q10(b): Apriori on a 10 x 8 binary table, min support 20%")
rows = [
    [1, 0, 0, 0, 1, 1, 0, 1],
    [0, 1, 0, 1, 0, 0, 0, 1],
    [0, 0, 0, 1, 1, 0, 1, 0],
    [0, 1, 1, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 1, 1, 0],
    [0, 1, 1, 1, 0, 0, 0, 0],
    [0, 1, 0, 0, 0, 1, 1, 0],
    [0, 0, 0, 0, 1, 0, 0, 0],
    [0, 1, 0, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 0, 1, 0],
]
T2 = [[f"A{j+1}" for j, v in enumerate(rw) if v] for rw in rows]
for i, t in enumerate(T2, 1):
    print(f"   T{i}: {t}")
F2 = apriori(T2, 2)
L = defaultdict(list)
for k, v in F2.items():
    L[len(k)].append(("".join(sorted(k)), v))
for k in sorted(L):
    print(f"   L{k}: {sorted(L[k])}")
assert len(L[1]) == 8 and len(L[2]) == 10 and [x for x, _ in L[3]] == ["A2A4A8"] and 4 not in L
maximal = sorted("".join(sorted(k)) for k in F2 if not any(k < o for o in F2))
print("   maximal frequent itemsets:", maximal)
assert len(F2) == 19

# =============================================================== GCECT 2016-17 Q11(b)
header("GCECT PE(IT)701A (2016-17) Q11(b): 2 clusters of 10 points, Manhattan distance")
names = [f"X{i}" for i in range(1, 11)]
P = [(2, 6), (3, 4), (3, 8), (4, 7), (6, 2), (6, 4), (7, 3), (7, 4), (8, 5), (7, 6)]
pts = dict(zip(names, P))


def cost(meds, show=False):
    tot, asg = 0, {}
    for n in names:
        d = {m: manhattan(pts[n], pts[m]) for m in meds}
        m = min(d, key=lambda k: (d[k], k))
        asg[n] = m
        tot += d[m]
        if show:
            print(f"      {n}{pts[n]}: " + "  ".join(f"d({m})={d[m]}" for m in meds) + f"  -> {m}")
    return tot, asg


meds = ["X2", "X8"]
print("k-medoids (PAM). Initial medoids X2(3,4) and X8(7,4):")
c0, a0 = cost(meds, show=True)
print("   total cost =", c0)
assert c0 == 20
print("   Try swapping X8 with the non-medoid X7(7,3):")
c1, _ = cost(["X2", "X7"], show=True)
print(f"   total cost = {c1}; S = {c1} - {c0} = {c1-c0} > 0, so the swap is rejected")
assert c1 == 22
# full PAM search
while True:
    best = (c0, None, None)
    for m in meds:
        for o in names:
            if o in meds:
                continue
            c, _ = cost([o if x == m else x for x in meds])
            if c < best[0]:
                best = (c, m, o)
    if best[1] is None:
        break
    print(f"   swap {best[1]} -> {best[2]} lowers cost {c0} -> {best[0]}")
    meds = [best[2] if x == best[1] else x for x in meds]
    c0, a0 = cost(meds)
print("   PAM result: medoids", meds, "cost", c0, "clusters", {m: sorted((n for n in names if a0[n] == m), key=lambda s: int(s[1:])) for m in meds})
assert c0 == 18
pam_clusters = {m: sorted((n for n in names if a0[n] == m), key=lambda s: int(s[1:])) for m in meds}

print("\nk-means with Manhattan distance, initial centroids X2 and X8:")
cl, cents, its = kmeans(P, [P[1], P[7]], dist=manhattan, names=names)
km = [sorted(n for n, _ in c) for c in cl]
print("   k-means result:", km)

# =============================================================== GCECT 2016-17 Q12(c)
header("GCECT PE(IT)701A (2016-17) Q12(c): smoothing by bin means, depth 3")
age = [13, 15, 16, 16, 19, 20, 20, 21, 22, 22, 25, 25, 25, 25, 30, 33, 33, 35, 35, 35, 35, 36, 40, 45, 46, 52, 70]
bins = [age[i:i + 3] for i in range(0, len(age), 3)]
for i, b in enumerate(bins, 1):
    print(f"   Bin {i}: {b} -> mean {r(mean(b), 2)}")
assert len(bins) == 9 and [r(mean(b), 2) for b in bins] == [14.67, 18.33, 21.0, 24.0, 26.67, 33.67, 35.0, 40.33, 56.0]

# =============================================================== GCECT 2016-17 Q13(b)
header("GCECT PE(IT)701A (2016-17) Q13(b): k-means on 5 points, k = 2")
P5 = [(0, 2), (0, 0), (1.5, 0), (5, 0), (5, 2)]
n5 = ["X1", "X2", "X3", "X4", "X5"]
C1, C2 = [0, 1, 3], [2, 4]        # assumed initial partition {X1,X2,X4}, {X3,X5}
m1 = tuple(sum(P5[i][d] for i in C1) / 3 for d in range(2))
m2 = tuple(sum(P5[i][d] for i in C2) / 2 for d in range(2))
e = lambda C, m: sum(euclid(P5[i], m) ** 2 for i in C)
print(f"   initial partition C1={{X1,X2,X4}}, C2={{X3,X5}}: M1={tuple(r(v,3) for v in m1)}, M2={m2}")
print(f"   e1^2 = {r(e(C1,m1),2)}, e2^2 = {r(e(C2,m2),2)}, E^2 = {r(e(C1,m1)+e(C2,m2),2)}")
cl5, c5, it5 = kmeans(P5, [m1, m2], names=n5)
fin = [sorted(n for n, _ in c) for c in cl5]
E2 = sse(cl5, c5)
print("   final:", fin, "E^2 =", r(E2, 2))
assert fin == [["X1", "X2", "X3"], ["X4", "X5"]] and r(E2, 2) == 6.17

# =============================================================== IT-802A 2011 (CS) Q9(a)
header("WBUT/MAKAUT IT 2011 Q9(a): Apriori, ASSUMED min support 30%, min confidence 50%")
T3 = [["Bread", "Jelly", "Butter"], ["Bread", "Butter"], ["Bread", "Milk", "Butter"], ["Coke", "Bread"], ["Coke", "Milk"]]
mc3 = math.ceil(0.3 * 5)
print("   min support count = ceil(0.3 x 5) =", mc3)
F3 = apriori(T3, mc3)
R3 = rules(F3, 5, Fraction(1, 2))
assert set("".join(sorted(k)) for k in F3 if len(k) == 2) == {"BreadButter"}

# =============================================================== IT 2011 Q10(a)
header("WBUT/MAKAUT IT 2011 Q10(a): agglomerative clustering of 5 items")
lab = ["A", "B", "C", "D", "E"]
M = [[0, 1, 2, 2, 3], [1, 0, 2, 4, 3], [2, 2, 0, 1, 5], [2, 4, 1, 0, 3], [3, 3, 5, 3, 0]]


def agg(link):
    clusters = [frozenset([l]) for l in lab]
    d = lambda a, b: M[lab.index(a)][lab.index(b)]
    out = []
    while len(clusters) > 1:
        best = None
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                ds_ = [d(a, b) for a in clusters[i] for b in clusters[j]]
                v = {"single": min, "complete": max, "average": lambda z: sum(z) / len(z)}[link](ds_)
                if best is None or v < best[0]:
                    best = (v, i, j)
        v, i, j = best
        out.append(("".join(sorted(clusters[i])), "".join(sorted(clusters[j])), r(v, 3)))
        clusters = [c for k, c in enumerate(clusters) if k not in (i, j)] + [clusters[i] | clusters[j]]
    return out


for link in ("single", "complete", "average"):
    print(f"   {link:<8}: {agg(link)}")
assert agg("single") == [("A", "B", 1), ("C", "D", 1), ("AB", "CD", 2), ("E", "ABCD", 3)]
assert agg("complete") == [("A", "B", 1), ("C", "D", 1), ("E", "AB", 3), ("CD", "ABE", 5)]

# =============================================================== IT 2011 Q10(b)
header("WBUT/MAKAUT IT 2011 Q10(b): BIRCH clustering features")


def cf_stats(N, LS, SS):
    c = LS / N
    R2 = SS / N - c * c
    D2 = (2 * N * SS - 2 * LS * LS) / (N * (N - 1))
    return c, R2, D2


for name, cf in [("CF1 as printed", (2, 8, 18)), ("CF2 as printed", (3, 6, 14))]:
    c, R2, D2 = cf_stats(*cf)
    print(f"   {name} {cf}: centroid={r(c,4)}  R^2={r(R2,4)}  D^2={r(D2,4)}")
print("   CF1 = (2, 8, 18) gives a NEGATIVE R^2: two numbers with sum 8 must have sum of squares >= 8^2/2 = 32.")
print("   So CF1 as printed is not a valid clustering feature (likely a misprint).")
print("   Worked with an assumed CF1 = (2, 8, 34), i.e. points {3, 5}; CF2 = (3, 6, 14) is points {1, 2, 3}:")
N1, LS1, SS1 = 2, 8, 34
N2, LS2, SS2 = 3, 6, 14
for nm, (N, LS, SS) in [("C1", (N1, LS1, SS1)), ("C2", (N2, LS2, SS2))]:
    c, R2, D2 = cf_stats(N, LS, SS)
    print(f"   {nm}: centroid = {c}  radius = {r(math.sqrt(R2),4)}  diameter = {r(math.sqrt(D2),4)}")
D2avg = (N2 * SS1 + N1 * SS2 - 2 * LS1 * LS2) / (N1 * N2)
print(f"   average inter-cluster distance D2 = sqrt((N2*SS1 + N1*SS2 - 2*LS1*LS2)/(N1*N2)) = {r(math.sqrt(D2avg),4)}")
brute = math.sqrt(sum((a - b) ** 2 for a in (3, 5) for b in (1, 2, 3)) / 6)
assert abs(brute - math.sqrt(D2avg)) < 1e-12
assert cf_stats(2, 8, 18)[1] < 0
print("   (checked against the raw points: identical)")
print("\nAll past-paper numericals checked.")
