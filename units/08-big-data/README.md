# Unit 8 — Introduction to Big Data and the Hadoop Ecosystem

> **Syllabus (Module 8, 2 lectures):** introduction to big data; basic concepts of the Hadoop ecosystem: HDFS for scalable storage, MapReduce for distributed data processing, YARN for resource management, Hive for SQL-like querying, and Spark for in-memory processing.
>
> **Exam weight:** short questions — 5 Vs, HDFS architecture, MapReduce word count, Hadoop vs Spark.

Every number here was recomputed and checked by computer.

---

## 8.1 What is big data?

Data whose **volume, speed or variety** is too large for traditional databases and single machines to store and process in reasonable time.

**The 5 Vs:**

| V | Meaning | Example |
|---|---|---|
| **Volume** | huge size (TB, PB) | years of sensor or transaction data |
| **Velocity** | speed of generation and processing | streaming clicks, stock ticks |
| **Variety** | structured, semi-structured (JSON, XML), unstructured (text, images, video) | tweets + images + logs |
| **Veracity** | uncertainty, noise, quality of data | fake reviews, sensor errors |
| **Value** | the useful insight that justifies the cost | better decisions, revenue |

**Why traditional systems fail:** vertical scaling (bigger server) is costly and limited; RDBMS needs a fixed schema; moving huge data to the computation is slow. **Big data idea:** scale **horizontally** on clusters of commodity machines and **move computation to the data**.

## 8.2 The Hadoop ecosystem

```mermaid
flowchart TB
    subgraph Processing
      MR[MapReduce - batch]
      SP[Spark - in-memory]
      HV[Hive - SQL-like queries]
    end
    Y[YARN - resource management and scheduling]
    H[(HDFS - distributed storage)]
    HV --> MR
    HV --> SP
    MR --> Y
    SP --> Y
    Y --> H
```

Other members (for awareness): Pig (data-flow scripts), HBase (NoSQL column store on HDFS), Sqoop (RDBMS ↔ HDFS import/export), Flume/Kafka (ingesting streams), ZooKeeper (coordination), Oozie (workflow scheduling), Mahout/Spark MLlib (machine learning).

## 8.3 HDFS — scalable storage

**Hadoop Distributed File System** stores very large files across many machines.

- **Master–slave architecture:**
  - **NameNode (master):** keeps the namespace and **metadata** — directory tree, file → block mapping, block → DataNode locations. Single point of coordination (a standby NameNode provides high availability).
  - **DataNodes (slaves):** store the actual blocks; send **heartbeats** and block reports to the NameNode.
  - **Secondary NameNode:** periodically merges the edit log with the file-system image (checkpointing); it is *not* a hot backup.
- Files are split into large **blocks** (default **128 MB** in Hadoop 2/3; 64 MB in Hadoop 1).
- Each block is **replicated** (default factor **3**) on different nodes and racks (rack awareness: e.g., one copy on the local rack, two on another rack) → **fault tolerance**.
- **Write-once, read-many**; optimised for high throughput streaming reads, not low-latency random access; not good for many small files.

### Worked example 8.1 — HDFS storage

A 1000 MB file, block size 128 MB, replication 3:
- Blocks $= \lceil 1000/128 \rceil = \mathbf{8}$ (7 full blocks + a last block of 1000 − 7 × 128 = **104 MB**).
- Block replicas stored = 8 × 3 = **24**.
- Raw disk used = 1000 × 3 = **3000 MB** (the last block occupies only 104 MB, not 128 MB).

<!-- fig:hdfs -->

## 8.4 MapReduce — distributed processing

A programming model for processing large data in parallel:

1. **Input splits:** the input is divided (usually one split per HDFS block).
2. **Map:** each mapper processes one split and emits intermediate **(key, value)** pairs.
3. **Combiner (optional):** a local "mini reduce" on each mapper's output to cut network traffic.
4. **Shuffle and sort:** pairs are partitioned by key (hash of key mod number of reducers), transferred, and sorted so each reducer gets **all values for a key** together.
5. **Reduce:** each reducer aggregates the values for each key and writes the output to HDFS.

`map(k1, v1) → list(k2, v2)`; `reduce(k2, list(v2)) → list(k3, v3)`.

### Worked example 8.2 — word count

Splits: "deer bear river" and "car car river deer car bear"; 2 reducers (keys a–m → R1, n–z → R2).

