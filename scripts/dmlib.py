"""
dmlib.py - small, dependency-free helpers used by every unit script.

Only the Python standard library is used, so the scripts run on any
lab computer with Python 3.8 or newer:  python scripts/unit03_association.py
"""
from fractions import Fraction
from itertools import combinations
from collections import Counter, defaultdict
import math


# ---------------------------------------------------------------- printing
def header(title):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


def r(x, d=4):
    """Round for display."""
    return round(float(x), d)


# ---------------------------------------------------------------- statistics
def mean(xs):
    return Fraction(sum(Fraction(x) for x in xs), len(xs))


def median(xs):
    s = sorted(xs)
    n = len(s)
    if n % 2:
        return Fraction(s[n // 2])
    return Fraction(s[n // 2 - 1] + s[n // 2], 2)


def modes(xs):
    c = Counter(xs)
    m = max(c.values())
    return sorted(k for k, v in c.items() if v == m), m


def quartiles(xs):
    """Q1 and Q3 as medians of the lower and upper halves
    (the median itself is excluded when n is odd). This is the
    'Tukey hinges' method used in most Indian university answer keys."""
    s = sorted(xs)
    n = len(s)
    lower = s[: n // 2]
    upper = s[(n + 1) // 2:]
    return median(lower), median(s), median(upper)


def pop_var(xs):
    m = mean(xs)
    return sum((Fraction(x) - m) ** 2 for x in xs) / len(xs)


def samp_var(xs):
    m = mean(xs)
    return sum((Fraction(x) - m) ** 2 for x in xs) / (len(xs) - 1)


# ---------------------------------------------------------------- distances
def euclid(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def manhattan(a, b):
    return sum(abs(x - y) for x, y in zip(a, b))


def minkowski(a, b, p):
    return sum(abs(x - y) ** p for x, y in zip(a, b)) ** (1 / p)


def chebyshev(a, b):
    return max(abs(x - y) for x, y in zip(a, b))


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))


# ---------------------------------------------------------------- entropy
def entropy(counts):
    n = sum(counts)
    return -sum((c / n) * math.log2(c / n) for c in counts if c)


def gini(counts):
    n = sum(counts)
    return 1 - sum((c / n) ** 2 for c in counts)


# ---------------------------------------------------------------- apriori
def apriori(transactions, min_count, verbose=True):
    """Classic level-wise Apriori. Returns {frozenset: count}.
    Prints C_k and L_k at every level, the way answers are written in exams."""
    tsets = [frozenset(t) for t in transactions]
    items = sorted({i for t in tsets for i in t})
    frequent = {}
    k = 1
    Ck = [frozenset([i]) for i in items]
    while Ck:
        counts = {c: sum(1 for t in tsets if c <= t) for c in Ck}
        Lk = {c: n for c, n in counts.items() if n >= min_count}
        if verbose:
            print(f"\nC{k} (candidates with counts):")
            for c in sorted(counts, key=lambda s: sorted(s)):
                mark = "kept" if c in Lk else "pruned (count < %d)" % min_count
                print(f"   {{{', '.join(sorted(c))}}} : {counts[c]}   {mark}")
            print(f"L{k} = " + (", ".join("{" + ",".join(sorted(c)) + "}" for c in sorted(Lk, key=lambda s: sorted(s))) or "empty"))
        frequent.update(Lk)
        # join step + prune step
        prev = sorted(Lk, key=lambda s: sorted(s))
        nxt = set()
        for a, b in combinations(prev, 2):
            u = a | b
            if len(u) == k + 1 and all(frozenset(s) in Lk for s in combinations(u, k)):
                nxt.add(u)
        Ck = sorted(nxt, key=lambda s: sorted(s))
        k += 1
    return frequent


def rules(frequent, n_trans, min_conf, verbose=True):
    """All rules X -> Y from frequent itemsets with confidence >= min_conf."""
    out = []
    for itemset, cnt in frequent.items():
        if len(itemset) < 2:
            continue
        for k in range(1, len(itemset)):
            for lhs in combinations(sorted(itemset), k):
                lhs = frozenset(lhs)
                rhs = itemset - lhs
                conf = Fraction(cnt, frequent[lhs])
                lift = conf / Fraction(frequent[rhs], n_trans)
                out.append((sorted(lhs), sorted(rhs), cnt, conf, lift))
    out.sort(key=lambda x: (-x[3], x[0], x[1]))
    if verbose:
        for lhs, rhs, cnt, conf, lift in out:
            ok = "STRONG" if conf >= min_conf else "weak"
            print(f"   {{{','.join(lhs)}}} -> {{{','.join(rhs)}}}  "
                  f"support={cnt}/{n_trans}  confidence={conf} = {r(conf*100,2)}%  lift={r(lift,3)}  {ok}")
    return out


# ---------------------------------------------------------------- k-means
def kmeans(points, centroids, dist=euclid, max_iter=20, names=None, verbose=True):
    names = names or [f"P{i+1}" for i in range(len(points))]
    cents = [tuple(map(float, c)) for c in centroids]
    for it in range(1, max_iter + 1):
        clusters = [[] for _ in cents]
        if verbose:
            print(f"\nIteration {it}: centroids = {[tuple(r(v,3) for v in c) for c in cents]}")
        for n, p in zip(names, points):
            ds = [dist(p, c) for c in cents]
            j = min(range(len(cents)), key=lambda i: (ds[i], i))
            clusters[j].append((n, p))
            if verbose:
                print(f"   {n}{p}: " + "  ".join(f"d(C{i+1})={r(d,3)}" for i, d in enumerate(ds)) + f"  -> C{j+1}")
        new = []
        for cl, old in zip(clusters, cents):
            if cl:
                new.append(tuple(sum(p[d] for _, p in cl) / len(cl) for d in range(len(old))))
            else:
                new.append(old)
        if verbose:
            for i, cl in enumerate(clusters):
                print(f"   C{i+1} = {[n for n, _ in cl]}  new centroid = {tuple(r(v,3) for v in new[i])}")
        if all(math.isclose(a, b) for c1, c2 in zip(new, cents) for a, b in zip(c1, c2)):
            if verbose:
                print("   Centroids did not change -> converged.")
            return clusters, new, it
        cents = new
    return clusters, cents, max_iter


def sse(clusters, cents):
    return sum(euclid(p, c) ** 2 for cl, c in zip(clusters, cents) for _, p in cl)
