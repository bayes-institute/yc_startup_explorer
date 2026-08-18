# Fintelite - Investment Memo

**Batch:** YC W22
**Founded:** 2021
**Stage:** Series A / Growth
**Team Size:** 20
**Location:** Singapore
**Website:** http://www.fintelite.ai
**YC Profile:** https://www.ycombinator.com/companies/fintelite
**Formerly:** Sribuu (personal finance, DeFi wallet)

---

## 1. Executive Summary

Fintelite is an AI-powered lending infrastructure company that provides bank statement analysis and transaction data enrichment to lenders across Southeast Asia. The platform enables lenders to automate loan underwriting, reduce fraud, accelerate approval decisions, and optimize risk management through AI analysis of borrower financial data. At 20 people and with named enterprise customers (ANZ, BCA subsidiary BlubyBCA, KoinWorks, Qazwa), Fintelite is the most mature company in this memo set. The company pivoted from Sribuu, a consumer personal finance and DeFi application, to a B2B lending infrastructure thesis -- a substantial strategic shift that has generated real enterprise traction. The primary risks are pivot credibility, competitive intensity in Southeast Asian fintech infrastructure, and the website accessibility issue suggesting possible operational uncertainty. Recommendation: diligence enterprise customer references and cohort unit economics before committing.

---

## 2. Company Overview

Fintelite operates as a B2B AI platform for lenders across Southeast Asia, with particular traction in Indonesia. The core product set includes:

- **Bank statement analysis:** Automated ingestion and analysis of borrower bank statements to extract cash flow patterns, income verification, and spending behavior
- **Transaction data enrichment:** Classification and enrichment of raw transaction records to build a holistic borrower financial profile
- **Fraud detection:** Identification of suspicious patterns in financial documents and transaction histories to flag fraudulent applications before approval
- **Loan processing automation:** No-code OCR and rule-based automation for loan underwriting, insurance, and back-office operations

The company was formerly Sribuu, a personal finance app and DeFi wallet targeting Indonesian retail consumers. The pivot to lending infrastructure leverages machine learning work done in the consumer context but applies it to a B2B enterprise buyer with dramatically different economics.

---

## 3. Problem

Lending in Southeast Asia -- particularly in Indonesia, one of the world's largest underbanked markets -- faces a fundamental data problem. Traditional credit scoring infrastructure (credit bureaus, FICO-equivalent scores) is underdeveloped or nonexistent for large segments of the population. Lenders rely on manual bank statement review, which is slow (days to weeks for underwriting), error-prone, and unable to detect sophisticated fraud. The result: (a) creditworthy borrowers denied or delayed because lenders cannot efficiently assess risk, and (b) fraudulent applications slipping through manual review, generating credit losses. Both problems are solvable with AI-powered analysis of the financial data that does exist -- bank statements and transaction records -- but most regional lenders lack the technical capability to build this in-house.

---

## 4. Solution

Fintelite provides lenders with an API-accessible AI layer that:

- Automatically parses and analyzes bank statements (PDFs, scanned images) using OCR and machine learning to extract structured financial data
- Enriches raw transaction data with merchant classification, spending category labels, and anomaly flags
- Identifies fraud indicators including forged documents, unusual transaction patterns, and inconsistencies between stated income and actual cash flows
- Generates underwriting-ready risk summaries that lenders use to make faster, more accurate credit decisions

The no-code configuration and API-first architecture allow lenders to deploy Fintelite without custom engineering, lowering integration friction and accelerating time-to-value.

Stated customer outcomes:
- BlubyBCA (BCA subsidiary) and ANZ: 15% efficiency improvement
- Qazwa and KoinWorks: 10x faster loan processing, 25% cost reduction

---

## 5. Market Opportunity

