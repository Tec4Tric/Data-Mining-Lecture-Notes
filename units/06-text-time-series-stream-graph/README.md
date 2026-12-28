# Unit 6 — Text, Time-Series, Stream and Graph Mining

> **Syllabus (Module 6, 6 lectures):** introduction to text mining (hidden pattern mining in text); mining time-series data (periodicity and trend analysis); mining data streams (pattern mining in stream data); graph mining (social network analysis).
>
> **Exam weight:** mostly short notes and definitions (text mining, time series, stream characteristics, social network analysis), sometimes a TF-IDF or moving-average numerical.

Numbers are recomputed by [`scripts/unit06_text_time_stream_graph.py`](../../scripts/unit06_text_time_stream_graph.py).

---

## 6.1 Text mining — finding hidden patterns in text

Text is **unstructured**: no fixed attributes. Text mining turns it into a structured form and then applies mining.

**Pipeline:**
1. **Tokenisation** — split text into words (tokens).
2. **Stop-word removal** — drop very common words (the, is, of).
3. **Stemming / lemmatisation** — reduce words to a root (mining, mined → mine).
4. **Representation** — **bag-of-words / vector-space model**: each document is a vector of term weights (term–document matrix).
5. **Mining** — classification (spam filtering), clustering (topic grouping), association (co-occurring terms), information extraction (names, dates), summarisation, sentiment analysis, topic modelling (LSI, LDA).

### TF-IDF weighting

$$\text{tf}(t, d) = \text{count of } t \text{ in } d, \qquad \text{idf}(t) = \log_{10}\frac{N}{\text{df}(t)}, \qquad w(t, d) = \text{tf} \times \text{idf}$$

A term is important for a document if it is frequent **in that document** but rare **across** documents. A term in every document has idf = 0.

**Retrieval measures:** precision $= \frac{|\text{relevant} \cap \text{retrieved}|}{|\text{retrieved}|}$, recall $= \frac{|\text{relevant} \cap \text{retrieved}|}{|\text{relevant}|}$. Document similarity: cosine of the TF-IDF vectors.

### Worked example 6.1

d1 = "data mining finds patterns in data", d2 = "text mining finds patterns in text", d3 = "graph mining studies networks". N = 3.

| Term | df | idf | w(d1) | w(d2) | w(d3) |
|---|---|---|---|---|---|
| data | 1 | 0.4771 | 2 × 0.4771 = 0.9542 | 0 | 0 |
| text | 1 | 0.4771 | 0 | 0.9542 | 0 |
| finds, patterns, in | 2 | 0.1761 | 0.1761 each | 0.1761 each | 0 |
| mining | 3 | **0** | 0 | 0 | 0 |
| graph, studies, networks | 1 | 0.4771 | 0 | 0 | 0.4771 each |

cos(d1, d2) $= \dfrac{3 \times 0.1761^2}{0.9542^2 + 3 \times 0.1761^2} = \mathbf{0.093}$; cos(d1, d3) = **0** (no shared weighted term). "mining" appears everywhere, so it does not help to tell documents apart.

## 6.2 Mining time-series data

A **time series** is a sequence of values measured at equal time intervals (daily stock price, monthly rainfall, sensor readings).

**Four components (trend analysis):**
1. **Trend (long-term movement, T):** overall upward/downward direction.
2. **Cyclic movement (C):** long-term oscillations, not of fixed period (business cycles).
3. **Seasonal movement (S):** patterns that repeat with a fixed calendar period (festival sales every October).
4. **Irregular / random movement (I):** unpredictable noise.

Model: $Y = T \times C \times S \times I$ (multiplicative) or $T + C + S + I$ (additive).

**Methods to find the trend:**
- **Freehand** curve (rough).
- **Moving average** of order n: replace each value by the mean of n consecutive values; smooths out seasonal/irregular parts.
- **Least squares** line $y = a + bt$.
- **Weighted moving average**, exponential smoothing.

**Periodicity analysis:** find repeating patterns (full periodicity: every point repeats; **partial periodicity**: only some points repeat, e.g., "every Monday morning traffic is high"; cyclic association rules). Tools: autocorrelation, Fourier transform.

**Similarity search:** find sequences similar to a query (subsequence or whole), using Euclidean distance after normalisation, or **dynamic time warping** for sequences with shifts. Dimensionality is reduced with DFT/DWT or piecewise aggregate approximation.

### Worked example 6.2 — trend

Quarterly sales (t = 1..8): 12, 15, 14, 18, 20, 19, 23, 26.

**3-point moving average** (centred at t = 2 … 7): (12+15+14)/3 = **13.67**, 15.67, 17.33, 19.00, 20.67, 22.67.

**Least-squares line:** $\bar t = 4.5$, $\bar y = 18.375$, $\sum (t-\bar t)(y-\bar y) = 77.5$, $\sum (t-\bar t)^2 = 42$.
$b = 77.5/42 = \mathbf{1.845}$, $a = 18.375 - 1.845 \times 4.5 = \mathbf{10.071}$ → **y = 10.07 + 1.85t**. Forecast for t = 9: **26.68**.

### Worked example 6.3 — periodicity by autocorrelation

Series 10, 20, 30, 10, 20, 30, … (12 values). Autocorrelation at lag k:

$$r_k = \frac{\sum_{i}(y_i - \bar y)(y_{i+k} - \bar y)}{\sum_i (y_i - \bar y)^2}$$

r₁ = −0.375, r₂ = −0.5, **r₃ = 0.75**, r₄ = −0.25 → the peak at lag 3 shows the **period is 3**.

## 6.3 Mining data streams

