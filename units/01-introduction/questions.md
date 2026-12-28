# Unit 1 — Practice questions with solutions

Questions marked **[PYQ]** appeared in a real past paper (see [pyq/](../../pyq/README.md)); the rest are practice questions in the same style.

## A. Multiple choice (1 mark each)

1. **[PYQ WBUT 2013-14]** A data warehouse should be (a) subject oriented (b) integrated (c) time variant (d) all of these
   **Answer: (d).**
2. **[PYQ WBUT 2013-14]** A data warehouse is called "time-varying" because (a) its contents vary automatically with time (b) its life-span is very limited (c) it contains historical data (d) its content has an explicit time-stamp
   **Answer: (c).** The warehouse keeps data over a long period; it is *time-variant* because history is stored, not because contents change by themselves.
3. **[PYQ WBUT 2013-14]** A data warehouse is "subject-oriented" because (a) its contents have a common theme (b) it is built for a specific application (c) it cannot support multiple subjects (d) it is a generalisation of "object-oriented"
   **Answer: (a).**
4. **[PYQ WBUT 2010]** Data warehousing is used for (a) decision support systems (b) OLTP applications (c) database applications (d) data manipulation applications
   **Answer: (a).**
5. **[PYQ WBUT 2010, 2011]** Which set of operations is appropriate to populate a data warehouse? (a) Insert & Update (b) Refresh & Load (c) Query, Edit & Update (d) Delete, Insert & Update
   **Answer: (b).** A warehouse is non-volatile: data is loaded and periodically refreshed.
6. **[PYQ WBUT 2013-14]** In which schema are dimension tables normalised into sub-tables? (a) Snowflake (b) Star (c) Fact constellation (d) None
   **Answer: (a).** *Note:* the printed question says "fact tables are normalised"; the intended answer is still snowflake, where the **dimension** tables are normalised.
7. **[PYQ WBUT 2013-14]** The DICE operation is (a) multiple runs of slice (b) slice on more than one dimension (c) selecting cells of more than one dimension (d) two consecutive slices
   **Answer: (b).** Dice selects a sub-cube by putting conditions on two or more dimensions; slice puts a condition on one dimension.
8. **[PYQ WBUT 2010]** If no hierarchy is associated with any dimension, an *n*-dimensional cube has (a) $n!$ (b) $2^n$ (c) $n^3$ (d) $n^2$ cuboids
   **Answer: (b) $2^n$.**
9. **[PYQ WBUT 2009]** A drill-down operation (a) merges cells of two dimensions (b) merges cells of one dimension (c) splits cells of two dimensions (d) splits cells of one dimension based on its hierarchy
   **Answer: (d).**
10. **[PYQ WBUT 2010]** "If we know exactly what we need, ____ is enough; if we only vaguely know the patterns, ____ is useful." (a) DW; data mining (b) DBMS query; data mining techniques (c) DBMS query; DW applications (d) DW applications; data mining
    **Answer: (b).**
11. **[PYQ WBUT 2011]** The relationship from a dimension table to the fact table is (a) 1:1 (b) 1:M (c) M:1 (d) M:M
    **Answer: (b) one-to-many** (one dimension row is referenced by many fact rows).
12. **[PYQ WBUT 2013-14]** Information delivered from both a central warehouse and dependent data marts is the (a) federated (b) hub-and-spoke (c) independent marts (d) data-mart bus architecture
    **Answer: (b) hub-and-spoke.**
13. A data cube structure is used for (a) aggregation (b) navigation (c) pre-computation of summarised data (d) all of these
    **Answer: (d).** *(PYQ WBUT 2013-14.)*
14. Which is **not** a data mining task? (a) clustering customers (b) listing all customers whose city is Durgapur (c) predicting loan default (d) finding items bought together
    **Answer: (b)** — it is a database query.

## B. Short answer (5 marks)

**Q1 [PYQ GCECT 2016-17, WBUT 2011] Explain KDD and its relationship with data mining.**
KDD is the whole process of turning raw data into useful knowledge: data cleaning → integration → selection → transformation → **data mining** → pattern evaluation → knowledge presentation (draw the flow diagram from the tutorial). Data mining is the single step in which intelligent algorithms extract patterns; the other steps prepare the data and evaluate/present the results. So data mining ⊂ KDD, though in industry the two words are often used as synonyms.

**Q2 [PYQ GCECT 2016-17, WBUT 2013-14] Differentiate OLTP and OLAP.** Use the table in §1.7 (any five rows: users, function, data, design, access, size, metric).

**Q3 [PYQ WBUT 2010] What is a data mart? How does it differ from a data warehouse?**
A data mart is a departmental subset of the warehouse focused on one subject (sales, finance).

