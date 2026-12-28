"""Unit 7 - Web structure mining: PageRank and HITS (hubs and authorities)."""
from dmlib import *

# Web graph: A->B, A->C, B->C, C->A, D->C
links = {"A": ["B", "C"], "B": ["C"], "C": ["A"], "D": ["C"]}
pages = sorted(links)

header("Problem 7.1  PageRank with damping d = 0.85 (normalised form, ranks sum to 1)")
d = 0.85
N = len(pages)
pr = {p: 1 / N for p in pages}
print("iter 0:", {p: r(v, 4) for p, v in pr.items()})
for it in range(1, 101):
    new = {}
    for p in pages:
        inc = sum(pr[q] / len(links[q]) for q in pages if p in links[q])
        new[p] = (1 - d) / N + d * inc
    if it <= 3:
        print(f"iter {it}:", {p: r(v, 4) for p, v in new.items()})
    done = max(abs(new[p] - pr[p]) for p in pages) < 1e-10
    pr = new
    if done:
        break
print(f"converged after {it} iterations:", {p: r(v, 4) for p, v in pr.items()}, " sum =", r(sum(pr.values()), 6))
assert [r(pr[p], 4) for p in pages] == [0.3725, 0.1958, 0.3941, 0.0375]
print("ranking:", sorted(pages, key=lambda p: -pr[p]))

header("Problem 7.2  Same graph, the 'PR(A) = (1-d) + d * sum' form used in many Indian textbooks")
pr2 = {p: 1.0 for p in pages}
for it in range(1, 201):
    new = {p: (1 - d) + d * sum(pr2[q] / len(links[q]) for q in pages if p in links[q]) for p in pages}
    if it <= 2:
        print(f"iter {it}:", {p: r(v, 4) for p, v in new.items()})
    if max(abs(new[p] - pr2[p]) for p in pages) < 1e-10:
        pr2 = new
        break
    pr2 = new
print("converged:", {p: r(v, 4) for p, v in pr2.items()}, " (= N x the normalised values)")
assert all(abs(pr2[p] - N * pr[p]) < 1e-6 for p in pages)

header("Problem 7.3  HITS: hub and authority scores (normalised to unit length each step)")
hub = {p: 1.0 for p in pages}
auth = {p: 1.0 for p in pages}
for it in range(1, 51):
    auth = {p: sum(hub[q] for q in pages if p in links[q]) for p in pages}
    na = sum(v * v for v in auth.values()) ** 0.5
    auth = {p: v / na for p, v in auth.items()}
    hub = {p: sum(auth[q] for q in links[p]) for p in pages}
    nh = sum(v * v for v in hub.values()) ** 0.5
    hub = {p: v / nh for p, v in hub.items()}
    if it <= 2:
        print(f"iter {it}: authority {{{', '.join(f'{p}: {r(v,4)}' for p, v in auth.items())}}}")
        print(f"        hub       {{{', '.join(f'{p}: {r(v,4)}' for p, v in hub.items())}}}")
print("after 50 iterations:")
print("   authority:", {p: r(v, 4) for p, v in auth.items()})
print("   hub      :", {p: r(v, 4) for p, v in hub.items()})
assert max(auth, key=auth.get) == "C" and max(hub, key=hub.get) == "A"
print("\nBest authority = C (pointed to by many good hubs); best hub = A (points to good authorities).")
print("All Unit 7 checks passed.")
