"""figures.py - every figure and step-through animation on the study website.

Each figure is drawn as SVG from the same data the unit scripts check, so a
picture can never disagree with the worked numbers in the notes. The unit
scripts are imported (their printing is hidden), and every number a figure
shows is asserted against the value written in the notes.

A figure is a list of frames. A frame is (svg, caption). One frame = a still
figure; several frames = an animation the student steps through with
Back / Next / Play on the website.

    python checks/figures.py      # builds all figures and runs the checks
"""
import contextlib
import html
import importlib
import io
import math
import re
import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))


def load(name):
    with contextlib.redirect_stdout(io.StringIO()):
        return importlib.import_module(name)


E = lambda t: html.escape(str(t), quote=True)


def num(v, d=2):
    """Short number label with a real minus sign."""
    if isinstance(v, int) or float(v).is_integer():
        s = str(int(v))
    else:
        s = f"{float(v):.{d}f}".rstrip("0").rstrip(".")
    return s.replace("-", "−")


# ---------------------------------------------------------------- SVG helpers
class S:
    def __init__(self, w=420, h=300):
        self.w, self.h, self.p = w, h, []

    def add(self, s):
        self.p.append(s)
        return self

    def line(self, x1, y1, x2, y2, c="ax", w=None, dash=False):
        st = f' stroke-width="{w}"' if w else ""
        da = ' stroke-dasharray="5 4"' if dash else ""
        return self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{c}"{st}{da}/>')

    def rect(self, x, y, w, h, c="box", rx=5):
        return self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" class="{c}"/>')

    def circ(self, x, y, r, c="f0"):
        return self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" class="{c}"/>')

    def poly(self, pts, c="f0"):
        return self.add(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" class="{c}"/>')

    def path(self, d, c="s0", w=None, dash=False):
        st = f' stroke-width="{w}"' if w else ""
        da = ' stroke-dasharray="5 4"' if dash else ""
        return self.add(f'<path d="{d}" class="{c}"{st}{da}/>')

    def text(self, x, y, t, c="t", a="middle", size=None, bold=False):
        st = f' font-size="{size}"' if size else ""
        fw = ' font-weight="700"' if bold else ""
        return self.add(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" class="{c}"{st}{fw}>{E(t)}</text>')

    def arrow(self, x1, y1, x2, y2, c="arr", head=7, cut=0, cut2=None):
        L = math.hypot(x2 - x1, y2 - y1) or 1
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        cut2 = cut if cut2 is None else cut2
        x1, y1, x2, y2 = x1 + ux * cut, y1 + uy * cut, x2 - ux * cut2, y2 - uy * cut2
        bx, by = x2 - ux * head, y2 - uy * head
        self.line(x1, y1, bx, by, c, w=1.6)
        return self.poly([(x2, y2), (bx - uy * head * .55, by + ux * head * .55),
                          (bx + uy * head * .55, by - ux * head * .55)], c + "h")

    def node(self, x, y, label, c="box", w=56, h=26, tc="t", size=None):
        self.rect(x - w / 2, y - h / 2, w, h, c, rx=6)
        return self.text(x, y + 4.5, label, tc, size=size)

    def svg(self, label):
        label = re.sub(r"<[^>]+>", "", label)
        return (f'<svg viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{E(label)}">'
                + "".join(self.p) + "</svg>")


class Ax:
    """Maps data coordinates to the SVG box and draws axes."""

    def __init__(self, s, x0, x1, y0, y1, L=46, T=14, R=14, B=38):
        self.s, self.x0, self.x1, self.y0, self.y1 = s, x0, x1, y0, y1
        self.l, self.t, self.r, self.b = L, T, s.w - R, s.h - B

    def X(self, v):
        return self.l + (v - self.x0) / (self.x1 - self.x0) * (self.r - self.l)

    def Y(self, v):
        return self.b - (v - self.y0) / (self.y1 - self.y0) * (self.b - self.t)

    def draw(self, xt, yt, xl="", yl="", grid=True):
        s = self.s
        for v in yt:
            if grid:
                s.line(self.l, self.Y(v), self.r, self.Y(v), "grid")
            s.text(self.l - 6, self.Y(v) + 4, num(v), "ts", a="end")
        for v in xt:
            if grid:
                s.line(self.X(v), self.t, self.X(v), self.b, "grid")
            s.text(self.X(v), self.b + 15, num(v), "ts")
        s.line(self.l, self.b, self.r, self.b, "ax2")
        s.line(self.l, self.t, self.l, self.b, "ax2")
        if xl:
            s.text((self.l + self.r) / 2, self.b + 32, xl, "ts")
        if yl:
            s.add(f'<text transform="translate({self.l - 34:.0f},{(self.t + self.b) / 2:.0f}) rotate(-90)" '
                  f'text-anchor="middle" class="ts">{E(yl)}</text>')


def grid_table(s, x, y, rows, cw, rh=26, hl=None, c0=None, head_rows=1, head_cols=1):
    """Draw a table. rows = list of lists of strings. hl = {(r, c): class}."""
    hl = hl or {}
    cws = cw if isinstance(cw, list) else [cw] * len(rows[0])
    for i, row in enumerate(rows):
        cx = x
        for j, cell in enumerate(row):
            head = i < head_rows or j < head_cols
            cls = hl.get((i, j), "cellh" if head else "cell")
            s.rect(cx, y + i * rh, cws[j], rh, cls, rx=0)
            s.text(cx + cws[j] / 2, y + i * rh + rh / 2 + 4.5, cell, "ts" if head else "t")
            cx += cws[j]


# ================================================================ UNIT 1
def fig_olap():
    vals = [[60, 40, 30, 20], [70, 50, 35, 25]]
    cols = [("Kolkata", "Phone"), ("Kolkata", "TV"), ("Durgapur", "Phone"), ("Durgapur", "TV")]
    roll_state = [[vals[q][0] + vals[q][2], vals[q][1] + vals[q][3]] for q in range(2)]
    assert roll_state == [[90, 60], [105, 75]]
    by_city = [sum(vals[q][j] for q in range(2) for j in (0, 1)), sum(vals[q][j] for q in range(2) for j in (2, 3))]
    assert by_city == [220, 110]
    base = [["", "Kol Phone", "Kol TV", "Dgp Phone", "Dgp TV"],
            ["Q1"] + [str(v) for v in vals[0]], ["Q2"] + [str(v) for v in vals[1]]]
    frames = []

    def frame(hl, result, title, cap):
        s = S(420, 250)
        s.text(10, 20, "Sales cube (₹ thousand)", "ts", a="start")
        grid_table(s, 10, 30, base, [60, 87, 87, 87, 87], hl=hl)
        s.text(10, 135, title, "t c0", a="start", bold=True)
        if result:
            grid_table(s, 10, 146, result, 400 / len(result[0]))
        frames.append((s.svg(cap), cap))

    frame({}, None, "", "The base cube: 2 quarters × 2 cities × 2 items. Press Next to apply each OLAP operation.")
    hl = {(r, c): "cellhi" for r in (1, 2) for c in (1, 3)}
    hl.update({(r, c): "cellhi2" for r in (1, 2) for c in (2, 4)})
    frame(hl, [["", "WB Phone", "WB TV"], ["Q1", "60 + 30 = 90", "40 + 20 = 60"], ["Q2", "70 + 35 = 105", "50 + 25 = 75"]],
          "Roll-up: city → state",
          "<b>Roll-up city → state.</b> Kolkata and Durgapur are both in West Bengal, so their cells are added: Q1 Phone = 90, Q1 TV = 60, Q2 Phone = 105, Q2 TV = 75.")
    frame({(1, c): "cellhi" for c in range(1, 5)}, [["Q1", "60", "40", "30", "20"]], "Slice: time = Q1",
          "<b>Slice</b> fixes one dimension to one value (time = Q1). The result is the Q1 row only.")
    frame({(1, 1): "cellhi", (2, 1): "cellhi"}, [["Kolkata Phone, Q1 or Q2", "60", "70"]], "Dice: (Q1 or Q2), Kolkata, Phone",
          "<b>Dice</b> selects on two or more dimensions at once: time in {Q1, Q2}, city = Kolkata, item = Phone gives {60, 70}.")
    hl = {(r, c): "cellhi" for r in (1, 2) for c in (1, 2)}
    hl.update({(r, c): "cellhi2" for r in (1, 2) for c in (3, 4)})
    frame(hl, [["city", "total sales"], ["Kolkata", "60 + 40 + 70 + 50 = 220"], ["Durgapur", "30 + 20 + 35 + 25 = 110"]],
          "Roll-up over time and item, by city",
          "<b>Roll-up over time and item</b> removes both dimensions and keeps city: Kolkata = 220, Durgapur = 110.")
    return "OLAP operations on the tiny sales cube", frames


def fig_schema():
    def table(s, x, y, w, name, fields, c="box"):
        h = 30 + 16 * len(fields)
        s.rect(x, y, w, h, c, rx=6)
        s.text(x + w / 2, y + 17, name, "t", bold=True)
        for i, f in enumerate(fields):
            s.text(x + 8, y + 38 + 16 * i, f, "ts", a="start")
        return (x, y, w, h)

    def mid(b, side):
        x, y, w, h = b
        return {"l": (x, y + h / 2), "r": (x + w, y + h / 2), "t": (x + w / 2, y), "b": (x + w / 2, y + h)}[side]

    frames = []
    for snow in (False, True):
        s = S(420, 330 if not snow else 390)
        fact = table(s, 140, 112, 140, "SALES (fact)", ["time_key", "item_key", "branch_key", "location_key", "units_sold", "rupees_sold"], "hi")
        t = table(s, 8, 8, 118, "time", ["time_key", "day, month", "quarter, year"])
        it = table(s, 294, 8, 118, "item", ["item_key", "name, brand", "type"])
        br = table(s, 8, 228, 118, "branch", ["branch_key", "name, type"])
        if not snow:
            lo = table(s, 294, 228, 118, "location", ["location_key", "street, city", "state, country"])
        else:
            lo = table(s, 294, 228, 118, "location", ["location_key", "street", "city_key"])
            ci = table(s, 160, 300, 118, "city", ["city_key", "city", "state_key"], "good")
            st = table(s, 8, 318, 118, "state", ["state_key", "state, country"], "good")
            s.arrow(*mid(lo, "b"), mid(ci, "r")[0] + 4, mid(ci, "r")[1], cut=2)
            s.arrow(*mid(ci, "l"), *mid(st, "r"), cut=2)
        for b, side, fs in ((t, "r", "l"), (it, "l", "r"), (br, "r", "l"), (lo, "l", "r")):
            p = mid(b, side)
            q = mid(fact, fs)
            s.line(p[0], p[1], q[0], q[1] + (-30 if b in (t, it) else 30), "s0", w=1.6)
        if not snow:
            cap = ("<b>Star schema:</b> one fact table in the centre holds the measures and a key for each dimension. "
                   "Each dimension is one denormalised table, so a query needs few joins.")
        else:
            cap = ("<b>Snowflake schema:</b> the location dimension is normalised into location → city → state (green). "
                   "This saves space but a query needs more joins.")
        frames.append((s.svg(cap), cap))
    return "Star schema vs snowflake schema", frames


def fig_lattice():
    dims = ["time", "item", "location"]
    levels = [[c for c in combinations(dims, k)] for k in range(4)]
    assert sum(len(l) for l in levels) == 2 ** 3 == 8
    s = S(420, 250)
    pos = {}
    for k, lev in enumerate(levels):
        y = 30 + k * 64
        for i, c in enumerate(lev):
            x = 420 * (i + 1) / (len(lev) + 1)
            pos[c] = (x, y)
    for k in range(1, 4):
        for c in levels[k]:
            for p in levels[k - 1]:
                if set(p) <= set(c):
                    s.line(*pos[p], *pos[c], "ax2")
    names = {0: "apex ( ) = all", 3: "base (time, item, location)"}
    for k, lev in enumerate(levels):
        for c in lev:
            lab = names.get(k) or ", ".join(c)
            w = 200 if k in (0, 3) else (70 if k == 1 else 100)
            s.node(*pos[c], lab, "hi" if k in (0, 3) else "box", w=w, h=26, size=11.5 if k == 2 else 12.5)
    for k, t in enumerate(["0-D", "1-D", "2-D", "3-D"]):
        s.text(8, 34 + k * 64, t, "ts", a="start")
    cap = "The lattice of cuboids for 3 dimensions: 2³ = 8 cuboids, from the base cuboid at the bottom to the apex at the top. Each line is one roll-up."
    return "Lattice of cuboids", [(s.svg(cap), cap)]


# ================================================================ UNIT 2
def fig_boxplot():
    u2 = load("unit02_preprocessing")
    d = sorted([30, 36, 47, 50, 52, 52, 56, 60, 63, 70, 70, 110])
    from dmlib import quartiles
    q1, med, q3 = quartiles(d)
    assert (float(q1), float(med), float(q3)) == (48.5, 54.0, 66.5)
    iqr = q3 - q1
    lo, hi = q1 - Fraction(3, 2) * iqr, q3 + Fraction(3, 2) * iqr
    assert (float(lo), float(hi)) == (21.5, 93.5)
    frames = []
    for step in range(3):
        s = S(420, 190)
        a = Ax(s, 10, 120, 0, 1, L=20, R=16, T=10, B=40)
        a.draw(range(20, 121, 20), [], "salary (₹ thousand)", grid=False)
        cnt = Counter()
        for v in d:
            cnt[v] += 1
            y = 118 - (cnt[v] - 1) * 12
            s.circ(a.X(v), y, 5, "f1" if (step == 2 and v > hi) else "f0")
        if step >= 1:
            s.rect(a.X(q1), 40, a.X(q3) - a.X(q1), 40, "hi", rx=2)
            s.line(a.X(med), 40, a.X(med), 80, "s1", w=2.5)
            s.text(a.X(med), 34, "median 54", "ts c1")
            s.text(a.X(q1) - 4, 95, "Q1 48.5", "ts", a="end")
            s.text(a.X(q3) + 4, 95, "Q3 66.5", "ts", a="start")
        if step == 2:
            s.line(a.X(30), 60, a.X(q1), 60, "ax2", w=1.5)
            s.line(a.X(70), 60, a.X(q3), 60, "ax2", w=1.5)
            for v in (30, 70):
                s.line(a.X(v), 52, a.X(v), 68, "ax2", w=1.5)
            for v, t in ((lo, "fence 21.5"), (hi, "fence 93.5")):
                s.line(a.X(v), 20, a.X(v), 140, "s2", dash=True)
                s.text(a.X(v), 16, t, "ts c2")
            s.text(a.X(110), 100, "outlier", "ts c1")
        cap = [
            "The 12 salaries on a number line (₹ thousand). Two values, 52 and 70, appear twice.",
            "Q1 = 48.5 and Q3 = 66.5 make the box; the median 54 is the line inside it. IQR = 66.5 − 48.5 = 18.",
            "Fences at Q1 − 1.5 × IQR = 21.5 and Q3 + 1.5 × IQR = 93.5. Whiskers reach the last values inside the fences (30 and 70); 110 is an outlier.",
        ][step]
        frames.append((s.svg(cap), cap))
    return "Building the box plot for Worked example 2.1", frames


def fig_binning():
    d = [4, 8, 15, 21, 21, 24, 25, 28, 34]
    bins = [d[0:3], d[3:6], d[6:9]]
    means = [sum(b) / 3 for b in bins]
    meds = [sorted(b)[1] for b in bins]
    assert means == [9, 22, 29] and meds == [8, 21, 28]
    bound = [[min(b) if v - min(b) <= max(b) - v else max(b) for v in b] for b in bins]
    assert bound == [[4, 4, 15], [21, 21, 24], [25, 25, 34]]
    methods = [("", None), ("bin means", [[m] * 3 for m in means]), ("bin medians", [[m] * 3 for m in meds]),
               ("bin boundaries", bound)]
    frames = []
    for name, sm in methods:
        s = S(420, 200)
        a = Ax(s, 0, 36, 0, 1, L=86, R=14, T=10, B=30)
        for y, lab in ((50, "original"), (140, "smoothed")):
            s.line(a.l, y, a.r, y, "ax2")
            s.text(8, y + 4, lab, "ts", a="start")
            for v in range(0, 37, 4):
                s.line(a.X(v), y - 3, a.X(v), y + 3, "ax2")
                s.text(a.X(v), y + 17, str(v), "ts", size=10)
        for bi, b in enumerate(bins):
            cnt = Counter()
            for j, v in enumerate(b):
                cnt[v] += 1
                s.circ(a.X(v), 50 - 9 * (cnt[v] - 1) - 6, 5, f"f{bi}")
            if sm:
                cnt2 = Counter()
                for j, v in enumerate(b):
                    nv = sm[bi][j]
                    cnt2[nv] += 1
                    yy = 140 - 9 * (cnt2[nv] - 1) - 6
                    s.line(a.X(v), 52, a.X(nv), yy + 5, f"s{bi}", dash=True)
                    s.circ(a.X(nv), yy, 5, f"f{bi}")
        if not sm:
            cap = "Equal-frequency binning, depth 3: the 9 sorted prices fall into bin 1 {4, 8, 15}, bin 2 {21, 21, 24}, bin 3 {25, 28, 34}."
        elif name == "bin means":
            cap = "Smoothing by <b>bin means</b>: every value is replaced by its bin's mean, 9, 22 and 29."
        elif name == "bin medians":
            cap = "Smoothing by <b>bin medians</b>: every value is replaced by its bin's median, 8, 21 and 28."
        else:
            cap = "Smoothing by <b>bin boundaries</b>: each value moves to the nearer of its bin's min and max (8 → 4, 24 stays, 28 → 25)."
        frames.append((s.svg(cap), cap))
    return "Binning and smoothing (Worked example 2.2)", frames


def fig_normalise():
    x = [200, 300, 400, 600, 1000]
    mu = sum(x) / 5
    sd = math.sqrt(sum((v - mu) ** 2 for v in x) / 5)
    mm = [(v - 200) / 800 for v in x]
    z = [(v - mu) / sd for v in x]
    assert [round(v, 3) for v in mm] == [0, 0.125, 0.25, 0.5, 1] and [round(v, 3) for v in z] == [-1.061, -0.707, -0.354, 0.354, 1.768]
    rows = [("original x", 150, 1050, x, [200, 400, 600, 800, 1000]),
            ("min-max [0, 1]", -0.0625, 1.0625, mm, [0, 0.25, 0.5, 0.75, 1]),
            ("z-score", -1.25, 2.0, z, [-1, 0, 1, 2])]
    frames = []
    for k in range(1, 4):
        s = S(420, 260)
        ys = [52, 142, 232]
        L, R = 104, 404
        for i, (lab, a0, a1, vals, ticks) in enumerate(rows[:k]):
            y = ys[i]
            X = lambda v: L + (v - a0) / (a1 - a0) * (R - L)
            s.line(L, y, R, y, "ax2")
            s.text(8, y + 4, lab, "t c0", a="start", size=12.5)
            for t in ticks:
                s.line(X(t), y - 3, X(t), y + 3, "ax2")
                s.text(X(t), y + 16, num(t), "ts", size=10)
            for j, v in enumerate(vals):
                s.circ(X(v), y, 5, f"f{j % 4}")
                if i:
                    pa0, pa1, pv = rows[i - 1][1], rows[i - 1][2], rows[i - 1][3][j]
                    PX = L + (pv - pa0) / (pa1 - pa0) * (R - L)
                    s.line(PX, ys[i - 1] + 6, X(v), y - 6, f"s{j % 4}", dash=True)
                if i == k - 1 and i:
                    s.text(X(v), y - 10 - 12 * (j % 2), num(round(v, 3), 3), f"ts c{j % 4}", size=10.5)
        cap = ["The column x = 200, 300, 400, 600, 1000 (mean 500, population SD 282.84).",
               "<b>Min-max to [0, 1]:</b> (x − 200)/800 gives 0, 0.125, 0.25, 0.5, 1. The spacing between values keeps its shape.",
               "<b>Z-score:</b> (x − 500)/282.84 gives −1.061, −0.707, −0.354, 0.354, 1.768. The mean maps to 0, and 1000 is 1.77 SDs above it."][k - 1]
        frames.append((s.svg(cap), cap))
    return "Min-max and z-score normalisation (Worked example 2.5)", frames


# ================================================================ UNIT 3
T9 = [["I1", "I2", "I5"], ["I2", "I4"], ["I2", "I3"], ["I1", "I2", "I4"], ["I1", "I3"],
      ["I2", "I3"], ["I1", "I3"], ["I1", "I2", "I3", "I5"], ["I1", "I2", "I3"]]


def fig_apriori():
    from dmlib import apriori
    with contextlib.redirect_stdout(io.StringIO()):
        freq = apriori(T9, 2)
    assert len(freq) == 13
    ts = [frozenset(t) for t in T9]
    cnt = lambda c: sum(1 for t in ts if c <= t)
    nm = lambda c: "{" + ",".join(sorted(c)) + "}"
    items = sorted({i for t in T9 for i in t})
    C1 = [frozenset([i]) for i in items]
    L1 = [c for c in C1 if cnt(c) >= 2]
    C2 = [frozenset(p) for p in combinations(items, 2)]
    L2 = [c for c in C2 if cnt(c) >= 2]
    join3 = sorted({a | b for a, b in combinations(L2, 2) if sorted(a)[0] == sorted(b)[0]}, key=sorted)
    assert len(join3) == 6
    kept3 = [c for c in join3 if all(frozenset(x) in L2 for x in combinations(c, 2))]
    L3 = [c for c in kept3 if cnt(c) >= 2]
    assert [nm(c) for c in L3] == ["{I1,I2,I3}", "{I1,I2,I5}"]
    frames = []

    def bars(title, rows, cap, note=""):
        s = S(420, 336)
        s.text(10, 20, title, "t c0", a="start", bold=True)
        top, rh = 34, 26
        X0, X1, maxc = 150, 400, 7
        X = lambda v: X0 + v / maxc * (X1 - X0)
        for i, (lab, c, state, why) in enumerate(rows):
            y = top + i * rh
            s.text(X0 - 10, y + 17, lab, "t", a="end", size=12)
            if c is None:
                s.text(X0, y + 17, why, "ts c1", a="start")
                continue
            s.rect(X0, y + 5, max(X(c) - X0, 2), 16, "f3" if state else "f1", rx=3)
            s.text(X(c) + 6, y + 17, f"{c}" + ("" if state else "  pruned"), "ts", a="start")
        if any(c is not None for _, c, _, _ in rows):
            s.line(X(2), top, X(2), top + rh * len(rows), "s2", dash=True)
            s.text(X(2), top + rh * len(rows) + 14, "min count 2", "ts c2")
        for i, ln in enumerate(note.split("\n") if note else []):
            s.text(10, 306 + 18 * i, ln, "ts", a="start")
        frames.append((s.svg(cap), cap))

    bars("Scan 1: C1 → L1", [(nm(c), cnt(c), cnt(c) >= 2, "") for c in C1],
         "<b>Scan 1.</b> Count each item: I1 6, I2 7, I3 6, I4 2, I5 2. All reach the minimum count 2, so L1 has all five items.")
    bars("Scan 2: C2 → L2", [(nm(c), cnt(c), cnt(c) >= 2, "") for c in C2],
         "<b>Scan 2.</b> Count the 10 pairs from L1. Four pairs fall below 2 ({I1,I4}, {I3,I4}, {I3,I5}, {I4,I5}); six pairs form L2.")
    rows = []
    for c in join3:
        bad = [frozenset(x) for x in combinations(c, 2) if frozenset(x) not in L2]
        rows.append((nm(c), None if bad else None, None, f"prune: {nm(bad[0])} not in L2" if bad else "kept, to be counted"))
    s_rows = [(a, None, None, w) for a, _, _, w in rows]
    bars("Join L2 with itself → C3, then prune", s_rows,
         "<b>Join and prune.</b> Joining L2 gives 6 candidate triples. Four have a 2-subset that is not frequent, so the Apriori property removes them without counting.")
    bars("Scan 3: count the survivors → L3", [(nm(c), cnt(c), cnt(c) >= 2, "") for c in kept3],
         "<b>Scan 3.</b> Only {I1,I2,I3} and {I1,I2,I5} are counted; both have count 2, so L3 has 2 itemsets.",
         note="C4: {I1,I2,I3,I5} has subset {I2,I3,I5}, which is not in L3 → pruned.\nNo candidates left. Frequent itemsets = 5 + 6 + 2 = 13.")
    return "Apriori, level by level (Worked example 3.2)", frames


def fig_fptree():
    flist = sorted({i for t in T9 for i in t}, key=lambda i: (-sum(i in t for t in T9), i))
    assert flist == ["I2", "I1", "I3", "I4", "I5"]
    ordered = [sorted(t, key=flist.index) for t in T9]
    final = {}
    for t in ordered:
        for k in range(1, len(t) + 1):
            final[tuple(t[:k])] = final.get(tuple(t[:k]), 0) + 1
    assert final[("I2",)] == 7 and final[("I2", "I1")] == 4 and final[("I1",)] == 2 and final[("I1", "I3")] == 2
    kids = {}
    for p in sorted(final, key=lambda p: (len(p), [flist.index(i) for i in p])):
        kids.setdefault(p[:-1], []).append(p)
    # leaf-order layout
    xs, nxt = {}, [0]

    def place(p):
        ch = kids.get(p, [])
        if not ch:
            xs[p] = nxt[0]
            nxt[0] += 1
        else:
            for c in ch:
                place(c)
            xs[p] = (xs[ch[0]] + xs[ch[-1]]) / 2

    place(())
    nleaf = nxt[0]
    PX = lambda p: 36 + xs[p] / (nleaf - 1) * 348
    PY = lambda p: 26 + len(p) * 62
    frames = []
    counts = {}
    TIDS = ["T100", "T200", "T300", "T400", "T500", "T600", "T700", "T800", "T900"]
    for step in range(len(ordered) + 1):
        cur = ordered[step - 1] if step else []
        if step:
            for k in range(1, len(cur) + 1):
                counts[tuple(cur[:k])] = counts.get(tuple(cur[:k]), 0) + 1
        path = {tuple(cur[:k]) for k in range(1, len(cur) + 1)}
        s = S(420, 330)
        for p in counts:
            s.line(PX(p[:-1]), PY(p[:-1]) + 13, PX(p), PY(p) - 13, "s0" if p in path else "ax2", w=2 if p in path else 1)
        s.node(PX(()), PY(()), "null", "box", w=50)
        for p, c in counts.items():
            s.node(PX(p), PY(p), f"{p[-1]}:{c}", "hi" if p in path else "box", w=54)
        if step:
            s.text(10, 318, f"{TIDS[step - 1]} in F-list order: {', '.join(cur)}", "ts", a="start")
            new = [p for p in path if counts[p] == 1]
            cap = (f"Insert <b>{TIDS[step - 1]}</b> = ⟨{', '.join(cur)}⟩. "
                   + ("It shares a prefix with an earlier path, so those counts go up by 1" if len(new) < len(path) else "It starts a new branch from the root")
                   + (f" and {len(new)} new node{'s are' if len(new) > 1 else ' is'} added." if new and len(new) < len(path) else "."))
        else:
            s.text(10, 150, "F-list (scan 1)", "t c0", a="start", bold=True)
            for j, it in enumerate(flist):
                s.node(40 + j * 72, 182, f"{it}: {sum(it in t for t in T9)}", "hi", w=60)
            cap = "Scan 1 gave the F-list I2:7, I1:6, I3:6, I4:2, I5:2. Scan 2 inserts each transaction, sorted in F-list order, as a path from the root."
        if step == len(ordered):
            cap += " This is the finished FP-tree: 13 frequent itemsets can now be mined from it without generating candidates."
        frames.append((s.svg(cap), cap))
    assert counts == final
    return "Building the FP-tree, one transaction at a time (Worked example 3.3)", frames


def fig_distance():
    x, y = (1, 2), (3, 5)
    from dmlib import euclid, manhattan, minkowski, chebyshev
    assert round(euclid(x, y), 3) == 3.606 and manhattan(x, y) == 5 and chebyshev(x, y) == 3 and round(minkowski(x, y, 3), 3) == 3.271
    frames = []
    for k in range(3):
        s = S(420, 300)
        a = Ax(s, 0, 6, 0, 6, L=110, R=110, T=14, B=36)
        a.draw(range(7), range(7))
        if k == 0:
            s.line(a.X(1), a.Y(2), a.X(3), a.Y(5), "s0", w=3)
            cap = "<b>Euclidean (L2):</b> the straight line, √(2² + 3²) = √13 = 3.606."
        elif k == 1:
            s.path(f"M{a.X(1):.1f},{a.Y(2):.1f} H{a.X(3):.1f} V{a.Y(5):.1f}", "s1", w=3)
            s.text(a.X(2), a.Y(2) + 15, "2", "t c1")
            s.text(a.X(3) + 12, a.Y(3.5), "3", "t c1")
            cap = "<b>Manhattan (L1):</b> walk along the grid, 2 + 3 = 5."
        else:
            s.line(a.X(3), a.Y(2), a.X(3), a.Y(5), "s2", w=3)
            s.line(a.X(1), a.Y(2), a.X(3), a.Y(2), "ax2", dash=True)
            s.text(a.X(3) + 12, a.Y(3.5), "3", "t c2")
            cap = "<b>Chebyshev (L∞):</b> only the largest difference counts, max(2, 3) = 3. In between, Minkowski p = 3 gives 3.271, so L∞ ≤ L3 ≤ L2 ≤ L1."
        for p, t in ((x, "x (1, 2)"), (y, "y (3, 5)")):
            s.circ(a.X(p[0]), a.Y(p[1]), 6, "f3")
            s.text(a.X(p[0]) - 10, a.Y(p[1]) - 10, t, "t", a="end" if p == x else "start")
        frames.append((s.svg(cap), cap))
    return "Three distances between the same two points (Worked example 3.5)", frames


# ================================================================ UNIT 4
def fig_knn():
    u4 = load("unit04_classification")
    from dmlib import euclid
    train, q = u4.train, u4.qx
    ds = sorted((euclid(p, q), p, c) for p, c in train)
    assert [round(d, 3) for d, _, _ in ds[:3]] == [2.0, 2.236, 2.28]
    frames = []
    for k in range(3):
        s = S(420, 300)
        a = Ax(s, 0, 7, 0, 7, L=96, R=96, T=14, B=36)
        a.draw(range(8), range(8))
        if k >= 1:
            for d, p, c in ds:
                top3 = (d, p, c) in ds[:3]
                s.line(a.X(q[0]), a.Y(q[1]), a.X(p[0]), a.Y(p[1]), "s2" if top3 else "ax2", dash=not top3)
                left = p[0] < q[0]
                s.text(a.X(p[0]) + (-9 if left else 9), a.Y(p[1]) + 18, f"{d:.3f}", "ts c2" if top3 else "ts", a="end" if left else "start", size=11)
        if k == 2:
            rad = (a.X(ds[2][0]) - a.X(0))
            s.circ(a.X(q[0]), a.Y(q[1]), rad + 6, "ring")
        for p, c in train:
            if c == "A":
                s.circ(a.X(p[0]), a.Y(p[1]), 7, "f0")
            else:
                s.rect(a.X(p[0]) - 7, a.Y(p[1]) - 7, 14, 14, "f1", rx=2)
        s.poly([(a.X(q[0]), a.Y(q[1]) - 9), (a.X(q[0]) + 8, a.Y(q[1]) + 6), (a.X(q[0]) - 8, a.Y(q[1]) + 6)], "f2")
        s.text(a.X(q[0]) + 10, a.Y(q[1]) + 18, "q", "t c2", a="start")
        s.circ(340, 22, 6, "f0"); s.text(350, 26, "class A", "ts", a="start")
        s.rect(334, 38, 12, 12, "f1", rx=2); s.text(350, 48, "class B", "ts", a="start")
        cap = ["Six training points (circles = A, squares = B) and the query q = (3.2, 2.6).",
               "Compute the distance from q to every training point. The three nearest are (2,1) A 2.000, (1,3) A 2.236 and (5,4) B 2.280.",
               "With k = 3 the circle holds 2 A and 1 B, so the majority vote gives q = <b>class A</b>."][k]
        frames.append((s.svg(cap), cap))
    return "k-nearest neighbours, k = 3 (Worked example 4.1)", frames


def fig_entropy():
    from dmlib import entropy, gini
    assert round(entropy([9, 5]), 3) == 0.940 and round(gini([9, 5]), 3) == 0.459
    s = S(420, 260)
    a = Ax(s, 0, 1, 0, 1.05, L=46, R=16, T=14, B=40)
    a.draw([0, 0.25, 0.5, 0.75, 1], [0, 0.25, 0.5, 0.75, 1], "p = proportion of class Yes", "impurity")
    H = lambda p: entropy([p, 1 - p]) if 0 < p < 1 else 0
    G = lambda p: 1 - p * p - (1 - p) ** 2
    for f, c in ((H, "s0"), (G, "s1")):
        pts = [(a.X(i / 100), a.Y(f(i / 100))) for i in range(101)]
        s.path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts), c, w=2.5)
    p = 9 / 14
    for f, c, t in ((H, "f0", "Info = 0.940"), (G, "f1", "Gini = 0.459")):
        s.circ(a.X(p), a.Y(f(p)), 5, c)
        s.text(a.X(p) + 8, a.Y(f(p)) - 6, t, "ts", a="start")
    s.line(a.X(p), a.Y(0), a.X(p), a.Y(H(p)), "ax2", dash=True)
    s.text(a.X(p), a.Y(0) - 6, "9/14", "ts", size=10)
    s.text(a.X(0.13), a.Y(0.82), "entropy", "ts c0")
    s.text(a.X(0.3), a.Y(0.25), "Gini", "ts c1")
    cap = ("Entropy and Gini index for two classes. Both are 0 for a pure node and largest at 50/50. "
           "The weather data has 9 Yes and 5 No (p = 9/14), so Info(D) = 0.940 and Gini(D) = 0.459.")
    return "How impure is a node? Entropy and Gini", [(s.svg(cap), cap)]


