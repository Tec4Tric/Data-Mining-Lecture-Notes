# Unit 3 — Practice questions with solutions

Checked by [`scripts/unit03_association.py`](../../scripts/unit03_association.py) and [`scripts/pyq_numericals.py`](../../scripts/pyq_numericals.py). **[PYQ]** = from a real past paper.

## A. Multiple choice

1. **[PYQ WBUT 2013-14]** Which technique mines frequent patterns **without candidate generation**? (a) Partitioning (b) Apriori (c) FP-growth (d) Dynamic itemset counting — **(c).**
2. **[PYQ WBUT 2010]** Parameters used in association rule mining are (a) confidence and support (b) confidence and item count (c) support and item count (d) decision support, confidence and item count — **(a).**
3. **[PYQ WBUT 2010, 2011]** The algorithm that uses the idea of a "train running over the data" with stops at intervals to start counting new itemsets is (a) Apriori (b) Partition (c) Dynamic Itemset Counting (DIC) (d) FP-growth — **(c).**
4. **[PYQ WBUT 2009, 2011]** Mining an FP-tree proceeds by (a) counting item occurrences (b) dividing the database into partitions (c) starting from each frequent length-1 pattern, building its conditional pattern base of prefix paths and its conditional FP-tree (d) pruning infrequent itemsets — **(c).**
5. If {A, B, C} is frequent, which must also be frequent? (a) {A, B, C, D} (b) {A, D} (c) {B, C} (d) none — **(c)** (Apriori property).
6. Lift = 1 means X and Y are (a) positively correlated (b) independent (c) negatively correlated (d) identical — **(b).**
7. Which is **not** a metric axiom? (a) $d(x,y) \ge 0$ (b) $d(x,y) = d(y,x)$ (c) $d(x,z) \le d(x,y)+d(y,z)$ (d) $d(x,y) \le 1$ — **(d).**
8. The Manhattan distance between (1, 2) and (4, 6) is (a) 5 (b) 7 (c) 4 (d) 25 — **(b)** 3 + 4.
9. For asymmetric binary attributes the right similarity is (a) SMC (b) Jaccard (c) Euclidean (d) cosine — **(b).**
10. DHP mainly reduces the size of (a) $C_1$ (b) $C_2$ (c) $L_1$ (d) the final rule set — **(b).**

## B. Short answer

**Q1 [PYQ WBUT 2010] State the Apriori algorithm.** Write the property, the join/prune/scan loop and rule generation from §3.2.

**Q2 [PYQ WBUT 2013-14, Q9(c)] Demerits of Apriori.** (i) Scans the database once per level (k scans for k-itemsets). (ii) Generates very large candidate sets, e.g. $10^4$ frequent items give about $5\times10^7$ candidate pairs. (iii) Counting support for many candidates is costly. (iv) Long patterns need $2^{100}$-scale candidates (a 100-item pattern).

**Q3 [PYQ WBUT 2011] How does FP-growth overcome these shortcomings?** It compresses the database into an FP-tree in two scans, never generates candidates, and mines by divide-and-conquer on small conditional trees.

**Q4 [PYQ WBUT 2010] Partitioning technique.** Divide D into n non-overlapping partitions that fit in memory. Scan 1: find *local* frequent itemsets in each partition (local min_sup = min_sup × partition size). Any globally frequent itemset must be locally frequent in at least one partition, so the union of local frequent itemsets is the global candidate set. Scan 2: count these candidates in the full database. *Efficiency:* only two scans of D.

**Q5 [PYQ WBUT 2010] Dynamic Itemset Counting (DIC).** The database is divided into blocks marked by start points. New candidate itemsets can start being counted at any start point (not only at the end of a full scan), once all their subsets are estimated frequent. Like passengers boarding a train at any station, itemsets start counting early, so fewer full scans are needed than in Apriori.

**Q6 What is DHP? How does it reduce candidates?** See §3.4: hash every 2-itemset into buckets during the first scan; drop a candidate pair if its bucket count < min_sup; also trims the transactions.

