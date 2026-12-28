# Unit 7 — Web Data Mining, Applications, Privacy and Social Impact

> **Syllabus (Module 7, 4 lectures):** web content mining, web usage mining, web structure mining, hubs and authorities, HITS, PageRank; data mining applications, information privacy and security, social impacts.
>
> **Exam weight:** "types of web mining" is a near-certain short question; PageRank/HITS concepts or a small numerical are common.

Numbers are recomputed by [`scripts/unit07_web_mining.py`](../../scripts/unit07_web_mining.py).

---

## 7.1 Web mining and its three types

**Web mining** = applying data mining techniques to discover patterns from the World Wide Web.

| | Web content mining | Web structure mining | Web usage mining |
|---|---|---|---|
| Data | text, images, audio, video in pages | hyperlink graph (pages = nodes, links = edges); also the DOM tree inside a page | server logs, browser logs, cookies, click streams |
| Goal | extract useful information/knowledge from page contents | find important pages, communities, link patterns | understand user navigation behaviour |
| Techniques | text mining, classification, clustering, information extraction, sentiment analysis | PageRank, HITS, community detection | preprocessing (cleaning, user/session identification), association rules, sequential patterns, clustering of users/pages |
| Example | grouping news articles by topic | ranking search results | recommending "users who viewed this also viewed" |

**Web mining vs data mining** (past-paper question): data mining works on structured data in databases/warehouses; web mining deals with semi-structured or unstructured, huge, dynamic, distributed and noisy web data, and uses the hyperlink structure and user logs in addition to contents.

**Challenges of the web:** huge size, complexity (pages lack a uniform structure), dynamic (changes constantly), diverse users, only a small part of the information is relevant to any user.

### Web usage mining process

1. **Preprocessing:** data cleaning (remove image/CSS requests, robot hits), user identification (IP + agent, cookies), session identification (timeout, e.g., 30 minutes), path completion.
2. **Pattern discovery:** statistics (most visited pages), association rules (pages visited together), sequential patterns (navigation paths), clustering (user groups), classification (user profiles).
3. **Pattern analysis:** filter interesting patterns (SQL/OLAP on weblog cubes, visualisation).

Applications: site redesign, personalisation and recommendation, caching/prefetching, targeted advertising.

## 7.2 Hubs and authorities — HITS

**HITS (Hyperlink-Induced Topic Search, Kleinberg 1998):**
- An **authority** is a page with good content on a topic — many good hubs point to it.
- A **hub** is a page that points to many good authorities (e.g., a curated list of links).
- Mutual reinforcement:

$$a(p) = \sum_{q \to p} h(q), \qquad h(p) = \sum_{p \to q} a(q)$$

In matrix form, with adjacency matrix A: $a = A^T h$, $h = A a$; iterate and **normalise** each step. a converges to the principal eigenvector of $A^TA$, h to that of $AA^T$.

**Steps:** (1) send the query to a search engine → **root set** (e.g., top 200 pages); (2) add pages linked to and from the root set → **base set**; (3) iterate the update rules on the base-set graph; (4) report top authorities and hubs. HITS is **query-dependent** and computed at query time.

## 7.3 PageRank

PageRank (Brin and Page, 1998) — the basis of Google ranking. A page is important if important pages link to it. It models a **random surfer** who follows a random out-link with probability d (damping factor, usually 0.85) and jumps to a random page with probability 1 − d.

$$PR(p) = \frac{1 - d}{N} + d \sum_{q \to p} \frac{PR(q)}{L(q)}$$

where L(q) = number of out-links of q and N = number of pages. (Many Indian textbooks write the un-normalised form $PR(p) = (1-d) + d\sum PR(q)/L(q)$; its values are just N times larger and give the **same ranking**.)

Compute iteratively from equal starting values until values stop changing. **Dangling pages** (no out-links) are treated as linking to all pages; **rank sinks** (cycles with no out-links) are handled by the (1 − d) teleport term.

| PageRank | HITS |
|---|---|
| one score per page | two scores (hub and authority) |
| query-independent, computed offline for the whole web | query-dependent, computed at query time on a small subgraph |
| random-surfer model with damping | mutual reinforcement of hubs and authorities |
| harder to spam | easier to spam (add links on your own hub page) |