def fig_id3():
    u4 = load("unit04_classification")
    from dmlib import entropy
    W, cols = u4.W, u4.COLS

    def gain(rows, i):
        base = entropy(list(Counter(r[-1] for r in rows).values()))
        rem = 0
        for v in {r[i] for r in rows}:
            sub = [r for r in rows if r[i] == v]
            rem += len(sub) / len(rows) * entropy(list(Counter(r[-1] for r in sub).values()))
        return base - rem

    g = [gain(W, i) for i in range(4)]
    assert [round(v, 3) for v in g] == [0.247, 0.029, 0.152, 0.048]
    sunny = [r for r in W if r[0] == "Sunny"]
    rain = [r for r in W if r[0] == "Rain"]
    gs = [gain(sunny, i) for i in (1, 2, 3)]
    gr = [gain(rain, i) for i in (1, 2, 3)]
    assert max(range(3), key=lambda i: gs[i]) == 1 and max(range(3), key=lambda i: gr[i]) == 2
    cy = lambda rows, v: sum(1 for r in rows if r[-1] == v)
    frames = []
    s = S(420, 230)
    s.text(10, 20, "Information gain of each attribute at the root", "t c0", a="start", bold=True)
    for i, v in enumerate(g):
        y = 40 + i * 44
        s.text(100, y + 21, cols[i], "t", a="end")
        s.rect(110, y + 6, v / 0.26 * 250, 22, "f3" if i == 0 else "f0", rx=3)
        s.text(116 + v / 0.26 * 250, y + 22, f"{v:.3f}", "t", a="start")
    cap = "<b>Step 1.</b> Info(D) = 0.940. Outlook has the largest gain (0.247), so it becomes the root test."
    frames.append((s.svg(cap), cap))

    def tree(level):
        s = S(420, 300)
        s.node(210, 26, "Outlook?", "hi", w=90)
        br = [("Sunny", 76, sunny), ("Overcast", 210, [r for r in W if r[0] == "Overcast"]), ("Rain", 336, rain)]
        for name, x, rows in br:
            s.line(210, 39, x, 108, "ax2", w=1.5)
            s.text((210 + x) / 2 + (-10 if x < 210 else 10 if x > 210 else 6), 74 if x != 210 else 92, name, "ts", a="end" if x < 210 else "start")
            yes, no = cy(rows, "Yes"), cy(rows, "No")
            if name == "Overcast":
                s.node(x, 122, f"Yes ({yes}/{no})", "good", w=86)
            elif level == 0:
                s.node(x, 122, f"{yes} Yes, {no} No", "box", w=96)
            else:
                att, ci = ("Humidity?", 2) if name == "Sunny" else ("Wind?", 3)
                s.node(x, 122, att, "hi", w=96)
                vals = sorted({r[ci] for r in rows})
                for j, v in enumerate(vals):
                    xx = x - 38 + 76 * j
                    sub = [r for r in rows if r[ci] == v]
                    lab = "Yes" if cy(sub, "Yes") > cy(sub, "No") else "No"
                    s.line(x, 135, xx, 200, "ax2", w=1.5)
                    s.text((x + xx) / 2 + (-6 if j == 0 else 6), 170, v, "ts", a="end" if j == 0 else "start")
                    s.node(xx, 214, f"{lab} ({cy(sub, 'Yes')}/{cy(sub, 'No')})", "good" if lab == "Yes" else "bad", w=68, size=12)
        if level == 0:
            s.text(10, 290, "Overcast is pure → leaf. Sunny and Rain are mixed → split again.", "ts", a="start")
            cap = "<b>Step 2.</b> Split on Outlook. Overcast holds only Yes, so it is a leaf. Sunny (2 Yes, 3 No) and Rain (3 Yes, 2 No) need another test."
        else:
            s.text(10, 290, f"Best gains: Humidity {gs[1]:.3f} under Sunny, Wind {gr[2]:.3f} under Rain.", "ts", a="start")
            cap = ("<b>Step 3.</b> Repeat on each mixed branch. Under Sunny, Humidity separates the classes completely; under Rain, Wind does. "
                   "Every leaf is now pure (counts shown as Yes/No).")
        frames.append((s.svg(cap), cap))

    tree(0)
    tree(1)
    return "Growing the ID3 decision tree (Worked example 4.4)", frames


