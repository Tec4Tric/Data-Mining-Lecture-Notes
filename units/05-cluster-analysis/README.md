# Unit 5 — Cluster Analysis

> **Syllabus (Module 5, 7 lectures):** types of data in cluster analysis; partitioning methods — k-means, k-medoids, PAM, CLARA, CLARANS; hierarchical methods — agglomerative clustering; density-based — DBSCAN; grid-based — STING.
>
> **Exam weight:** a k-means or k-medoids numerical is very common; CLARA vs CLARANS and DBSCAN are frequent short questions.

Every number here was recomputed and checked by computer.

---

## 5.1 What is clustering?

**Clustering** groups data objects so that objects in the same cluster are **similar** (high intra-cluster similarity) and objects in different clusters are **dissimilar** (low inter-cluster similarity). It is **unsupervised** — no class labels.

| Clustering | Classification |
|---|---|
| unsupervised (no labels) | supervised (labelled training data) |
| groups are discovered | classes are predefined |
| e.g., k-means, DBSCAN | e.g., decision tree, Naïve Bayes |

**Requirements of a good clustering method:** scalability; ability to handle different attribute types; discovery of clusters of **arbitrary shape**; minimal domain knowledge for input parameters; robustness to noise and outliers; insensitivity to input order; handling high dimensionality; interpretability.

## 5.2 Types of data in cluster analysis

Two data structures:
- **Data matrix** (object-by-attribute, *n × p*): rows = objects, columns = attributes ("two-mode").
- **Dissimilarity matrix** (object-by-object, *n × n*, lower triangular, d(i, i) = 0) ("one-mode").

| Type | How dissimilarity is computed |
|---|---|
| **Interval-scaled** (numeric) | standardise first (z-score or mean absolute deviation), then Euclidean / Manhattan / Minkowski |
| **Binary** | symmetric: $d = \frac{r+s}{q+r+s+t}$; asymmetric: $d = \frac{r+s}{q+r+s}$ (Jaccard distance), where q = 1-1 matches, t = 0-0, r and s = mismatches |
| **Nominal** (categorical) | simple matching: $d(i,j) = \frac{p - m}{p}$, m = number of matching attributes, p = total attributes |
| **Ordinal** | replace value by rank $r_{if} \in \{1..M_f\}$, map to [0,1] by $z = \frac{r-1}{M_f-1}$, then treat as interval |
| **Ratio-scaled** (e.g., exponential growth) | apply log transform, then treat as interval |
| **Mixed types** | weighted combination: $d(i,j) = \frac{\sum_f \delta_{ij}^{(f)} d_{ij}^{(f)}}{\sum_f \delta_{ij}^{(f)}}$ |

**Why categorical data is hard to cluster** (a past-paper question): there is no natural order or mean, so centroids cannot be computed (k-means fails), and simple matching gives coarse distances. Methods like k-modes or ROCK (links between neighbours) are used instead.

## 5.3 Partitioning methods

Given *k*, divide n objects into k clusters to optimise a criterion, usually the **sum of squared errors**:

$$E = \sum_{i=1}^{k} \sum_{p \in C_i} \text{dist}(p, c_i)^2$$

### k-means

1. Choose k initial centroids (randomly or given).
2. **Assign** each object to the nearest centroid.
3. **Update** each centroid to the mean of its cluster.
4. Repeat 2–3 until assignments (centroids) no longer change.

Complexity O(nkt). Pros: simple, efficient. Cons: k must be given; sensitive to initial centroids, noise and outliers (a mean is pulled by outliers); finds only convex (spherical) clusters; needs numeric data.

#### Worked example 5.1 — k-means, k = 3

Points: A1(2,10), A2(2,5), A3(8,4), B1(5,8), B2(7,5), B3(6,4), C1(1,2), C2(4,9). Initial centroids A1, B1, C1. Euclidean distance.

**Iteration 1** (centroids (2,10), (5,8), (1,2)):

