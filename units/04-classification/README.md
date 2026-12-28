# Unit 4 — Classification and Prediction

> **Syllabus (Module 4, 9 lectures — the largest unit):** k-Nearest Neighbours, Naïve Bayes, decision tree, random forests, support vector machines, rule-based classification. Prediction: linear regression, logistic regression.
>
> **Exam weight:** a decision-tree (entropy / information gain) or Naïve Bayes numerical is very likely. Short questions on SVM, kNN and evaluation measures are common.

Every number here was recomputed and checked by computer.

---

## 4.1 Classification basics

- **Classification** predicts a **categorical** class label (safe / risky). **Prediction (regression)** predicts a **continuous** value (salary).
- Two steps: (1) **learning / training** — build a model from labelled training data; (2) **classification / testing** — estimate accuracy on an independent **test set**, then use the model on new data.
- **Training set** is used to build the model; the **test set** (never seen in training) gives an unbiased estimate of accuracy. Evaluation methods: holdout (e.g., 2/3 train, 1/3 test), k-fold cross-validation, bootstrap.

### Evaluation measures (binary, "positive" = class of interest)

| | Predicted + | Predicted − |
|---|---|---|
| **Actual +** | TP | FN |
| **Actual −** | FP | TN |

$$\text{Accuracy} = \frac{TP+TN}{P+N} \quad \text{Precision} = \frac{TP}{TP+FP} \quad \text{Recall (sensitivity)} = \frac{TP}{TP+FN}$$

$$\text{Specificity} = \frac{TN}{TN+FP} \qquad F_1 = \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$$

**Worked example 4.0 (cancer test, 10,000 patients):** TP = 90, FN = 210, FP = 140, TN = 9560. Accuracy = 9650/10000 = **96.5%**, but precision = 90/230 = **39.13%**, recall = 90/300 = **30%**, specificity = 98.56%, F1 = 0.34. High accuracy hides poor detection of the rare class — use precision/recall for imbalanced data.

## 4.2 k-Nearest Neighbours (kNN)

A **lazy learner**: stores all training tuples; to classify a new tuple, find the *k* closest training tuples (usually Euclidean distance) and take the **majority class** (for prediction: the mean of their values).

- Normalise attributes first (min-max) so no attribute dominates the distance.
- Choose k odd for two classes (avoids ties); small k → sensitive to noise; large k → smoother but may include other classes. Choose k by cross-validation.
- Pros: simple, no training, handles complex boundaries. Cons: slow at query time, needs memory, sensitive to irrelevant attributes and scale.

### Worked example 4.1 (k = 3)

Training: (1,1) A, (2,1) A, (1,3) A, (5,4) B, (6,5) B, (4,6) B. Query q = (3.2, 2.6).

| Point | Class | Distance to q |
|---|---|---|
| (2, 1) | A | √(1.44 + 2.56) = **2.000** |
| (1, 3) | A | √(4.84 + 0.16) = **2.236** |
| (5, 4) | B | √(3.24 + 1.96) = **2.280** |
| (1, 1) | A | 2.720 |
| (4, 6) | B | 3.493 |
| (6, 5) | B | 3.688 |

3 nearest: A, A, B → **class A**.

<!-- fig:knn -->

## 4.3 Naïve Bayes classifier

Bayes' theorem: $P(C_i \mid X) = \dfrac{P(X \mid C_i)\,P(C_i)}{P(X)}$. Choose the class with the largest **posterior**. Since $P(X)$ is the same for every class, maximise $P(X \mid C_i)\,P(C_i)$.

**Naïve assumption (class-conditional independence):** attributes are independent given the class:

$$P(X \mid C_i) = \prod_{k=1}^{n} P(x_k \mid C_i)$$

