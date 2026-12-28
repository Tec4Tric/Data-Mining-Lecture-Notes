"""Unit 2 - Data Preprocessing: every number used in units/02-data-preprocessing."""
from dmlib import *
import math

# ------------------------------------------------------------------ 2.1
header("Problem 2.1  Central tendency and dispersion")
salary = [30, 36, 47, 50, 52, 52, 56, 60, 63, 70, 70, 110]   # in thousands
m = mean(salary)
md = median(salary)
mo, freq = modes(salary)
q1, q2, q3 = quartiles(salary)
iqr = q3 - q1
pv, sv = pop_var(salary), samp_var(salary)
print("data       :", salary)
print("mean       :", m, "=", r(m, 3))
print("median     :", md)
print("mode(s)    :", mo, "each appears", freq, "times  -> bimodal")
print("midrange   :", Fraction(min(salary) + max(salary), 2))
print("Q1, Q2, Q3 :", q1, q2, q3, "  IQR =", iqr)
print("5-number   :", min(salary), q1, md, q3, max(salary))
lo, hi = q1 - Fraction(3, 2) * iqr, q3 + Fraction(3, 2) * iqr
print("fences     :", lo, hi, "  outliers:", [x for x in salary if x < lo or x > hi])
print("pop var    :", pv, "=", r(pv, 3), "  pop sd =", r(math.sqrt(pv), 3))
print("sample var :", sv, "=", r(sv, 3), "  sample sd =", r(math.sqrt(sv), 3))
assert m == 58 and md == 54 and mo == [52, 70]
assert (q1, q3) == (Fraction(97, 2), Fraction(133, 2)) and iqr == 18
assert [x for x in salary if x < lo or x > hi] == [110]
assert r(math.sqrt(pv), 2) == 19.47 and r(math.sqrt(sv), 2) == 20.34

# ------------------------------------------------------------------ 2.2
header("Problem 2.2  Min-max, z-score, decimal scaling")
mn, mx, v = 12000, 98000, 73600
mm = (v - mn) / (mx - mn)
print("min-max to [0,1]  :", r(mm, 3))
mm2 = (v - mn) / (mx - mn) * (1.0 - (-1.0)) + (-1.0)
print("min-max to [-1,1] :", r(mm2, 3))
mu, sd = 54000, 16000
z = (v - mu) / sd
print("z-score           :", r(z, 3))
assert r(mm, 3) == 0.716 and r(z, 3) == 1.225 and r(mm2, 3) == 0.433

# small dataset, both scalings done fully
x = [200, 300, 400, 600, 1000]
print("\ndataset x =", x)
mnx, mxx = min(x), max(x)
mmx = [Fraction(v - mnx, mxx - mnx) for v in x]
print("min-max [0,1]   :", [str(f) for f in mmx], "=", [r(f, 3) for f in mmx])
mux = mean(x)
sdp = math.sqrt(pop_var(x))
sds = math.sqrt(samp_var(x))
print("mean =", mux, " population sd =", r(sdp, 4), " sample sd =", r(sds, 4))
print("z (population sd):", [r((v - mux) / sdp, 3) for v in x])
print("z (sample sd)    :", [r((v - mux) / sds, 3) for v in x])
assert mux == 500 and r(sdp, 2) == 282.84
# decimal scaling
y = [-986, 917, 45, -120]
j = len(str(max(abs(t) for t in y)))
print("\ndecimal scaling of", y, ": divide by 10^%d ->" % j, [t / 10 ** j for t in y])
assert j == 3

# ------------------------------------------------------------------ 2.3
header("Problem 2.3  Binning (equal-depth / equal-frequency, depth 3)")
price = [4, 8, 15, 21, 21, 24, 25, 28, 34]
bins = [price[i:i + 3] for i in range(0, len(price), 3)]
print("bins           :", bins)
means = [[r(mean(b), 2)] * len(b) for b in bins]
print("by bin means   :", means)
print("by bin medians :", [[int(median(b))] * len(b) for b in bins])
bnd = []
for b in bins:
    lo_, hi_ = b[0], b[-1]
    bnd.append([lo_ if (v - lo_) <= (hi_ - v) else hi_ for v in b])
