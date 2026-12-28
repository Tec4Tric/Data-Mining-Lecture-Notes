# GCECT — PE(IT)701A Data Warehousing & Data Mining, 2016-17

**Paper:** B.Tech IT, Semester VII, PE(IT)701A · Full marks 75 · Time 3 hours
**Institution:** Government College of Engineering & Ceramic Technology, Kolkata — an autonomous college affiliated to MAKAUT. *This is the college's own semester paper, not a MAKAUT university paper*, but it follows the MAKAUT pattern and covers the same topics.
**Source:** PDF on gcect.ac.in (see [pyq/README.md](README.md#sources)). Question wording is paraphrased; all data tables and marks are as printed.

---

## Group A — MCQ (10 × 1)

Only the topics of the ten MCQs could be read (not the options): definition of a data warehouse; distance measure used by k-means; slice operation; web usage mining; alternatives to the star schema; other names for data mining; why the warehouse is separate from operational databases; why OLAP is not run on operational data; when to use querying vs data mining; when ROLAP is preferred over MOLAP. Expected answers:

| Topic | Expected answer |
|---|---|
| Data warehouse | subject-oriented, integrated, time-variant, non-volatile collection for decision support |
| k-means distance | Euclidean distance (to the centroid) |
| Slice | selects one value of one dimension → sub-cube |
| Web usage mining | mining web server logs / click streams for access patterns |
| Alternatives to star schema | snowflake schema, fact constellation (galaxy) |
| Other names for data mining | KDD, knowledge extraction, data/pattern analysis, data archaeology, data dredging |
| Separate warehouse | performance of OLTP + need for historical, integrated, summarised data |
| OLAP not on operational data | operational data is normalised for OLTP, needs concurrency control and logging, and lacks history/summaries |
| Query vs mining | if you know exactly what you want → DBMS query; if you only vaguely know the patterns → data mining |
| ROLAP over MOLAP | when data is very large or sparse and scalability matters |

## Group B — Short answer (any 4 × 5)

2. **Metadata and its categories** — [Unit 1 questions Q4](../units/01-introduction/questions.md#b-short-answer-5-marks).
3. **OLAP vs OLTP** — [Unit 1 §1.7](../units/01-introduction/README.md#why-a-separate-warehouse-oltp-vs-olap).
4. **Data mart; when appropriate** — appropriate when one department needs fast, focused analysis, when budget/time is limited, or as a first step towards an enterprise warehouse. [Unit 1 questions Q3](../units/01-introduction/questions.md#b-short-answer-5-marks).
5. **KDD and its relation to data mining** — [Unit 1 questions Q1](../units/01-introduction/questions.md#b-short-answer-5-marks).
6. **OLAP operations in the multidimensional model** — [Unit 1 §1.9](../units/01-introduction/README.md#19-olap-operations).
7. **CLARANS vs CLARA with an example** — [Unit 5 questions Q2](../units/05-cluster-analysis/questions.md#b-short-answer).

## Group C — Long answer (any 3 × 15)

### Q8. Star schema for a sales fact table; factless tables; attribute hierarchies; star vs snowflake
Full answer: [Unit 1 questions C-Q4](../units/01-introduction/questions.md#c-long-answer-15-marks).

### Q9. FP-tree construction; web usage vs structure vs content mining; PageRank
FP-tree method and example: [Unit 3 §3.3](../units/03-association-rules/README.md#33-fp-growth-frequent-pattern-tree). Web mining types: [Unit 7 §7.1](../units/07-web-mining/README.md#71-web-mining-and-its-three-types). PageRank with a worked example: [Unit 7 §7.3](../units/07-web-mining/README.md#73-pagerank).

### Q10. (a) Explain Apriori (6). (b) Find all frequent itemsets with σ = 20% (9)

| Row | A1 | A2 | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 1 |
| 2 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 1 |
| 3 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 0 |
| 4 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 |
| 6 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| 7 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 |
| 8 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| 9 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
| 10 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |

(a) Apriori algorithm: [Unit 3 §3.2](../units/03-association-rules/README.md#32-the-apriori-algorithm).

(b) **Solution.** 10 transactions, σ = 20% → minimum support count **2**.

Transactions as item lists: T1 {A1, A5, A6, A8}, T2 {A2, A4, A8}, T3 {A4, A5, A7}, T4 {A2, A3}, T5 {A5, A6, A7}, T6 {A2, A3, A4}, T7 {A2, A6, A7}, T8 {A5}, T9 {A2, A4, A6, A8}, T10 {A1, A3, A5, A7}.

**C1 → L1:** A1 2, A2 5, A3 3, A4 4, A5 5, A6 4, A7 4, A8 3 → all 8 items frequent (column sums).

**C2** (all 28 pairs counted; frequent ones marked ✔):

| Pair | Count | Pair | Count | Pair | Count | Pair | Count |
|---|---|---|---|---|---|---|---|
| A1A2 | 0 | A2A3 | **2 ✔** | A3A5 | 1 | A4A8 | **2 ✔** |
| A1A3 | 1 | A2A4 | **3 ✔** | A3A6 | 0 | A5A6 | **2 ✔** |
| A1A4 | 0 | A2A5 | 0 | A3A7 | 1 | A5A7 | **3 ✔** |
| A1A5 | **2 ✔** | A2A6 | **2 ✔** | A3A8 | 0 | A5A8 | 1 |
| A1A6 | 1 | A2A7 | 1 | A4A5 | 1 | A6A7 | **2 ✔** |
| A1A7 | 1 | A2A8 | **2 ✔** | A4A6 | 1 | A6A8 | **2 ✔** |
| A1A8 | 1 | A3A4 | 1 | A4A7 | 1 | A7A8 | 0 |

**L2** = {A1,A5}, {A2,A3}, {A2,A4}, {A2,A6}, {A2,A8}, {A4,A8}, {A5,A6}, {A5,A7}, {A6,A7}, {A6,A8} (10 pairs).

**C3** — join L2 pairs that share the first item, then prune:
- {A2,A3,A4}: {A3,A4} ∉ L2 → pruned. {A2,A3,A6}, {A2,A3,A8}: pruned ({A3,A6}, {A3,A8} ∉ L2).
- {A2,A4,A6}: {A4,A6} ∉ L2 → pruned. **{A2,A4,A8}**: all subsets in L2 → count = **2** (T2, T9) ✔.
- **{A2,A6,A8}**: all subsets in L2 → count = 1 (T9) ✘.
- **{A5,A6,A7}**: all subsets in L2 → count = 1 (T5) ✘.
- {A6,A7,A8}: {A7,A8} ∉ L2 → pruned.
- {A1,A5,…}: A1 pairs only with A5, so nothing to join.

**L3** = {A2, A4, A8}. **C4** is empty → stop.

**All frequent itemsets (19):** 8 single items + 10 pairs + {A2, A4, A8}.
Maximal frequent itemsets: {A2,A4,A8}, {A1,A5}, {A2,A3}, {A2,A6}, {A5,A6}, {A5,A7}, {A6,A7}, {A6,A8}.
Verified by [`scripts/pyq_numericals.py`](../scripts/pyq_numericals.py).

### Q11. (a) Similarity metrics in clustering; why categorical data is hard (6). (b) Two clusters of ten points, distance |xᵢ − xⱼ| + |yᵢ − yⱼ| (9)

(a) [Unit 5 questions Q4](../units/05-cluster-analysis/questions.md#b-short-answer).

(b) Points: X1 (2,6), X2 (3,4), X3 (3,8), X4 (4,7), X5 (6,2), X6 (6,4), X7 (7,3), X8 (7,4), X9 (8,5), X10 (7,6). The distance is **Manhattan**. Use **k-medoids (PAM)**, k = 2, initial medoids **X2 (3,4)** and **X8 (7,4)** (any two well-separated points are acceptable; state your choice).

**Step 1 — assign to the nearer medoid:**

| Point | d(·, X2) | d(·, X8) | Assigned |
|---|---|---|---|
| X1 (2,6) | 3 | 7 | X2 |
| X3 (3,8) | 4 | 8 | X2 |
| X4 (4,7) | 4 | 6 | X2 |
| X5 (6,2) | 5 | 3 | X8 |
| X6 (6,4) | 3 | 1 | X8 |
| X7 (7,3) | 5 | 1 | X8 |
| X9 (8,5) | 6 | 2 | X8 |
| X10 (7,6) | 6 | 2 | X8 |

Total cost = (3 + 4 + 4) + (3 + 1 + 1 + 2 + 2) = **20**.

**Step 2 — try a swap, e.g. X8 ↔ X7 (7,3):** new distances to X7: X5 2, X6 2, X8 1, X9 3, X10 3; the X2 side is unchanged (11). Cost = 11 + 11 = **22**. Swap cost S = 22 − 20 = **+2 > 0 → reject**.

**Step 3 — continue PAM (try every medoid / non-medoid swap):** swapping X2 with X1 gives cost **18** (X1 cluster: X2 3, X3 3, X4 3 = 9; X8 cluster = 9). No further swap lowers the cost below 18.

**Final clusters:** **{X1, X2, X3, X4}** and **{X5, X6, X7, X8, X9, X10}**, medoids X1 and X8, total cost 18. (X3 or X4 as the first medoid also gives cost 18 — a tie; the clusters are the same.)

*Alternative using k-means* with Manhattan distance and initial centroids X2, X8: iteration 1 gives the same two clusters with centroids (3, 6.25) and (6.83, 4); iteration 2 changes nothing → same final clusters.
Verified by [`scripts/pyq_numericals.py`](../scripts/pyq_numericals.py).

### Q12. (a) Clustering vs classification (3). (b) BIRCH, ROCK, CURE (6). (c) Bin-mean smoothing of ages, depth 3 (6)

(a) [Unit 5 §5.1](../units/05-cluster-analysis/README.md#51-what-is-clustering). (b) [Unit 5 §5.4](../units/05-cluster-analysis/README.md#54-hierarchical-methods--agglomerative-clustering). (c) Fully solved in [Unit 2 questions P4](../units/02-data-preprocessing/questions.md#c-numericals-full-solutions): bin means 14.67, 18.33, 21, 24, 26.67, 33.67, 35, 40.33, 56.

### Q13. (a) Multi-feature cube query (8). (b) k-means on five points (7)

(a) Query: group by all subsets of {item, region, month}; find the minimum shelf life in 2000 for each group, and the fraction of total sales due to tuples whose price < 100 and whose shelf life is within 25% (and within 50%) of the minimum shelf life.

*(i) Multi-feature cube graph:* a root node **R0** (the group, with aggregate `min(R0.shelf)` over all tuples of 2000 in the group) and two children: **R1** = tuples of R0 with price < 100 and shelf ≤ 1.25 × min(R0.shelf), aggregate `sum(R1.sales)`; **R2** = tuples of R0 with price < 100 and shelf ≤ 1.5 × min(R0.shelf), aggregate `sum(R2.sales)`. Both depend on R0's minimum.

```
            R0  [min(shelf)]  (all tuples of the group, year = 2000)
           /  \
         R1    R2
 price<100,      price<100,
 shelf<=1.25*min shelf<=1.5*min
 [sum(sales)]    [sum(sales)]
```

*(ii) Extended SQL (grouping variables):*
```sql
SELECT   item, region, month, MIN(R0.shelf),
         SUM(R1.sales) / SUM(R0.sales),  SUM(R2.sales) / SUM(R0.sales)
FROM     Purchases
WHERE    year = 2000
CUBE BY  item, region, month : R0, R1, R2
SUCH THAT R1.price < 100 AND R1.shelf <= 1.25 * MIN(R0.shelf)
     AND  R2.price < 100 AND R2.shelf <= 1.50 * MIN(R0.shelf)
```

*(iii) Distributive?* **No.** The minimum shelf life is distributive, but the R1/R2 sums depend on the group's own minimum, which is different at each level of the cube. A coarser group's fraction cannot be computed by combining its sub-groups' fractions (each sub-group used a different minimum), so the full cube cannot be built bottom-up from sub-aggregates — it is not a distributive multi-feature cube.

(b) Points X1 (0,2), X2 (0,0), X3 (1.5,0), X4 (5,0), X5 (5,2), k = 2. Start from the initial partition **C1 = {X1, X2, X4}, C2 = {X3, X5}** (the usual textbook start; state your assumption).

- Centroids: M1 = ((0+0+5)/3, (2+0+0)/3) = **(1.67, 0.67)**; M2 = ((1.5+5)/2, (0+2)/2) = **(3.25, 1)**.
- Within-cluster squared error: e₁² = 19.33, e₂² = 8.125, **E² = 27.46**.
- Reassign by Euclidean distance:

| Point | d(M1) | d(M2) | Cluster |
|---|---|---|---|
| X1 (0,2) | 2.13 | 3.40 | C1 |
| X2 (0,0) | 1.80 | 3.40 | C1 |
| X3 (1.5,0) | 0.69 | 2.02 | C1 |
| X4 (5,0) | 3.40 | 2.02 | C2 |
| X5 (5,2) | 3.59 | 2.02 | C2 |

- New clusters C1 = {X1, X2, X3}, C2 = {X4, X5}; centroids **(0.5, 0.67)** and **(5, 1)**.
- Reassigning again changes nothing → **converged**. Final E² = 4.17 + 2 = **6.17** (down from 27.46).
Verified by [`scripts/pyq_numericals.py`](../scripts/pyq_numericals.py).
