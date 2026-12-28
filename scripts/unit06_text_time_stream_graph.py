"""Unit 6 - Text mining, time-series mining, stream mining, graph mining / SNA."""
from dmlib import *
import math
import random

# ------------------------------------------------------------------ text
header("Problem 6.1  TF-IDF and cosine similarity of documents")
docs = {
    "d1": "data mining finds patterns in data",
    "d2": "text mining finds patterns in text",
    "d3": "graph mining studies networks",
}
tok = {d: s.split() for d, s in docs.items()}
vocab = sorted({w for t in tok.values() for w in t})
N = len(docs)
df = {w: sum(1 for t in tok.values() if w in t) for w in vocab}
idf = {w: math.log10(N / df[w]) for w in vocab}
tfidf = {d: [t.count(w) * idf[w] for w in vocab] for d, t in tok.items()}
print("term   df  idf=log10(N/df)   tf-idf(d1)  tf-idf(d2)  tf-idf(d3)")
for i, w in enumerate(vocab):
    print(f"   {w:<9}{df[w]}  {r(idf[w],4):<8} " + "  ".join(f"{r(tfidf[d][i],4):<10}" for d in docs))
c12 = cosine(tfidf["d1"], tfidf["d2"])
c13 = cosine(tfidf["d1"], tfidf["d3"])
print("cos(d1,d2) =", r(c12, 4), "  cos(d1,d3) =", r(c13, 4))
assert r(idf["mining"], 4) == 0 and r(idf["data"], 4) == 0.4771
assert r(c13, 4) == 0.0 and c12 > c13

# ------------------------------------------------------------------ time series
header("Problem 6.2  Trend: 3-point moving average and least-squares trend line")
sales = [12, 15, 14, 18, 20, 19, 23, 26]       # quarterly sales, t = 1..8
ma3 = [Fraction(sum(sales[i - 1:i + 2]), 3) for i in range(1, len(sales) - 1)]
print("sales      :", sales)
print("3-pt MA    :", [r(v, 3) for v in ma3], "(centred on t = 2..7)")
t = list(range(1, len(sales) + 1))
mt, ms = mean(t), mean(sales)
b = sum((a - mt) * (y - ms) for a, y in zip(t, sales)) / sum((a - mt) ** 2 for a in t)
a0 = ms - b * mt
print(f"trend line : y = {r(a0,4)} + {r(b,4)} t   forecast t=9: {r(a0 + 9*b, 3)}")
assert [r(v, 3) for v in ma3] == [13.667, 15.667, 17.333, 19.0, 20.667, 22.667]
assert r(b, 4) == 1.8452 and r(a0, 4) == 10.0714

header("Problem 6.3  Periodicity: autocorrelation of a seasonal series")
y = [10, 20, 30, 10, 20, 30, 10, 20, 30, 10, 20, 30]
my = sum(y) / len(y)


def acf(k):
    num = sum((y[i] - my) * (y[i + k] - my) for i in range(len(y) - k))
    den = sum((v - my) ** 2 for v in y)
    return num / den


for k in range(1, 5):
    print(f"   lag {k}: r_k = {r(acf(k), 4)}")
best = max(range(1, 6), key=acf)
print("   highest autocorrelation at lag", best, "-> period =", best)
assert best == 3

# ------------------------------------------------------------------ streams
header("Problem 6.4  Stream mining: lossy counting (epsilon = 0.2, bucket width w = 5)")
stream = list("aabacbaadbacaabeaacb")
eps = Fraction(1, 5)
w = int(1 / eps)
D = {}
for i, x in enumerate(stream, start=1):
    bcur = math.ceil(i / w)
    if x in D:
        D[x][0] += 1
    else:
        D[x] = [1, bcur - 1]
    if i % w == 0:
        before = {k: tuple(v) for k, v in D.items()}
        D = {k: v for k, v in D.items() if v[0] + v[1] > bcur}
        print(f"   end of bucket {bcur}: entries (f, delta) before prune {before} -> kept {list(D)}")
true = Counter(stream)
s = Fraction(3, 10)
N = len(stream)
out = sorted(k for k, (f, d) in D.items() if f >= (s - eps) * N)
print(f"   true counts {dict(true)}; with support s = 0.3 output items with f >= (s - eps) N = {(s-eps)*N}: {out}")
assert out == ["a", "b"]
print("   guarantee: no item with true frequency >= sN is missed; each count is low by at most eps*N =", eps * N)

header("Problem 6.5  Reservoir sampling (k = 3) - a fixed-size uniform sample of a stream")
random.seed(7)
res = []
for i, x in enumerate(range(1, 21), start=1):
    if i <= 3:
        res.append(x)
    else:
        j = random.randint(1, i)
        if j <= 3:
            res[j - 1] = x
print("   sample of 3 items kept from a stream of 20:", res, "(each item kept with probability 3/20)")

# ------------------------------------------------------------------ graph / SNA
header("Problem 6.6  Social network analysis on a 6-person friendship graph")
E = [("A", "B"), ("A", "C"), ("B", "C"), ("C", "D"), ("D", "E"), ("D", "F"), ("E", "F")]
V = sorted({v for e in E for v in e})
adj = {v: set() for v in V}
for u, v in E:
    adj[u].add(v); adj[v].add(u)


def bfs(s):
    dist = {s: 0}
    q = [s]
    while q:
        u = q.pop(0)
        for v in sorted(adj[u]):
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def paths_count(s):
    dist, sigma = {s: 0}, {s: 1}
    order, q = [], [s]
    preds = defaultdict(list)
    while q:
        u = q.pop(0)
        order.append(u)
        for v in adj[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                sigma[v] = 0
                q.append(v)
            if dist[v] == dist[u] + 1:
                sigma[v] += sigma[u]
                preds[v].append(u)
    return order, sigma, preds


bet = {v: 0.0 for v in V}
for s_ in V:
    order, sigma, preds = paths_count(s_)
    delta = {v: 0.0 for v in V}
    for wv in reversed(order):
        for p in preds[wv]:
            delta[p] += sigma[p] / sigma[wv] * (1 + delta[wv])
        if wv != s_:
            bet[wv] += delta[wv]
bet = {v: b / 2 for v, b in bet.items()}       # undirected: each pair counted twice
n = len(V)
print("node  degree  deg.centrality  closeness  betweenness  clustering-coef")
for v in V:
    d = bfs(v)
    clo = (n - 1) / sum(d.values())
    nb = list(adj[v])
    links = sum(1 for i in range(len(nb)) for j in range(i + 1, len(nb)) if nb[j] in adj[nb[i]])
    cc = links / (len(nb) * (len(nb) - 1) / 2) if len(nb) > 1 else 0
    print(f"   {v}     {len(adj[v])}       {r(len(adj[v])/(n-1),3):<6}          {r(clo,3):<6}     {r(bet[v],3):<6}       {r(cc,3)}")
dens = len(E) / (n * (n - 1) / 2)
print("graph density = 2m / (n(n-1)) =", r(dens, 4))
assert bet["C"] == 6 and bet["D"] == 6 and bet["A"] == 0
assert r(dens, 4) == 0.4667
print("\nAll Unit 6 checks passed.")
