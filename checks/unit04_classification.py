"""Unit 4 - Classification and prediction: kNN, Naive Bayes, decision trees,
random forests, SVM, rule-based classifiers, linear and logistic regression."""
from dmlib import *
import math

# The classic 14-day weather ("play tennis") data set
COLS = ["Outlook", "Temp", "Humidity", "Wind", "Play"]
W = [
    ("Sunny", "Hot", "High", "Weak", "No"),
    ("Sunny", "Hot", "High", "Strong", "No"),
    ("Overcast", "Hot", "High", "Weak", "Yes"),
    ("Rain", "Mild", "High", "Weak", "Yes"),
    ("Rain", "Cool", "Normal", "Weak", "Yes"),
    ("Rain", "Cool", "Normal", "Strong", "No"),
    ("Overcast", "Cool", "Normal", "Strong", "Yes"),
    ("Sunny", "Mild", "High", "Weak", "No"),
    ("Sunny", "Cool", "Normal", "Weak", "Yes"),
    ("Rain", "Mild", "Normal", "Weak", "Yes"),
    ("Sunny", "Mild", "Normal", "Strong", "Yes"),
    ("Overcast", "Mild", "High", "Strong", "Yes"),
    ("Overcast", "Hot", "Normal", "Weak", "Yes"),
    ("Rain", "Mild", "High", "Strong", "No"),
]

# ------------------------------------------------------------------ kNN
header("Problem 4.1  k-Nearest Neighbours (k = 3, Euclidean)")
train = [((1, 1), "A"), ((2, 1), "A"), ((1, 3), "A"), ((5, 4), "B"), ((6, 5), "B"), ((4, 6), "B")]
qx = (3.2, 2.6)
ds = sorted(((euclid(p, qx), p, c) for p, c in train))
for d, p, c in ds:
    print(f"   {p} class {c}: d = {r(d, 4)}")
top = ds[:3]
vote = Counter(c for _, _, c in top)
print("3 nearest:", [(p, c) for _, p, c in top], "votes:", dict(vote), "-> predict", vote.most_common(1)[0][0])
assert vote.most_common(1)[0][0] == "A"
assert [p for _, p, _ in top] == [(2, 1), (1, 3), (5, 4)]
assert len({round(d, 9) for d, _, _ in ds}) == len(ds), "no distance ties"

# ------------------------------------------------------------------ Naive Bayes
header("Problem 4.2  Naive Bayes on the weather data: X = (Sunny, Cool, High, Strong)")
X = ("Sunny", "Cool", "High", "Strong")
classes = Counter(row[-1] for row in W)
score = {}
for c in sorted(classes):
    prior = Fraction(classes[c], len(W))
    terms = [prior]
    txt = [f"P({c})={prior}"]
    for i, v in enumerate(X):
        num = sum(1 for row in W if row[i] == v and row[-1] == c)
        f = Fraction(num, classes[c])
        terms.append(f)
        txt.append(f"P({COLS[i]}={v}|{c})={f}")
    s = math.prod(terms)
    score[c] = s
    print("  ", "  ".join(txt))
    print(f"   product = {s} = {r(s, 5)}")
tot = sum(score.values())
print("Normalised: ", {c: r(v / tot, 4) for c, v in score.items()}, "-> predict", max(score, key=score.get))
assert r(score["Yes"], 4) == 0.0053 and r(score["No"], 4) == 0.0206 and max(score, key=score.get) == "No"

print("\nWith Laplace (add-1) smoothing for X = (Overcast, Hot, High, Strong):")
X2 = ("Overcast", "Hot", "High", "Strong")
values = {i: sorted({row[i] for row in W}) for i in range(4)}
sc2 = {}
for c in sorted(classes):
    s = Fraction(classes[c], len(W))
    for i, v in enumerate(X2):
        num = sum(1 for row in W if row[i] == v and row[-1] == c)
        s *= Fraction(num + 1, classes[c] + len(values[i]))
        if c == "No" and i == 0:
            print(f"   raw P(Outlook=Overcast|No) = {num}/{classes[c]} = 0 -> smoothed ({num}+1)/({classes[c]}+3) = {Fraction(num+1, classes[c]+3)}")
    sc2[c] = s
