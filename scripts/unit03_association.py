"""Unit 3 - Association rules (Apriori, FP-tree, DHP) and distance metrics."""
from dmlib import *
import math

# AllElectronics-style transaction database (9 transactions, items I1..I5)
D = {
    "T100": ["I1", "I2", "I5"],
    "T200": ["I2", "I4"],
    "T300": ["I2", "I3"],
    "T400": ["I1", "I2", "I4"],
    "T500": ["I1", "I3"],
    "T600": ["I2", "I3"],
    "T700": ["I1", "I3"],
    "T800": ["I1", "I2", "I3", "I5"],
    "T900": ["I1", "I2", "I3"],
}
T = list(D.values())

header("Problem 3.1  Apriori, min support count = 2 (22%), min confidence = 70%")
F = apriori(T, 2)
assert len(F) == 13
assert F[frozenset(["I1", "I2", "I3"])] == 2 and F[frozenset(["I1", "I2", "I5"])] == 2
print("\nRules from {I1,I2,I5}:")
R = rules({k: v for k, v in F.items() if k <= frozenset(["I1", "I2", "I5"])}, len(T), Fraction(7, 10))
strong = [(a, b) for a, b, _, c, _ in R if len(a) + len(b) == 3 and c >= Fraction(7, 10)]
print("strong 3-item rules:", strong)
assert strong == [(["I1", "I5"], ["I2"]), (["I2", "I5"], ["I1"]), (["I5"], ["I1", "I2"])]

header("Problem 3.2  Support, confidence, lift for one rule")
# 10,000 transactions; 6000 games, 7500 videos, 4000 both
n, g, v, gv = 10000, 6000, 7500, 4000
sup = Fraction(gv, n); conf = Fraction(gv, g); lift = conf / Fraction(v, n)
print("support =", sup, "=", r(sup * 100, 2), "%  confidence =", r(conf * 100, 2), "%  lift =", r(lift, 3))
assert r(lift, 3) == 0.889

# ------------------------------------------------------------------ FP-tree
header("Problem 3.3  FP-tree and FP-growth on the same 9 transactions (min count 2)")


class Node:
    def __init__(self, item, parent):
        self.item, self.parent, self.count, self.children = item, parent, 0, {}


def build_fp(transactions, min_count):
    cnt = Counter(i for t in transactions for i in t)
    order = sorted([i for i in cnt if cnt[i] >= min_count], key=lambda i: (-cnt[i], i))
    root = Node(None, None)
    heads = defaultdict(list)
    for t in transactions:
        path = [i for i in order if i in t]
        node = root
        for i in path:
            if i not in node.children:
                node.children[i] = Node(i, node)
                heads[i].append(node.children[i])
            node = node.children[i]
            node.count += 1
    return root, order, cnt, heads


def show(node, depth=0, lines=None):
    lines = [] if lines is None else lines
    for c in sorted(node.children.values(), key=lambda x: (-x.count, x.item)):
        lines.append("   " + "    " * depth + f"{c.item}:{c.count}")
        show(c, depth + 1, lines)
    return lines


root, order, cnt, heads = build_fp(T, 2)
print("Item support counts:", dict(sorted(cnt.items())))
print("F-list (descending support):", order)
print("Ordered transactions:")
for tid, t in D.items():
    print("  ", tid, [i for i in order if i in t])
print("FP-tree (root = null):")
tree_lines = show(root)
print("\n".join(tree_lines))
assert tree_lines[0].strip() == "I2:7"

print("\nConditional pattern bases, conditional FP-trees, patterns (bottom of F-list first):")
expected_cpb = {}
for item in reversed(order):
    base = []
    for nd in heads[item]:
        path, p = [], nd.parent
        while p.item is not None:
            path.append(p.item)
            p = p.parent
        if path:
            base.append((list(reversed(path)), nd.count))
    expected_cpb[item] = base
    c2 = Counter()
    for path, c in base:
        for i in path:
            c2[i] += c
    cond = {i: c for i, c in c2.items() if c >= 2}
    print(f"  {item}: base = {base}   conditional item counts = {dict(c2)}   kept = {cond}")
assert expected_cpb["I5"] == [(["I2", "I1"], 1), (["I2", "I1", "I3"], 1)]


def fpgrowth(transactions, min_count, suffix=()):
    """Recursive FP-growth; returns {frozenset: count}."""
    out = {}
    cnt = Counter(i for t, w in transactions for i in t for _ in range(w))
    items = [i for i in cnt if cnt[i] >= min_count]
    for i in items:
        pat = frozenset(suffix + (i,))
        out[pat] = cnt[i]
        # conditional database of i
        order_ = sorted(items, key=lambda x: (-cnt[x], x))
        cond = []
        for t, w in transactions:
            if i in t:
                prefix = [x for x in order_ if x in t and order_.index(x) < order_.index(i)]
                if prefix:
                    cond.append((prefix, w))
        out.update(fpgrowth(cond, min_count, suffix + (i,)))
    return out


FG = fpgrowth([(t, 1) for t in T], 2)
assert FG == F, "FP-growth must give exactly the Apriori result"
print("\nFP-growth found", len(FG), "frequent itemsets - identical to Apriori. ✓")