| Data warehouse | Data mart |
|---|---|
| enterprise-wide, many subjects | one department / subject |
| large (TB), long project (months–years) | small (GB), quick to build |
| built top-down (Inmon) | often built bottom-up (Kimball) |
| detailed + summarised data | mostly summarised data |

Types: dependent (from central DW), independent (directly from sources), hybrid.

**Q4 [PYQ GCECT 2016-17, WBUT 2013-14] What is metadata? Types?**
Metadata is data about the warehouse data. (i) *Business/semantic metadata*: definitions, ownership, business rules. (ii) *Operational metadata*: lineage (where data came from), currency (active/archived), monitoring info. (iii) *Technical/structural metadata*: schema, views, dimensions, hierarchies, summarisation algorithms, mapping from sources, refresh rules. It is vital to end users because it tells them what each field means, where it came from and how fresh it is, so they trust and correctly use the reports.

**Q5 Why is a separate data warehouse needed?** (i) Performance: OLAP queries are complex and would slow the OLTP system. (ii) OLAP needs historical, consolidated data that OLTP does not keep. (iii) Different data models (normalised vs multidimensional). (iv) Data from many sources must be integrated and cleaned once.

**Q6 [PYQ WBUT 2013-14] Major steps of ETL.** *Extract* data from heterogeneous sources (full or incremental); *Transform*: clean (fix missing/invalid values), standardise formats and codes, de-duplicate, integrate keys, derive and aggregate; *Load*: initial load, then periodic incremental refresh into the warehouse; build indexes and summaries. Requirements: data quality, audit trail, scheduling, error handling, metadata capture.

**Q7 Supervised vs unsupervised learning, with one example each.** See §1.6. Example: decision tree on labelled loan data (supervised); k-means on customer purchase data (unsupervised).

## C. Long answer (15 marks)

**Q1 [PYQ WBUT 2010] A sales warehouse has dimensions time, item, branch and measures quantity, value.**
(a) *Star schema:* fact table `SALES(time_key, item_key, branch_key, quantity, value)`; dimension tables `TIME(time_key, day, month, quarter, year)`, `ITEM(item_key, item_name, brand, type)`, `BRANCH(branch_key, branch_name, city, state)`. Draw the fact table in the middle with three arms.
(b) *Total sales of each branch in 2008, starting from base cuboid [day, item, branch]:* roll-up on time from day to year; slice on year = 2008; roll-up (aggregate away) the item dimension. The result is the cuboid [year = 2008, branch] with the value measure.

**Q2 [PYQ WBUT 2011] Hospital warehouse with dimensions doctor, time, patient and measures count, charge.**
(i) Star schema: fact `VISIT(doctor_key, time_key, patient_key, count, charge)`; dimension tables `DOCTOR(doctor_key, name, specialisation, department)`, `TIME(time_key, day, month, quarter, year)`, `PATIENT(patient_key, name, age, sex, city)`.
(ii) To list the total fee collected by each doctor in 2025, starting from base cuboid (day, doctor, patient): roll-up time from day to year → slice year = 2025 → roll-up on patient (from individual patient to "all") → result (doctor, sum of charge).

**Q3 [PYQ WBUT 2013-14] Explain the three-tier architecture; compare ROLAP and MOLAP; top-down vs bottom-up.**
- Architecture: see §1.7 with diagram.
- ROLAP vs MOLAP:

| ROLAP | MOLAP |
|---|---|
| stores cube in relational tables (star schema) | stores cube in multidimensional arrays |
| scales to very large data | limited by array size; sparse data wastes space |
| slower aggregation (SQL) | very fast aggregation (precomputed) |
| example: Oracle with star schema | example: Essbase |

For a large enterprise warehouse ROLAP is more appropriate (scalability); for small, dense, frequently queried summaries MOLAP is better.
- Top-down (Inmon): build the enterprise warehouse first, then derive marts — consistent but slow and costly. Bottom-up (Kimball): build data marts first and integrate them — quick returns, risk of inconsistency. A practical choice is a hybrid: plan enterprise-wide, deliver mart by mart.

**Q4 [PYQ GCECT 2016-17] Star schema design for a sales fact table; factless tables; attribute hierarchy; star vs snowflake.**
- Sales star schema with dimensions location, time, product, person (salesperson); measures units_sold, amount.
- Factless fact table: no measures, only foreign keys, e.g. `PROMOTION_COVERAGE(product_key, store_key, time_key, promo_key)` recording which products were on promotion.
- Attribute hierarchy: product < category < department; day < month < quarter < year. Purpose: supports roll-up and drill-down, and pre-aggregation at each level.
- Use star when query speed and simplicity matter; snowflake when dimensions are huge or shared sub-dimensions save a lot of space.