Southeast Asia's lending market is one of the most dynamic in the world, driven by rapidly expanding digital financial services, large underbanked populations, and governments actively promoting financial inclusion. Indonesia alone has a credit gap estimated at hundreds of billions of dollars. Digital lenders -- P2P lending platforms, buy-now-pay-later providers, digital banks -- are growing rapidly but lack the underwriting infrastructure to serve this demand safely and profitably.

The addressable market for lending automation and risk infrastructure in Southeast Asia is estimated at $1-3B in annual software and services spend, growing as the digital lending market itself expands. Fintelite's API-first model means revenue scales with loan volume, creating natural alignment with customer growth.

---

## 6. Business Model

Fintelite likely operates on a combination of:

- **API call pricing:** Revenue per bank statement analyzed or per transaction enriched, creating a volume-linked revenue model that scales with customer lending activity
- **SaaS subscription:** Monthly or annual access fees for platform access, particularly for the no-code rule-based automation layer
- **Enterprise contracts:** Custom agreements with large lenders (e.g., ANZ) that may include minimum volume commitments and support SLAs

The volume-linked model is attractive: as customers' loan books grow, Fintelite's revenue grows automatically without additional sales effort. Deep embedding into lenders' underwriting workflows creates high switching costs and should produce strong NRR.

---

## 7. Competitive Landscape

Fintelite operates in a regional B2B fintech infrastructure market with both global and local competitors:

**Global alternatives:** Plaid and MX provide bank data aggregation in the US but have limited Southeast Asian coverage. Scienaptic and Provenir offer credit underwriting AI globally but with limited regional customization.

**Regional competitors:** In Indonesia and Southeast Asia, companies like Ayoconnect (open banking), Brick (financial data API), and CredoLab (alternative credit scoring) compete for lending infrastructure budget. CredoLab in particular is a close analogue -- credit scoring using alternative data for underbanked populations.

**In-house build:** Large banks and sophisticated digital lenders may build their own bank statement analysis tools. The competitive risk is that as lenders scale, the build-vs-buy calculus shifts.

Fintelite's advantages: regional data depth (Indonesian bank statement formats, transaction patterns, and fraud schemes require local training data), named enterprise customer references, and a 4+ year head start in building ML models on regional financial data.

---

## 8. Traction and Milestones

Fintelite is the most traction-rich company in this memo set:

- **Named enterprise customers:** BlubyBCA (BCA subsidiary), ANZ, Qazwa, KoinWorks -- credible institutional references, not development partners
- **Measurable outcomes:** 15% efficiency improvement (ANZ/BlubyBCA), 10x loan processing speed and 25% cost reduction (Qazwa/KoinWorks)
- **Team of 20:** Meaningful operational scale for a company at this stage
- **4+ years of operation:** Model training data accumulated since 2021 through at least one consumer finance product

Key additional indicators to validate:
- ARR and growth trajectory
- Number of active lender customers beyond named references
- API call volumes and trends
- Gross margin and path to profitability
- Churn rate among enterprise customers

---

## 9. Team

**Nadia Amalia (CEO and Co-Founder)**
Nadia brings an unusual combination of financial markets credibility, community-building scale, and entrepreneurial track record. Former investment analyst at Deutsche Bank (institutional finance credibility), MIT Master's degree in Finance, and builder of the largest financial literacy community in Indonesia (millions of followers and students -- demonstrates distribution capability and market understanding). The consumer financial literacy background explains the Sribuu origin story and the pivot insight: Nadia understood how underserved Indonesians think about and manage money, which is directly applicable to designing credit risk models for this population.

**Nadia Fadhila (Co-Founder)**
Responsible for digital marketing, B2B lead generation, sales conversion, and CRM. Her background is on the commercial side -- building the go-to-market engine that converted the platform into enterprise revenue. A dedicated co-founder on GTM while the CEO focuses on product and market credibility is a strong organizational structure for an enterprise B2B company.

The team structure suggests a clear division of labor. At 20 people, the company has built meaningful organizational depth beyond the founding team.

---