| Stage | Output |
|---|---|
| Map 1 | (deer,1) (bear,1) (river,1) |
| Map 2 | (car,1) (car,1) (river,1) (deer,1) (car,1) (bear,1) |
| Combiner 2 | (bear,1) (car,3) (deer,1) (river,1) |
| Shuffle → R1 | bear [1,1], car [1,1,1] (or [3] with combiner), deer [1,1] |
| Shuffle → R2 | river [1,1] |
| Reduce | **bear 2, car 3, deer 2, river 2** |

```python
def map_fn(_, line):
    for word in line.split():
        yield word, 1

def reduce_fn(word, counts):
    yield word, sum(counts)
```

Fault tolerance: if a map or reduce task fails, it is simply re-run on another node (tasks are deterministic and input is replicated in HDFS).

<!-- fig:mapreduce -->

## 8.5 YARN — resource management

**YARN (Yet Another Resource Negotiator)**, Hadoop 2+, separates resource management from processing so that many engines (MapReduce, Spark, Tez) can share a cluster.

- **ResourceManager** (master): global scheduler that allocates cluster resources (containers of CPU + memory) to applications.
- **NodeManager** (one per node): launches and monitors containers, reports resource usage.
- **ApplicationMaster** (one per application): negotiates containers from the ResourceManager and coordinates the application's tasks; restarts failed tasks.
- **Container:** a bundle of CPU and memory on one node where a task runs.

Before YARN (Hadoop 1), the JobTracker did both scheduling and job monitoring, which limited scalability.

## 8.6 Hive — SQL-like querying

**Hive** (from Facebook) is a data-warehouse layer on Hadoop. Users write **HiveQL** (SQL-like); Hive compiles it into MapReduce, Tez or Spark jobs.

- Tables are stored as files in HDFS; the **metastore** keeps the schema (**schema-on-read**: structure is applied when reading).
- Supports partitioning and bucketing for faster queries.
- Best for batch analytics on large data; not for low-latency transactions (it is not an OLTP database).

```sql
CREATE TABLE sales (item STRING, city STRING, amount DOUBLE)
  ROW FORMAT DELIMITED FIELDS TERMINATED BY ',';
SELECT city, SUM(amount) FROM sales GROUP BY city;   -- runs as a distributed job
```

## 8.7 Spark — in-memory processing

**Apache Spark** is a fast, general engine that keeps intermediate data **in memory** instead of writing it to disk between steps.

- Core abstraction: **RDD (Resilient Distributed Dataset)** — an immutable, partitioned collection; fault tolerance by **lineage** (an RDD can be recomputed from the operations that built it). Higher-level APIs: DataFrames and Datasets.
- **Transformations** (lazy: `map`, `filter`, `reduceByKey`) build a DAG; **actions** (`count`, `collect`, `saveAsTextFile`) trigger execution.
- Libraries: Spark SQL, MLlib (machine learning), GraphX (graphs), Structured Streaming.
- Runs on YARN, Kubernetes or standalone; reads HDFS, Hive tables, etc.

| MapReduce | Spark |
|---|---|
| writes intermediate results to disk after each job | keeps data in memory between steps |
| only map and reduce; multi-step jobs are chained | rich set of operators, DAG of stages |
| slow for iterative algorithms (k-means, PageRank, ML) | up to 10–100× faster for iterative and interactive work |
| batch only | batch, streaming, SQL, ML, graph in one engine |
| Java (mostly) | Scala, Java, Python (PySpark), R, SQL |

### Worked example 8.3 — why iterations favour Spark (simple cost model)

Reading the data from HDFS takes 20 s; reading a cached copy from memory takes 1 s. For 10 iterations, MapReduce re-reads HDFS each time: 10 × 20 = 200 s. Spark reads once and caches: 20 + 9 × 1 = 29 s → about **6.9× faster** on I/O alone.

```python
# PySpark word count
lines = spark.sparkContext.textFile("hdfs:///data/input.txt")
counts = (lines.flatMap(lambda l: l.split())
               .map(lambda w: (w, 1))
               .reduceByKey(lambda a, b: a + b))
counts.saveAsTextFile("hdfs:///data/output")
```

---

## Quick revision box

- 5 Vs: Volume, Velocity, Variety, Veracity, Value.
- HDFS: NameNode (metadata), DataNodes (blocks), 128 MB blocks, replication 3, write-once read-many.
- MapReduce: split → map → (combine) → shuffle & sort → reduce.
- YARN: ResourceManager, NodeManager, ApplicationMaster, containers.
- Hive: HiveQL → MapReduce/Tez/Spark jobs; metastore; schema-on-read.
- Spark: RDDs in memory, lazy transformations + actions, lineage for fault tolerance; best for iterative jobs.

➡️ Practice: [questions.md](questions.md)
