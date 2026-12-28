# Unit 2 — Practice questions with solutions

Numbers are checked by [`scripts/unit02_preprocessing.py`](../../scripts/unit02_preprocessing.py). **[PYQ]** = from a real past paper.

## A. Multiple choice

1. Which measure of central tendency is least affected by outliers? (a) mean (b) median (c) midrange (d) range — **(b).**
2. Grade (A, B, C) is which attribute type? (a) nominal (b) ordinal (c) interval (d) ratio — **(b).**
3. Temperature in °C is (a) ratio (b) interval (c) ordinal (d) binary — **(b)** (no true zero).
4. Z-score normalisation of the mean value gives (a) 1 (b) 0 (c) −1 (d) undefined — **(b).**
5. After min-max normalisation to [0, 1], the maximum value becomes (a) 0 (b) 0.5 (c) 1 (d) the mean — **(c).**
6. PCA is a technique for (a) numerosity reduction (b) dimensionality reduction (c) data cleaning (d) integration — **(b).**
7. Correlation between two numeric attributes is measured by (a) χ² (b) Pearson's r (c) Jaccard (d) entropy — **(b).**
8. A dataset with two modes is (a) unimodal (b) bimodal (c) skewed (d) symmetric — **(b).**
9. The best way to fill a missing value is usually (a) a global constant (b) the attribute mean (c) the most probable value from a model such as regression or a decision tree (d) ignore the tuple — **(c).**
10. Smoothing by bin boundaries replaces a value by (a) the bin mean (b) the bin median (c) the closer of the bin's min and max (d) zero — **(c).**

## B. Short answer

**Q1. Why is data preprocessing needed? Name its major tasks.**
Real-world data is incomplete, noisy and inconsistent, and "garbage in, garbage out" applies to mining. Tasks: data cleaning, data integration, data reduction, data transformation (including normalisation and discretisation).

**Q2. How can missing values be handled?** List the six methods from §2.4 and state that the most probable value (regression / Bayesian / tree) is preferred.

**Q3. Differentiate min-max and z-score normalisation.**

| Min-max | Z-score |
|---|---|
| maps to a fixed range, usually [0, 1] | result has mean 0, SD 1, no fixed range |
| needs min and max | needs mean and SD |
| sensitive to outliers (one huge value squeezes the rest) | less sensitive to outliers |
| future value outside old range goes out of [0,1] | no such problem |

**Q4. What is data reduction? Name three strategies.** Dimensionality reduction (PCA, attribute subset selection), numerosity reduction (regression, histograms, clustering, sampling), data compression; also cube aggregation and discretisation.

**Q5 [PYQ GCECT 2016-17, 12(b)] Define BIRCH, ROCK and CURE** — answered in [Unit 5 questions](../05-cluster-analysis/questions.md).

## C. Numericals (full solutions)

**P1. Marks of 10 students: 45, 52, 56, 61, 61, 68, 72, 75, 80, 95. Find mean, median, mode, Q1, Q3, IQR, the standard deviation, and check for outliers.**

- Mean $= 665/10 = \mathbf{66.5}$
- Median $= (61 + 68)/2 = \mathbf{64.5}$ (5th and 6th values)
- Mode = **61**
- Q1 = median of {45, 52, 56, 61, 61} = **56**; Q3 = median of {68, 72, 75, 80, 95} = **75**; IQR = **19**
- Fences: $56 - 1.5(19) = 27.5$, $75 + 1.5(19) = 103.5$ → **no outliers** (95 < 103.5)
- Deviations from 66.5: −21.5, −14.5, −10.5, −5.5, −5.5, 1.5, 5.5, 8.5, 13.5, 28.5; squares sum = 1942.5
- Population variance $= 1942.5/10 = 194.25$, σ = **13.94**; sample variance $= 1942.5/9 = 215.83$, s = **14.69**

**P2. Using P1's data, normalise 61 by (a) min-max to [0, 1], (b) min-max to [0, 10], (c) z-score (population SD).**
(a) $(61 - 45)/(95 - 45) = 16/50 = \mathbf{0.32}$ (b) $0.32 \times 10 = \mathbf{3.2}$ (c) $(61 - 66.5)/13.94 = \mathbf{-0.395}$

**P3. Data: 5, 10, 11, 13, 15, 35, 50, 55, 72. Partition into equal-frequency bins of depth 3; smooth by bin means and by bin boundaries.**

| Bin | Values | Means | Boundaries |
|---|---|---|---|
| 1 | 5, 10, 11 | 8.67, 8.67, 8.67 | 5, 11, 11 |
| 2 | 13, 15, 35 | 21, 21, 21 | 13, 13, 35 |
| 3 | 50, 55, 72 | 59, 59, 59 | 50, 50, 72 |

**P4 [PYQ GCECT 2016-17, Q12(c), 6 marks]. Age data: 13, 15, 16, 16, 19, 20, 20, 21, 22, 22, 25, 25, 25, 25, 30, 33, 33, 35, 35, 35, 35, 36, 40, 45, 46, 52, 70. Smooth by bin means with bin depth 3; comment on the effect.**

The data is already sorted; 27 values → 9 bins of 3.

| Bin | Values | Bin mean |
|---|---|---|
| 1 | 13, 15, 16 | 14.67 |
| 2 | 16, 19, 20 | 18.33 |
| 3 | 20, 21, 22 | 21 |
| 4 | 22, 25, 25 | 24 |
| 5 | 25, 25, 30 | 26.67 |
| 6 | 33, 33, 35 | 33.67 |
| 7 | 35, 35, 35 | 35 |
| 8 | 36, 40, 45 | 40.33 |
| 9 | 46, 52, 70 | 56 |

Each value is replaced by its bin mean. *Effect:* local noise is removed (small random variations inside each bin disappear), and the data now has only 9 distinct values. The outlier 70 is pulled down to 56, but it also drags 46 and 52 up to 56, so binning reduces noise at the cost of some detail; a larger bin depth smooths more.

**P5. Correlation.** For A = (2, 4, 6, 8, 10), B = (1, 3, 7, 9, 10): $\bar A = 6$, $\bar B = 6$, $\sum (a-\bar A)(b-\bar B) = 20 + 6 + 0 + 6 + 16 = 48$, σ_A = 2.828, σ_B = 3.464, so $r = 48/(5 \times 2.828 \times 3.464) = \mathbf{0.98}$ → strong positive correlation; one attribute may be redundant.

**P6. χ² test.** See worked example 2.3 in the tutorial: χ² = 507.94 with 1 degree of freedom → reject independence.
