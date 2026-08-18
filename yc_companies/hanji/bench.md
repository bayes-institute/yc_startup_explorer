# Document Parsing Accuracy Benchmark · Hanji

**URL:** https://hanji.dev/bench
**Description:** 400 pages from public datasets and public documents, human-verified region by region and run through 7 providers across seven document types.

---

## Document parsing
accuracy benchmark

400 pages from public datasets and documents, human-verified region by region and run through 7 providers across seven document types.

### Full results

Hanji leads two of four columns. Means with 95% confidence intervals, sorted by text accuracy.

### By document type

Grounded accuracy by document type. Hanji holds the highest floor in the field: even its weakest type scores 86.6%, while every other provider drops below that on at least one type. Specialists edge ahead on individual cuts; none stays this consistent across all seven.

#### GROUNDED ACCURACY · TABLES & FINANCIAL

#### THE PAGES · 65 DOCUMENTS · 536 VERIFIED REGIONS

Financial table · sec10k_aapl_p0044__p0001 · 6 regions
Financial table · sec10k_aapl_p0047__p0001 · 7 regions
Financial table · sec10k_aapl_p0065__p0001 · 2 regions
Financial table · sec10k_aapl_p0079__p0001 · 4 regions
Financial table · sec10k_aapl_p0082__p0001 · 2 regions
Financial table · sec10k_aapl_p0088__p0001 · 5 regions
Financial table · sec10k_aapl_p0090__p0001 · 7 regions
+58 more pages
in this cut

### What we measured

Four metrics, each with its scoring rule. Every score is a document‑level mean with a bootstrap confidence interval.

#### Grounded accuracy

#### Text accuracy

#### Word-overlap F1

#### Layout IoU

#### METHODOLOGY

All 400 pages span seven document types: forms & invoices, tables & financial, multi-column, multilingual, image-heavy, presentations, and scanned & degraded. They are drawn from public OCR datasets (CORD, SROIE), arXiv pages, lecture slides, SEC 10-K filings, and synthetic multilingual renders. Every page was human-verified region by region against its source. Each score is a document-level mean with a 95% confidence interval from bootstrap resampling over pages. Test pages are held out from training.

### Speed and coverage at scale

The larger consensus benchmark asks a different question: across 156 business PDFs and 13,671 pages, who stays fast while remaining competitive with the provider-agreement reference? Corpus mix: financial reports, compliance audits, legal contracts, healthcare and insurance packets, government forms, technical specs, manuals, slides, image-heavy pages, multilingual docs, and scanned/OCR cases.

### Show us where it breaks

---
## Images

![Financial table · sec10k_aapl_p0044__p0001, gold benchmark page](images/02_sec10k_aapl_p0044__p0001.png)
![image](images/03_hanji-mark.png)
![image](images/04_hanji-mark.png)
![image](images/05_hanji-mark.png)
![Financial table · sec10k_aapl_p0047__p0001, gold benchmark page](images/06_sec10k_aapl_p0047__p0001.png)
![Financial table · sec10k_aapl_p0065__p0001, gold benchmark page](images/07_sec10k_aapl_p0065__p0001.png)
![Financial table · sec10k_aapl_p0079__p0001, gold benchmark page](images/08_sec10k_aapl_p0079__p0001.png)