### Worked example 7.1 — PageRank (d = 0.85)

Links: A → B, A → C, B → C, C → A, D → C. N = 4. Out-degrees: L(A) = 2, L(B) = 1, L(C) = 1, L(D) = 1.

Equations:
- $PR(A) = 0.0375 + 0.85\,PR(C)$
- $PR(B) = 0.0375 + 0.85\,PR(A)/2$
- $PR(C) = 0.0375 + 0.85\,[PR(A)/2 + PR(B) + PR(D)]$
- $PR(D) = 0.0375$ (no in-links)

| Iteration | A | B | C | D |
|---|---|---|---|---|
| 0 | 0.25 | 0.25 | 0.25 | 0.25 |
| 1 | 0.2500 | 0.1437 | 0.5687 | 0.0375 |
| 2 | 0.5209 | 0.1437 | 0.2978 | 0.0375 |
| 3 | 0.2906 | 0.2589 | 0.4130 | 0.0375 |
| … converged | **0.3725** | **0.1958** | **0.3941** | **0.0375** |

Ranking: **C > A > B > D**. The values sum to 1. (Iteration 1, for A: $0.0375 + 0.85 \times 0.25 = 0.25$; for C: $0.0375 + 0.85(0.125 + 0.25 + 0.25) = 0.5687$.)

In the un-normalised form the converged values are A = 1.490, B = 0.783, C = 1.577, D = 0.15 (four times the above).

### Worked example 7.2 — HITS on the same graph

Start with all hub and authority scores = 1; each step: authority update, normalise to unit length, hub update, normalise.

Iteration 1: a = (A 0.302, B 0.302, C 0.905, D 0) — C is pointed to by A, B and D; h = (A 0.676, B 0.507, C 0.169, D 0.507).
After convergence: **authority** A 0, B 0.383, **C 0.924**, D 0; **hub** **A 0.707**, B 0.5, C 0, D 0.5.
Best authority = **C**; best hub = **A** (it points to both B and C).

## 7.4 Data mining applications

- **Financial data analysis:** loan payment prediction, credit policy, money-laundering detection.
- **Retail:** sales trends, customer retention, recommendation, market-basket analysis.
- **Telecommunications:** fraud patterns, churn, multidimensional analysis of call data.
- **Biological / medical data:** gene sequence analysis, disease diagnosis, drug discovery.
- **Intrusion detection** and cyber-security: anomaly detection in network traffic.
- **Science and engineering, education, agriculture, e-governance.**

## 7.5 Information privacy, security and social impacts

**Privacy concerns:** mining can reveal sensitive personal information (health, location, purchase habits, political views) and link records across sources to re-identify people.

**Privacy-preserving data mining (PPDM) methods:**
- **Randomisation / perturbation:** add noise to values; reconstruct the distribution, not individual values.
- **k-anonymity:** generalise or suppress quasi-identifiers (age, ZIP, gender) so each record is indistinguishable from at least k−1 others; **l-diversity** adds variety of sensitive values in each group.
- **Data swapping, aggregation, suppression.**
- **Distributed / secure multi-party computation:** mine across parties without sharing raw data.
- **Differential privacy:** add calibrated noise so the result barely changes whether or not one person is in the data.

**Security measures:** access control, encryption, auditing, data minimisation, purpose limitation, informed consent (e.g., India's Digital Personal Data Protection Act, 2023; the EU GDPR).

**Social impacts:**
- *Positive:* better products and services, fraud prevention, medical advances, personalised education.
- *Negative:* loss of privacy, surveillance, discrimination (biased models in credit or hiring), filter bubbles, misuse of profiles for manipulation.
- Mining should be **transparent, fair and accountable**: explain decisions, test for bias, keep humans in the loop.

---

## Quick revision box

- Content (page data) / Structure (links) / Usage (logs).
- HITS: authority = Σ hubs pointing in; hub = Σ authorities pointed to; normalise; query-dependent.
- PageRank: $PR(p) = (1-d)/N + d\sum PR(q)/L(q)$, d = 0.85; query-independent; random surfer.
- Usage mining steps: preprocessing → pattern discovery → pattern analysis.
- Privacy: randomisation, k-anonymity, l-diversity, SMC, differential privacy.

➡️ Practice: [questions.md](questions.md)