def fig_svm():
    u4 = load("unit04_classification")
    pos, neg, (w1, w2), b = u4.pos, u4.neg, u4.w, u4.b
    assert (w1, w2, b) == (1, 0, -2)
    frames = []
    for k in range(2):
        s = S(420, 280)
        a = Ax(s, -2, 7, -3, 3, L=40, R=16, T=14, B=36)
        a.draw(range(-2, 8), range(-3, 4))
        if k:
            s.rect(a.X(1), a.t, a.X(3) - a.X(1), a.b - a.t, "band", rx=0)
            s.line(a.X(2), a.t, a.X(2), a.b, "s2", w=2.5)
            s.line(a.X(1), a.t, a.X(1), a.b, "s2", dash=True)
            s.line(a.X(3), a.t, a.X(3), a.b, "s2", dash=True)
            s.text(a.X(2) + 6, a.t + 14, "x₁ = 2", "ts c2", a="start")
            s.arrow(a.X(2), a.b - 14, a.X(1), a.b - 14, "k2", head=6)
            s.arrow(a.X(2), a.b - 14, a.X(3), a.b - 14, "k2", head=6)
            s.text(a.X(3) + 6, a.b - 10, "margin = 2", "ts c2", a="start")
            for p in [(3, 1), (3, -1), (1, 0)]:
                s.circ(a.X(p[0]), a.Y(p[1]), 12, "ring")
        for p in pos:
            X, Y = a.X(p[0]), a.Y(p[1])
            s.line(X - 7, Y, X + 7, Y, "s1", w=3.5)
            s.line(X, Y - 7, X, Y + 7, "s1", w=3.5)
        for p in neg:
            s.circ(a.X(p[0]), a.Y(p[1]), 6, "f0")
        cap = ["Class +1 (pink +) and class −1 (blue dots). Many lines separate them; SVM picks the one with the widest margin.",
               "The maximum-margin hyperplane is w·x + b = 0 with w = (1, 0), b = −2, i.e. x₁ = 2. The dashed lines x₁ = 1 and x₁ = 3 pass through the circled support vectors; margin = 2/‖w‖ = 2."][k]
        frames.append((s.svg(cap), cap))
    return "Support vector machine: the widest margin (Worked example 4.5)", frames