# ------------------------------------------------------------------ DHP
header("Problem 3.4  DHP (Direct Hashing and Pruning) for 2-itemsets, min count 2")
rank = {"I1": 1, "I2": 2, "I3": 3, "I4": 4, "I5": 5}
L1 = [i for i in rank if sum(1 for t in T if i in t) >= 2]


def dhp(M):
    buckets = defaultdict(list)
    for t in T:
        for a, b in combinations(sorted(t, key=rank.get), 2):
            buckets[(rank[a] * 10 + rank[b]) % M].append(f"{{{a},{b}}}")
    print(f"\nHash h(x,y) = (10*order(x) + order(y)) mod {M}")
    for h in range(M):
        print(f"   bucket {h:>2}: count={len(buckets[h]):<2} contents={buckets[h]}")
    keep = [(a, b) for a, b in combinations(L1, 2) if len(buckets[(rank[a] * 10 + rank[b]) % M]) >= 2]
    drop = [p for p in combinations(L1, 2) if p not in keep]
    print("   C2 kept  :", keep)
    print("   removed  :", drop)
    return buckets, keep, drop


b7, k7, d7 = dhp(7)      # textbook table: every bucket reaches 2, so nothing is pruned
assert [len(b7[h]) for h in range(7)] == [2, 2, 4, 2, 2, 4, 4] and d7 == []
b13, k13, d13 = dhp(13)  # bigger table, fewer collisions -> real pruning
assert d13 == [("I1", "I4"), ("I3", "I4"), ("I3", "I5"), ("I4", "I5")] and len(k13) == 6

# ------------------------------------------------------------------ distances
header("Problem 3.5  Distance metrics between x = (1, 2) and y = (3, 5)")
x, y = (1, 2), (3, 5)
print("Euclidean  :", r(euclid(x, y), 4), "= sqrt(13)")
print("Manhattan  :", manhattan(x, y))
print("Minkowski p=3:", r(minkowski(x, y, 3), 4))
print("Chebyshev  :", chebyshev(x, y))
assert r(euclid(x, y), 3) == 3.606 and manhattan(x, y) == 5 and chebyshev(x, y) == 3
assert r(minkowski(x, y, 3), 3) == 3.271

header("Problem 3.6  Binary attributes: SMC and Jaccard")
p = [1, 0, 0, 0, 1, 0, 1, 0, 0, 1]
q = [1, 1, 0, 0, 1, 0, 0, 0, 0, 1]
m11 = sum(a == b == 1 for a, b in zip(p, q)); m00 = sum(a == b == 0 for a, b in zip(p, q))
m10 = sum(a == 1 and b == 0 for a, b in zip(p, q)); m01 = sum(a == 0 and b == 1 for a, b in zip(p, q))
smc = Fraction(m11 + m00, len(p)); jac = Fraction(m11, m11 + m10 + m01)
print(f"M11={m11} M00={m00} M10={m10} M01={m01}  SMC={smc}={r(smc,2)}  Jaccard={jac}={r(jac,2)}  Jaccard distance={1-jac}")
assert (m11, m00, m10, m01) == (3, 5, 1, 1) and jac == Fraction(3, 5)

header("Problem 3.7  Cosine similarity of two term-frequency vectors")
d1 = [3, 2, 0, 5, 0, 0, 0, 2, 0, 0]
d2 = [1, 0, 0, 0, 0, 0, 0, 1, 0, 2]
print("cos(d1,d2) =", r(cosine(d1, d2), 4))
assert r(cosine(d1, d2), 2) == 0.31

header("Problem 3.8  Checking the four metric axioms numerically on 3 points")
pts = [(0, 0), (3, 4), (6, 0)]
for name, f in [("Euclidean", euclid), ("Manhattan", manhattan), ("Chebyshev", chebyshev)]:
    ok = True
    for a in pts:
        for b in pts:
            ok &= f(a, b) >= 0 and (f(a, b) == 0) == (a == b) and math.isclose(f(a, b), f(b, a))
            for c in pts:
                ok &= f(a, c) <= f(a, b) + f(b, c) + 1e-12
    print(f"   {name}: all four axioms hold on these points -> {ok}")
    assert ok
print("   d(A,C) Euclid =", euclid((0, 0), (6, 0)), "<= d(A,B)+d(B,C) =", euclid((0, 0), (3, 4)) + euclid((3, 4), (6, 0)))

header("Practice P1-P2 (units/03-association-rules/questions.md)")
TP = [["Bread", "Milk"], ["Bread", "Diaper", "Beer", "Eggs"], ["Milk", "Diaper", "Beer", "Coke"],
      ["Bread", "Milk", "Diaper", "Beer"], ["Bread", "Milk", "Diaper", "Coke"]]
FP_ = apriori(TP, 3)
print("\nrules, min confidence 75%:")
RP = rules(FP_, 5, Fraction(3, 4))
assert len(FP_) == 8 and max(len(k) for k in FP_) == 2
assert sum(1 for x in RP if x[3] >= Fraction(3, 4)) == 8
rootP, orderP, cntP, headsP = build_fp(TP, 3)
print("F-list:", orderP)
print("\n".join(show(rootP)))
assert orderP == ["Bread", "Diaper", "Milk", "Beer"]
print("\nAll Unit 3 checks passed.")
