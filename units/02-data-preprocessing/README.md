# Unit 2 — Data Preprocessing

> **Syllabus (Module 2, 4 lectures):** data types, data quality, descriptive data summarisation (central tendency and dispersion), data cleaning, data integration and transformation, data reduction, min-max scaling and z-score normalisation.
>
> **Exam weight:** numericals on mean/median/mode/quartiles, min-max and z-score, and binning appear very often.

Every number here was recomputed and checked by computer.

---

## 2.1 Data types (attribute types)

| Type | Meaning | Example | Allowed operations |
|---|---|---|---|
| **Nominal** | names / categories, no order | colour, city, blood group | =, ≠, mode |
| **Binary** | two states (0/1) | smoker yes/no | mode |
| — symmetric binary | both states equally important | gender | SMC |
| — asymmetric binary | the "1" is rarer / more important | test positive | Jaccard |
| **Ordinal** | categories with a meaningful order | grade (A > B > C), size (S < M < L) | median, rank |
| **Numeric – interval** | equal differences, no true zero | temperature in °C, calendar year | +, −, mean |
| **Numeric – ratio** | true zero, ratios meaningful | height, salary, count | all incl. ×, ÷ |

*Discrete* (countable, e.g., number of children) vs *continuous* (real-valued, e.g., weight).

## 2.2 Data quality

Data is of good quality if it is **accurate, complete, consistent, timely, believable and interpretable**. Real data is "dirty":

- **Incomplete:** missing values ("occupation = ").
- **Noisy:** errors or outliers ("salary = −10").
- **Inconsistent:** discrepancies ("age = 42, birth year = 2015"; rating 1–3 in one source, A–C in another).

## 2.3 Descriptive data summarisation

### Central tendency

$$\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i \qquad \text{weighted mean } = \frac{\sum w_i x_i}{\sum w_i} \qquad \text{midrange} = \frac{\min + \max}{2}$$

- **Median:** the middle value of sorted data (average of the two middle values if *n* is even). Robust to outliers.
- **Mode:** most frequent value. A dataset can be *unimodal*, *bimodal*, *multimodal*.
- Empirical relation for moderately skewed data: $\text{mean} - \text{mode} \approx 3(\text{mean} - \text{median})$.
- **Trimmed mean:** mean after dropping a small % of the highest and lowest values.

### Dispersion

$$\text{Range} = \max - \min \qquad \text{IQR} = Q_3 - Q_1$$

$$\sigma^2 = \frac{1}{n}\sum (x_i - \bar{x})^2 \ \ \text{(population)} \qquad s^2 = \frac{1}{n-1}\sum (x_i - \bar{x})^2 \ \ \text{(sample)}$$

- **Five-number summary:** Min, Q1, Median, Q3, Max → drawn as a **box plot**.
- **Outlier rule:** a value is a suspected outlier if it is below $Q_1 - 1.5\,\text{IQR}$ or above $Q_3 + 1.5\,\text{IQR}$.

> ⚠️ **Exam tip:** say which standard deviation you use. Data-mining textbooks (Han & Kamber) use the population formula (divide by *n*) unless "sample" is stated. Write "using population SD" in your answer.
>
> ⚠️ **Quartiles:** several methods exist. The method used here (median of the lower half and median of the upper half, excluding the median itself when *n* is odd) is the one most answer keys follow. Mention your method in one line.

### Worked example 2.1

Salaries (₹ thousand) of 12 employees, already sorted: 30, 36, 47, 50, 52, 52, 56, 60, 63, 70, 70, 110.

| Measure | Working | Result |
|---|---|---|
| Mean | $696/12$ | **58** |
| Median | $(52+56)/2$ (6th and 7th values) | **54** |
| Mode | 52 and 70 both occur twice | **52 and 70 (bimodal)** |
| Midrange | $(30+110)/2$ | 70 |
| Q1 | median of first six: $(47+50)/2$ | **48.5** |
| Q3 | median of last six: $(63+70)/2$ | **66.5** |
| IQR | $66.5 - 48.5$ | **18** |
| Outlier fences | $48.5 - 27 = 21.5$, $66.5 + 27 = 93.5$ | **110 is an outlier** |
| Population variance | $\sum (x_i-58)^2 / 12 = 4550/12$ | 379.17, σ = **19.47** |
| Sample variance | $4550/11$ | 413.64, s = 20.34 |