| Point | d to c1 | d to c2 | d to c3 | Cluster |
|---|---|---|---|---|
| A1 (2,10) | 0 | 3.606 | 8.062 | 1 |
| A2 (2,5) | 5.000 | 4.243 | 3.162 | 3 |
| A3 (8,4) | 8.485 | 5.000 | 7.280 | 2 |
| B1 (5,8) | 3.606 | 0 | 7.211 | 2 |
| B2 (7,5) | 7.071 | 3.606 | 6.708 | 2 |
| B3 (6,4) | 7.211 | 4.123 | 5.385 | 2 |
| C1 (1,2) | 8.062 | 7.211 | 0 | 3 |
| C2 (4,9) | 2.236 | 1.414 | 7.616 | 2 |

New centroids: c1 = (2, 10); c2 = mean of A3, B1, B2, B3, C2 = **(6, 6)**; c3 = mean of A2, C1 = **(1.5, 3.5)**.

**Iteration 2:** C2 moves to cluster 1 (d = 2.236 vs 3.606). Clusters {A1, C2}, {A3, B1, B2, B3}, {A2, C1}; centroids (3, 9.5), (6.5, 5.25), (1.5, 3.5).

**Iteration 3:** B1 moves to cluster 1 (2.5 vs 3.132). Clusters {A1, B1, C2}, {A3, B2, B3}, {A2, C1}; centroids **(3.67, 9), (7, 4.33), (1.5, 3.5)**.

**Iteration 4:** no point changes cluster → **converged**.
Final: **C1 = {A1, B1, C2}, C2 = {A3, B2, B3}, C3 = {A2, C1}**, SSE = 14.33.

<!-- fig:kmeans -->

### k-medoids and PAM

A **medoid** is the most centrally located *actual object* of a cluster. Using medoids instead of means makes the method **robust to outliers** and usable with any dissimilarity.

**PAM (Partitioning Around Medoids):**
1. Select k objects as initial medoids.
2. Assign every non-medoid to the nearest medoid; total cost = sum of distances.
3. For each pair (medoid $o_j$, non-medoid $o_h$): compute the **swap cost** $S = \text{cost(after swap)} - \text{cost(before)}$.
4. If the minimum S < 0, perform that swap and go to step 2; otherwise stop.

Cost per iteration O(k(n−k)²) — fine for small data, too slow for large data.

#### Worked example 5.2 — PAM, k = 2, Manhattan distance

O1(1,2), O2(2,2), O3(2,3), O4(6,7), O5(7,7), O6(7,8), O7(3,2). Initial medoids O1, O4.
- Cost with {O1, O4}: O2→O1 (1), O3→O1 (2), O7→O1 (2), O5→O4 (1), O6→O4 (2) → **8**.
- Best swap O1 → O2: cost 6 (S = −2) → accept.
- Best swap O4 → O5: cost 5 (S = −1) → accept.
- No further swap lowers the cost → stop.
Final medoids **O2, O5**; clusters {O1, O2, O3, O7} and {O4, O5, O6}; total cost **5**.

### CLARA and CLARANS (for large data)

| | PAM | CLARA | CLARANS |
|---|---|---|---|
| Idea | try all swaps on the whole data | run PAM on several **random samples** (e.g., 5 samples of size 40 + 2k); keep the medoid set with the lowest cost on the **whole** data | **randomised search**: from the current medoid set, try a random neighbour (one swap); move if cheaper; stop after *maxneighbor* failures; repeat *numlocal* times |
| Data size | small | large | large |
| Weakness | O(k(n−k)²) per iteration | quality depends on the sample: if the best medoids are not in any sample, CLARA cannot find them | still O(n²) in the worst case; results depend on random choices; assumes data fits in memory |
| Strength | exact local search | scales well | usually better quality than CLARA, not tied to one fixed sample |

**CLARANS vs CLARA in one line:** CLARA restricts the search to fixed samples; CLARANS samples **neighbours dynamically** during the search over the whole graph of medoid sets, so each step can reach any object.

