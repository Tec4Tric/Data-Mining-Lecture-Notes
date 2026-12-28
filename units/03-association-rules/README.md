# Unit 3 — Association Rule Mining and Distance Metrics

> **Syllabus (Module 3, 5 lectures):** market-basket analysis basics, Apriori algorithm, frequent-pattern tree (FP-growth), Direct Hashing and Pruning (DHP); distance metrics: examples and the four axioms.
>
> **Exam weight:** an Apriori numerical (find frequent itemsets and strong rules) is in almost every long-answer section. FP-tree construction is the next most common.

Every number here was recomputed and checked by computer.

---

## 3.1 Market-basket analysis — basic terms

- **Item set** $I = \{i_1, \dots, i_m\}$; a **transaction** $T \subseteq I$; database $D$ of $N$ transactions.
- **k-itemset:** an itemset with *k* items.
- **Support count** σ(X): number of transactions containing X.
- **Association rule** $X \Rightarrow Y$, with $X \cap Y = \emptyset$.

$$\text{support}(X \Rightarrow Y) = P(X \cup Y) = \frac{\sigma(X \cup Y)}{N}$$

$$\text{confidence}(X \Rightarrow Y) = P(Y \mid X) = \frac{\sigma(X \cup Y)}{\sigma(X)}$$

$$\text{lift}(X \Rightarrow Y) = \frac{\text{confidence}(X \Rightarrow Y)}{\text{support}(Y)} = \frac{P(X \cup Y)}{P(X)\,P(Y)}$$

- **Frequent itemset:** support ≥ min_sup.
- **Strong rule:** support ≥ min_sup **and** confidence ≥ min_conf.
- Lift > 1: positive correlation; = 1: independent; < 1: negative correlation.

**Two-step process:** (1) find all frequent itemsets; (2) generate strong rules from them. Step 1 is the expensive part.

### Worked example 3.1 — why lift matters

10,000 transactions: 6,000 contain computer games, 7,500 videos, 4,000 both. Rule *games ⇒ videos*:
support $= 4000/10000 = 40\%$, confidence $= 4000/6000 = 66.67\%$, lift $= 0.6667/0.75 = \mathbf{0.889}$.
The rule looks strong (40%, 67%), but lift < 1: buying games actually makes buying videos **less** likely than average. Support and confidence alone can mislead.

## 3.2 The Apriori algorithm

**Apriori property (anti-monotone / downward closure):** *every non-empty subset of a frequent itemset must be frequent.* Equivalently, if an itemset is infrequent, all its supersets are infrequent — so they can be pruned without counting.

**Algorithm (level-wise search):**
1. Scan D to count each item → $C_1$; keep those with count ≥ min_sup → $L_1$.
2. For k = 2, 3, …:
   - **Join:** $C_k = L_{k-1} \bowtie L_{k-1}$ (join two (k−1)-itemsets that share their first k−2 items).
   - **Prune:** remove any candidate with a (k−1)-subset not in $L_{k-1}$.
   - **Scan** D to count candidates; $L_k$ = candidates with count ≥ min_sup.
3. Stop when $L_k$ is empty.

**Rule generation:** for every frequent itemset *l* and every non-empty proper subset *s*, output $s \Rightarrow (l - s)$ if $\sigma(l)/\sigma(s) \ge$ min_conf.

### Worked example 3.2 — Apriori (min support count 2, min confidence 70%)

| TID | Items |
|---|---|
| T100 | I1, I2, I5 |
| T200 | I2, I4 |
| T300 | I2, I3 |
| T400 | I1, I2, I4 |
| T500 | I1, I3 |
| T600 | I2, I3 |
| T700 | I1, I3 |
| T800 | I1, I2, I3, I5 |
| T900 | I1, I2, I3 |

**C1 → L1:** I1:6, I2:7, I3:6, I4:2, I5:2 — all ≥ 2, so $L_1$ = all five.

**C2 (10 pairs):**

| Itemset | Count | | Itemset | Count |
|---|---|---|---|---|
| {I1,I2} | 4 ✔ | | {I2,I4} | 2 ✔ |
| {I1,I3} | 4 ✔ | | {I2,I5} | 2 ✔ |
| {I1,I4} | 1 ✘ | | {I3,I4} | 0 ✘ |
| {I1,I5} | 2 ✔ | | {I3,I5} | 1 ✘ |
| {I2,I3} | 4 ✔ | | {I4,I5} | 0 ✘ |

$L_2$ = {I1,I2}, {I1,I3}, {I1,I5}, {I2,I3}, {I2,I4}, {I2,I5}.

**C3:** joining gives {I1,I2,I3}, {I1,I2,I5}, {I1,I3,I5}, {I2,I3,I4}, {I2,I3,I5}, {I2,I4,I5}. *Prune* with the Apriori property: {I1,I3,I5} has subset {I3,I5} ∉ L2; {I2,I3,I4} has {I3,I4} ∉ L2; {I2,I3,I5} has {I3,I5} ∉ L2; {I2,I4,I5} has {I4,I5} ∉ L2. Remaining candidates: {I1,I2,I3}: 2 ✔, {I1,I2,I5}: 2 ✔. $L_3$ = {I1,I2,I3}, {I1,I2,I5}.