- Categorical attribute: $P(x_k \mid C_i) = \dfrac{\text{count of class } C_i \text{ tuples with value } x_k}{\text{count of } C_i}$
- Continuous attribute: use a Gaussian $g(x, \mu, \sigma) = \dfrac{1}{\sqrt{2\pi}\sigma} e^{-\frac{(x-\mu)^2}{2\sigma^2}}$ with the class mean and SD.
- **Zero-frequency problem:** one zero factor makes the whole product 0. Fix with **Laplace correction**: $\dfrac{\text{count} + 1}{\text{class count} + (\text{number of distinct values of the attribute})}$.

### The weather data set (used for Naïve Bayes and decision trees)

| # | Outlook | Temp | Humidity | Wind | Play |
|---|---|---|---|---|---|
| 1 | Sunny | Hot | High | Weak | No |
| 2 | Sunny | Hot | High | Strong | No |
| 3 | Overcast | Hot | High | Weak | Yes |
| 4 | Rain | Mild | High | Weak | Yes |
| 5 | Rain | Cool | Normal | Weak | Yes |
| 6 | Rain | Cool | Normal | Strong | No |
| 7 | Overcast | Cool | Normal | Strong | Yes |
| 8 | Sunny | Mild | High | Weak | No |
| 9 | Sunny | Cool | Normal | Weak | Yes |
| 10 | Rain | Mild | Normal | Weak | Yes |
| 11 | Sunny | Mild | Normal | Strong | Yes |
| 12 | Overcast | Mild | High | Strong | Yes |
| 13 | Overcast | Hot | Normal | Weak | Yes |
| 14 | Rain | Mild | High | Strong | No |

9 Yes, 5 No.

### Worked example 4.2 — classify X = (Sunny, Cool, High, Strong)

| | Yes | No |
|---|---|---|
| Prior | 9/14 | 5/14 |
| P(Sunny \| ·) | 2/9 | 3/5 |
| P(Cool \| ·) | 3/9 | 1/5 |
| P(High \| ·) | 3/9 | 4/5 |
| P(Strong \| ·) | 3/9 | 3/5 |
| **Product** | **0.00529** | **0.02057** |

0.02057 > 0.00529 → **Play = No**. Normalised posteriors: P(No | X) = 0.795, P(Yes | X) = 0.205.

### Worked example 4.3 — Laplace correction, X = (Overcast, Hot, High, Strong)

P(Overcast | No) = 0/5 = 0 would kill the "No" product. With add-1 smoothing (Outlook and Temp have 3 values, Humidity and Wind have 2):
Yes: $\frac{9}{14}\cdot\frac{4+1}{9+3}\cdot\frac{2+1}{9+3}\cdot\frac{3+1}{9+2}\cdot\frac{3+1}{9+2} = 0.00885$;
No: $\frac{5}{14}\cdot\frac{0+1}{5+3}\cdot\frac{2+1}{5+3}\cdot\frac{4+1}{5+2}\cdot\frac{3+1}{5+2} = 0.00683$ → **Yes**.

## 4.4 Decision tree induction (ID3, C4.5, CART)

