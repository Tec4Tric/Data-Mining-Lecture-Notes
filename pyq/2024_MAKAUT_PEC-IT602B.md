# MAKAUT — PEC-IT602B Data Warehousing and Data Mining, 2024

**Paper:** B.Tech CSE / IT, Semester 6, PEC-IT602B (the current MAKAUT code for this subject) · UPID 006584 · Full marks 70 · Time 3 hours

**University:** Maulana Abul Kalam Azad University of Technology, West Bengal (university end-semester paper)

**Source:** a student upload on Studocu (see [pyq/README.md](README.md#sources)). The questions below are as they appear on that page.

**What the source does not show:** the marks for each question (the margin figures are not visible), so the group totals below follow the standard MAKAUT 70-mark pattern (10 × 1 + 3 × 5 + 3 × 15). Three items are damaged in the source and are marked where they occur. This paper has **no numericals**; it is all theory.

> **How this paper differs from the older ones:** it puts most of its weight on **Unit 6** (time series, data streams, graph and sequence mining) and **Unit 7** (web mining, applications), and asks less about warehouse design. Revise those two units well.

---

## Group A — Very short answer (answer any ten, 10 × 1 = 10)

| No. | Question | Answer (one or two lines) |
|---|---|---|
| I | Explain the concept of prediction. | Prediction builds a model from past data to estimate an unknown **continuous** value for new data (e.g., next month's sales) — usually by regression. Classification predicts a class label instead. |
| II | How does autocorrelation impact time series analysis? | Autocorrelation is the correlation of a series with a lagged copy of itself; a high value at lag k reveals a **period of k** and shows that values are not independent, so the model must account for it. |
| III | What are some challenges in mining data streams? | Unbounded data, only **one pass**, limited memory, high arrival speed, **concept drift**, and answers must be approximate and in real time. |
| IV | Explain the difference between web content mining and web usage mining. | **Content mining** extracts knowledge from what pages contain (text, images); **usage mining** finds patterns in how users browse, from server logs and click streams. |
| V | What are some challenges in implementing distributed data mining? | Data spread across sites, communication cost, combining local models, privacy and security of each site's data, and different formats (heterogeneity). |
| VI | Define data mining. | The process of discovering interesting (valid, novel, useful, understandable) patterns and knowledge from large amounts of data; one step of KDD. |
| VII | What is the significance of clustering algorithms like … *(the end of this item is cut off in the source)* | Clustering algorithms (e.g., k-means, DBSCAN) group unlabelled data into similar groups, which reveals structure, supports customer segmentation and outlier detection, and is a preprocessing step for other methods. |
| VIII | What is the role of decomposition in time series analysis? | Decomposition splits a series into **trend, seasonal, cyclic and irregular** components so each can be studied and forecast separately. |
| IX | What is the importance of sampling in data stream mining? | A stream is too large to store, so a small **random sample** (e.g., reservoir sampling) is kept that represents the whole stream and lets queries be answered approximately with bounded memory. |
| X | Discuss the ethical considerations in web mining. | Privacy of users' browsing and personal data, informed consent, misuse of profiles (manipulation, discrimination), data security and transparency about what is collected. |
| XI | What is the significance of modulation in communication systems? | *Not a data-mining topic — this item appears to be misprinted from another subject's paper.* Modulation varies a carrier signal's amplitude, frequency or phase so the message can be transmitted over long distances, with smaller antennas and with several signals sharing a channel. Skip it in the exam if you can choose another item. |
| XII | Evaluate the challenges associated with data integration in data warehousing. | Schema integration and entity identification, redundancy, value conflicts (units, scales, encodings), duplicate tuples, and differing data quality across sources. |

---

## Group B — Short answer (answer any three, 3 × 5 = 15)

**2. Discuss the challenges associated with mining time series data and how they can be addressed.**

- **Noise and irregular variation** → smooth with moving averages or exponential smoothing.
- **Trend and seasonality hide other patterns** → decompose into trend, seasonal, cyclic and irregular parts; de-trend before analysis.
- **High dimensionality** (very long series) → reduce with DFT/DWT or piecewise aggregate approximation (PAA).
- **Shifts and different speeds** when comparing series → use dynamic time warping instead of plain Euclidean distance.
- **Different scales** → normalise (z-score) before comparing.
- **Missing values and irregular sampling** → interpolate or resample.
- **Concept change over time** → use sliding windows and retrain.

See [Unit 6 §6.2](../units/06-text-time-series-stream-graph/README.md#62-mining-time-series-data).

**3. What are data streams, and how do they differ from static datasets in data mining?**

A **data stream** is an ordered, continuous, rapidly arriving and potentially unbounded sequence of data items (sensor readings, click streams, network packets, stock ticks).

| | Static data set | Data stream |
|---|---|---|
| Size | finite, stored on disk | unbounded, cannot be stored fully |
| Access | random access, many passes | sequential, usually **one pass** |
| Memory | can load large parts | small, fixed memory |
| Answers | exact | approximate (with error bounds) |
| Time | offline | real time |
| Distribution | fixed | may change (**concept drift**) |

Techniques: sampling, sliding windows, sketches/histograms, tilted time frames, lossy counting. See [Unit 6 §6.3](../units/06-text-time-series-stream-graph/README.md#63-mining-data-streams).

**4. Explain the significance of mining the web page layout structure in web mining.**

A web page is a tree of HTML/DOM elements, and its visual layout divides it into **blocks** (header, navigation bar, main content, sidebar, advertisements, footer). Mining this layout (e.g., the VIPS — Vision-based Page Segmentation — approach) is significant because:

- it separates the **main content** from noise such as menus and ads, which improves indexing and text mining;
- links inside different blocks carry different weight, so link analysis (PageRank, HITS) can be done at **block level** instead of page level;
- it supports **information extraction** (product names, prices) from pages that follow a template;
- it helps adapt pages for small screens and improves search-result snippets.

This is part of **web structure mining**, which studies structure both between pages (hyperlinks) and inside a page (DOM tree). See [Unit 7 §7.1](../units/07-web-mining/README.md#71-web-mining-and-its-three-types).

**5. How does graph mining contribute to extracting insights from interconnected data structures? Explain with a neat diagram.**

Graph mining finds patterns in data modelled as **nodes and edges** (social networks, web graphs, chemical compounds, road and computer networks). It extracts:

- **frequent subgraphs** (e.g., common chemical substructures, gSpan algorithm);
- **central nodes** by degree, closeness or betweenness (influencers, brokers);
- **communities** (densely connected groups);
- **link prediction** (who will connect next) and **anomalies** (unusual nodes or edges).

Diagram — the friendship graph of [Worked example 6.5](../units/06-text-time-series-stream-graph/README.md#worked-example-65--friendship-graph): two triangles A–B–C and D–E–F joined by the bridge C–D.

```
   A ---- C ======== D ---- E
    \    /            \    /
     \  /              \  /
      B                  F
```

Insights: C and D have the highest **betweenness (6)** — every shortest path between the two groups passes through them, so they are the brokers; removing the edge C–D splits the network into **two communities**. (The website shows this graph as a figure with node sizes.)

**6. Discuss the significance of frequent patterns in analyzing data.**

A frequent pattern is an itemset, subsequence or substructure that appears at least *min_sup* times. Significance:

- it is the basis of **association rules** (market-basket analysis: bread ⇒ butter) used for cross-selling, store layout and recommendations;
- it reveals **correlations** and causal hints in the data (with lift to check);
- it supports **classification** (associative classifiers), **clustering** and indexing;
- **sequential patterns** show order of events (customer buys a phone, then a cover);
- frequent subgraphs find common structures in chemistry and networks.

Methods: Apriori, FP-growth, DHP. See [Unit 3](../units/03-association-rules/README.md).

---

## Group C — Long answer (answer any three, 3 × 15 = 45)

*Sub-part marks are not shown in the source; give each sub-part roughly equal space.*

**7. (a) What are some recent advancements in distributed warehousing technologies, and how do they impact data mining operations?**

- **Distributed file systems and processing** — HDFS with MapReduce, and Spark for in-memory processing ([Unit 8](../units/08-big-data/README.md)).
- **Cloud data warehouses** (e.g., Amazon Redshift, Google BigQuery, Snowflake): storage and compute scale separately and on demand.
- **Massively parallel processing (MPP)** and **columnar storage** with compression, which make aggregate queries fast.
- **Data lakes and lakehouses**: raw structured and unstructured data kept together, with SQL engines (Hive, Spark SQL) on top.
- **Real-time ingestion** with streaming tools (e.g., Kafka) for near-real-time warehouses.

Impact on mining: algorithms can run **where the data is**, on far larger data; iterative algorithms (k-means, PageRank) run faster in memory; mining can be done on fresh, near-real-time data; the cost is the need for **parallel versions** of algorithms and for handling data movement, consistency and security.

**7. (b) Discuss the role of ensemble learning methods in addressing the class imbalance problem.**

**Class imbalance:** one class is rare (fraud, disease), so a classifier can get high accuracy by always predicting the majority class (see [Worked example 4.0](../units/04-classification/README.md#evaluation-measures-binary-positive--class-of-interest): 96.5% accuracy but only 30% recall).

Ensembles combine many base classifiers and can be adapted to the rare class:

- **Bagging with resampling** — each bootstrap sample is balanced by under-sampling the majority or over-sampling the minority (e.g., *UnderBagging*, *Balanced Random Forest*).
- **Boosting** (AdaBoost) increases the weight of misclassified examples, which are often minority examples; variants such as **SMOTEBoost** and **RUSBoost** add synthetic minority samples or random under-sampling in each round.
- **EasyEnsemble / BalanceCascade** — train several classifiers, each on all minority examples plus a different subset of the majority class, and combine them.
- **Cost-sensitive ensembles** give a higher misclassification cost to the rare class.

Because each member sees a balanced view and their errors differ, the combined vote improves **recall and F1** on the rare class without throwing away most of the data. Evaluate with precision, recall, F1 or ROC-AUC, not accuracy.

**7. (c) How does graph mining contribute to anomaly detection in network data?**

Network data (computer traffic, transactions, social links) is a graph; anomalies are nodes, edges or subgraphs that do not fit the normal structure.

- **Structural features:** unusually high degree or a sudden jump in degree (a host scanning many ports), a node that suddenly bridges two communities, or an ego-network that is a star or a near-clique.
- **Community-based:** nodes whose links do not match their community, or edges between communities that rarely interact.
- **Frequent-subgraph based:** substructures that are rare compared with frequent patterns (e.g., an unusual money-transfer cycle in fraud).
- **Dynamic graphs:** compare graph snapshots over time to catch sudden changes (botnets, DDoS attacks).
- **Graph-based scores** such as PageRank or random-walk distances flag nodes that are reached unusually often.

Applications: intrusion detection, credit-card and telecom fraud, fake-account and spam-ring detection.

**8. (a) Illustrate how data mining techniques can be applied in retail to improve sales and customer satisfaction.**

| Technique | Retail use | Benefit |
|---|---|---|
| Association rules / market-basket analysis | items bought together → shelf placement, combo offers, "frequently bought together" | higher basket size |
| Clustering | customer segmentation by purchase behaviour | targeted promotions |
| Classification | predict churn, response to a campaign, credit risk | retain customers, cut marketing cost |
| Regression / time series | forecast demand per store and season | right stock, fewer stock-outs |
| Sequential patterns | what customers buy next | timely recommendations |
| Outlier analysis | fraud and unusual returns | loss prevention |
| Multidimensional (OLAP) analysis | sales by product, region, time | better pricing and planning |

Customer satisfaction improves through personalised recommendations, availability of products, relevant offers and loyalty programmes.

**8. (b) Explain the significance of scalable methods in data mining and provide examples of scalable algorithms.**

Real data has millions of records and many attributes; an algorithm is **scalable** if its running time grows roughly linearly with data size and it does not need all data in memory. Without scalability, mining is too slow or impossible, so results are late or must be based on small samples.

Examples:
- **FP-growth** (two scans, compressed tree) and **partitioning / sampling Apriori**;
- **BIRCH** (one scan with clustering features), **CLARA / CLARANS** (sampling-based k-medoids);
- **SLIQ, SPRINT, RainForest** for decision trees on disk-resident data;
- **Mini-batch k-means**, **stochastic gradient descent** for linear models;
- distributed versions on **MapReduce / Spark** (Spark MLlib k-means, FP-growth).

**8. (c) Discuss the concept of correlation analysis in data mining and its applications.**

Correlation analysis measures how strongly two attributes vary together.

- **Numeric attributes — Pearson coefficient:** $r_{A,B} = \dfrac{\sum (a_i-\bar A)(b_i-\bar B)}{n\,\sigma_A\sigma_B}$, between −1 and +1. Example from Unit 2: A = (2, 4, 6, 8, 10), B = (1, 3, 7, 9, 10) gives **r = 0.98**, strongly positive.
- **Nominal attributes — χ² test:** $\chi^2 = \sum (o-e)^2/e$. Unit 2's survey example gives **χ² = 507.94** with 1 degree of freedom (critical value 10.828), so the two attributes are correlated.
- **Association rules — lift:** lift > 1 positive, = 1 independent, < 1 negative ([Worked example 3.1](../units/03-association-rules/README.md#worked-example-31--why-lift-matters): games ⇒ videos has lift 0.889 despite 67% confidence).

Applications: detecting **redundant attributes** during data integration, feature selection, checking whether a strong rule is really interesting, finding related products, and studying relationships in finance and medicine. Correlation does not prove causation.

**9. (a) Discuss the challenges associated with mining transactional patterns in datasets.**

- **Huge number of candidates** — with many items, candidate itemsets grow exponentially (10⁴ frequent items → about 5 × 10⁷ candidate pairs).
- **Many database scans** (Apriori scans once per level) and costly support counting.
- **Choosing min_sup and min_conf** — too high misses rare but important patterns; too low gives an explosion of patterns.
- **Too many rules, many uninteresting** — need lift/correlation, closed and maximal itemsets to summarise.
- **Rare-item problem** — expensive items occur rarely but matter.
- **Memory** — the FP-tree may not fit for large sparse data.
- **Changing data** — patterns must be updated incrementally.

Solutions: FP-growth, DHP, partitioning, sampling, DIC, closed/maximal patterns, constraint-based mining. See [Unit 3](../units/03-association-rules/README.md).

**9. (b) Explain the concept of sequence mining and provide an example of its application.**

**Sequential pattern mining** finds frequent **ordered** sequences of events in a sequence database. A sequence is an ordered list of itemsets, e.g. ⟨{laptop}, {mouse, bag}, {printer}⟩; a pattern is frequent if it is contained (in order, not necessarily consecutively) in at least *min_sup* sequences.

Algorithms: **GSP** (Apriori-like, level-wise), **SPADE** (vertical id-lists), **PrefixSpan** (pattern growth on projected databases).

*Example:* in an online shop, customers' purchase histories show the frequent pattern ⟨{smartphone}, {phone cover}, {screen guard}⟩. The shop then recommends a cover soon after a phone purchase. Other uses: web click-path analysis, DNA sequences, predicting equipment failure from event logs.

**10. (a) Explain the difference between seasonal and … patterns in sequence data.** *(One word is missing in the source; it is most likely "cyclic", which is the usual pairing, so that is answered here.)*

| | Seasonal pattern | Cyclic pattern |
|---|---|---|
| Period | **fixed and known** (day, week, month, year) | **not fixed**, usually longer than a year |
| Cause | calendar and climate (festivals, monsoon) | economic or business cycles |
| Example | ice-cream sales peak every summer | boom-recession cycle in the economy |
| Predictability | highly predictable | harder to predict |

Both differ from the **trend** (long-term upward or downward movement) and **irregular** (random) components.

**10. (b) Discuss the role of spectral analysis in detecting periodicity in sequence data.**

Spectral analysis transforms a time series from the time domain to the **frequency domain**, usually with the **Discrete Fourier Transform (DFT / FFT)**. The **periodogram** (power at each frequency) shows peaks at the frequencies that dominate the series; a peak at frequency f means a period of 1/f.

- It detects **hidden or multiple periodicities** that are hard to see in the raw plot.
- It separates real cycles from noise (noise spreads power across all frequencies).
- It complements autocorrelation, which detects period k from the lag with the highest correlation ([Worked example 6.3](../units/06-text-time-series-stream-graph/README.md#worked-example-63--periodicity-by-autocorrelation): the series 10, 20, 30, … peaks at lag 3, so period 3).
- The leading Fourier coefficients also give a compact representation for **similarity search** (dimensionality reduction).

**10. (c) How can mining time series data be used in predicting future trends or events?**

1. **Trend analysis:** fit a moving average or least-squares line and extend it — [Worked example 6.2](../units/06-text-time-series-stream-graph/README.md#worked-example-62--trend) forecasts **26.68** for quarter 9 from y = 10.07 + 1.85t.
2. **Seasonal adjustment:** remove seasonal effects, forecast, then add them back.
3. **Models:** exponential smoothing, ARIMA, regression on lagged values, and neural networks (LSTM).
4. **Similarity search:** find past sub-sequences similar to the current one and see what followed.
5. **Event prediction:** sequential patterns and anomaly detection warn of failures, fraud or demand spikes.

Applications: sales and demand forecasting, stock prices, weather, electricity load, website traffic.

**11. (a) Explain the data mining applications for retail industry.**

Multidimensional analysis of sales, customers, products, time and region; market-basket analysis for product placement and bundles; customer segmentation and loyalty analysis; churn prediction; demand forecasting and inventory control; recommendation systems; analysis of promotion effectiveness; fraud detection; and analysis of web and mobile shopping behaviour. (Use the table in 8(a) as the answer structure.)

**11. (b) List the issues to be considered during data integration.**

1. **Schema integration and entity identification** — is `cust_id` in one source the same as `customer_no` in another? Use metadata.
2. **Redundancy** — an attribute derivable from others (annual revenue = 12 × monthly); detect with correlation analysis.
3. **Data value conflicts** — different units (kg vs pound), scales, encodings, currencies.
4. **Tuple duplication** — the same entity stored twice.
5. **Data quality and timeliness** differences between sources.

See [Unit 2 §2.5](../units/02-data-preprocessing/README.md#25-data-integration).

**11. (c) Discuss about detecting data redundancy using correlation analysis.**

Two attributes are redundant if one can be (almost) derived from the other. Correlation analysis measures this:

- **Numeric:** compute Pearson r. |r| close to 1 means the attributes carry the same information, so one can be dropped. Example: A = (2, 4, 6, 8, 10), B = (1, 3, 7, 9, 10) → cov = 9.6, σ_A = 2.828, σ_B = 3.464, **r = 0.98** → B is nearly redundant given A.
- **Nominal:** χ² test on the contingency table. Example (Unit 2): 1500 people, gender vs preferred reading → **χ² = 507.94** ≫ 10.828 (df = 1, 0.001 level) → strongly correlated.
- Also look for **duplicate tuples** and derived attributes found from metadata.

Removing redundant attributes reduces storage, speeds up mining and avoids giving one factor double weight. All numbers above are the checked results of [Unit 2 §2.5](../units/02-data-preprocessing/README.md#25-data-integration).