**Q7 State the four axioms of a distance metric and verify them for Manhattan distance.** (1) Sum of absolute values ≥ 0. (2) It is 0 only if every $x_i = y_i$. (3) $\lvert x_i - y_i\rvert = \lvert y_i - x_i\rvert$. (4) For each coordinate $\lvert x_i - z_i\rvert \le \lvert x_i - y_i\rvert + \lvert y_i - z_i\rvert$; summing over i gives the triangle inequality.

## C. Numericals

**P1. Transactions: T1 {Bread, Milk}, T2 {Bread, Diaper, Beer, Eggs}, T3 {Milk, Diaper, Beer, Coke}, T4 {Bread, Milk, Diaper, Beer}, T5 {Bread, Milk, Diaper, Coke}. min support count = 3, min confidence = 75%. Find frequent itemsets and strong rules.**

- $C_1$: Beer 3, Bread 4, Coke 2 ✘, Diaper 4, Eggs 1 ✘, Milk 4 → $L_1$ = {Beer, Bread, Diaper, Milk}
- $C_2$: {Beer,Bread} 2 ✘, {Beer,Diaper} 3 ✔, {Beer,Milk} 2 ✘, {Bread,Diaper} 3 ✔, {Bread,Milk} 3 ✔, {Diaper,Milk} 3 ✔
- $C_3$: only {Bread, Diaper, Milk} survives pruning (its subsets are all in $L_2$); count 2 ✘ → $L_3$ = ∅
- Frequent itemsets: 4 + 4 = **8**
- Strong rules (8): Beer ⇒ Diaper (100%), Diaper ⇒ Beer (75%), Bread ⇒ Diaper (75%), Diaper ⇒ Bread (75%), Bread ⇒ Milk (75%), Milk ⇒ Bread (75%), Diaper ⇒ Milk (75%), Milk ⇒ Diaper (75%).
- Lift of Beer ⇒ Diaper = 1.0 / 0.8 = 1.25 (positive); lift of Bread ⇒ Milk = 0.75 / 0.8 = 0.94 (slightly negative).

**P2. Build the FP-tree for P1 (min count 3).**
F-list: Bread 4, Diaper 4, Milk 4, Beer 3 (ties in alphabetical order; any fixed tie order is accepted if stated).
Ordered transactions: T1 (Bread, Milk), T2 (Bread, Diaper, Beer), T3 (Diaper, Milk, Beer), T4 (Bread, Diaper, Milk, Beer), T5 (Bread, Diaper, Milk).

```
null
├── Bread:4
│   ├── Diaper:3
│   │   ├── Milk:2
│   │   │   └── Beer:1
│   │   └── Beer:1
│   └── Milk:1
└── Diaper:1
    └── Milk:1
        └── Beer:1
```

Conditional pattern base of Beer: {Bread, Diaper, Milk : 1}, {Bread, Diaper : 1}, {Diaper, Milk : 1} → item counts in the base: Diaper 3, Bread 2, Milk 2 → conditional FP-tree ⟨Diaper : 3⟩ → pattern {Diaper, Beer : 3}. Same answer as Apriori.

**P3. Main 9-transaction example (I1–I5):** full Apriori, FP-growth and DHP solutions are in the [tutorial](README.md#worked-example-32--apriori-min-support-count-2-min-confidence-70).

**P4 [PYQ WBUT 2013-14, Q9(b)]**, **P5 [PYQ GCECT 2016-17, Q10(b)]**, **P6 [PYQ WBUT 2011 Q9(a)]** — solved step by step in [pyq/](../../pyq/README.md).

**P7. Distances between x = (1, 2) and y = (3, 5).** Euclidean 3.606, Manhattan 5, Minkowski p=3 3.271, Chebyshev 3 (see §3.5).

**P8. Binary vectors p = 1000101001, q = 1100100001.** SMC 0.8, Jaccard 0.6 (see §3.5).
