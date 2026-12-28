# Unit 4 — Practice questions with solutions

Checked by [`scripts/unit04_classification.py`](../../scripts/unit04_classification.py). **[PYQ]** = from a real past paper.

## A. Multiple choice

1. **[PYQ WBUT 2009, 2011]** Gain ratio has an advantage over information gain when an attribute is (a) categorical with two values (b) numerical with two values (c) categorical with a large number of distinct values (d) numerical with many distinct values — **(c).** Gain is biased towards many-valued attributes (like an ID); SplitInfo penalises them.
2. **[PYQ WBUT 2009, 2011]** An oblique decision tree is relevant when (a) attributes are correlated (b) attributes are independent (c) there are only two attributes (d) all attributes are categorical — **(a).** Oblique splits use linear combinations of attributes.
3. **[PYQ WBUT 2010]** The ____ tree algorithm uses ____ data to determine the rules. — **decision; training.**
4. Entropy of a node with 50% Yes and 50% No is (a) 0 (b) 0.5 (c) 1 (d) 2 — **(c).**
5. Entropy of a pure node is (a) 0 (b) 1 (c) undefined (d) 0.5 — **(a).**
6. CART uses (a) information gain (b) gain ratio (c) Gini index (d) chi-square — **(c).**
7. kNN is called a lazy learner because (a) it is slow (b) it builds no model until a query arrives (c) it uses few attributes (d) it ignores distance — **(b).**
8. The tuples that lie on the margin of an SVM are called (a) outliers (b) support vectors (c) medoids (d) centroids — **(b).**
9. In a random forest each tree is trained on (a) the whole data (b) a bootstrap sample (c) the test set (d) one attribute — **(b).**
10. Logistic regression outputs (a) a class label only (b) a probability between 0 and 1 (c) any real number (d) a cluster id — **(b).**
11. Recall is (a) TP/(TP+FP) (b) TP/(TP+FN) (c) TN/(TN+FP) (d) (TP+TN)/N — **(b).**
12. **[PYQ WBUT 2009]** Classification in which class labels of training data are known is (a) supervised (b) unsupervised (c) clustering (d) association — **(a).**

## B. Short answer

**Q1 [PYQ WBUT 2011] Define entropy and explain it in terms of information gain.**
Entropy $\text{Info}(D) = -\sum p_i \log_2 p_i$ measures the impurity (uncertainty) of the class labels in D: 0 for a pure set, maximum ($\log_2 m$) when the m classes are equally likely. Splitting D on attribute A produces partitions with (hopefully) lower weighted entropy $\text{Info}_A(D)$. Information gain $= \text{Info}(D) - \text{Info}_A(D)$ is the reduction in entropy — the information we obtain by knowing A. ID3 chooses the attribute with the highest gain.

**Q2 [PYQ WBUT 2011] Explain the construction phase and pruning phase of a decision tree.** See §4.4 "Overfitting and pruning".

**Q3 [PYQ WBUT 2009] Advantages and disadvantages of decision trees.** See §4.4.

**Q4 [PYQ WBUT 2010] Uses of the training set and test set in decision-tree classification.** The training set (labelled tuples) is used to choose split attributes and build the tree. The test set (labelled, but never used in training) measures the accuracy of the finished tree on unseen data, and helps detect overfitting; a separate validation set can guide post-pruning.

**Q5 [PYQ WBUT 2009] Define classification. Distinguish supervised and unsupervised classification.** Classification assigns objects to predefined classes using a model learned from labelled data. Supervised: labels known (decision tree, Naïve Bayes). Unsupervised: no labels, groups are discovered (clustering).

**Q6 [PYQ WBUT 2013-14, Q10(c)] Write an algorithm for decision-tree construction and state the criterion for splitting.**
```
Generate_tree(D, attribute_list):
  create node N
  if all tuples in D have the same class C: return N as a leaf labelled C
  if attribute_list is empty: return N as a leaf labelled with the majority class in D
  A = attribute in attribute_list with the best selection measure
      (highest information gain / gain ratio, or lowest Gini)
  label N with A; remove A from attribute_list (if A is discrete, multiway split)
  for each value a_j of A:
      D_j = tuples of D with A = a_j
      if D_j is empty: attach a leaf labelled with the majority class of D
      else: attach Generate_tree(D_j, attribute_list)
  return N
```