A **data stream** is a continuous, rapid, potentially **unbounded** sequence of data (sensor data, network traffic, click streams, stock ticks, call records).

**Characteristics / challenges:**
- Huge or infinite volume; cannot store it all.
- **Single pass** (one look at each element), limited memory, fast response.
- Data distribution changes over time (**concept drift**).
- Answers are usually **approximate**.

**Techniques (synopses):**
- **Sampling:** **reservoir sampling** keeps a uniform random sample of fixed size k: keep the first k items; for the i-th item (i > k), keep it with probability k/i, replacing a random item in the reservoir.
- **Sliding windows:** analyse only the last w elements (or last w seconds).
- **Histograms, sketches** (e.g., Count-Min sketch), **wavelets**.
- **Tilted time frame:** keep recent data at fine granularity, older data at coarse granularity (minutes → hours → days).
- **Stream OLAP / stream cube.**

**Pattern mining in streams — Lossy Counting** (finds frequent items approximately):
- User gives support s and error ε (ε ≪ s). Divide the stream into buckets of width $w = \lceil 1/\varepsilon \rceil$.
- Keep entries (item, f, Δ): f = counted frequency, Δ = maximum possible undercount = (bucket id when inserted) − 1.
- At each bucket boundary b, delete entries with $f + \Delta \le b$.
- To answer, output items with $f \ge (s - \varepsilon) N$.
- **Guarantees:** no item with true frequency ≥ sN is missed (no false negatives); a reported count is at most εN below the true count; memory $O(\frac{1}{\varepsilon}\log(\varepsilon N))$.

Other stream tasks: stream classification (Hoeffding tree / VFDT, ensembles that adapt to concept drift), stream clustering (CluStream with micro-clusters).

### Worked example 6.4 — lossy counting, ε = 0.2 (w = 5), s = 0.3

Stream (20 items): a a b a c | b a a d b | a c a a b | e a a c b

| End of bucket | Entries before pruning (f, Δ) | Kept |
|---|---|---|
| 1 | a (3,0), b (1,0), c (1,0) | a |
| 2 | a (5,0), b (2,1), d (1,1) | a, b |
| 3 | a (8,0), b (3,1), c (1,2) | a, b |
| 4 | a (10,0), b (4,1), e (1,3), c (1,3) | a, b |

N = 20, output threshold $(s - \varepsilon)N = 0.1 \times 20 = 2$ → output **a (f = 10), b (f = 4)**. True counts: a = 10, b = 5 — b's count is low by 1 ≤ εN = 4, as guaranteed.

## 6.4 Graph mining and social network analysis

**Graph mining** discovers patterns in data modelled as graphs:
- **Frequent subgraph mining:** subgraphs that occur in many graphs (e.g., common chemical substructures). Algorithms: Apriori-based (AGM, FSG — grow by one edge/vertex) and pattern-growth (gSpan, using DFS codes). Hard part: subgraph isomorphism is NP-complete.
- Graph classification, clustering, indexing.

**Social network analysis (SNA)** studies people (nodes) and relationships (edges). Properties of real social networks: **small-world** (short average path length — "six degrees"), **high clustering**, **power-law degree distribution** (few hubs, many low-degree nodes), densification over time.

**Key measures (n nodes):**

| Measure | Definition | What it tells |
|---|---|---|
| Degree centrality | $\deg(v)/(n-1)$ | how many direct contacts |
| Closeness centrality | $(n-1)/\sum_u d(v,u)$ | how quickly v reaches everyone |
| Betweenness centrality | $\sum_{s \ne v \ne t} \sigma_{st}(v)/\sigma_{st}$ | how often v lies on shortest paths (a broker / bridge) |
| Clustering coefficient | links among v's neighbours / possible links | how cliquish v's neighbourhood is |
| Density | $2m / (n(n-1))$ | fraction of possible edges present |

Other SNA tasks: **community detection** (dense groups), **link prediction** (who will connect next — common neighbours, Jaccard of neighbour sets), **influence / information diffusion**, **PageRank-style ranking of people**.

### Worked example 6.5 — friendship graph

Edges: A–B, A–C, B–C, C–D, D–E, D–F, E–F (two triangles joined by the bridge C–D). n = 6, m = 7.

| Node | Degree | Degree centrality | Closeness | Betweenness | Clustering coefficient |
|---|---|---|---|---|---|
| A, B, E, F | 2 | 0.4 | 0.5 | 0 | 1.0 |
| C, D | 3 | 0.6 | 0.714 | **6** | 0.333 |

Betweenness of C: every shortest path from {A, B} to {D, E, F} (2 × 3 = 6 pairs) passes through C. Closeness of C: distances to A, B, D, E, F = 1, 1, 1, 2, 2 → 5/7 = 0.714. Density = 14/30 = **0.467**.
C and D are the brokers: removing the edge C–D splits the network into two communities.

---

## Quick revision box

- Text: tokenise → stop words → stem → TF-IDF vector → mine. idf = log(N/df); a term in all docs has idf 0.
- Time series components: Trend, Cyclic, Seasonal, Irregular. Trend by moving average or least squares. Period by autocorrelation peak.
- Streams: unbounded, one pass, limited memory, concept drift, approximate answers. Tools: sampling, sliding window, sketches, tilted time frame. Lossy counting: buckets of 1/ε, prune f + Δ ≤ b, output f ≥ (s−ε)N.
- SNA: degree, closeness, betweenness, clustering coefficient, density; small-world, power-law.
- Frequent subgraphs: AGM/FSG (Apriori-based), gSpan (pattern growth).

➡️ Practice: [questions.md](questions.md)