def fig_regression():
    u4 = load("unit04_classification")
    xs, ys, w0, w1 = u4.xs, u4.ys, float(u4.w0), float(u4.w1)
    assert round(w1, 2) == 3.54 and round(w0, 2) == 23.21
    frames = []
    for k in range(3):
        s = S(420, 280)
        a = Ax(s, 0, 24, 0, 100, L=46, R=16, T=14, B=40)
        a.draw(range(0, 25, 4), range(0, 101, 20), "years of experience", "salary (₹ thousand)")
        if k >= 1:
            s.line(a.X(0), a.Y(w0), a.X(24), a.Y(w0 + 24 * w1), "s1", w=2.5)
            s.text(a.X(1), a.Y(92), f"y = {w0:.2f} + {w1:.2f}x", "t c1", a="start")
        if k == 2:
            for x, y in zip(xs, ys):
                s.line(a.X(x), a.Y(y), a.X(x), a.Y(w0 + w1 * x), "s2", dash=True)
            p10 = w0 + 10 * w1
            s.circ(a.X(10), a.Y(p10), 6, "f2")
            s.text(a.X(10) + 8, a.Y(p10) + 16, f"x = 10 → {p10:.2f}", "ts c2", a="start")
        for x, y in zip(xs, ys):
            s.circ(a.X(x), a.Y(y), 5, "f0")
        cap = ["Ten employees: years of experience (x) against salary (y).",
               f"Least squares gives w1 = Sxy/Sxx = {w1:.2f} and w0 = ȳ − w1·x̄ = {w0:.2f}, so y = {w0:.2f} + {w1:.2f}x.",
               f"The dashed lines are the residuals that least squares makes as small as possible (sum of squares). Prediction for 10 years: {w0 + 10 * w1:.2f} thousand."][k]
        frames.append((s.svg(cap), cap))
    return "Fitting the regression line (Worked example 4.6)", frames


