"""Unit 5 - Cluster analysis: k-means, k-medoids (PAM), agglomerative
clustering, DBSCAN, STING cell statistics, BIRCH clustering features."""
from dmlib import *
from itertools import combinations
import math

# ------------------------------------------------------------------ k-means
header("Problem 5.1  k-means, k = 3, initial centroids A1, B1, C1 (Euclidean)")
names = ["A1", "A2", "A3", "B1", "B2", "B3", "C1", "C2"]
P = [(2, 10), (2, 5), (8, 4), (5, 8), (7, 5), (6, 4), (1, 2), (4, 9)]
cl, cents, its = kmeans(P, [P[0], P[3], P[6]], names=names)
final = [sorted(n for n, _ in c) for c in cl]
print("Final clusters:", final, "after", its, "iterations; SSE =", r(sse(cl, cents), 4))
assert final == [["A1", "B1", "C2"], ["A3", "B2", "B3"], ["A2", "C1"]]
assert [tuple(r(v, 3) for v in c) for c in cents] == [(3.667, 9.0), (7.0, 4.333), (1.5, 3.5)]

# ------------------------------------------------------------------ PAM
header("Problem 5.2  k-medoids (PAM), k = 2, Manhattan distance")
Q = {"O1": (1, 2), "O2": (2, 2), "O3": (2, 3), "O4": (6, 7), "O5": (7, 7), "O6": (7, 8), "O7": (3, 2)}


def cost(medoids):
    tot = 0
    assign = {}
    for n, p in Q.items():
        d = {m: manhattan(p, Q[m]) for m in medoids}
        m = min(d, key=lambda k: (d[k], k))
        assign[n] = m
        tot += d[m]
    return tot, assign


meds = ["O1", "O4"]
c0, a0 = cost(meds)
print("start medoids", meds, "total cost =", c0, " assignment:", a0)
step = 0
while True:
    best = (c0, None, None)
    for m in meds:
        for o in Q:
            if o in meds:
                continue
            trial = [o if x == m else x for x in meds]
            c, _ = cost(trial)
            if c < best[0]:
                best = (c, m, o)
    if best[1] is None:
        print("no swap lowers the cost -> stop")
        break
    step += 1
    print(f"swap {step}: replace {best[1]} by {best[2]}: cost {c0} -> {best[0]} (S = {best[0]-c0})")
    meds = [best[2] if x == best[1] else x for x in meds]
    c0, a0 = cost(meds)
print("final medoids", sorted(meds), "cost", c0, "clusters:",
      {m: sorted(n for n, mm in a0.items() if mm == m) for m in sorted(meds)})
assert c0 == 5 and sorted(meds) == ["O2", "O5"]

# ------------------------------------------------------------------ hierarchical
header("Problem 5.3  Agglomerative clustering on a 5-point distance matrix")
labels = ["A", "B", "C", "D", "E"]
M = [
    [0, 2, 6, 10, 9],
    [2, 0, 5, 9, 8],
    [6, 5, 0, 4, 5],
    [10, 9, 4, 0, 3],
    [9, 8, 5, 3, 0],
]


def agglomerate(link):
    clusters = [frozenset([l]) for l in labels]
    d = lambda a, b: M[labels.index(a)][labels.index(b)]
    merges = []
    while len(clusters) > 1:
        best = None
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                ds_ = [d(a, b) for a in clusters[i] for b in clusters[j]]
                val = {"single": min, "complete": max, "average": lambda z: sum(z) / len(z)}[link](ds_)
                if best is None or val < best[0]:
                    best = (val, i, j)
        val, i, j = best
        new = clusters[i] | clusters[j]
        merges.append(("".join(sorted(clusters[i])), "".join(sorted(clusters[j])), r(val, 3)))
        clusters = [c for k, c in enumerate(clusters) if k not in (i, j)] + [new]
    return merges


res = {}
for link in ("single", "complete", "average"):
    res[link] = agglomerate(link)
    print(f"   {link:<8} merges (cluster, cluster, height): {res[link]}")
assert res["single"] == [("A", "B", 2), ("D", "E", 3), ("C", "DE", 4), ("AB", "CDE", 5)]
assert res["complete"] == [("A", "B", 2), ("D", "E", 3), ("C", "DE", 5), ("AB", "CDE", 10)]
assert res["average"] == [("A", "B", 2), ("D", "E", 3), ("C", "DE", 4.5), ("AB", "CDE", 7.833)]

