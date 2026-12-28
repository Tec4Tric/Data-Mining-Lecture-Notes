# Unit 7 — Practice questions with solutions

Checked by [`scripts/unit07_web_mining.py`](../../scripts/unit07_web_mining.py). **[PYQ]** = from a real past paper.

## A. Multiple choice

1. **[PYQ WBUT 2013-14]** Mining web log records to discover user access patterns is (a) web content mining (b) web usage mining (c) web structure mining (d) web search mining — **(b).**
2. Web usage mining works mainly on (a) page text (b) hyperlinks (c) server/browser logs (d) images — **(c).**
3. PageRank was introduced by (a) Kleinberg (b) Brin and Page (c) Agrawal (d) Quinlan — **(b).**
4. HITS gives each page (a) one score (b) a hub and an authority score (c) a class label (d) a cluster id — **(b).**
5. The usual PageRank damping factor is (a) 0.15 (b) 0.5 (c) 0.85 (d) 1 — **(c).**
6. Which is query-independent? (a) HITS (b) PageRank (c) both (d) neither — **(b).**
7. k-anonymity protects privacy by (a) encryption (b) generalising quasi-identifiers so each record matches at least k−1 others (c) deleting all data (d) adding random links — **(b).**

## B. Short answer

**Q1 [PYQ GCECT 2016-17, Q9] Differentiate web usage, web structure and web content mining.** Table in §7.1.

**Q2 [PYQ WBUT 2009] Explain web mining and compare it with data mining.** §7.1, "Web mining vs data mining".

**Q3 [PYQ GCECT 2016-17, Q9] Explain PageRank.** Formula, random-surfer model, damping factor, iterative computation, dangling pages, query independence (§7.3), plus a small example.

**Q4 [PYQ WBUT 2009] Short note: web mining.** Definition, three types with one example each, two applications (search ranking, recommendation).

**Q5 [PYQ WBUT 2013-14, Q9(a)] How can the web be a data source for a warehouse? Why is security a major concern for a web-enabled warehouse?**
The web provides external data (market prices, competitor information, social-media opinion, government statistics, click-stream data from the company's own site) that can be extracted, cleaned and loaded like any other source. Clickstream logs feed a "data webhouse". Security is a major concern because a web-enabled warehouse is reachable over the public internet: it needs authentication and authorisation for many remote users, encryption of data in transit, protection against intrusion and denial-of-service, firewalls, and auditing — and it often holds sensitive customer data whose leakage causes legal and reputational damage.

**Q6 [PYQ WBUT 2013-14, Q11(d)] Short note: web-enabled data warehouse.** A warehouse whose information is delivered through web browsers (intranet/extranet/internet), and which may also store web data (clickstreams). Features: browser-based OLAP/reporting, wide user access at low cost, needs a web server/application layer between the warehouse and users, strong security, scalable to many concurrent users.

**Q7 Compare PageRank and HITS.** Table in §7.3.

**Q8 Privacy-preserving data mining: name and explain three methods.** §7.5.

**Q9 Social impacts of data mining.** §7.5.

## C. Numericals

**P1. PageRank** for A → B, A → C, B → C, C → A, D → C with d = 0.85: iteration 1 gives A 0.25, B 0.1437, C 0.5687, D 0.0375; converged A 0.3725, B 0.1958, C 0.3941, D 0.0375 (worked example 7.1). Ranking C > A > B > D.

**P2. HITS** on the same graph: best authority C, best hub A (worked example 7.2).

**P3. Un-normalised PageRank** $PR = (1-d) + d\sum PR(q)/L(q)$ starting from 1: iteration 1 gives A 1.0, B 0.575, C 2.275, D 0.15; converged A 1.490, B 0.783, C 1.577, D 0.15.