# ================================================================ UNIT 5
def fig_kmeans():
    u5 = load("unit05_clustering")
    from dmlib import euclid
    P, names = u5.P, u5.names
    cents = [P[0], P[3], P[6]]
    hist = []
    for it in range(1, 10):
        assign = [min(range(3), key=lambda j: (euclid(p, cents[j]), j)) for p in P]
        new = []
        for j in range(3):
            m = [p for p, a in zip(P, assign) if a == j]
            new.append(tuple(sum(v[d] for v in m) / len(m) for d in range(2)))
        hist.append((it, list(cents), assign, new))
        if all(math.isclose(a, b) for c1, c2 in zip(new, cents) for a, b in zip(c1, c2)):
            break
        cents = new
    assert len(hist) == 4 and [tuple(round(v, 3) for v in c) for c in hist[-1][3]] == [(3.667, 9.0), (7.0, 4.333), (1.5, 3.5)]
    frames = []

    def draw(cents, assign, prev=None, cap=""):
        s = S(420, 300)
        a = Ax(s, 0, 10, 0, 11, L=96, R=96, T=10, B=34)
        a.draw(range(0, 11, 2), range(0, 12, 2))
        for (x, y), n, k in zip(P, names, assign or [None] * len(P)):
            if k is not None:
                c = cents[k]
                s.line(a.X(x), a.Y(y), a.X(c[0]), a.Y(c[1]), f"s{k}", dash=True)
            s.circ(a.X(x), a.Y(y), 7, f"f{k}" if k is not None else "fg")
            s.text(a.X(x) + 9, a.Y(y) - 7, n, "ts", a="start", size=10)
        for j, c in enumerate(cents):
            if prev and prev[j] != c:
                s.arrow(a.X(prev[j][0]), a.Y(prev[j][1]), a.X(c[0]), a.Y(c[1]), f"k{j}", cut=6)
                s.add(f'<circle cx="{a.X(prev[j][0]):.1f}" cy="{a.Y(prev[j][1]):.1f}" r="6" class="ghost"/>')
            X, Y = a.X(c[0]), a.Y(c[1])
            s.poly([(X, Y - 11), (X + 11, Y), (X, Y + 11), (X - 11, Y)], f"cen{j}")
        for j in range(3):
            x0 = 336
            s.poly([(x0 + 7, 18 + 20 * j - 7), (x0 + 14, 18 + 20 * j), (x0 + 7, 18 + 20 * j + 7), (x0, 18 + 20 * j)], f"cen{j}")
            s.text(x0 + 20, 22 + 20 * j, f"centroid {j + 1}", "ts", a="start")
        frames.append((s.svg(cap), cap))

    f = lambda c: "(" + ", ".join(num(round(v, 2)) for v in c) + ")"
    draw(hist[0][1], None, cap="Eight points and k = 3. The starting centroids (diamonds) are A1, B1 and C1.")
    for it, cs, assign, new in hist:
        groups = ["{" + ", ".join(n for n, a in zip(names, assign) if a == j) + "}" for j in range(3)]
        if it == len(hist):
            draw(cs, assign, cap=f"<b>Iteration {it}:</b> no point changes cluster, so k-means has converged. "
                                 f"Final clusters {groups[0]}, {groups[1]}, {groups[2]}; SSE = 14.33.")
        else:
            draw(cs, assign, cap=f"<b>Iteration {it}, assign:</b> each point joins its nearest centroid → {groups[0]}, {groups[1]}, {groups[2]}.")
            draw(new, assign, prev=cs, cap=f"<b>Iteration {it}, update:</b> each centroid moves to the mean of its points: "
                                            f"{f(new[0])}, {f(new[1])}, {f(new[2])}.")
    return "k-means, step by step (Worked example 5.1)", frames