**Q7 Explain the zero-probability problem in Naïve Bayes and its solution.** If a value never occurs with a class in training, its conditional probability is 0 and the whole product becomes 0 regardless of other evidence. Laplace (add-one) correction adds 1 to each count and adds the number of distinct values to the denominator, so no probability is zero.

**Q8 Explain SVM: hyperplane, margin, support vectors, kernel.** See §4.6.

**Q9 Bagging vs boosting.** Bagging trains models in parallel on bootstrap samples and votes with equal weight (random forest is bagging + random features); it reduces variance. Boosting (AdaBoost) trains models one after another, increasing the weights of misclassified tuples, and gives better models a larger vote; it reduces bias but can overfit noise.

**Q10 Linear vs logistic regression.** See the table in §4.9.

## C. Numericals

**P1. Decision tree root on the `buys_computer` data** (14 tuples: age ∈ {youth, middle_aged, senior}, income, student, credit_rating; 9 yes, 5 no — the class distribution per age value is youth 2 yes/3 no, middle_aged 4/0, senior 3/2).

Info(D) = 0.940. Info_age(D) = (5/14)(0.971) + (4/14)(0) + (5/14)(0.971) = 0.694.
Gain(age) = **0.247**, Gain(income) = **0.029**, Gain(student) = **0.152**, Gain(credit_rating) = **0.048** → root = **age**.
*(Textbooks often print 0.246 for age because they subtract the rounded values 0.940 − 0.694; the unrounded value is 0.2467.)*

**P2. Naïve Bayes on the same data: X = (age = youth, income = medium, student = yes, credit = fair).**
P(yes) = 9/14, P(no) = 5/14.
P(youth | yes) = 2/9, P(medium | yes) = 4/9, P(student | yes) = 6/9, P(fair | yes) = 6/9 → P(X | yes) P(yes) = 0.044 × 0.643 = **0.028**.
P(youth | no) = 3/5, P(medium | no) = 2/5, P(student | no) = 1/5, P(fair | no) = 2/5 → P(X | no) P(no) = 0.019 × 0.357 = **0.007**.
Prediction: **buys_computer = yes**.

**P3. Gini split for CART on income** (binary split {low, medium} vs {high}): the 10 low/medium tuples have 7 yes, 3 no; the 4 high tuples have 2 yes, 2 no.
Gini = (10/14)(1 − 0.49 − 0.09) + (4/14)(1 − 0.25 − 0.25) = (10/14)(0.42) + (4/14)(0.5) = **0.443**. Reduction from Gini(D) = 0.459 is only 0.016, so income is a weak split.

**P4. kNN.** For the training set and query (3.2, 2.6) in worked example 4.1: k = 1 → A; k = 3 → A (2 A, 1 B); k = 5 → A (3 A, 2 B).

**P5. Naïve Bayes on the weather data**, X = (Sunny, Cool, High, Strong) → **No** (0.0206 vs 0.0053). See worked example 4.2.

**P6. Linear regression.** For the experience–salary data of worked example 4.6: y = 23.21 + 3.54x; for x = 10, ŷ = 58.58.

**P7. Evaluation.** TP = 90, FN = 210, FP = 140, TN = 9560 → accuracy 96.5%, precision 39.13%, recall 30%, F1 0.34.

**P8. SVM.** For the 8 points of worked example 4.5 the hyperplane is x₁ = 2, w = (1, 0), b = −2, margin 2.

**P9. Bayes' theorem (practice).** If P(disease) = 0.01, P(positive | disease) = 0.9, P(positive | no disease) = 0.05, then P(disease | positive) = 0.009 / (0.009 + 0.0495) = **0.1538** (about 15%).