**C4:** {I1,I2,I3,I5} is pruned since {I2,I3,I5} ∉ L3. Stop. Total frequent itemsets = 5 + 6 + 2 = **13**.

**Rules from {I1, I2, I5}** (σ = 2):

| Rule | Confidence | Strong (≥ 70%)? |
|---|---|---|
| I1 ∧ I2 ⇒ I5 | 2/4 = 50% | no |
| I1 ∧ I5 ⇒ I2 | 2/2 = 100% | **yes** |
| I2 ∧ I5 ⇒ I1 | 2/2 = 100% | **yes** |
| I1 ⇒ I2 ∧ I5 | 2/6 = 33% | no |
| I2 ⇒ I1 ∧ I5 | 2/7 = 29% | no |
| I5 ⇒ I1 ∧ I2 | 2/2 = 100% | **yes** |

**Limitations of Apriori:** many database scans (one per level); huge candidate sets (10⁴ frequent 1-itemsets → about 5 × 10⁷ candidate 2-itemsets); costly support counting. Improvements: hashing (DHP), transaction reduction, partitioning, sampling, dynamic itemset counting (DIC), and FP-growth.

<!-- fig:apriori -->

## 3.3 FP-growth (Frequent-Pattern tree)

Mines frequent itemsets **without candidate generation**, using **two database scans**.

1. **Scan 1:** count items, drop infrequent ones, sort the rest by descending support → **F-list**.
2. **Scan 2:** for each transaction, keep frequent items in F-list order and insert as a path from the root (`null`); shared prefixes share nodes and their counts increase. A **header table** links all nodes of each item.
3. **Mining:** for each item, starting from the **least** frequent: collect its **conditional pattern base** (prefix paths with counts) → build its **conditional FP-tree** (keep items with count ≥ min_sup) → generate patterns by adding the item as a suffix; recurse.

### Worked example 3.3 — FP-tree on the same 9 transactions (min count 2)

F-list: **I2:7, I1:6, I3:6, I4:2, I5:2** (ties broken by item name).

Ordered transactions: T100 (I2, I1, I5), T200 (I2, I4), T300 (I2, I3), T400 (I2, I1, I4), T500 (I1, I3), T600 (I2, I3), T700 (I1, I3), T800 (I2, I1, I3, I5), T900 (I2, I1, I3).

```
null
├── I2:7
│   ├── I1:4
│   │   ├── I3:2
│   │   │   └── I5:1
│   │   ├── I4:1
│   │   └── I5:1
│   ├── I3:2
│   └── I4:1
└── I1:2
    └── I3:2
```

| Item | Conditional pattern base | Conditional FP-tree | Frequent patterns |
|---|---|---|---|
| I5 | {I2,I1:1}, {I2,I1,I3:1} | ⟨I2:2, I1:2⟩ | {I2,I5:2}, {I1,I5:2}, {I2,I1,I5:2} |
| I4 | {I2,I1:1}, {I2:1} | ⟨I2:2⟩ | {I2,I4:2} |
| I3 | {I2,I1:2}, {I2:2}, {I1:2} | ⟨I2:4, I1:2⟩, ⟨I1:2⟩ | {I2,I3:4}, {I1,I3:4}, {I2,I1,I3:2} |
| I1 | {I2:4} | ⟨I2:4⟩ | {I2,I1:4} |

The result is exactly the same 13 frequent itemsets as Apriori (the script checks this).

**FP-growth vs Apriori:** no candidate generation, only 2 scans, compressed tree in memory, divide-and-conquer. Disadvantage: the tree may not fit in memory for very large, sparse data.

<!-- fig:fptree -->

## 3.4 Direct Hashing and Pruning (DHP)

DHP (Park, Chen and Yu, 1995) improves Apriori's **2-itemset** step, where candidate sets are largest.