Five-number summary: **30, 48.5, 54, 66.5, 110**.

<!-- fig:boxplot -->

## 2.4 Data cleaning

**Missing values** — options, from simplest to best:
1. Ignore the tuple (only if many attributes are missing or the class label is missing).
2. Fill manually (slow).
3. Use a global constant ("Unknown") — may create a false pattern.
4. Use the attribute mean (or median for skewed data).
5. Use the mean/median of the **same class**.
6. Use the **most probable value** (regression, Bayesian inference, decision tree) — most popular and accurate.

**Noisy data** — smoothing techniques:
- **Binning:** sort, partition into bins, then smooth by bin means, bin medians or bin boundaries.
- **Regression:** fit a function and replace values by the fitted values.
- **Outlier analysis / clustering:** values outside clusters are flagged.

### Worked example 2.2 — binning (equal-frequency bins of depth 3)

Sorted prices: 4, 8, 15, 21, 21, 24, 25, 28, 34.

| Bin | Values | By means | By medians | By boundaries |
|---|---|---|---|---|
| 1 | 4, 8, 15 | 9, 9, 9 | 8, 8, 8 | 4, 4, 15 |
| 2 | 21, 21, 24 | 22, 22, 22 | 21, 21, 21 | 21, 21, 24 |
| 3 | 25, 28, 34 | 29, 29, 29 | 28, 28, 28 | 25, 25, 34 |

*Boundary rule:* each value is replaced by the nearer of the bin's min and max (8 is closer to 4 than to 15, so 8 → 4).

**Equal-width** binning with 3 bins: width $= (34-4)/3 = 10$, ranges [4,14), [14,24), [24,34] → {4, 8}, {15, 21, 21}, {24, 25, 28, 34}. Equal-width is simple but sensitive to outliers; equal-frequency gives balanced bins.

<!-- fig:binning -->

## 2.5 Data integration

Combining data from several sources raises:
- **Schema integration / entity identification:** is `cust_id` in one DB the same as `customer_no` in another? Use metadata.
- **Redundancy:** an attribute may be derivable from another (annual revenue = 12 × monthly). Detect with **correlation analysis**.
- **Value conflicts:** units (kg vs pound), scales, encodings.
- **Tuple duplication.**

**Nominal attributes — χ² (chi-square) test:**

$$\chi^2 = \sum_{i}\sum_{j}\frac{(o_{ij} - e_{ij})^2}{e_{ij}}, \qquad e_{ij} = \frac{\text{row}_i\ \text{total} \times \text{col}_j\ \text{total}}{N}$$

**Worked example 2.3.** 1500 people surveyed: like-fiction & male 250, fiction & female 200, non-fiction & male 50, non-fiction & female 1000.
Row totals 450, 1050; column totals 300, 1200; N = 1500.
Expected: $e_{11} = 450\times300/1500 = 90$, $e_{12} = 360$, $e_{21} = 210$, $e_{22} = 840$.

$$\chi^2 = \frac{160^2}{90} + \frac{160^2}{360} + \frac{160^2}{210} + \frac{160^2}{840} = 284.44 + 71.11 + 121.90 + 30.48 = 507.94$$

Degrees of freedom $= (2-1)(2-1) = 1$; the χ² value needed to reject independence at the 0.001 level is 10.828. Since 507.94 ≫ 10.828, gender and preferred reading are **strongly correlated**.

**Numeric attributes — Pearson correlation:**

$$r_{A,B} = \frac{\sum (a_i - \bar{A})(b_i - \bar{B})}{n\,\sigma_A \sigma_B} \in [-1, +1]$$

