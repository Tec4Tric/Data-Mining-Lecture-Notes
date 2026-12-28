# Data Mining (CS505) — One-page exam cheat sheet

Read this the night before and again 30 minutes before the exam. Every formula links back to a worked example in the units.

## Unit 1 — Introduction and warehousing
- **KDD:** clean → integrate → select → transform → **mine** → evaluate → present.
- **Warehouse = SITN:** Subject-oriented, Integrated, Time-variant, Non-volatile (Inmon).
- **OLTP vs OLAP:** current/detailed/normalised/updates vs historical/summarised/denormalised/reads.
- **Schemas:** star (denormalised dims), snowflake (normalised dims), fact constellation (shared dims). Dimension → fact is 1:M.
- **OLAP ops:** roll-up, drill-down, slice (1 dim), dice (≥ 2 dims), pivot.
- **Cuboids:** $2^n$; with hierarchies $\prod (L_i + 1)$.
- **ROLAP** (tables, scalable) · **MOLAP** (arrays, fast) · **HOLAP** (both).

## Unit 2 — Preprocessing
| | |
|---|---|
| Mean / median / mode | Σx/n · middle value · most frequent |
| Pop. / sample variance | Σ(x−x̄)²/n · Σ(x−x̄)²/(n−1) |
| IQR, outliers | Q3 − Q1; outside [Q1 − 1.5 IQR, Q3 + 1.5 IQR] |
| Min-max | (v − min)/(max − min) × (new_max − new_min) + new_min |
| Z-score | (v − mean)/σ |
| Decimal scaling | v/10^j, smallest j with max abs value < 1 |
| χ² | Σ (o − e)²/e, e = row × col / N, df = (r−1)(c−1) |
| Pearson r | Σ(a−ā)(b−b̄) / (n σa σb) |

Binning: sort → equal-depth bins → replace by mean / median / nearer boundary. Reduction: PCA, attribute subset selection, sampling, histograms, clustering, cube aggregation.

## Unit 3 — Association rules and distances
- support = σ(X∪Y)/N · confidence = σ(X∪Y)/σ(X) · lift = conf / sup(Y) (> 1 positive, < 1 negative).
- **Apriori property:** all subsets of a frequent itemset are frequent → prune any candidate with an infrequent subset.
- Apriori loop: join L(k−1) with itself → prune → scan & count → L(k).
- **FP-growth:** 2 scans, F-list (descending support), FP-tree, conditional pattern base → conditional tree, **no candidates**.
- **DHP:** hash all 2-itemsets into buckets in scan 1; drop pairs whose bucket count < min_sup.
- **Metric axioms:** d ≥ 0; d = 0 iff x = y; d(x,y) = d(y,x); d(x,z) ≤ d(x,y) + d(y,z).
- Euclidean √Σ(x−y)², Manhattan Σ|x−y|, Minkowski (Σ|x−y|^p)^(1/p), Chebyshev max|x−y|.
- Binary: SMC = (M11+M00)/all; Jaccard = M11/(M11+M10+M01). Cosine = x·y/(‖x‖‖y‖).

## Unit 4 — Classification and prediction
| | |
|---|---|
| Entropy | −Σ p log₂ p (pure = 0, 50/50 = 1) |
| Gain | Info(D) − Σ (size of Dj / size of D) Info(Dj) |
| Gain ratio | Gain / SplitInfo, SplitInfo = −Σ (size of Dj / size of D) log₂(same) |
| Gini | 1 − Σ p²; pick the smallest weighted Gini |
| Naïve Bayes | argmax P(C) Π P(xk / C); Laplace: (count + 1)/(n_C + #values) |
| kNN | normalise → k nearest → majority vote |
| SVM | maximise margin 2/‖w‖ s.t. yᵢ(w·xᵢ + b) ≥ 1; support vectors on the margin; kernels for non-linear |
| Random forest | bootstrap samples + random √p attributes per split + vote; OOB ≈ 36.8% |
| Rule | coverage = covered/all; accuracy = correct/covered |
| Linear regression | w₁ = Sxy/Sxx, w₀ = ȳ − w₁x̄ |
| Logistic | p = 1/(1 + e^(−z)); class 1 if p ≥ 0.5 (z ≥ 0) |
| Precision / recall / F1 | TP/(TP+FP) · TP/(TP+FN) · 2PR/(P+R) |

Weather data: Info(D) = 0.940; Gain Outlook 0.247 > Humidity 0.152 > Wind 0.048 > Temp 0.029.

## Unit 5 — Clustering
- **k-means:** assign to nearest centroid → recompute means → repeat until no change. SSE = Σ dist².
- **k-medoids / PAM:** real objects as centres; swap cost S = new − old; accept if S < 0. Robust to outliers.
- **CLARA:** PAM on samples. **CLARANS:** random neighbour search (swap one medoid); better than CLARA.
- **Agglomerative:** merge closest pair; single = min, complete = max, average = mean; draw the dendrogram.
- **DBSCAN:** ε, MinPts; core (≥ MinPts in ε), border, noise; arbitrary shapes.
- **STING:** grid hierarchy; each cell stores count, mean, sd, min, max, distribution; one scan.
- **BIRCH:** CF = (N, LS, SS); centroid LS/N; R = √(SS/N − (LS/N)²).
- Nominal d = (p − m)/p; ordinal z = (r − 1)/(M − 1).

## Unit 6 — Text, time series, streams, graphs
- TF-IDF = tf × log(N/df). Term in every doc → idf 0.
- Time series = Trend + Cyclic + Seasonal + Irregular; trend by moving average or least squares; period = autocorrelation peak.
- Streams: one pass, little memory, concept drift; reservoir sampling (keep with prob k/i), sliding window, sketches; lossy counting (bucket width 1/ε, prune f + Δ ≤ b, output f ≥ (s − ε)N).
- SNA: degree, closeness (n−1)/Σd, betweenness, clustering coefficient, density 2m/(n(n−1)).

## Unit 7 — Web mining
- Content (page data) / Structure (links) / Usage (logs).
- **PageRank:** PR(p) = (1−d)/N + d Σ PR(q)/L(q), d = 0.85; query-independent.
- **HITS:** authority = Σ hubs pointing in; hub = Σ authorities pointed to; normalise; query-dependent.
- Privacy: randomisation, k-anonymity, l-diversity, secure multi-party computation, differential privacy.

## Unit 8 — Big data
- 5 Vs: Volume, Velocity, Variety, Veracity, Value.
- **HDFS:** NameNode (metadata) + DataNodes (blocks); 128 MB blocks; replication 3.
- **MapReduce:** split → map → combine → shuffle & sort → reduce.
- **YARN:** ResourceManager, NodeManager, ApplicationMaster, containers.
- **Hive:** HiveQL → MapReduce/Spark jobs; metastore. **Spark:** in-memory RDDs, lazy transformations + actions, fast for iterative jobs.

## Exam habits that earn marks
1. Write the formula before substituting numbers.
2. Convert percentage thresholds to counts and say so.
3. State assumptions (initial centroids, population vs sample SD, tie-breaking).
4. Draw: KDD flow, 3-tier architecture, star schema, FP-tree, dendrogram, HDFS.
5. Box the final answer.