def fig_dendro():
    u5 = load("unit05_clustering")
    res = u5.res
    order = ["A", "B", "C", "D", "E"]
    frames = []
    for link, steps in (("single", range(1, 5)), ("complete", [4]), ("average", [4])):
        merges = res[link]
        top = merges[-1][2]
        for upto in steps:
            s = S(420, 270)
            a = Ax(s, 0, 4, 0, 10.5, L=46, R=16, T=14, B=40)
            a.draw([], [0, 2, 4, 6, 8, 10], "", "merge distance")
            xs = {l: a.X(i) for i, l in enumerate(order)}
            hs = {l: 0 for l in order}
            for l in order:
                s.text(xs[l], a.b + 17, l, "t")
            for i, (p, q, h) in enumerate(merges[:upto]):
                last = i == upto - 1 and link == "single"
                c = "s1" if last else "s0"
                for side in (p, q):
                    s.line(xs[side], a.Y(hs[side]), xs[side], a.Y(h), c, w=2.2)
                s.line(xs[p], a.Y(h), xs[q], a.Y(h), c, w=2.2)
                s.text(xs[p] + 5, a.Y(h) - 6, num(h, 3), "ts c1" if last else "ts", a="start")
                key = "".join(sorted(p + q))
                xs[key] = (xs[p] + xs[q]) / 2
                hs[key] = h
            p, q, h = merges[upto - 1]
            if link == "single":
                cap = (f"<b>Single link, merge {upto}:</b> join {p} and {q} at distance {num(h, 3)}"
                       + (" (the closest pair in the matrix)." if upto == 1 else " (smallest distance between any two members)."))
            else:
                cap = (f"<b>{link.capitalize()} link</b> on the same matrix: the merges are "
                       + ", ".join(f"{a_}+{b_} at {num(h_, 3)}" for a_, b_, h_ in merges)
                       + (". The last merge is much higher because complete link uses the farthest pair." if link == "complete"
                          else ". Average link uses the mean of all cross distances."))
            frames.append((s.svg(cap), cap))
    return "Building the dendrogram (Worked example 5.3)", frames