print("   scores:", {c: r(v, 5) for c, v in sc2.items()}, "-> predict", max(sc2, key=sc2.get))
assert max(sc2, key=sc2.get) == "Yes"

# ------------------------------------------------------------------ decision tree
header("Problem 4.3  ID3: entropy and information gain on the weather data")


def info(rows):
    return entropy(list(Counter(r_[-1] for r_ in rows).values()))


def split_info(rows, i):
    return entropy(list(Counter(r_[i] for r_ in rows).values()))


def gain(rows, i):
    tot_ = info(rows)
    rem = 0
    for v in sorted({r_[i] for r_ in rows}):
        sub = [r_ for r_ in rows if r_[i] == v]
        rem += len(sub) / len(rows) * info(sub)
    return tot_ - rem


def gini_split(rows, i):
    g = 0
    for v in sorted({r_[i] for r_ in rows}):
        sub = [r_ for r_ in rows if r_[i] == v]
        g += len(sub) / len(rows) * gini(list(Counter(r_[-1] for r_ in sub).values()))
    return g


print("Info(D) = H(9/14, 5/14) =", r(info(W), 4))
G = {}
for i in range(4):
    G[COLS[i]] = gain(W, i)
    parts = ", ".join(f"{v}:{dict(Counter(r_[-1] for r_ in W if r_[i]==v))}" for v in sorted({r_[i] for r_ in W}))
    print(f"   {COLS[i]:<9} Gain = {r(G[COLS[i]], 4):<7} SplitInfo = {r(split_info(W, i), 4):<7} "
          f"GainRatio = {r(G[COLS[i]] / split_info(W, i), 4):<7} Gini_split = {r(gini_split(W, i), 4)}   [{parts}]")
assert r(info(W), 3) == 0.940
assert [r(G[c], 3) for c in COLS[:4]] == [0.247, 0.029, 0.152, 0.048]
print("Gini(D) =", r(gini([9, 5]), 4))
assert r(gini([9, 5]), 3) == 0.459


def id3(rows, attrs, depth=0, lines=None):
    lines = [] if lines is None else lines
    labels = Counter(r_[-1] for r_ in rows)
    if len(labels) == 1 or not attrs:
        lines.append("    " * depth + "-> " + labels.most_common(1)[0][0])
        return lines
    best = max(attrs, key=lambda i: (gain(rows, i), -i))
    for v in sorted({r_[best] for r_ in rows}):
        sub = [r_ for r_ in rows if r_[best] == v]
        lines.append("    " * depth + f"{COLS[best]} = {v}  (gain={r(gain(rows,best),3)}, n={len(sub)})")
        id3(sub, [a for a in attrs if a != best], depth + 1, lines)
    return lines


tree = id3(W, [0, 1, 2, 3])
print("\nFinal ID3 tree:")
print("\n".join("   " + t for t in tree))
sunny = [r_ for r_ in W if r_[0] == "Sunny"]
rain = [r_ for r_ in W if r_[0] == "Rain"]
print("Gains inside Outlook=Sunny:", {COLS[i]: r(gain(sunny, i), 3) for i in (1, 2, 3)})
print("Gains inside Outlook=Rain :", {COLS[i]: r(gain(rain, i), 3) for i in (1, 2, 3)})
assert r(gain(sunny, 2), 3) == 0.971 and r(gain(rain, 3), 3) == 0.971

# ------------------------------------------------------------------ random forest
header("Problem 4.4  Random forest: bootstrap sampling and voting")
for n in (10, 100, 1000):
    p_out = (1 - 1 / n) ** n
    print(f"   n={n:<5} P(a given row is NOT in a bootstrap sample) = (1-1/n)^n = {r(p_out, 4)}")
print("   limit 1/e =", r(1 / math.e, 4), "-> about 63.2% of rows appear in each bootstrap sample")
votes = ["Yes", "No", "Yes", "Yes", "No"]
print("   5 trees vote", votes, "-> majority =", Counter(votes).most_common(1)[0][0])
print("   features tried per split for p = 16 features: sqrt(16) =", int(math.sqrt(16)))
assert r((1 - 1 / 10) ** 10, 4) == 0.3487

