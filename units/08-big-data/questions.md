# Unit 8 — Practice questions with solutions

Checked by [`scripts/unit08_big_data.py`](../../scripts/unit08_big_data.py). This module is new in the CS505 syllabus, so the older past papers have no questions on it; all questions here are practice questions.

## A. Multiple choice

1. The default HDFS block size in Hadoop 2.x/3.x is (a) 32 MB (b) 64 MB (c) 128 MB (d) 1 GB — **(c).**
2. The default HDFS replication factor is (a) 1 (b) 2 (c) 3 (d) 5 — **(c).**
3. Which node stores HDFS metadata? (a) DataNode (b) NameNode (c) NodeManager (d) ApplicationMaster — **(b).**
4. The phase that groups all values of the same key together is (a) map (b) shuffle and sort (c) reduce (d) split — **(b).**
5. YARN stands for (a) Yet Another Resource Negotiator (b) Yield And Run Nodes (c) Your Application Resource Node (d) none — **(a).**
6. Hive queries are written in (a) Pig Latin (b) HiveQL (c) Scala (d) Java only — **(b).**
7. Spark's basic fault-tolerant data abstraction is the (a) block (b) RDD (c) container (d) partition key — **(b).**
8. Which V refers to data quality/uncertainty? (a) volume (b) velocity (c) veracity (d) value — **(c).**
9. A combiner runs (a) on the reducer after reduce (b) on the mapper's output before the shuffle (c) on the NameNode (d) only in Spark — **(b).**

## B. Short answer

**Q1. What is big data? Explain the 5 Vs.** §8.1.

**Q2. Explain HDFS architecture.** NameNode, DataNodes, secondary NameNode, blocks, replication and rack awareness, heartbeats, write-once read-many (§8.3); draw the master–slave diagram.

**Q3. Explain MapReduce with the word-count example.** §8.4 with the table.

**Q4. What is YARN? Explain its components.** §8.5.

**Q5. What is Hive? When would you use it?** §8.6 — SQL-like batch analytics on HDFS data for users who know SQL; not for transactions.

**Q6. Compare Hadoop MapReduce and Spark.** Table in §8.7.

**Q7. Why is moving computation to the data better than moving data to the computation?** Data is huge and the network is slow; shipping a small program to the nodes holding the blocks (data locality) avoids transferring terabytes and lets all nodes work in parallel.

## C. Numericals

**P1.** A 1000 MB file with 128 MB blocks and replication 3 → **8 blocks** (last block 104 MB), **24 block replicas**, **3000 MB** raw storage.

**P2.** A 2 GB (2048 MB) file with 128 MB blocks and replication 2 → 2048/128 = **16 blocks**, **32 replicas**, **4096 MB** raw storage.

**P3.** Word count of "deer bear river" and "car car river deer car bear" → bear 2, car 3, deer 2, river 2.