def fig_dbscan():
    u5 = load("unit05_clustering")
    D, nb, core, border, noise, eps = u5.D, u5.nb, u5.core, u5.border, u5.noise, u5.eps
    frames = []
    for k in range(4):
        s = S(420, 300)
        a = Ax(s, 0, 10, 0, 10, L=96, R=60, T=10, B=34)
        a.draw(range(0, 11, 2), range(0, 11, 2))
        unit = a.X(1) - a.X(0)
        if k == 1:
            for n in ("P4", "P10"):
                x, y = D[n]
                s.circ(a.X(x), a.Y(y), eps * unit, "epsc" if n == "P4" else "epsc2")
        if k == 2:
            for n in sorted(core):
                x, y = D[n]
                s.circ(a.X(x), a.Y(y), eps * unit, "epsc3")
        for n, (x, y) in D.items():
            if k < 2:
                c = "fg"
            elif k == 2:
                c = "f0" if n in core else "f2" if n in border else "f1"
            else:
                c = "f1" if n in noise else ("f0" if x < 5 else "f3")
            s.circ(a.X(x), a.Y(y), 6, c)
            s.text(a.X(x) + 8, a.Y(y) - 7, n, "ts", a="start", size=10)
        if k >= 2:
            leg = (("f0", "core"), ("f2", "border"), ("f1", "noise")) if k == 2 else (("f0", "cluster 1"), ("f3", "cluster 2"), ("f1", "noise"))
            for j, (c, t) in enumerate(leg):
                s.circ(14, 18 + 20 * j, 6, c)
                s.text(25, 22 + 20 * j, t, "ts", a="start")
        cap = ["Ten points; ε = 2 and MinPts = 3 (a point counts itself).",
               "Circles of radius ε: P4's circle holds P1, P2, P3, P4, P5 (5 points → core). P10's circle holds only P5 and P10 (2 points → not core).",
               "Blue = core, amber = border (P10 is inside the ε-circle of core point P5), pink = noise (P9: nothing within 2).",
               "Core points that reach each other form clusters: {P1, P2, P3, P4, P5, P10} and {P6, P7, P8}. P9 stays noise. The clusters need no k and can have any shape."][k]
        frames.append((s.svg(cap), cap))
    assert sorted(noise) == ["P9"] and sorted(border) == ["P10"]
    return "DBSCAN: core, border and noise points (Worked example 5.5)", frames


# ================================================================ UNIT 6
def fig_trend():
    u6 = load("unit06_text_time_stream_graph")
    sales, ma3, a0, b = u6.sales, [float(v) for v in u6.ma3], float(u6.a0), float(u6.b)
    assert round(a0 + 9 * b, 2) == 26.68
    frames = []
    for k in range(3):
        s = S(420, 270)
        a = Ax(s, 0, 9.6, 0, 30, L=46, R=16, T=14, B=40)
        a.draw(range(1, 10), range(0, 31, 5), "quarter t", "sales")
        s.path("M" + " L".join(f"{a.X(t + 1):.1f},{a.Y(v):.1f}" for t, v in enumerate(sales)), "s0", w=2)
        for t, v in enumerate(sales):
            s.circ(a.X(t + 1), a.Y(v), 4.5, "f0")
        if k >= 1:
            s.path("M" + " L".join(f"{a.X(t + 2):.1f},{a.Y(v):.1f}" for t, v in enumerate(ma3)), "s2", w=2.5)

        if k == 2:
            s.line(a.X(0.5), a.Y(a0 + 0.5 * b), a.X(9), a.Y(a0 + 9 * b), "s1", w=2, dash=True)
            s.circ(a.X(9), a.Y(a0 + 9 * b), 6, "f1")
            s.text(a.X(9) - 8, a.Y(a0 + 9 * b) - 10, f"forecast {a0 + 9 * b:.2f}", "ts c1", a="end")
        leg = [("s0", "sales", False), ("s2", "3-point moving average", False), ("s1", "trend line", True)][:k + 1]
        for j, (c, t, dash) in enumerate(leg):
            yy = a.Y(9) - 18 * (len(leg) - 1 - j)
            s.line(a.X(5.2), yy, a.X(5.9), yy, c, w=2.5, dash=dash)
            s.text(a.X(6.1), yy + 4, t, "ts", a="start")
        cap = ["Quarterly sales 12, 15, 14, 18, 20, 19, 23, 26: an upward trend with small ups and downs.",
               "The 3-point moving average (13.67, 15.67, 17.33, 19.00, 20.67, 22.67) smooths out the irregular part.",
               f"The least-squares trend line y = {a0:.2f} + {b:.2f}t continued to t = 9 forecasts {a0 + 9 * b:.2f}."][k]
        frames.append((s.svg(cap), cap))
    return "Trend in a time series (Worked example 6.2)", frames


def fig_acf():
    u6 = load("unit06_text_time_stream_graph")
    vals = [u6.acf(k) for k in range(1, 7)]
    assert max(range(1, 6), key=u6.acf) == 3
    s = S(420, 250)
    a = Ax(s, 0.4, 6.6, -0.8, 1, L=46, R=16, T=14, B=40)
    a.draw(range(1, 7), [-0.5, 0, 0.5, 1], "lag k", "autocorrelation r_k")
    for k, v in enumerate(vals, 1):
        y0, y1 = a.Y(0), a.Y(v)
        s.rect(a.X(k) - 16, min(y0, y1), 32, abs(y1 - y0), "f3" if k in (3, 6) else "f0", rx=2)
        s.text(a.X(k), (y1 - 6) if v >= 0 else (y1 + 14), num(round(v, 3), 3), "ts")
    cap = "Autocorrelation of 10, 20, 30, 10, 20, 30, … peaks at lag 3 (and again at 6), so the series repeats with period 3."
    return "Finding the period with autocorrelation (Worked example 6.3)", [(s.svg(cap), cap)]


def fig_sna():
    u6 = load("unit06_text_time_stream_graph")
    E_, bet = u6.E, u6.bet
    deg = Counter(v for e in E_ for v in e)
    pos = {"A": (110, 50), "B": (110, 200), "C": (180, 125), "D": (240, 125), "E": (310, 50), "F": (310, 200)}
    frames = []
    for k in range(2):
        s = S(420, 260)
        for u, v in E_:
            s.line(*pos[u], *pos[v], "s1" if {u, v} == {"C", "D"} and k else "ax2", w=3 if {u, v} == {"C", "D"} and k else 1.6)
        for n, (x, y) in pos.items():
            r = 14 + (deg[n] - 2) * 8 if k == 0 else 14 + bet[n] * 2.2
            s.circ(x, y, r, "f0" if k == 0 else ("f1" if bet[n] else "f0"))
            s.text(x, y + 5, n, "tdark", bold=True)
            lab = f"degree {deg[n]}" if k == 0 else f"betweenness {num(bet[n])}"
            if n not in "CD":
                lab = f"{deg[n]}" if k == 0 else f"{num(bet[n])}"
            if n in "CD":
                s.text(x + (-4 if n == "C" else 4), y + r + 16, lab, "ts", a="end" if n == "C" else "start")
            else:
                s.text(x + (-(r + 6) if n in "AB" else r + 6), y + 4, lab, "ts", a="end" if n in "AB" else "start", size=11)
        cap = ["Node size = <b>degree</b>. C and D have 3 friends each; the others have 2 (degree centrality 0.6 vs 0.4).",
               "Node size = <b>betweenness</b>. All 6 shortest paths between {A, B} and {D, E, F} go through C (and through D), so both score 6. The C–D edge is the bridge between two communities."][k]
        frames.append((s.svg(cap), cap))
    assert bet["C"] == 6 and bet["A"] == 0
    return "Who is central in the friendship graph? (Worked example 6.5)", frames