$r > 0$: positively correlated (one is possibly redundant); $r = 0$: no linear correlation; $r < 0$: negatively correlated.
*Example:* A = (2, 4, 6, 8, 10), B = (1, 3, 7, 9, 10) → cov = 9.6, σ_A = 2.828, σ_B = 3.464, **r = 0.98**.

## 2.6 Data transformation and normalisation

Transformation includes smoothing, aggregation, generalisation (city → country), attribute construction (area = length × width), discretisation and **normalisation** (scaling values into a small range so attributes with large ranges do not dominate distance computations).

### Min-max normalisation

$$v' = \frac{v - \min_A}{\max_A - \min_A}\,(\text{new\_max} - \text{new\_min}) + \text{new\_min}$$

### Z-score normalisation

$$v' = \frac{v - \bar{A}}{\sigma_A}$$

Useful when min/max are unknown or there are outliers.

### Decimal scaling

$$v' = \frac{v}{10^{\,j}}, \quad j = \text{smallest integer such that } \max|v'| < 1$$

### Worked example 2.4

Income has min ₹12,000, max ₹98,000, mean ₹54,000, SD ₹16,000. Normalise ₹73,600.

- Min-max to [0, 1]: $(73600 - 12000)/(98000 - 12000) = 61600/86000 = \mathbf{0.716}$
- Min-max to [−1, 1]: $0.716 \times 2 - 1 = \mathbf{0.433}$
- Z-score: $(73600 - 54000)/16000 = \mathbf{1.225}$

### Worked example 2.5 (full column)

x = 200, 300, 400, 600, 1000. Mean = 500. Population SD = √80000 = 282.84; sample SD = √100000 = 316.23.

| x | min-max [0,1] | z (population SD) | z (sample SD) |
|---|---|---|---|
| 200 | 0 | −1.061 | −0.949 |
| 300 | 0.125 | −0.707 | −0.632 |
| 400 | 0.25 | −0.354 | −0.316 |
| 600 | 0.5 | 0.354 | 0.316 |
| 1000 | 1 | 1.768 | 1.581 |

Decimal scaling of −986, 917, 45, −120: max |v| = 986 → j = 3 → −0.986, 0.917, 0.045, −0.12.

<!-- fig:normalise -->

## 2.7 Data reduction

Goal: a much smaller representation that gives (almost) the same mining results.

| Strategy | Methods |
|---|---|
| **Dimensionality reduction** | Principal Component Analysis (PCA), wavelet transforms, attribute subset selection (forward selection, backward elimination, decision-tree induction) |
| **Numerosity reduction** | parametric: regression, log-linear models; non-parametric: histograms, clustering, sampling (SRSWOR, SRSWR, cluster, stratified) |
| **Data compression** | lossless (e.g., run-length) or lossy (e.g., wavelet, PCA) |
| **Data cube aggregation** | store sums by quarter instead of daily data |
| **Discretisation and concept hierarchy** | binning, histogram, entropy-based discretisation |

- **SRSWOR:** simple random sample *without* replacement; **SRSWR:** *with* replacement.
- **Stratified sampling:** sample from each group (stratum) in proportion — good for skewed data.

---

## Quick revision box

| Formula | |
|---|---|
| Mean | $\sum x / n$ |
| Pop. variance | $\sum (x-\bar x)^2 / n$ |
| Sample variance | $\sum (x-\bar x)^2/(n-1)$ |
| IQR | $Q_3 - Q_1$; outlier if outside $[Q_1-1.5\,IQR,\ Q_3+1.5\,IQR]$ |
| Min-max | $\frac{v-\min}{\max-\min}(\text{nmax}-\text{nmin})+\text{nmin}$ |
| Z-score | $(v-\bar x)/\sigma$ |
| Decimal scaling | $v/10^j$ |
| χ² | $\sum (o-e)^2/e$, $e = \text{row}\times\text{col}/N$ |
| Pearson r | $\sum(a-\bar a)(b-\bar b)/(n\sigma_a\sigma_b)$ |

Binning: sort → split into bins → replace by mean / median / nearest boundary.

➡️ Practice: [questions.md](questions.md)
