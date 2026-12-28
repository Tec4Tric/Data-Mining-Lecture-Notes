"""Unit 1 - Introduction and data warehousing: cuboid counts and OLAP on a tiny cube."""
from dmlib import *
from itertools import combinations
import math

header("Problem 1.1  How many cuboids does a data cube have?")
dims = ["time", "item", "location"]
cub = [c for k in range(len(dims) + 1) for c in combinations(dims, k)]
print(f"   n = {len(dims)} dimensions, no hierarchies -> 2^n = {2**len(dims)} cuboids:")
for c in cub:
    print("     ", "(" + ", ".join(c) + ")" if c else "() apex cuboid = 'all'")
assert len(cub) == 8
levels = {"time": 4, "item": 2, "location": 3}   # day<month<quarter<year ; item<type ; city<state<country
tot = math.prod(L + 1 for L in levels.values())
print("   with hierarchies (levels", levels, ") -> product of (L_i + 1) =", tot)
assert tot == 60

header("Problem 1.2  OLAP operations on a small sales cube (values in thousand rupees)")
cube = {  # (quarter, city, item) -> sales
    ("Q1", "Kolkata", "Phone"): 60, ("Q1", "Kolkata", "TV"): 40,
    ("Q1", "Durgapur", "Phone"): 30, ("Q1", "Durgapur", "TV"): 20,
    ("Q2", "Kolkata", "Phone"): 70, ("Q2", "Kolkata", "TV"): 50,
    ("Q2", "Durgapur", "Phone"): 35, ("Q2", "Durgapur", "TV"): 25,
}
state = {"Kolkata": "West Bengal", "Durgapur": "West Bengal"}
roll = defaultdict(int)
for (q, c, i), v in cube.items():
    roll[(q, state[c], i)] += v
print("   roll-up city -> state:", dict(roll))
slice_ = {k: v for k, v in cube.items() if k[0] == "Q1"}
print("   slice time = Q1:", slice_)
dice = {k: v for k, v in cube.items() if k[0] in ("Q1", "Q2") and k[1] == "Kolkata" and k[2] == "Phone"}
print("   dice (Q1 or Q2) and Kolkata and Phone:", dice)
by_city = defaultdict(int)
for (q, c, i), v in cube.items():
    by_city[c] += v
print("   total by city (roll-up over time and item):", dict(by_city))
assert roll[("Q1", "West Bengal", "Phone")] == 90 and by_city["Kolkata"] == 220
print("\nAll Unit 1 checks passed.")
