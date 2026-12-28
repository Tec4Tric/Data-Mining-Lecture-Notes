# Previous-year questions (PYQ) with solutions

This folder has every past question paper we could find on public sites for this subject, solved in full. **Nothing here is invented and presented as a university question.** Practice questions written by us are in each unit's `questions.md` and are clearly marked as practice.

## Which papers match CS505?

CS505 (Data Mining) is the BCREC syllabus. The matching MAKAUT/WBUT university papers are **Data Warehousing and Data Mining**, which has had several codes over the years:

| Code | Programme | Years |
|---|---|---|
| IT-802A | B.Tech IT, Sem 8 | 2009–2011 |
| CS-704C / IT-704C | B.Tech CSE / IT, Sem 7 | 2013-14 onwards |
| PEC-IT602B | B.Tech CSE / IT, Sem 6 (current MAKAUT code) | 2021 onwards |

The old papers lean more on data warehousing; CS505 puts more weight on mining algorithms and adds big data (Unit 8), which no old paper covers.

## Papers in this folder

| Paper | Year | Completeness | Numericals | Solutions |
|---|---|---|---|---|
| **MAKAUT PEC-IT602B (CSE/IT, Sem 6) — current code** | 2024 | full paper; marks per question not visible, 3 items damaged in the source | none (all theory) | [2024_MAKAUT_PEC-IT602B.md](2024_MAKAUT_PEC-IT602B.md) |
| WBUT CS-704C (CSE, Sem 7) | 2013-14 | full paper | Apriori (Q9b) | [2013-14_WBUT_CS-704C.md](2013-14_WBUT_CS-704C.md) |
| WBUT IT-704C (IT, Sem 7) | 2013-14 | only MCQs i–iii readable | — | end of [2013-14_WBUT_CS-704C.md](2013-14_WBUT_CS-704C.md#companion-paper-wbut-it-704c-2013-14-it-branch--group-a-items-iiii-only) |
| GCECT PE(IT)701A *(autonomous college under MAKAUT; college paper, not university)* | 2016-17 | full paper (MCQ options not readable) | Apriori 10×8, k-medoids, binning, k-means, multi-feature cube | [2016-17_GCECT_PE-IT-701A.md](2016-17_GCECT_PE-IT-701A.md) |
| WBUT B.Tech IT DWDM | 2011 | partial | Apriori, dendrogram, BIRCH CF | [2011_WBUT_IT_DWDM.md](2011_WBUT_IT_DWDM.md) |
| WBUT IT-802A (supplementary) | 2011 | partial | — | [2009-2011_WBUT_IT-802A.md](2009-2011_WBUT_IT-802A.md#c-it-802a-2011-separate-supplementary) |
| WBUT IT-802A | 2010 | partial | — | [2009-2011_WBUT_IT-802A.md](2009-2011_WBUT_IT-802A.md#b-it-802a-2010) |
| WBUT IT-802A | April 2009 | partial | — | [2009-2011_WBUT_IT-802A.md](2009-2011_WBUT_IT-802A.md#a-it-802a-april-2009) |

**Count:** 8 papers — 7 university (WBUT/MAKAUT) papers and 1 MAKAUT-affiliated college paper. 3 are complete, 5 are partial.

### Errors found in the printed papers

1. **WBUT IT 2011, Q10(b):** the clustering feature CF1 = (2, 8, 18) is impossible (two numbers adding to 8 cannot have a sum of squares of 18; the radius comes out as √−7). Solved with CF1 = (2, 8, 34) and the error explained.
2. **WBUT IT 2011, Q9(a):** the minimum support and confidence are not legible in the source; solved with the standard textbook values for this data set (30%, 50%) and marked as an assumption.
3. **WBUT CS-704C 2013-14, Q9(b):** min support 0.2 on 5 transactions means a count of 1, so every itemset that appears at all is frequent (15 itemsets, 20 strong rules). This is correct, just unusual — students should not "fix" it.

### Not included — please add if you have them

The **PEC-IT602B 2024** paper is now included (from a Studocu upload). Other **PEC-IT602B** papers (2022, 2023 and later) are listed on makaut.com and paper.erudition.co.in, but those sites do not allow automated reading, and no other public copy could be found (searched on 28 Dec 2026: Studocu, Scribd, askfilo, mywbut, Google). If you have these PDFs, add them to this folder and solve them in the same format (the answer-checking scripts in the `checks/` folder can be reused).

## Sources

- MAKAUT PEC-IT602B 2024: <https://www.studocu.com/in/document/siliguri-institute-of-technology/btech-computer-science/btech-cse-it-6th-sem-data-warehousing-data-mining-pec-it602b-2024-exam/128525247>
- WBUT CS-704C 2013-14: <https://bengalstudents.com/sites/default/files/2017-11/user8918/blog_entry_attachments/%5BCS-704C%5D%20DATA%20WAREHOUSING%20AND%20DATA%20MINING%5B2013-14%5D.pdf>
- WBUT IT-704C 2013-14: <https://www.bengalstudents.com/content/questionpapercontent/wbut-2013-data-warehousing-and-0>
- GCECT PE(IT)701A 2016-17: <https://www.gcect.ac.in/download/previous-question-papers/2016-PE(IT)701A-Data-warehouse-Data-Mining.pdf>
- WBUT IT 2011: <https://www.studocu.com/in/document/maulana-abul-kalam-azad-university-of-technology/data-warehousing-and-data-mining/cs-btech-it-2011-data-warehousing-data-mining-pyq-paper/129041766>
- WBUT IT-802A 2011 (supplementary): <https://www.studocu.com/in/document/maulana-abul-kalam-azad-university-of-technology/data-warehousing-and-data-mining/data-warehousing-and-data-mining-pyq-2011-previous-year-questions/129041757>
- WBUT IT-802A 2010: <https://www.studocu.com/in/document/maulana-abul-kalam-azad-university-of-technology/data-warehousing-and-data-mining/data-warehousing-and-data-mining-pyq-2010-full-marks-70/129041762>
- WBUT IT-802A 2009: <https://www.studocu.com/in/document/maulana-abul-kalam-azad-university-of-technology/data-warehousing-and-data-mining/data-warehousing-data-mining-it-sem-8-pyq-april-2009/129041764>

Question wording in these pages is a close paraphrase of the printed papers; options, data tables and marks are reproduced as printed. All numerical answers were recomputed and checked by computer.

## How to write PYQ answers in the exam

- **Numericals:** state the threshold as a count first ("min support 20% of 10 = 2"), show every C_k and L_k table, and mark pruned candidates with the reason.
- **Clustering:** say which distance you use and which initial centres you chose.
- **Theory (5 marks):** definition → 3–5 points or a comparison table → one example or diagram.
- **Theory (15 marks):** split by the sub-parts; give each sub-part marks-proportional space; always draw a diagram for architectures and schemas.
