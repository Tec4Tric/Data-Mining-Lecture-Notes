"""Unit 8 - Big data: HDFS storage arithmetic and a MapReduce word count
simulated step by step (map -> shuffle/sort -> reduce)."""
from dmlib import *
import math

header("Problem 8.1  HDFS blocks and replication")
file_mb = 1000          # a 1000 MB log file
block = 128             # HDFS default block size (Hadoop 2.x and 3.x)
rep = 3                 # default replication factor
blocks = math.ceil(file_mb / block)
last = file_mb - (blocks - 1) * block
print(f"   blocks = ceil({file_mb}/{block}) = {blocks}  (7 full blocks of 128 MB + last block of {last} MB)")
print(f"   block replicas stored = {blocks} x {rep} = {blocks*rep};  raw disk used = {file_mb} x {rep} = {file_mb*rep} MB")
print("   (the last block uses only 104 MB of disk, not 128 MB)")
assert blocks == 8 and last == 104 and blocks * rep == 24
b2 = math.ceil(2048 / 128)
print("   P2: 2048 MB file ->", b2, "blocks,", b2 * 2, "replicas with factor 2,", 2048 * 2, "MB raw")
assert (b2, b2 * 2, 2048 * 2) == (16, 32, 4096)

header("Problem 8.2  MapReduce word count, 2 input splits, 2 reducers")
splits = ["deer bear river", "car car river deer car bear"]
mapped = []
for i, s in enumerate(splits, 1):
    pairs = [(w, 1) for w in s.split()]
    mapped.append(pairs)
    print(f"   map task {i} on '{s}' -> {pairs}")
# combiner (optional local reduce)
for i, pairs in enumerate(mapped, 1):
    c = Counter(w for w, _ in pairs)
    print(f"   combiner {i} -> {sorted(c.items())}")
# shuffle: partition by hash of key into 2 reducers (here: first letter a-m -> R1, n-z -> R2)
shuffle = defaultdict(list)
for pairs in mapped:
    for w, one in pairs:
        shuffle[w].append(one)
for red, rng in (("R1", "a-m"), ("R2", "n-z")):
    keys = sorted(k for k in shuffle if (k[0] <= "m") == (red == "R1"))
    print(f"   reducer {red} ({rng}) receives", {k: shuffle[k] for k in keys}, "-> outputs", {k: sum(shuffle[k]) for k in keys})
final = {k: sum(v) for k, v in shuffle.items()}
assert final == {"deer": 2, "bear": 2, "river": 2, "car": 3}
print("   final:", dict(sorted(final.items())))

header("Problem 8.3  Why Spark is faster for iterative jobs (simple cost model)")
iters, read_disk, read_mem = 10, 20.0, 1.0      # seconds to read the data once
mr = iters * read_disk                          # MapReduce re-reads HDFS every iteration
sp = read_disk + (iters - 1) * read_mem         # Spark caches the RDD after the first read
print(f"   10 iterations: MapReduce ~ {mr} s of I/O, Spark ~ {sp} s -> speed-up ~ {r(mr/sp,2)}x")
assert r(mr / sp, 2) == 6.9
print("\nAll Unit 8 checks passed.")