- During the scan that counts 1-itemsets, also generate **every 2-itemset** of each transaction and hash it into a **hash table** of buckets, incrementing the bucket count.
- A 2-itemset can be frequent only if its **bucket count ≥ min_sup** (the bucket count is an upper bound on the pair's support). So when building $C_2$ from $L_1$, discard pairs whose bucket count is below min_sup.
- DHP also **trims transactions**: items/transactions that cannot contribute to longer frequent itemsets are removed in later scans.

### Worked example 3.4 — DHP on the 9 transactions (min count 2)

Order: I1 = 1, …, I5 = 5. Hash function $h(x, y) = (10\cdot\text{order}(x) + \text{order}(y)) \bmod 13$.

| Bucket | Pairs hashed (with repetitions) | Count | Pairs kept? |
|---|---|---|---|
| 0 | {I1,I3} ×4 | 4 | ✔ |
| 1 | {I1,I4} | 1 | ✘ pruned |
| 2 | {I1,I5} ×2 | 2 | ✔ |
| 3–8 | — | 0 | — |
| 9 | {I3,I5} | 1 | ✘ pruned |
| 10 | {I2,I3} ×4 | 4 | ✔ |
| 11 | {I2,I4} ×2 | 2 | ✔ |
| 12 | {I1,I2} ×4, {I2,I5} ×2 | 6 | ✔ |

{I3,I4} and {I4,I5} hash to empty buckets (3 and 8). So $C_2$ shrinks from **10** candidates (plain Apriori) to **6**, which are exactly the frequent pairs.

*Note:* with the textbook hash $h = (10x + y) \bmod 7$ every bucket reaches count 2 here, so nothing is pruned. A larger table means fewer collisions and more pruning; collisions can only make DHP keep extra candidates, never lose a frequent one.

## 3.5 Distance metrics and the four axioms

A function *d* is a **metric** if, for all points x, y, z:

1. **Non-negativity:** $d(x, y) \ge 0$
2. **Identity of indiscernibles:** $d(x, y) = 0 \iff x = y$
3. **Symmetry:** $d(x, y) = d(y, x)$
4. **Triangle inequality:** $d(x, z) \le d(x, y) + d(y, z)$

### Common distances (x and y are n-dimensional)

| Name | Formula |
|---|---|
| Euclidean ($L_2$) | $\sqrt{\sum_i (x_i - y_i)^2}$ |
| Manhattan / city-block ($L_1$) | $\sum_i \lvert x_i - y_i \rvert$ |
| Minkowski ($L_p$) | $\left(\sum_i \lvert x_i - y_i\rvert^p\right)^{1/p}$, p ≥ 1 |
| Chebyshev / supremum ($L_\infty$) | $\max_i \lvert x_i - y_i\rvert$ |
| Hamming | number of positions where the values differ |
| Cosine similarity | $\dfrac{x \cdot y}{\lVert x\rVert\,\lVert y\rVert}$ (distance $= 1 - \cos$) |

**Binary data** (counts $M_{11}, M_{00}, M_{10}, M_{01}$):
- Simple matching coefficient (symmetric binary): $SMC = \dfrac{M_{11}+M_{00}}{M_{11}+M_{00}+M_{10}+M_{01}}$
- Jaccard coefficient (asymmetric binary): $J = \dfrac{M_{11}}{M_{11}+M_{10}+M_{01}}$, Jaccard distance $= 1 - J$

### Worked example 3.5

x = (1, 2), y = (3, 5): Euclidean $= \sqrt{4 + 9} = \sqrt{13} = \mathbf{3.606}$; Manhattan $= 2 + 3 = \mathbf{5}$; Minkowski (p = 3) $= (8 + 27)^{1/3} = \mathbf{3.271}$; Chebyshev $= \max(2, 3) = \mathbf{3}$. Note $L_\infty \le L_3 \le L_2 \le L_1$.

<!-- fig:distance -->

### Worked example 3.6 — binary vectors

p = 1 0 0 0 1 0 1 0 0 1, q = 1 1 0 0 1 0 0 0 0 1 → $M_{11} = 3$, $M_{00} = 5$, $M_{10} = 1$, $M_{01} = 1$.
SMC = 8/10 = **0.8**; Jaccard = 3/5 = **0.6**; Jaccard distance = **0.4**.

### Worked example 3.7 — cosine similarity

d1 = (3, 2, 0, 5, 0, 0, 0, 2, 0, 0), d2 = (1, 0, 0, 0, 0, 0, 0, 1, 0, 2).
$d_1\cdot d_2 = 3 + 2 = 5$; $\lVert d_1\rVert = \sqrt{42} = 6.481$; $\lVert d_2\rVert = \sqrt{6} = 2.449$; $\cos = 5/(6.481 \times 2.449) = \mathbf{0.315}$.

### Worked example 3.8 — checking the triangle inequality

A = (0, 0), B = (3, 4), C = (6, 0): $d(A,C) = 6 \le d(A,B) + d(B,C) = 5 + 5 = 10$ ✔.
**Not every similarity gives a metric:** cosine distance $1 - \cos$ breaks the triangle inequality in general, and squared Euclidean distance also breaks it (points 0, 1, 2 on a line: $4 > 1 + 1$).

---

## Quick revision box

- support = σ(X∪Y)/N; confidence = σ(X∪Y)/σ(X); lift = conf/sup(Y).
- Apriori property: subsets of frequent sets are frequent → prune supersets of infrequent sets.
- Apriori = join + prune + scan per level. Many scans, many candidates.
- FP-growth = 2 scans, F-list order, tree, conditional pattern bases, **no candidates**.
- DHP = hash all 2-itemsets into buckets during scan 1; drop pairs whose bucket count < min_sup; trim transactions.
- Metric axioms: d ≥ 0; d = 0 iff same; symmetric; triangle inequality.
- $L_1$ (Manhattan), $L_2$ (Euclidean), $L_\infty$ (Chebyshev); Jaccard for asymmetric binary; SMC for symmetric binary; cosine for text.

➡️ Practice: [questions.md](questions.md)
