# Unit 1 — Introduction to Data Mining and Data Warehousing

> **Syllabus (CS505, Module 1, 5 lectures):** Data mining concept, origin, process, applications, techniques, challenges, introduction to data warehousing, supervised and unsupervised learning.
>
> **Exam weight:** almost every past paper has 3–5 MCQs and one long question from this unit (KDD, OLTP vs OLAP, star schema, OLAP operations).

**Read in 15 minutes:** sections 1.2, 1.3, 1.7, 1.8, 1.9 and the [revision box](#quick-revision-box).

---

## 1.1 What is data mining?

**Data mining** is the process of discovering interesting (non-trivial, previously unknown, potentially useful) patterns and knowledge from large amounts of data.

- *Interesting* means: valid on new data, novel, useful, and understandable.
- Other names: **Knowledge Discovery in Databases (KDD)**, knowledge extraction, data/pattern analysis, data archaeology, data dredging.
- **What is NOT data mining:** a simple SQL query ("list all customers from Durgapur"), looking up a phone number, or an expert system that only applies hand-written rules. These retrieve known facts; mining finds unknown patterns.

### Origin (where data mining comes from)

Data mining sits at the meeting point of several older fields:

| Field | What it contributes |
|---|---|
| Statistics | sampling, estimation, hypothesis testing, regression |
| Machine learning | learning algorithms (decision trees, neural networks, clustering) |
| Database systems | efficient storage, indexing, query processing on huge data |
| Pattern recognition | classification of signals and images |
| Visualisation | presenting the discovered patterns |
| High-performance computing | parallel and distributed algorithms for big data |

The term "data mining" became popular in the 1990s when cheap storage produced very large databases that classical statistics alone could not handle.

## 1.2 The KDD process (very important)

Data mining is **one step** of the larger KDD process.

```mermaid
flowchart LR
    A[Databases / files] --> B[1. Data cleaning]
    B --> C[2. Data integration]
    C --> D[(Data warehouse)]
    D --> E[3. Data selection]
    E --> F[4. Data transformation]
    F --> G[5. Data mining]
    G --> H[6. Pattern evaluation]
    H --> I[7. Knowledge presentation]
```

1. **Data cleaning** – remove noise, fill missing values, fix inconsistencies.
2. **Data integration** – combine several sources (files, databases) into one store.
3. **Data selection** – retrieve only the data relevant to the task.
4. **Data transformation** – convert into a form fit for mining (normalisation, aggregation).
5. **Data mining** – apply intelligent methods to extract patterns.
6. **Pattern evaluation** – keep only truly interesting patterns (using measures like support, confidence, accuracy).
7. **Knowledge presentation** – show results with visualisation and reports.

> **Exam line:** "Data mining is an essential step in the process of knowledge discovery." Steps 1–4 are *preprocessing*; they usually take 60–80% of the project time.

## 1.3 Data mining techniques (functionalities)

| Technique | Question it answers | Example | Unit |
|---|---|---|---|
| Characterisation / discrimination | What are the general features of a class? How do two classes differ? | profile of students who score > 80% | 1 |
| Frequent patterns and association | Which items occur together? | {bread} ⇒ {butter} | 3 |
| Classification | Which predefined class does a new object belong to? | loan: safe / risky | 4 |
| Prediction (regression) | What numeric value will it take? | next month's sales | 4 |
| Clustering | Which objects form natural groups (no labels)? | customer segments | 5 |
| Outlier analysis | Which objects do not fit? | credit-card fraud | 5 |
| Evolution / trend analysis | How does data change over time? | stock trends | 6 |

**Descriptive mining** describes the data (clustering, association, summarisation).
**Predictive mining** predicts unknown values (classification, regression).

## 1.4 Applications

- **Retail / market-basket analysis:** product placement, cross-selling, recommendations.
- **Banking and finance:** credit scoring, loan approval, fraud detection.
- **Telecom:** churn prediction, call-pattern analysis.
- **Healthcare:** disease prediction, drug-interaction discovery.
- **Agriculture:** crop-yield prediction, disease detection from field data.
- **Web and social media:** search ranking, community detection, sentiment analysis.
- **Education:** predicting students at risk, course recommendation.
- **Science and engineering:** gene expression analysis, sensor fault detection.

## 1.5 Major challenges (issues) in data mining

1. **Mining methodology:** mining different kinds of knowledge, handling noise and incomplete data, evaluating which patterns are interesting.
2. **User interaction:** interactive mining, using background knowledge, presenting results understandably.
3. **Efficiency and scalability:** algorithms must handle terabytes; parallel, distributed and incremental mining.
4. **Diversity of data types:** text, images, time series, streams, graphs, web data.
5. **Data mining and society:** privacy, security, misuse of personal data (see Unit 7).

## 1.6 Supervised vs unsupervised learning

| | Supervised | Unsupervised |
|---|---|---|
| Training data | labelled (each record has a known class / target) | unlabelled |
| Goal | learn a mapping input → output | find structure / groups |
| Examples | classification, regression (kNN, Naive Bayes, decision tree, SVM, linear regression) | clustering, association rules (k-means, DBSCAN, Apriori) |
| Evaluation | accuracy, precision, recall on test data | cluster quality (SSE, silhouette), support/confidence |

**Semi-supervised:** few labelled + many unlabelled records. **Reinforcement learning:** learn from rewards (not in this syllabus).

## 1.7 Introduction to data warehousing

### Definition (W. H. Inmon)

> A **data warehouse** is a **subject-oriented, integrated, time-variant and non-volatile** collection of data in support of management's decision-making process.

| Property | Meaning |
|---|---|
| Subject-oriented | organised around subjects (customer, product, sales), not around applications |
| Integrated | data from many sources made consistent (same units, codes, names) |
| Time-variant | holds historical data (5–10 years); every record has a time element |
| Non-volatile | data is loaded and read; not updated or deleted in normal use. Only two operations: **initial load** and **access** (refresh) |

### Why a separate warehouse? OLTP vs OLAP

| Feature | OLTP (operational DB) | OLAP (data warehouse) |
|---|---|---|
| Users | clerks, IT staff | managers, analysts |
| Function | day-to-day operations | decision support |
| Data | current, detailed, up to date | historical, summarised, consolidated |
| Design | ER model, normalised | star / snowflake schema, denormalised |
| Access | read/write, short transactions | mostly read, complex queries |
| Records per query | tens | millions |
| Size | MB to GB | GB to TB |
| Metric | transaction throughput | query response time |

Running OLAP queries on the operational database would slow down transactions, and the operational DB lacks history and consolidated data. So we keep a separate warehouse.

### Three-tier architecture

```mermaid
flowchart TB
    S1[Operational DBs] --> ETL
    S2[External sources] --> ETL
    ETL[Extract, clean, transform, load, refresh] --> W[(Bottom tier: warehouse server + data marts + metadata repository)]
    W --> O[Middle tier: OLAP server - ROLAP / MOLAP / HOLAP]
    O --> F[Top tier: front-end tools - query, reports, analysis, data mining]
```

- **Bottom tier:** warehouse database server (usually relational), fed by ETL tools; also holds metadata.
- **Middle tier:** OLAP server — **ROLAP** (relational OLAP, stores cube in tables, scales to big data), **MOLAP** (multidimensional arrays, fast but sparse-data problem), **HOLAP** (hybrid: detail in ROLAP, aggregates in MOLAP).
- **Top tier:** client tools.

### Data mart and metadata

- **Data mart:** a subset of the warehouse for one department (sales mart, finance mart). Cheaper and faster to build. *Dependent* mart: fed from the central warehouse. *Independent* mart: fed directly from sources.
- **Metadata:** "data about data" — structure of the warehouse, source-to-target mapping, transformation rules, summarisation algorithms, refresh schedule, business definitions.
- **ETL:** Extract (from sources) → Transform (clean, convert, integrate) → Load (into warehouse) → Refresh (propagate updates).

## 1.8 Multidimensional model: star, snowflake, fact constellation

A **fact table** holds numeric *measures* (sales amount, units sold) and foreign keys to **dimension tables** (time, item, branch, location). The relationship from a dimension table to the fact table is **one-to-many**.

**Star schema:** one fact table in the centre, one (denormalised) table per dimension.

```
             time(time_key, day, month, quarter, year)
                         |
item(item_key, name,     |          branch(branch_key, name, type)
 brand, type) ---- SALES FACT (time_key, item_key, branch_key, location_key,
                         |        units_sold, rupees_sold)
                         |
             location(location_key, street, city, state, country)
```

- **Snowflake schema:** dimension tables are normalised into sub-tables (e.g., location → city table → state table). Saves space, more joins, slower queries.
- **Fact constellation (galaxy):** several fact tables share dimension tables (e.g., *sales* and *shipping* both use *time* and *item*).
- **Factless fact table:** a fact table with no numeric measure, only keys; records that an event happened (e.g., student attended a class).
- **Concept hierarchy:** day < month < quarter < year; city < state < country.

**Star is more popular** because queries are simpler and faster (fewer joins). Snowflake is used when dimension tables are very large.

<!-- fig:schema -->

## 1.9 OLAP operations

| Operation | What it does | Example |
|---|---|---|
| **Roll-up** (drill-up) | aggregate: climb a hierarchy or remove a dimension | city → state |
| **Drill-down** | reverse of roll-up: go to finer detail or add a dimension | quarter → month |
| **Slice** | fix **one** dimension to one value → sub-cube | time = "Q1" |
| **Dice** | select on **two or more** dimensions → sub-cube | (time = Q1 or Q2) and (city = Kolkata) and (item = Phone) |
| **Pivot** (rotate) | rotate axes to view from another angle | swap rows and columns |

### Worked example 1.1 — number of cuboids

A cube with *n* dimensions and no hierarchies has $2^n$ cuboids (every subset of dimensions). For (time, item, location): $2^3 = 8$ cuboids, from the base cuboid (time, item, location) up to the apex cuboid ().

With hierarchies, if dimension $i$ has $L_i$ levels (not counting the top "all"):

$$\text{Total cuboids} = \prod_{i=1}^{n} (L_i + 1)$$

Time has 4 levels (day, month, quarter, year), item 2, location 3: $(4+1)(2+1)(3+1) = 60$ cuboids.

<!-- fig:lattice -->

### Worked example 1.2 — OLAP on a tiny cube

Sales (₹ thousand) for quarters Q1–Q2, cities Kolkata, Durgapur and items Phone, TV:

| | Kolkata Phone | Kolkata TV | Durgapur Phone | Durgapur TV |
|---|---|---|---|---|
| Q1 | 60 | 40 | 30 | 20 |
| Q2 | 70 | 50 | 35 | 25 |

- *Roll-up city → state (both cities are in West Bengal):* Q1 Phone = 60 + 30 = **90**, Q1 TV = 60, Q2 Phone = 105, Q2 TV = 75.
- *Slice time = Q1:* the first row only.
- *Dice (Q1 or Q2) and Kolkata and Phone:* {60, 70}.
- *Roll-up over time and item, by city:* Kolkata = **220**, Durgapur = 110.

Every number here was recomputed and checked by computer.

**Exam-style question (WBUT 2010):** "Starting with base cuboid [day, item, branch], which OLAP operations list the total sales of each branch in 2008?" → *Roll-up* time from day to year, *slice* year = 2008, and *roll-up* (remove) the item dimension, leaving sales by branch.

<!-- fig:olap -->

---

## Quick revision box

- KDD = clean → integrate → select → transform → **mine** → evaluate → present.
- Warehouse = **S**ubject-oriented, **I**ntegrated, **T**ime-variant, **N**on-volatile (mnemonic **SITN**).
- OLTP = current, detailed, normalised, many short updates. OLAP = historical, summarised, denormalised, complex reads.
- Star (denormalised dims, fewer joins) vs snowflake (normalised dims) vs fact constellation (many facts share dims).
- Slice = 1 dimension fixed; dice = 2 or more dimensions selected.
- Cuboids: $2^n$, or $\prod (L_i+1)$ with hierarchies.
- ROLAP = tables, scalable; MOLAP = arrays, fast; HOLAP = both.
- Supervised = labelled data (classification, regression); unsupervised = unlabelled (clustering, association).

➡️ Practice: [questions.md](questions.md)
