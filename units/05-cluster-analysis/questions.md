# Unit 5 — Practice questions with solutions

Checked by [`scripts/unit05_clustering.py`](../../scripts/unit05_clustering.py) and [`scripts/pyq_numericals.py`](../../scripts/pyq_numericals.py). **[PYQ]** = from a real past paper.

## A. Multiple choice

1. **[PYQ WBUT 2013-14]** The k-means clustering technique is based on (a) root mean square (b) Hamming distance (c) centroid (d) Euclidean distance — **(c) centroid.** (It usually measures closeness with Euclidean distance, but the method is defined by the cluster centroid/mean.)
2. **[PYQ WBUT 2013-14]** Which is a hierarchical clustering algorithm? (a) CLARANS (b) C4.5 (c) BIRCH (d) ROCK — **(c) BIRCH** is the standard answer. *Note:* ROCK is also an agglomerative hierarchical algorithm, so (d) is defensible; CLARANS is partitioning and C4.5 is a classifier.
3. **[PYQ WBUT 2009, 2011]** The major drawback of CLARANS is (a) it cannot handle very large data (b) it assumes all objects fit in main memory and is sensitive to input order (c) it cannot find the best clustering if a sampled medoid is not among the best k medoids (d) it is time-inefficient — **(b).** Option (c) describes CLARA, not CLARANS.
4. **[PYQ WBUT 2010]** The two main types of clustering techniques are (a) serial and parallel (b) hierarchical and partitioning (c) homogeneous and heterogeneous (d) k-medoids and k-means — **(b).**
5. The distance measure normally used by k-means is (a) Euclidean (b) Jaccard (c) cosine (d) edit distance — **(a).** *(Topic asked in GCECT 2016-17; the options here are written for practice.)*
6. DBSCAN needs which parameters? (a) k (b) ε and MinPts (c) number of levels (d) linkage — **(b).**
7. A point with fewer than MinPts neighbours but lying in a core point's ε-neighbourhood is (a) core (b) border (c) noise (d) medoid — **(b).**
8. Which method is most robust to outliers? (a) k-means (b) k-medoids (c) single linkage (d) none — **(b).**
9. STING is a (a) density-based (b) grid-based (c) model-based (d) partitioning method — **(b).**
10. Complete linkage uses the (a) minimum (b) maximum (c) average distance between points of two clusters — **(b).**

## B. Short answer

**Q1 [PYQ WBUT 2010, 2011] What is clustering? Discuss the two main methods / basic features.**
Definition in §5.1. *Partitioning* (k-means, k-medoids) divides the data into k flat groups optimising a criterion; *hierarchical* (agglomerative / divisive) builds a tree of nested clusters (dendrogram) without needing k in advance. Features of good clustering: scalability, arbitrary shapes, noise handling, few parameters, insensitivity to order, high dimensionality, interpretability.

**Q2 [PYQ GCECT 2016-17, Q7] How does CLARANS differ from CLARA? Illustrate.** Table in §5.3. *Illustration:* with n = 10,000 and k = 5, CLARA might draw 5 samples of 50 objects and run PAM on each; medoids can only be chosen from those 250 objects. CLARANS starts with 5 random medoids, tries swapping one medoid with a random object from all 10,000; if the cost falls it moves there, else it tries another random neighbour, and stops after `maxneighbor` failures (restarting `numlocal` times).

**Q3 [PYQ WBUT 2009] Describe PAM; compare its performance with CLARA and CLARANS.** PAM steps in §5.3. PAM: O(k(n−k)²) per iteration, best quality on small data. CLARA: O(ks² + k(n−k)) per sample of size s, scales but quality limited by sampling. CLARANS: no fixed sample; usually better than CLARA and faster than PAM on large data.

**Q4 [PYQ GCECT 2016-17, Q11(a)] Importance of similarity metrics in clustering; why is categorical data hard?** The similarity measure *defines* what "close" means, so it decides which objects end up together; a wrong measure (or unscaled attributes) gives meaningless clusters. Categorical data has no order or arithmetic mean (see §5.2).

**Q5 [PYQ GCECT 2016-17, Q12(a)] Compare clustering and classification.** Table in §5.1.

**Q6 [PYQ GCECT 2016-17, Q12(b)] Define BIRCH, ROCK, CURE.** See §5.4 "Other hierarchical methods".

**Q7 [PYQ WBUT 2010] What is an outlier in clustering?** An object that does not belong to any cluster because it is far from all others (or lies in a low-density region). It may be noise, or the most interesting object (fraud, fault).

**Q8 [PYQ WBUT 2009] Partitional vs hierarchical clustering.**

| Partitional | Hierarchical |
|---|---|
| one flat set of k clusters | nested clusters (dendrogram) |
| k needed in advance | k chosen later by cutting the tree |
| iterative relocation, can undo assignments | a merge/split cannot be undone |
| usually O(nkt), scalable | at least O(n²), costly for big n |

**Q9 Explain DBSCAN with core, border and noise points.** §5.5.

**Q10 Explain STING.** §5.6.

## C. Numericals

**P1. Cluster {2, 4, 10, 12, 3, 20, 30, 11, 25} into k = 2 groups with k-means, initial means 2 and 4.**

| Iteration | Means | Cluster 1 | Cluster 2 |
|---|---|---|---|
| 1 | 2, 4 | {2, 3} *(3 is equidistant; assigned to the first)* | {4, 10, 11, 12, 20, 25, 30} |
| 2 | 2.5, 16 | {2, 3, 4} | {10, 11, 12, 20, 25, 30} |
| 3 | 3, 18 | {2, 3, 4, 10} | {11, 12, 20, 25, 30} |
| 4 | 4.75, 19.6 | {2, 3, 4, 10, 11, 12} | {20, 25, 30} |
| 5 | 7, 25 | same | same → **stop** |

Answer: **{2, 3, 4, 10, 11, 12}** (mean 7) and **{20, 25, 30}** (mean 25).

**P2. Nominal attributes.** O1 = (red, small, round), O2 = (red, large, round), O3 = (blue, small, square). $d = (p - m)/p$ with p = 3: d(O1,O2) = 1/3, d(O1,O3) = 2/3, d(O2,O3) = 1.

**P3. k-means, k = 3, eight points A1…C2** — see worked example 5.1 (final {A1,B1,C2}, {A3,B2,B3}, {A2,C1}).

**P4. PAM on O1…O7** — worked example 5.2 (final medoids O2, O5, cost 5).

**P5. Single / complete / average linkage on the 5×5 matrix** — worked example 5.3.

**P6. DBSCAN (ε = 2, MinPts = 3)** — worked example 5.5.

**P7 [PYQ GCECT 2016-17, Q11(b)]** 10 points into 2 clusters with Manhattan distance (k-medoids), **P8 [PYQ GCECT 2016-17, Q13(b)]** k-means on 5 points, **P9 [PYQ WBUT 2011 Q10]** dendrogram and BIRCH clustering features — all solved in [pyq/](../../pyq/README.md).