# ------------------------------------------------------------------ SVM
header("Problem 4.5  Linear SVM by hand (hard margin)")
pos = [(3, 1), (3, -1), (6, 1), (6, -1)]
neg = [(1, 0), (0, 1), (0, -1), (-1, 0)]
# Support vectors s1=(3,1), s2=(3,-1) (class +1) and s3=(1,0) (class -1).
# Solve w.x + b = +1 at s1, s2 and = -1 at s3 -> w=(1,0), b=-2
w, b = (1, 0), -2
for p in pos:
    assert 1 * (w[0] * p[0] + w[1] * p[1] + b) >= 1
for p in neg:
    assert -1 * (w[0] * p[0] + w[1] * p[1] + b) >= 1
margin = 2 / math.sqrt(w[0] ** 2 + w[1] ** 2)
print("w =", w, " b =", b, " hyperplane: x1 = 2   margin width 2/||w|| =", margin)
print("all 8 points satisfy y_i (w.x_i + b) >= 1 ✓")
for p in [(4, 5), (0.5, 3)]:
    f = w[0] * p[0] + w[1] * p[1] + b
    print(f"   classify {p}: f = {f} -> {'+1' if f > 0 else '-1'}")
assert margin == 2

# ------------------------------------------------------------------ rule based
header("Problem 4.6  Rule-based classifier: coverage and accuracy")
for name, cond, cls in [
    ("R1: Outlook=Overcast -> Yes", lambda x: x[0] == "Overcast", "Yes"),
    ("R2: Humidity=High -> No", lambda x: x[2] == "High", "No"),
    ("R3: Outlook=Sunny AND Humidity=High -> No", lambda x: x[0] == "Sunny" and x[2] == "High", "No"),
]:
    cov = [x for x in W if cond(x)]
    cor = [x for x in cov if x[-1] == cls]
    print(f"   {name:<45} coverage = {len(cov)}/14 = {r(len(cov)/14*100,2)}%  accuracy = {len(cor)}/{len(cov)} = {r(len(cor)/len(cov)*100,2)}%")

# ------------------------------------------------------------------ metrics
header("Problem 4.7  Confusion-matrix measures")
TP, FN, FP, TN = 90, 210, 140, 9560
acc = Fraction(TP + TN, TP + FN + FP + TN)
prec = Fraction(TP, TP + FP); rec = Fraction(TP, TP + FN); spec = Fraction(TN, TN + FP)
f1 = 2 * prec * rec / (prec + rec)
print(f"   accuracy={r(acc*100,2)}%  precision={r(prec*100,2)}%  recall(sensitivity)={r(rec*100,2)}%  specificity={r(spec*100,2)}%  F1={r(f1,4)}")
assert r(acc * 100, 2) == 96.5 and r(prec * 100, 2) == 39.13 and r(rec * 100, 2) == 30.0

# ------------------------------------------------------------------ regression
header("Problem 4.8  Simple linear regression by least squares")
xs = [3, 8, 9, 13, 3, 6, 11, 21, 1, 16]          # years of experience
ys = [30, 57, 64, 72, 36, 43, 59, 90, 20, 83]    # salary in thousands
mx, my = mean(xs), mean(ys)
sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
sxx = sum((x - mx) ** 2 for x in xs)
w1 = sxy / sxx
w0 = my - w1 * mx
print(f"   x_bar={mx}  y_bar={my}  Sxy={sxy}  Sxx={sxx}")
print(f"   w1 = Sxy/Sxx = {r(w1, 4)}   w0 = y_bar - w1*x_bar = {r(w0, 4)}")
print(f"   y = {r(w0,2)} + {r(w1,2)} x ;  prediction for x = 10: {r(w0 + w1*10, 2)}")
yhat = [w0 + w1 * x for x in xs]
sse_ = sum((y - h) ** 2 for y, h in zip(ys, yhat))
sst = sum((y - my) ** 2 for y in ys)
print(f"   R^2 = 1 - SSE/SST = {r(1 - sse_/sst, 4)}")
assert r(w1, 2) == 3.54 and r(w0, 2) == 23.21