## 5.4 Hierarchical methods — agglomerative clustering

**Agglomerative (bottom-up, AGNES):** start with each object as its own cluster; repeatedly **merge the two closest clusters** until one cluster remains (or k clusters). The merge history is drawn as a **dendrogram**; cutting it at a height gives a clustering. (Divisive / DIANA is top-down.)

Inter-cluster distance (linkage):

| Linkage | Distance between clusters $C_i$, $C_j$ |
|---|---|
| **Single** (MIN) | smallest distance between a point in $C_i$ and a point in $C_j$ |
| **Complete** (MAX) | largest such distance |
| **Average** | mean of all pairwise distances |
| Centroid | distance between the centroids |

Single link finds elongated chains (and suffers from "chaining"); complete link finds compact clusters and is sensitive to outliers.

#### Worked example 5.3 — five objects

| | A | B | C | D | E |
|---|---|---|---|---|---|
| A | 0 | 2 | 6 | 10 | 9 |
| B | 2 | 0 | 5 | 9 | 8 |
| C | 6 | 5 | 0 | 4 | 5 |
| D | 10 | 9 | 4 | 0 | 3 |
| E | 9 | 8 | 5 | 3 | 0 |

**Single linkage:**
1. Smallest entry d(A,B) = 2 → merge **{A,B}** at height 2.
2. Update: d(AB,C) = min(6,5) = 5, d(AB,D) = 9, d(AB,E) = 8. Smallest is d(D,E) = 3 → merge **{D,E}** at 3.
3. d(C,DE) = min(4,5) = 4, d(AB,DE) = 8, d(AB,C) = 5 → merge **{C,D,E}** at 4.
4. d(AB,CDE) = min(5, 9, 8) = 5 → merge all at **5**.

| Step | Single | Complete | Average |
|---|---|---|---|
| 1 | {A,B} at 2 | {A,B} at 2 | {A,B} at 2 |
| 2 | {D,E} at 3 | {D,E} at 3 | {D,E} at 3 |
| 3 | {C,D,E} at 4 | {C,D,E} at 5 | {C,D,E} at 4.5 |
| 4 | all at 5 | all at 10 | all at 7.83 |

Dendrogram (single linkage):

```
height
  5 |          ┌───────────┐
  4 |          │       ┌───┴───┐
  3 |          │       │     ┌─┴─┐
  2 |        ┌─┴─┐     │     │   │
  0 |        A   B     C     D   E
```

**Other hierarchical methods (definitions often asked):**
- **BIRCH:** builds a **CF-tree** of clustering features $CF = (N, LS, SS)$ in one scan; CFs are additive, so clusters are summarised compactly; good for very large numeric data.
- **ROCK:** for categorical data; uses the number of **links** (common neighbours) between objects instead of distance.
- **CURE:** represents each cluster by a fixed number of **well-scattered points shrunk** towards the centroid; finds non-spherical clusters and is robust to outliers.
- **CHAMELEON:** merges clusters using dynamic modelling of relative interconnectivity and closeness.

<!-- fig:dendro -->

#### Worked example 5.4 — BIRCH clustering feature

Points (3,4), (2,6), (4,5), (4,7), (3,8): N = 5, LS = (16, 30), SS = 9+16+4+36+16+25+16+49+9+64 = **244**.
Centroid = LS/N = (3.2, 6). Radius $R = \sqrt{SS/N - \lVert\text{centroid}\rVert^2} = \sqrt{48.8 - 46.24} = \mathbf{1.6}$. Diameter $D = \sqrt{\dfrac{2N\cdot SS - 2\lVert LS\rVert^2}{N(N-1)}} = \sqrt{\dfrac{2440 - 2312}{20}} = \mathbf{2.53}$.
Additivity: merging two clusters just adds their CFs.

## 5.5 Density-based clustering — DBSCAN

Clusters are dense regions separated by sparse regions. Parameters: **ε** (neighbourhood radius) and **MinPts**.