A flow-chart-like tree: internal node = test on an attribute, branch = outcome, leaf = class label. Built top-down, recursively, greedily (Hunt's algorithm):

1. If all tuples in the node are of one class → make it a leaf.
2. If no attributes remain → leaf with the majority class.
3. Otherwise choose the **best splitting attribute** by an attribute selection measure, create a branch for each value, and recurse on each partition.

### Attribute selection measures

**Entropy (expected information):**

$$\text{Info}(D) = -\sum_{i=1}^{m} p_i \log_2 p_i$$

**Information gain (ID3):**

$$\text{Info}_A(D) = \sum_{j=1}^{v} \frac{|D_j|}{|D|}\,\text{Info}(D_j), \qquad \text{Gain}(A) = \text{Info}(D) - \text{Info}_A(D)$$

**Gain ratio (C4.5)** — fixes gain's bias towards attributes with many values (e.g., a unique ID):

$$\text{SplitInfo}_A(D) = -\sum_{j=1}^{v} \frac{|D_j|}{|D|}\log_2\frac{|D_j|}{|D|}, \qquad \text{GainRatio}(A) = \frac{\text{Gain}(A)}{\text{SplitInfo}_A(D)}$$

**Gini index (CART)** — binary splits, choose the split with the **smallest** Gini:

$$\text{Gini}(D) = 1 - \sum_i p_i^2, \qquad \text{Gini}_A(D) = \sum_j \frac{|D_j|}{|D|}\text{Gini}(D_j)$$

<!-- fig:entropy -->

### Worked example 4.4 — ID3 on the weather data

$$\text{Info}(D) = -\tfrac{9}{14}\log_2\tfrac{9}{14} - \tfrac{5}{14}\log_2\tfrac{5}{14} = 0.940$$

**Outlook:** Sunny (2 Yes, 3 No), Overcast (4, 0), Rain (3, 2).
$\text{Info}(\text{Sunny}) = \text{Info}(\text{Rain}) = 0.971$, $\text{Info}(\text{Overcast}) = 0$.
$\text{Info}_{\text{Outlook}} = \tfrac{5}{14}(0.971) + \tfrac{4}{14}(0) + \tfrac{5}{14}(0.971) = 0.694$ → **Gain = 0.940 − 0.694 = 0.247**.

| Attribute | Gain | SplitInfo | Gain ratio | Gini split |
|---|---|---|---|---|
| **Outlook** | **0.247** | 1.577 | **0.156** | **0.343** |
| Temp | 0.029 | 1.557 | 0.019 | 0.440 |
| Humidity | 0.152 | 1.000 | 0.152 | 0.367 |
| Wind | 0.048 | 0.985 | 0.049 | 0.429 |

Gini(D) = 1 − (9/14)² − (5/14)² = 0.459. All three measures choose **Outlook** as the root.

**Second level:**
- Outlook = Overcast: all 4 are Yes → leaf **Yes**.
- Outlook = Sunny (5 tuples): Gain(Humidity) = 0.971, Gain(Temp) = 0.571, Gain(Wind) = 0.020 → split on **Humidity** (High → No, Normal → Yes).
- Outlook = Rain (5 tuples): Gain(Wind) = 0.971, Gain(Temp) = Gain(Humidity) = 0.020 → split on **Wind** (Strong → No, Weak → Yes).

```mermaid
flowchart TD
    O{Outlook?} -->|Sunny| H{Humidity?}
    O -->|Overcast| Y1[Yes]
    O -->|Rain| W{Wind?}
    H -->|High| N1[No]
    H -->|Normal| Y2[Yes]
    W -->|Strong| N2[No]
    W -->|Weak| Y3[Yes]
```

Rules from the tree: IF Outlook = Sunny AND Humidity = High THEN No; IF Outlook = Overcast THEN Yes; IF Outlook = Rain AND Wind = Weak THEN Yes; etc.

<!-- fig:idtree -->

### Overfitting and pruning

- **Overfitting:** the tree fits noise in the training data, has too many branches, and performs badly on new data.
- **Pre-pruning:** stop growing early (when gain < threshold, or too few tuples). **Post-pruning:** grow the full tree, then remove subtrees whose removal does not increase error on validation data (cost-complexity pruning in CART, pessimistic pruning in C4.5).
- **Construction phase vs pruning phase** (a past-paper question): construction grows the tree recursively using the training set until leaves are pure; pruning then simplifies it to improve accuracy on unseen data.

**Advantages of trees:** easy to understand, rules can be read off, no domain knowledge or parameter setting, handle numeric and categorical data, fast. **Disadvantages:** unstable (small data change → different tree), greedy (not globally optimal), axis-parallel splits (an **oblique tree** with splits on linear combinations of attributes helps when attributes are correlated), overfitting.

## 4.5 Random forests

An **ensemble** of many decision trees.

1. **Bagging (bootstrap aggregating):** each tree is trained on a bootstrap sample — N tuples drawn **with replacement** from the N training tuples.
2. **Random feature selection:** at each node, only a random subset of *F* attributes (commonly $F = \sqrt{p}$ for classification) is considered for the split. This makes trees less correlated.
3. **Prediction:** majority vote (classification) or average (regression).

Probability that a given tuple is **not** in a bootstrap sample: $(1 - 1/N)^N$; for N = 10 this is 0.349, and as N → ∞ it tends to $1/e = 0.368$. So each tree sees about **63.2%** of the distinct tuples; the rest (≈ 36.8%) are **out-of-bag (OOB)** tuples used to estimate error without a separate test set.

*Example:* 5 trees vote Yes, No, Yes, Yes, No → forest predicts **Yes**. With 16 attributes, each split looks at $\sqrt{16} = 4$ random attributes.

Advantages: high accuracy, robust to noise and overfitting, gives variable importance. Disadvantage: less interpretable than one tree.

## 4.6 Support Vector Machines (SVM)

For linearly separable data, an SVM finds the **maximum-margin hyperplane** $w \cdot x + b = 0$ that separates the two classes (labels $y_i \in \{+1, -1\}$).

- Constraints: $y_i(w \cdot x_i + b) \ge 1$ for every training tuple.
- The tuples lying on the margin boundaries $w\cdot x + b = \pm 1$ are the **support vectors**; only they define the hyperplane.
- **Margin width** $= \dfrac{2}{\lVert w \rVert}$; maximising it = minimising $\tfrac{1}{2}\lVert w\rVert^2$ subject to the constraints (a convex quadratic programming problem).
- **Non-separable data:** soft margin with slack variables and penalty C. **Non-linear data:** map to a higher-dimensional space with a **kernel**: polynomial $(x\cdot y + 1)^h$, Gaussian RBF $e^{-\lVert x-y\rVert^2/2\sigma^2}$, sigmoid.

### Worked example 4.5 — SVM by hand

Class +1: (3, 1), (3, −1), (6, 1), (6, −1). Class −1: (1, 0), (0, 1), (0, −1), (−1, 0).
The closest points of the two classes are (3, ±1) and (1, 0), so these are the support vectors. With $w = (w_1, 0)$ (the data is symmetric about the x-axis):
$3w_1 + b = +1$ and $1\cdot w_1 + b = -1$ → $w_1 = 1$, $b = -2$.

Hyperplane: $x_1 - 2 = 0$, i.e. **x₁ = 2**. Margin $= 2/\lVert w\rVert = 2$. All 8 tuples satisfy $y_i(w\cdot x_i + b) \ge 1$ (checked in code).
Classify (4, 5): $4 - 2 = 2 > 0$ → **+1**. Classify (0.5, 3): $0.5 - 2 = -1.5$ → **−1**.

<!-- fig:svm -->

## 4.7 Rule-based classification

Rules: **IF** condition (antecedent) **THEN** class (consequent), e.g. IF age = youth AND student = yes THEN buys_computer = yes.

$$\text{coverage}(R) = \frac{n_{\text{covers}}}{|D|}, \qquad \text{accuracy}(R) = \frac{n_{\text{correct}}}{n_{\text{covers}}}$$

| Rule (weather data) | Coverage | Accuracy |
|---|---|---|
| Outlook = Overcast → Yes | 4/14 = 28.57% | 4/4 = 100% |
| Humidity = High → No | 7/14 = 50% | 4/7 = 57.14% |
| Outlook = Sunny ∧ Humidity = High → No | 3/14 = 21.43% | 3/3 = 100% |

**Conflict resolution** when several rules fire: *size ordering* (most specific rule wins), *class-based ordering* (by class importance or frequency), *rule-based ordering* (a decision list ordered by quality). A **default rule** covers tuples that no rule fires on.

**Rule extraction:** one rule per root-to-leaf path of a decision tree (rules are mutually exclusive and exhaustive). **Sequential covering** (e.g., RIPPER, CN2): learn one rule at a time for a class, remove the tuples it covers, repeat.

## 4.8 Prediction: linear regression

Model $y = w_0 + w_1 x$. Least-squares estimates:

$$w_1 = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}, \qquad w_0 = \bar{y} - w_1 \bar{x}$$

