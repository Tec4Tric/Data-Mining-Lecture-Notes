# WBUT (now MAKAUT) — B.Tech IT, Data Warehousing & Data Mining, 2011

**Paper:** CS/B.Tech (IT), 2011 · Full marks 70 · Time 3 hours
**Source:** Studocu preview (see [pyq/README.md](README.md#sources)). The preview is **incomplete**: Group A items vii–x and Questions 2–4 are missing, and Q9's support/confidence values are not legible. Wording is paraphrased; data tables are as printed.

---

## Group A — MCQ (visible items)

| # | Question (paraphrased) | Answer |
|---|---|---|
| i | Most distinguishing characteristic of DSS (decision-support) data: granularity / timespan / dimensionality / data currency | **(c) dimensionality** — DSS data is viewed along many dimensions |
| ii | Relationship between the fact table and each dimension table: 1:1 / 1:M / M:1 / M:M | **(b) 1:M** — one dimension row, many fact rows (seen from the fact side it is M:1) |
| iii | Optimised warehouse design: normalise facts & denormalise dimensions / normalise both / denormalise both / normalise dimensions & denormalise facts | **(a)** — in a star schema the fact table is already normalised (keys + measures, no repeated descriptions) while dimension tables are denormalised for fast, simple queries. *Some guides argue for (d), since snowflaking normalises dimensions; if you choose differently, justify it in one line.* |
| iv | Data-warehouse architecture is only an overall guideline, not a blueprint (True/False) | **False** — the statement is from Ponniah's *Data Warehousing Fundamentals* (Ch. 7 exercises), where the architecture is the plan (blueprint) for how all components are knit together into one working system |
| v | Major drawback of CLARANS | **(b) assumes all objects fit in main memory and is sensitive to input order** |
| vi | Algorithm using the "train running over the data" idea | **(c) Dynamic (Itemset) Counting** |

## Group B (visible items)

**5. CF-tree operations** (the second term is illegible in the source). A **CF-tree** (BIRCH) is a height-balanced tree whose nodes store clustering features CF = (N, LS, SS). *Insertion:* descend from the root choosing the closest child CF; at the leaf, absorb the point into the closest entry if the new radius/diameter stays below the threshold T, else add a new entry; if the leaf has more than L entries, split it and propagate the split upwards (B = branching factor). *Rebuilding:* if memory runs out, increase T and rebuild a smaller tree from the leaf entries. CFs are additive, so updates are O(1) per level.

**6. Sequence mining and its relation to temporal mining.** [Unit 6 questions Q2](../units/06-text-time-series-stream-graph/questions.md#b-short-answer).

## Group C — Long answer

### Q7. (a) OLAP cube. (b) Hospital warehouse: doctor, time, patient; measures count, charge — (i) star schema, (ii) OLAP operations for total fee per doctor in a year. (c) OLAP architecture.
(a) An OLAP cube is a multidimensional array of measures indexed by dimensions (e.g., sales by time × item × location), with every cuboid (group-by) available for roll-up, drill-down, slice and dice. (b) [Unit 1 questions C-Q2](../units/01-introduction/questions.md#c-long-answer-15-marks). (c) Three-tier diagram with the OLAP server in the middle tier, ROLAP/MOLAP/HOLAP — [Unit 1 §1.7](../units/01-introduction/README.md#three-tier-architecture).

### Q8. Star schema for sales with location, time, product, person (5); factless table (2); attribute hierarchies (5); star vs snowflake (3)
[Unit 1 questions C-Q4](../units/01-introduction/questions.md#c-long-answer-15-marks).

### Q9(a). Apriori on five transactions (5)

| TID | Items |
|---|---|
| T1 | Bread, Jelly, Butter |
| T2 | Bread, Butter |
| T3 | Bread, Milk, Butter |
| T4 | Coke, Bread |
| T5 | Coke, Milk |

> ⚠️ The minimum support and confidence are not legible in the source. This data set is the standard textbook example (Dunham) that uses **min support 30% and min confidence 50%**, so we solve with those values. If your copy shows other values, redo the counting with the same steps.

Minimum support count = ⌈0.3 × 5⌉ = **2**.
- **C1:** Bread 4, Butter 3, Coke 2, Jelly 1 ✘, Milk 2 → L1 = {Bread, Butter, Coke, Milk}
- **C2:** {Bread, Butter} **3 ✔**, {Bread, Coke} 1, {Bread, Milk} 1, {Butter, Coke} 0, {Butter, Milk} 1, {Coke, Milk} 1 → L2 = {Bread, Butter}
- **C3:** none → stop.

Rules: **Bread ⇒ Butter** (support 60%, confidence 3/4 = **75%**) and **Butter ⇒ Bread** (support 60%, confidence 3/3 = **100%**) — both strong.

### Q10(a). Agglomerative clustering of five items (dendrogram)

|   | A | B | C | D | E |
|---|---|---|---|---|---|
| A | 0 | 1 | 2 | 2 | 3 |
| B | 1 | 0 | 2 | 4 | 3 |
| C | 2 | 2 | 0 | 1 | 5 |
| D | 2 | 4 | 1 | 0 | 3 |
| E | 3 | 3 | 5 | 3 | 0 |

**Single linkage:**
1. Smallest distance 1, for both A–B and C–D (a tie) → merge **{A,B}** and **{C,D}** at level 1.
2. d(AB, CD) = min(2, 2, 2, 4) = **2**; d(AB, E) = min(3, 3) = 3; d(CD, E) = min(5, 3) = 3 → merge **{A,B,C,D}** at level 2.
3. d(ABCD, E) = **3** → merge everything at level 3.

```
level
  3 |         ┌─────────────┐
  2 |   ┌─────┴─────┐       │
  1 | ┌─┴─┐       ┌─┴─┐     │
  0 | A   B       C   D     E
```

A and B join at 1, C and D join at 1, {A,B} and {C,D} join at 2, and E joins last at 3.

**Complete linkage:** {A,B} and {C,D} at 1; then d(AB, E) = max(3, 3) = 3, d(AB, CD) = max(2, 2, 2, 4) = 4, d(CD, E) = 5 → merge **{A,B,E}** at 3; finally everything at **5**.
**Average linkage:** {A,B} and {C,D} at 1; d(AB, CD) = (2 + 2 + 2 + 4)/4 = **2.5** → merge at 2.5; d(ABCD, E) = (3 + 3 + 5 + 3)/4 = **3.5**.

*The source mentions a threshold step value ("0.9"/"1"?), which is not clearly legible. With thresholds 1, 2, 3, … single linkage gives the clusterings: level 0: five singletons; level 1: {A,B}, {C,D}, {E}; level 2: {A,B,C,D}, {E}; level 3: one cluster.*

### Q10(b). BIRCH clustering features: CF1 = (2, 8, 18), CF2 = (3, 6, 14) (6)

For one-dimensional data CF = (N, LS, SS): centroid $x_0 = LS/N$, radius $R = \sqrt{SS/N - x_0^2}$, diameter $D = \sqrt{\dfrac{2N\cdot SS - 2LS^2}{N(N-1)}}$, average inter-cluster distance $D_2 = \sqrt{\dfrac{N_2 SS_1 + N_1 SS_2 - 2\,LS_1 LS_2}{N_1 N_2}}$.

> ⚠️ **CF1 as printed is impossible.** Two numbers that add up to 8 have sum of squares at least $8^2/2 = 32$, but SS₁ = 18. The formulas then give $R_1^2 = 9 - 16 = -7 < 0$. This is a misprint in the source. Students should point this out; we solve with **CF1 = (2, 8, 34)**, which is the points {3, 5}. (CF2 = (3, 6, 14) is valid: the points {1, 2, 3}.)

| | C1 = (2, 8, 34) | C2 = (3, 6, 14) |
|---|---|---|
| (i) Centroid | 8/2 = **4** | 6/3 = **2** |
| (ii) Radius | $\sqrt{17 - 16} = \mathbf{1}$ | $\sqrt{14/3 - 4} = \sqrt{0.667} = \mathbf{0.816}$ |
| (iii) Diameter | $\sqrt{(136 - 128)/2} = \mathbf{2}$ | $\sqrt{(84 - 72)/6} = \sqrt{2} = \mathbf{1.414}$ |

(iv) $D_2 = \sqrt{\dfrac{3(34) + 2(14) - 2(8)(6)}{2 \times 3}} = \sqrt{\dfrac{102 + 28 - 96}{6}} = \sqrt{5.667} = \mathbf{2.380}$ (equals the RMS distance over all 6 cross pairs of {3,5} × {1,2,3} — checked in code).

With the misprinted SS₁ = 18 the same formula gives $(54 + 28 - 96)/6 < 0$, confirming that the printed CF1 cannot be a real cluster.

## Q11. Short notes (any 3)
(a) MOLAP — [Unit 1 questions C-Q3](../units/01-introduction/questions.md#c-long-answer-15-marks). (b) Data warehouse — [Unit 1 §1.7](../units/01-introduction/README.md#17-introduction-to-data-warehousing). (c) ROCK vs CACTUS: ROCK clusters categorical data hierarchically using *links* (common neighbours); CACTUS clusters categorical data by summarising attribute-value co-occurrence counts in a few scans and growing cluster projections — faster than ROCK on large data. (d) GSP vs SPADE — [Unit 6 questions Q3](../units/06-text-time-series-stream-graph/questions.md#b-short-answer). (e) Decision-tree construction with presorting (SLIQ/SPRINT): numeric attributes are sorted once into attribute lists at the start, so the best split point for every node is found in one linear scan instead of re-sorting at each node — this makes tree induction scalable to data that does not fit in memory.

All numericals verified by [`scripts/pyq_numericals.py`](../scripts/pyq_numericals.py).