- **ε-neighbourhood** of p: all points within distance ε of p (including p).
- **Core point:** its ε-neighbourhood has at least MinPts points.
- **Border point:** not a core point, but inside the ε-neighbourhood of a core point.
- **Noise:** neither core nor border.
- **Directly density-reachable:** q is in the ε-neighbourhood of core point p. **Density-reachable:** a chain of such steps. **Density-connected:** both reachable from a common core point.
- A **cluster** = a maximal set of density-connected points.

Pros: finds clusters of **arbitrary shape**, handles noise, k not needed. Cons: sensitive to ε and MinPts; struggles when clusters have different densities.

#### Worked example 5.5 — ε = 2, MinPts = 3 (the point itself counts)

P1(1,1), P2(2,1), P3(1,2), P4(2,2), P5(3,3), P6(8,8), P7(8,9), P8(9,8), P9(6,6), P10(4,4).

| Point | ε-neighbourhood | Size | Type |
|---|---|---|---|
| P1, P2, P3 | {P1, P2, P3, P4} | 4 | core |
| P4 | {P1, P2, P3, P4, P5} | 5 | core |
| P5 | {P4, P5, P10} | 3 | core |
| P6, P7, P8 | {P6, P7, P8} | 3 | core |
| P10 | {P5, P10} | 2 | **border** (near core P5) |
| P9 | {P9} | 1 | **noise** |

Clusters: **{P1, P2, P3, P4, P5, P10}** and **{P6, P7, P8}**; P9 is noise. (d(P5,P10) = √2 = 1.41 ≤ 2; d(P9,P10) = √8 = 2.83 > 2.)

<!-- fig:dbscan -->

## 5.6 Grid-based clustering — STING

**STING (STatistical INformation Grid):** the space is divided into rectangular cells at several levels (a hierarchy: each cell splits into 4 children at the next level, like a quad-tree). Each cell stores statistics: **count, mean, standard deviation, min, max, and distribution type** (normal, uniform, exponential, none). Higher-level statistics are computed from lower-level ones, so the structure is built in **one scan**.

**Query processing (top-down):** start at a high level, mark each cell relevant or irrelevant using its statistics and a confidence interval, go down only into relevant cells, and finally combine relevant cells into regions.

- Pros: query-independent, easy to parallelise and update incrementally, fast — O(number of grid cells), not O(n).
- Cons: cluster boundaries are only horizontal or vertical (no diagonal edges); quality depends on the grid's granularity.

#### Worked example 5.6 — parent cell from four children

Children (n, mean, SD): (20, 10, 2), (30, 12, 3), (10, 8, 1), (40, 15, 4).
- n = 100
- mean = (20·10 + 30·12 + 10·8 + 40·15)/100 = 1240/100 = **12.4**
- $E[x^2] = \sum n_i(\sigma_i^2 + m_i^2)/n = (20·104 + 30·153 + 10·65 + 40·241)/100 = 169.6$
- SD = $\sqrt{169.6 - 12.4^2} = \sqrt{15.84} = \mathbf{3.98}$
- min = smallest child min; max = largest child max.

---

## Quick revision box

- SSE $= \sum \text{dist}^2$ to own centroid; k-means = assign → update → repeat.
- k-medoids/PAM: actual objects as centres; swap if S < 0; robust to outliers; O(k(n−k)²).
- CLARA = PAM on samples; CLARANS = randomised neighbour search (better).
- Single = min, complete = max, average = mean pairwise distance; draw a dendrogram.
- DBSCAN: core (≥ MinPts in ε), border, noise; arbitrary shapes.
- STING: grid hierarchy of cell statistics, one scan, fast, axis-parallel boundaries.
- BIRCH CF = (N, LS, SS): centroid LS/N, $R=\sqrt{SS/N-(LS/N)^2}$.
- Nominal $d = (p-m)/p$; ordinal $z = (r-1)/(M-1)$; asymmetric binary: Jaccard.

➡️ Practice: [questions.md](questions.md)