print("by boundaries  :", bnd)
assert means == [[9.0] * 3, [22.0] * 3, [29.0] * 3]
assert bnd == [[4, 4, 15], [21, 21, 24], [25, 25, 34]]
# equal width
w = (max(price) - min(price)) / 3
print("equal-width, 3 bins, width =", w, "-> ranges",
      [(min(price) + i * w, min(price) + (i + 1) * w) for i in range(3)])
ew = [[p for p in price if min(price) + i * w <= p < min(price) + (i + 1) * w or (i == 2 and p == max(price))] for i in range(3)]
print("   members:", ew)
assert w == 10 and ew == [[4, 8], [15, 21, 21], [24, 25, 28, 34]]

# ------------------------------------------------------------------ 2.4
header("Problem 2.4  Data integration: chi-square test of two nominal attributes")
obs = [[250, 200], [50, 1000]]          # rows: fiction / non-fiction ; cols: male / female
N = sum(map(sum, obs))
rows = [sum(rw) for rw in obs]
cols = [sum(c) for c in zip(*obs)]
chi = 0
for i in range(2):
    for jx in range(2):
        e = Fraction(rows[i] * cols[jx], N)
        chi += (obs[i][jx] - e) ** 2 / e
        print(f"   cell({i},{jx}) observed={obs[i][jx]} expected={e}")
print("chi-square =", r(chi, 2), " (df = 1, critical value at 0.001 = 10.828) -> correlated")
assert r(chi, 2) == 507.94

header("Problem 2.5  Pearson correlation coefficient")
A = [2, 4, 6, 8, 10]
B = [1, 3, 7, 9, 10]
ma, mb = mean(A), mean(B)
cov = sum((a - ma) * (b - mb) for a, b in zip(A, B)) / len(A)
rr = cov / (math.sqrt(pop_var(A)) * math.sqrt(pop_var(B)))
print("A =", A, " B =", B, " cov(pop) =", cov, " r =", r(rr, 4))
assert r(rr, 3) == 0.98

header("Practice P1-P3 (units/02-data-preprocessing/questions.md)")
marks = [45, 52, 56, 61, 61, 68, 72, 75, 80, 95]
q1_, q2_, q3_ = quartiles(marks)
iq = q3_ - q1_
print("P1 mean", mean(marks), "median", median(marks), "mode", modes(marks)[0], "Q1", q1_, "Q3", q3_, "IQR", iq,
      "fences", q1_ - Fraction(3, 2) * iq, q3_ + Fraction(3, 2) * iq,
      "pop var", pop_var(marks), "=", r(pop_var(marks), 3), "pop sd", r(math.sqrt(pop_var(marks)), 3),
      "sample sd", r(math.sqrt(samp_var(marks)), 3))
assert mean(marks) == Fraction(133, 2) and median(marks) == Fraction(129, 2) and (q1_, q3_) == (56, 75)
assert r(math.sqrt(pop_var(marks)), 2) == 13.94 and r(math.sqrt(samp_var(marks)), 2) == 14.69
mm61 = Fraction(61 - 45, 95 - 45)
z61 = (61 - mean(marks)) / math.sqrt(pop_var(marks))
print("P2 min-max(61) =", mm61, "=", r(mm61, 2), "  z(61) =", r(z61, 3), "  min-max(61) to [0,10] =", r(mm61 * 10, 2))
assert r(mm61, 2) == 0.32 and r(z61, 3) == -0.395
data3 = [5, 10, 11, 13, 15, 35, 50, 55, 72]
b3 = [data3[i:i + 3] for i in range(0, 9, 3)]
bm = [r(mean(b), 2) for b in b3]
bb = [[b[0] if v - b[0] <= b[-1] - v else b[-1] for v in b] for b in b3]
print("P3 bins", b3, "means", bm, "boundaries", bb)
assert bm == [8.67, 21.0, 59.0] and bb == [[5, 11, 11], [13, 13, 35], [50, 50, 72]]
print("\nAll Unit 2 checks passed.")