### Worked example 4.6 — salary vs experience

| x (years) | 3 | 8 | 9 | 13 | 3 | 6 | 11 | 21 | 1 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|
| y (₹ thousand) | 30 | 57 | 64 | 72 | 36 | 43 | 59 | 90 | 20 | 83 |

$\bar x = 9.1$, $\bar y = 55.4$, $S_{xy} = 1269.6$, $S_{xx} = 358.9$.
$w_1 = 1269.6/358.9 = \mathbf{3.537}$, $w_0 = 55.4 - 3.537 \times 9.1 = \mathbf{23.21}$.
**y = 23.21 + 3.54x**; predicted salary for 10 years: **₹58.58 thousand**. $R^2 = 0.945$.

> Some textbooks round $w_1$ to 3.5 first and get $w_0 = 23.6$ and a prediction of 58.6. Both are accepted if the working is shown; the unrounded values above are the exact least-squares answer.

**Multiple linear regression:** $y = w_0 + w_1x_1 + \dots + w_nx_n$, solved by least squares (matrix form $w = (X^TX)^{-1}X^Ty$).

<!-- fig:regression -->

## 4.9 Prediction: logistic regression

Used when the target is **binary** (pass/fail). Model the log-odds as linear:

$$\ln\frac{p}{1-p} = \beta_0 + \beta_1 x \quad\Longleftrightarrow\quad p = \sigma(z) = \frac{1}{1 + e^{-z}}, \ z = \beta_0 + \beta_1 x$$