## 10. Risks

**Pivot credibility:** The shift from Sribuu (consumer DeFi/personal finance) to Fintelite (B2B lending infrastructure) is a substantial pivot. While domain knowledge transfers, the product, customer relationship model, and sales motion are entirely different. Understanding what of Sribuu's work translated versus what was rebuilt from scratch is important.

**Website/operational uncertainty:** Fintelite's website was timing out at time of research (Cloudflare error 522), suggesting possible infrastructure issues or a planned relaunch. For a B2B infrastructure company whose pitch is reliability, website downtime is a yellow flag worth probing.

**Geographic concentration:** Primary traction appears concentrated in Indonesia. Expansion to other Southeast Asian markets (Philippines, Vietnam, Thailand) requires significant localization of data models and regulatory compliance work.

**Regulatory complexity:** Lending infrastructure in Southeast Asia involves navigating complex and rapidly evolving fintech regulations across multiple jurisdictions (OJK in Indonesia, MAS in Singapore). Regulatory changes can affect customer operations and Fintelite's revenue.

**Enterprise dependency:** If a small number of large customers (ANZ, BCA) represent a significant portion of ARR, customer concentration creates revenue risk.

---

## 11. Investment Thesis

Fintelite has the most concrete enterprise traction of the companies in this memo set, with named institutional customers and quantified outcomes. The Southeast Asian lending infrastructure market is large, underserved, and growing. The founding team combines financial markets expertise, massive consumer fintech distribution experience, and enterprise GTM capability. The pivot from Sribuu to Fintelite, while substantial, reflects founders who understood their domain deeply enough to redirect toward a more defensible B2B business model.

The key investment questions are whether ARR growth is accelerating, whether the 20-person team is efficiently deployed, and whether the platform can expand beyond Indonesia into the broader Southeast Asian market. The website accessibility issue and Cloudflare timeout warrant an operational explanation. Subject to satisfactory answers on these points, Fintelite represents a compelling growth-stage investment opportunity in an underinvested regional fintech infrastructure market.

**Overall Rating:** High Conviction, Subject to Diligence -- meaningful traction, strong team, large regional market; pivot history and operational indicators require validation.

---

## Founder Questions

1. **Pivot from Sribuu:** What specific insight or data point made you pivot from Sribuu's consumer personal finance model to Fintelite's B2B lending infrastructure? How much of Sribuu's ML work translated directly to Fintelite's models?

2. **Customer concentration and ARR:** What percentage of your ARR comes from ANZ and BCA-affiliated customers? What is your ARR today and what was the growth rate over the past 12 months?

3. **Model performance benchmarks:** What are the precision and recall rates of your bank statement fraud detection model in production? How do these compare to the manual baseline your customers used before Fintelite?

4. **Website and infrastructure:** Your website was experiencing Cloudflare timeouts at time of our research. What is the status of your infrastructure, and how does this relate (or not) to your production customer-facing API reliability?

5. **Southeast Asia expansion:** Beyond Indonesia, which market are you targeting next and what is the localization effort required -- new training data, new OCR models, regulatory compliance work?

6. **Competitive differentiation from CredoLab and Brick:** When lenders are evaluating Fintelite versus competitors like CredoLab or Brick, what is the primary reason they choose you? Can you point to a specific competitive win?

7. **API economics:** What is your average revenue per bank statement analyzed, and what does the unit economics look like at your current scale? At what volume do you reach gross margin targets?

8. **Enterprise sales cycle:** What is the typical time from first contact to signed contract with an enterprise lender like ANZ? What are the key decision criteria and who are the economic buyers?

9. **Team structure at 20:** How is the 20-person team allocated across engineering, data science, sales, and operations? Where is the most significant hiring gap today?

10. **DeFi and Sribuu legacy:** Are there any legacy obligations, user relationships, or technical debt from the Sribuu consumer product that affect Fintelite's operations or IP ownership today?