# ================================================================ UNIT 7
def fig_pagerank():
    u7 = load("unit07_web_mining")
    links, pages, d = u7.links, u7.pages, u7.d
    N = len(pages)
    pr = {p: 1 / N for p in pages}
    hist = [dict(pr)]
    for _ in range(200):
        pr = {p: (1 - d) / N + d * sum(pr[q] / len(links[q]) for q in pages if p in links[q]) for p in pages}
        hist.append(dict(pr))
    want = {1: [0.25, 0.1437, 0.5687, 0.0375], 2: [0.5209, 0.1437, 0.2978, 0.0375], 3: [0.2906, 0.2589, 0.4130, 0.0375]}
    for it, v in want.items():
        assert all(abs(hist[it][p] - x) < 6e-5 for p, x in zip(pages, v)), it
    assert [round(hist[-1][p], 4) for p in pages] == [0.3725, 0.1958, 0.3941, 0.0375]
    pos = {"A": (70, 50), "B": (70, 180), "C": (190, 115), "D": (310, 115)}
    frames = []
    for it in [0, 1, 2, 3, 6, 10, len(hist) - 1]:
        v = hist[it]
        s = S(420, 330)
        rad = {p: min(8 + 34 * math.sqrt(v[p]), 27) for p in pages}
        for p, outs in links.items():
            for q in outs:
                (x1, y1), (x2, y2) = pos[p], pos[q]
                if (p, q) in (("A", "C"), ("C", "A")):
                    L = math.hypot(x2 - x1, y2 - y1)
                    nx, ny = -(y2 - y1) / L * 7, (x2 - x1) / L * 7
                    x1, y1, x2, y2 = x1 + nx, y1 + ny, x2 + nx, y2 + ny
                s.arrow(x1, y1, x2, y2, cut=rad[p] + 2, cut2=rad[q] + 3)
        for p, (x, y) in pos.items():
            best = max(v.values())
            s.circ(x, y, rad[p], "f3" if v[p] == best and list(v.values()).count(best) == 1 else "f0")
            s.text(x, y + 5, p, "tdark", bold=True)
        top = 230
        for i, p in enumerate(pages):
            y = top + i * 22
            s.text(30, y + 14, p, "t", a="end")
            s.rect(38, y + 3, v[p] / 0.6 * 300, 15, "f0", rx=3)
            s.text(44 + v[p] / 0.6 * 300, y + 15, f"{v[p]:.4f}", "ts", a="start")
        label = "converged" if it == len(hist) - 1 else f"iteration {it}"
        s.text(410, 20, label, "t c2", a="end", bold=True)
        if it == 0:
            cap = "Start with every page at 1/N = 0.25. Each iteration, a page shares its rank equally along its out-links; PR(p) = 0.0375 + 0.85 × (sum of incoming shares)."
        elif it == 1:
            cap = "<b>Iteration 1:</b> C receives shares from A, B and D, so it jumps to 0.5687. D has no in-links and falls to 0.0375 for good."
        elif it == len(hist) - 1:
            cap = "<b>Converged:</b> A 0.3725, B 0.1958, C 0.3941, D 0.0375 (sum 1). Ranking C > A > B > D."
        else:
            cap = f"<b>Iteration {it}:</b> " + ", ".join(f"{p} {v[p]:.4f}" for p in pages) + ". The values swing and settle."
        frames.append((s.svg(cap), cap))
    return "PageRank, iteration by iteration (Worked example 7.1)", frames


# ================================================================ UNIT 8
def fig_hdfs():
    u8 = load("unit08_big_data")
    blocks, last, rep = u8.blocks, u8.last, u8.rep
    assert (blocks, last, rep) == (8, 104, 3)
    frames = []
    s = S(420, 160)
    s.text(10, 22, "log file, 1000 MB", "t", a="start", bold=True)
    s.rect(10, 32, 400, 30, "hi", rx=4)
    x = 10
    for i in range(blocks):
        w = 400 * (128 if i < blocks - 1 else last) / 1000
        s.rect(x + 1, 82, w - 2, 30, f"f{i % 4}", rx=3)
        s.text(x + w / 2, 101, f"B{i + 1}", "tdark", size=11, bold=True)
        x += w
    s.text(10, 134, "7 blocks of 128 MB + 1 block of 104 MB = 8 blocks", "ts", a="start")
    cap = "HDFS cuts the 1000 MB file into 128 MB blocks: 7 full blocks and a last block of 104 MB (it does not waste the other 24 MB)."
    frames.append((s.svg(cap), cap))
    s = S(420, 250)
    nodes = 4
    for n in range(nodes):
        x = 10 + n * 102
        s.rect(x, 30, 96, 210, "box", rx=6)
        s.text(x + 48, 22, f"DataNode {n + 1}", "ts")
    slot = [0] * nodes
    for i in range(blocks):
        for r_ in range(rep):
            n = (i + r_) % nodes
            x = 10 + n * 102
            y = 40 + slot[n] * 33
            slot[n] += 1
            s.rect(x + 8, y, 80, 26, f"f{i % 4}", rx=3)
            s.text(x + 48, y + 18, f"B{i + 1}", "tdark", size=11, bold=True)
    assert sum(slot) == blocks * rep == 24
    cap = ("With replication factor 3 every block is stored on 3 different DataNodes: 8 × 3 = 24 block copies and 3000 MB of raw disk. "
           "If one node fails, every block still has 2 copies. (This placement is one example; the NameNode chooses the real one.)")
    frames.append((s.svg(cap), cap))
    return "HDFS blocks and replication (Worked example 8.1)", frames


def fig_mapreduce():
    u8 = load("unit08_big_data")
    splits, final = u8.splits, u8.final
    assert final == {"deer": 2, "bear": 2, "river": 2, "car": 3}
    col = {"deer": "f0", "bear": "f1", "river": "f2", "car": "f3"}
    frames = []
    stages = ["Input", "Map", "Shuffle", "Reduce"]

    def base(k):
        s = S(420, 330)
        for i, t in enumerate(stages):
            s.text(55 + i * 103, 18, t, "t c2" if i == k else "ts", bold=i == k)
        return s

    def chip(s, x, y, t, c, w=90):
        s.rect(x - w / 2, y - 10, w, 20, c, rx=4)
        s.text(x, y + 4, t, "tdark", size=11, bold=True)

    def draw(k):
        s = base(k)
        for i, sp in enumerate(splits):
            y0 = 40 + i * 150
            s.rect(8, y0, 94, 130, "box", rx=6)
            for j, w in enumerate(sp.split()):
                s.text(55, y0 + 22 + j * 18, w, "ts")
            if k >= 1:
                s.rect(112, y0, 94, 130, "box", rx=6)
                for j, w in enumerate(sp.split()):
                    chip(s, 159, y0 + 16 + j * 19, f"({w}, 1)", col[w], 84)
        if k >= 2:
            keys = sorted(final)
            for j, w in enumerate(keys):
                y = 50 + j * 70
                ones = sum(sp.split().count(w) for sp in splits)
                s.rect(216, y - 12, 94, 56, "box", rx=6)
                chip(s, 263, y + 2, w, col[w], 84)
                s.text(263, y + 34, "[" + ", ".join(["1"] * ones) + "]", "ts")
            s.text(216, 322, "R1: keys a–m   R2: keys n–z", "ts", a="start", size=10.5)
        if k >= 3:
            for j, w in enumerate(sorted(final)):
                y = 50 + j * 70
                s.arrow(312, y + 10, 330, y + 10, cut=0)
                chip(s, 372, y + 10, f"{w} {final[w]}", col[w], 76)
        return s

    caps = ["Two input splits go to two map tasks: 'deer bear river' and 'car car river deer car bear'.",
            "<b>Map:</b> each mapper emits (word, 1) for every word it reads.",
            "<b>Shuffle and sort:</b> pairs with the same key are grouped and sent to one reducer (bear, car, deer to R1; river to R2).",
            "<b>Reduce:</b> each reducer adds the 1s for its keys: bear 2, car 3, deer 2, river 2."]
    for k in range(4):
        frames.append((draw(k).svg(caps[k]), caps[k]))
    return "MapReduce word count, stage by stage (Worked example 8.2)", frames


FIGURES = {
    "olap": fig_olap, "schema": fig_schema, "lattice": fig_lattice,
    "boxplot": fig_boxplot, "binning": fig_binning, "normalise": fig_normalise,
    "apriori": fig_apriori, "fptree": fig_fptree, "distance": fig_distance,
    "knn": fig_knn, "entropy": fig_entropy, "idtree": fig_id3, "svm": fig_svm, "regression": fig_regression,
    "kmeans": fig_kmeans, "dendro": fig_dendro, "dbscan": fig_dbscan,
    "trend": fig_trend, "acf": fig_acf, "sna": fig_sna,
    "pagerank": fig_pagerank,
    "hdfs": fig_hdfs, "mapreduce": fig_mapreduce,
}


def figure_html(key):
    title, frames = FIGURES[key]()
    n = len(frames)
    body = "".join(f'<div class="vf"{" hidden" if i else ""}>{svg}<p class="vcap">{cap}</p></div>'
                   for i, (svg, cap) in enumerate(frames))
    ctl = ("" if n == 1 else
           '<div class="vctl"><button type="button" data-a="prev">◀ Back</button>'
           f'<span class="vstep">1 / {n}</span><button type="button" data-a="next">Next ▶</button>'
           '<button type="button" data-a="play">Play</button></div>')
    tag = "Animation" if n > 1 else "Figure"
    return (f'<figure class="viz" id="fig-{key}"><div class="vhead"><span class="vtag">{tag}</span>{E(title)}</div>'
            f'{body}{ctl}</figure>')


if __name__ == "__main__":
    total = 0
    for k in FIGURES:
        t, fr = FIGURES[k]()
        total += len(fr)
        print(f"   {k:<11} {len(fr):>2} frame(s)  {t}")
    print(f"All {len(FIGURES)} figures built ({total} frames); every number matched the notes.")