Predict class 1 if $p \ge 0.5$ (i.e., $z \ge 0$). Parameters are fitted by **maximum likelihood** (minimising log-loss $-\frac{1}{n}\sum [y\ln p + (1-y)\ln(1-p)]$), usually with gradient descent.

### Worked example 4.7

Model: $z = -4 + 0.8 \times \text{hours studied}$.

| Hours | z | P(pass) | Decision |
|---|---|---|---|
| 2 | −2.4 | 0.083 | Fail |
| 5 | 0 | 0.500 | boundary (Pass if ≥ 0.5) |
| 6 | 0.8 | **0.690** | Pass |
| 8 | 2.4 | 0.917 | Pass |

Decision boundary: $z = 0$ → hours = 4/0.8 = **5**.

| Linear regression | Logistic regression |
|---|---|
| continuous target | binary (categorical) target |
| output any real number | output a probability in (0, 1) |
| least squares | maximum likelihood |
| straight-line relationship with y | S-shaped (sigmoid) relationship |

---

## Quick revision box

| Formula | |
|---|---|
| Entropy | $-\sum p_i\log_2 p_i$ (2 classes, 50/50 → 1; pure → 0) |
| Gain | Info(D) − Σ (size of Dj / size of D) × Info(Dj) |
| Gain ratio | Gain / SplitInfo |
| Gini | $1-\sum p_i^2$; choose smallest weighted Gini |
| Naïve Bayes | $P(C)\prod P(x_k\mid C)$; Laplace: (count+1)/(n_C + #values) |
| kNN | majority of k nearest (normalise first) |
| SVM | max margin $2/\lVert w\rVert$, constraints $y_i(w\cdot x_i+b)\ge1$ |
| Random forest | bootstrap + random √p features + vote; OOB ≈ 36.8% |
| Rule | coverage = tuples covered / all tuples; accuracy = correct / covered |
| Linear regression | $w_1 = S_{xy}/S_{xx}$, $w_0 = \bar y - w_1\bar x$ |
| Logistic | $p = 1/(1+e^{-z})$, class 1 if $z \ge 0$ |
| Precision / Recall | TP/(TP+FP) / TP/(TP+FN) |

Weather data answers to remember: Info(D) = 0.940, Gain(Outlook) = 0.247, Humidity 0.152, Wind 0.048, Temp 0.029.

➡️ Practice: [questions.md](questions.md)