header("Problem 4.9  Logistic regression: probability and decision")
b0, b1 = -4, 0.8          # log-odds of passing = -4 + 0.8 * hours
for h in (2, 5, 6, 8):
    z = b0 + b1 * h
    p = 1 / (1 + math.exp(-z))
    print(f"   hours={h}: z = {r(z,2)}  P(pass) = sigmoid(z) = {r(p,4)}  -> {'Pass' if p >= 0.5 else 'Fail'}")
print("   decision boundary: z = 0 -> hours =", -b0 / b1)
assert r(1 / (1 + math.exp(-(b0 + b1 * 6))), 4) == 0.6900
# log-loss for 4 labelled students
data = [(2, 0), (4, 0), (6, 1), (8, 1)]
ll = -sum(y * math.log(1 / (1 + math.exp(-(b0 + b1 * x)))) + (1 - y) * math.log(1 - 1 / (1 + math.exp(-(b0 + b1 * x)))) for x, y in data) / len(data)
print("   average log-loss on (2,0),(4,0),(6,1),(8,1) =", r(ll, 4))

header("Practice P1-P3 (units/04-classification/questions.md): buys_computer data")
BC = [
    ("youth", "high", "no", "fair", "no"), ("youth", "high", "no", "excellent", "no"),
    ("middle", "high", "no", "fair", "yes"), ("senior", "medium", "no", "fair", "yes"),
    ("senior", "low", "yes", "fair", "yes"), ("senior", "low", "yes", "excellent", "no"),
    ("middle", "low", "yes", "excellent", "yes"), ("youth", "medium", "no", "fair", "no"),
    ("youth", "low", "yes", "fair", "yes"), ("senior", "medium", "yes", "fair", "yes"),
    ("youth", "medium", "yes", "excellent", "yes"), ("middle", "medium", "no", "excellent", "yes"),
    ("middle", "high", "yes", "fair", "yes"), ("senior", "medium", "no", "excellent", "no"),
]
BCC = ["age", "income", "student", "credit"]
gb = {BCC[i]: r(gain(BC, i), 3) for i in range(4)}
print("gains:", gb)
assert gb == {"age": 0.247, "income": 0.029, "student": 0.152, "credit": 0.048}
Xq = ("youth", "medium", "yes", "fair")
cl = Counter(rw[-1] for rw in BC)
sc = {}
for c in ("yes", "no"):
    p = Fraction(cl[c], 14)
    for i, v in enumerate(Xq):
        p *= Fraction(sum(1 for rw in BC if rw[i] == v and rw[-1] == c), cl[c])
    sc[c] = p
print("NB scores:", {c: (str(v), r(v, 4)) for c, v in sc.items()})
assert r(sc["yes"], 3) == 0.028 and r(sc["no"], 3) == 0.007
gi = {BCC[i]: r(gini_split(BC, i), 3) for i in range(4)}
print("weighted Gini of multiway splits:", gi)
# CART binary split on income {low, medium} vs {high}
lm = [rw for rw in BC if rw[1] in ("low", "medium")]
hi = [rw for rw in BC if rw[1] == "high"]
g_inc = len(lm) / 14 * gini(list(Counter(x[-1] for x in lm).values())) + len(hi) / 14 * gini(list(Counter(x[-1] for x in hi).values()))
print("Gini(income in {low,medium} vs {high}) =", r(g_inc, 3), "  Gini(D) =", r(gini([9, 5]), 3), " reduction =", r(gini([9, 5]) - g_inc, 3))
assert r(g_inc, 3) == 0.443
# extra kNN practice: k=1 and k=5
q2 = (3.2, 2.6)
print("kNN k=1 ->", ds[0][2], " k=5 ->", Counter(c for _, _, c in ds[:5]).most_common(1)[0][0])
assert ds[0][2] == "A" and Counter(c for _, _, c in ds[:5]).most_common(1)[0][0] == "A"
post = Fraction(1, 100) * Fraction(9, 10) / (Fraction(1, 100) * Fraction(9, 10) + Fraction(99, 100) * Fraction(5, 100))
print("P9 Bayes: P(disease | positive) =", post, "=", r(post, 4))
assert r(post, 4) == 0.1538
print("\nAll Unit 4 checks passed.")
