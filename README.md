# Data Mining (CS505) — Tutorials, Worked Problems and Past Papers

**For:** B.Tech CSE, 5th semester, Dr. B. C. Roy Engineering College, Durgapur (MAKAUT-affiliated)
**Course:** CS505 Data Mining (Professional Elective) · 3 credits · CIA-1 20 + CIA-2 20 + End-semester 60
**Teacher:** Sayan De

This repository is a complete, exam-oriented study pack: a readable tutorial for every module of the syllabus, worked numericals with step-by-step solutions, practice questions with answers, and past university papers solved in full. **Every numerical answer is recomputed by a Python script in [`scripts/`](scripts)**, so you can trust (and re-check) the numbers.

---

## ⏱️ Short on time? Use this order

| Time left | Do this |
|---|---|
| **1 hour** | Read [CHEATSHEET.md](CHEATSHEET.md) → solve the Apriori example ([Unit 3 §3.2](units/03-association-rules/README.md#32-the-apriori-algorithm)) and the ID3 example ([Unit 4 §4.4](units/04-classification/README.md#44-decision-tree-induction-id3-c45-cart)) on paper → read the [past-paper index](pyq/README.md). |
| **1 evening** | For each unit read only the **Quick revision box** at the end of its tutorial, then do the numericals in that unit's `questions.md` without looking, then check. |
| **2–3 days** | Read every tutorial in order (1 → 8), do all `questions.md`, then attempt one full past paper in 3 hours and compare with the solution. |

**Most-asked numericals:** Apriori / FP-tree (Unit 3), decision tree with information gain and Naïve Bayes (Unit 4), k-means / k-medoids / dendrogram (Unit 5), min-max and z-score, binning (Unit 2), PageRank (Unit 7).

## 📚 Units

| # | Module | Tutorial | Practice + solutions | Lectures |
|---|---|---|---|---|
| 1 | Introduction, data warehousing, supervised vs unsupervised | [README](units/01-introduction/README.md) | [questions](units/01-introduction/questions.md) | 5 |
| 2 | Data preprocessing: summarisation, cleaning, integration, normalisation, reduction | [README](units/02-data-preprocessing/README.md) | [questions](units/02-data-preprocessing/questions.md) | 4 |
| 3 | Association rules (Apriori, FP-tree, DHP) and distance metrics | [README](units/03-association-rules/README.md) | [questions](units/03-association-rules/questions.md) | 5 |
| 4 | Classification (kNN, Naïve Bayes, decision tree, random forest, SVM, rules) and prediction (linear, logistic regression) | [README](units/04-classification/README.md) | [questions](units/04-classification/questions.md) | 9 |
| 5 | Cluster analysis (k-means, k-medoids, PAM, CLARA, CLARANS, agglomerative, DBSCAN, STING) | [README](units/05-cluster-analysis/README.md) | [questions](units/05-cluster-analysis/questions.md) | 7 |
| 6 | Text, time-series, stream and graph mining | [README](units/06-text-time-series-stream-graph/README.md) | [questions](units/06-text-time-series-stream-graph/questions.md) | 6 |
| 7 | Web mining (content, usage, structure, HITS, PageRank), applications, privacy | [README](units/07-web-mining/README.md) | [questions](units/07-web-mining/questions.md) | 4 |
| 8 | Big data: Hadoop, HDFS, MapReduce, YARN, Hive, Spark | [README](units/08-big-data/README.md) | [questions](units/08-big-data/questions.md) | 2 |

Each tutorial has: syllabus line → concepts → formulas → worked examples → a **Quick revision box**.

## 📝 Past papers

[pyq/README.md](pyq/README.md) lists **7 past papers** (6 WBUT/MAKAUT university papers from 2009–2014 and 1 MAKAUT-affiliated college paper from 2016-17) with full solutions, their sources, and the printing errors we found. Questions labelled **[PYQ]** inside the units come from these papers; everything else is practice.

## 🐍 Check any answer yourself

Only Python 3.8+ is needed (no extra libraries).

```bash
git clone <this repository>
cd <repository folder>
python scripts/run_all.py                    # runs every check: should print 9/9 scripts passed
python scripts/unit03_association.py         # prints every Apriori / FP-tree / DHP table
python scripts/pyq_numericals.py             # prints the full working of every past-paper numerical
```

Change the data inside a script to practise on your own numbers — the printed tables show each step the way an exam answer should.

| Script | Covers |
|---|---|
| `unit01_intro_warehouse.py` | cuboid counts, OLAP roll-up/slice/dice |
| `unit02_preprocessing.py` | mean, median, mode, quartiles, SD, normalisation, binning, χ², correlation |
| `unit03_association.py` | Apriori, rule generation, FP-tree and FP-growth, DHP, distance metrics |
| `unit04_classification.py` | kNN, Naïve Bayes, entropy/gain/Gini, ID3 tree, random forest, SVM, rules, metrics, regression |
| `unit05_clustering.py` | k-means, PAM, single/complete/average linkage, DBSCAN, STING, BIRCH |
| `unit06_text_time_stream_graph.py` | TF-IDF, moving average, trend line, autocorrelation, lossy counting, centralities |
| `unit07_web_mining.py` | PageRank, HITS |
| `unit08_big_data.py` | HDFS blocks, MapReduce word count |
| `pyq_numericals.py` | every numerical from the past papers |

## 📖 Reference books (from the syllabus)

- Jiawei Han, Micheline Kamber (and Jian Pei), *Data Mining: Concepts and Techniques*.
- Pang-Ning Tan, Michael Steinbach, Vipin Kumar, *Introduction to Data Mining*.
- Arun K. Pujari, *Data Mining Techniques*.

Classic textbook data sets (the 9-transaction AllElectronics database, the 14-day weather data, the buys_computer data) are used for worked examples because they are what examiners use; all their numbers are recomputed here.

## ⚠️ Notes

- This repository is **private** and meant for students of this course only. Please do not re-upload it publicly.
- Found a mistake? Tell your teacher; the matching script makes it easy to check and fix.