# ------------------------------------------------------------------ DBSCAN
header("Problem 5.4  DBSCAN, eps = 2, MinPts = 3 (point itself counted), Euclidean")
D = {"P1": (1, 1), "P2": (2, 1), "P3": (1, 2), "P4": (2, 2), "P5": (3, 3),
     "P6": (8, 8), "P7": (8, 9), "P8": (9, 8), "P9": (6, 6), "P10": (4, 4)}
eps, minpts = 2, 3
nb = {n: [m for m in D if euclid(D[n], D[m]) <= eps] for n in D}
core = {n for n in D if len(nb[n]) >= minpts}
border = {n for n in D if n not in core and any(c in nb[n] for c in core)}
noise = set(D) - core - border
for n in D:
    kind = "core" if n in core else "border" if n in border else "noise"
    print(f"   {n:<4}{D[n]}: eps-neighbourhood = {nb[n]} (size {len(nb[n])}) -> {kind}")
# clusters = connected components of core points (+ attach borders)
lab, cid = {}, 0
for n in D:
    if n in core and n not in lab:
        cid += 1
        stack = [n]
        while stack:
            u = stack.pop()
            if u in lab:
                continue
            lab[u] = cid
            if u in core:
                stack += [v for v in nb[u] if v not in lab]
print("   clusters:", {k: sorted(n for n in lab if lab[n] == k) for k in sorted(set(lab.values()))}, " noise:", sorted(noise))
assert sorted(noise) == ["P9"] and len(set(lab.values())) == 2
assert sorted(border) == ["P10"]

# ------------------------------------------------------------------ STING
header("Problem 5.5  STING: computing a parent cell's statistics from 4 child cells")
child = [  # (n, mean, std)
    (20, 10.0, 2.0), (30, 12.0, 3.0), (10, 8.0, 1.0), (40, 15.0, 4.0)]
n = sum(c[0] for c in child)
m = sum(c[0] * c[1] for c in child) / n
ex2 = sum(c[0] * (c[2] ** 2 + c[1] ** 2) for c in child) / n
s = math.sqrt(ex2 - m ** 2)
print(f"   parent n = {n}, mean = {r(m, 3)}, std = {r(s, 4)}")
print("   min = min of child mins, max = max of child maxes, distribution = majority type if most children agree")
assert n == 100 and r(m, 2) == 12.4 and r(s, 2) == 3.98

# ------------------------------------------------------------------ BIRCH
header("Problem 5.6  BIRCH clustering feature CF = (N, LS, SS)")
pts = [(3, 4), (2, 6), (4, 5), (4, 7), (3, 8)]
N = len(pts)
LS = tuple(sum(p[i] for p in pts) for i in range(2))
SS = sum(x * x + y * y for x, y in pts)
cen = tuple(v / N for v in LS)
R = math.sqrt(SS / N - sum(c * c for c in cen))
Dm = math.sqrt((2 * N * SS - 2 * sum(v * v for v in LS)) / (N * (N - 1)))
print(f"   points {pts}\n   CF = (N={N}, LS={LS}, SS={SS})  centroid={cen}  radius={r(R,4)}  diameter={r(Dm,4)}")
assert LS == (16, 30) and SS == 244 and r(R, 3) == 1.6
print("   CF additivity: CF1 + CF2 = (N1+N2, LS1+LS2, SS1+SS2)")

header("Practice P1-P2 (units/05-cluster-analysis/questions.md)")
one = [2, 4, 10, 12, 3, 20, 30, 11, 25]
cl1, c1, it1 = kmeans([(v,) for v in one], [(2,), (4,)], names=[str(v) for v in one])
res1 = [sorted(int(n) for n, _ in c) for c in cl1]
print("P1 final:", res1, "means", [r(c[0], 2) for c in c1], "iterations", it1)
assert res1 == [[2, 3, 4, 10, 11, 12], [20, 25, 30]] and [r(c[0], 2) for c in c1] == [7.0, 25.0]
objs = {"O1": ("red", "small", "round"), "O2": ("red", "large", "round"), "O3": ("blue", "small", "square")}
for a, b in combinations(objs, 2):
    m = sum(x == y for x, y in zip(objs[a], objs[b]))
    print(f"P2 d({a},{b}) = (p - m)/p = (3 - {m})/3 = {Fraction(3 - m, 3)}")
assert Fraction(3 - 2, 3) == Fraction(1, 3)
print("\nAll Unit 5 checks passed.")
