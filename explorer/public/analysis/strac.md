# Strac — Investment Memo

**Batch:** W22 | **Stage:** Growth | **Location:** Seattle, WA | **Team:** 8
**Tagline:** Data Discovery, DLP, DSPM for SaaS, Cloud, Gen AI & Endpoints
**Website:** strac.io

---

## 1. Industry Reality and Underlying Pain

Enterprise data is sprawling across dozens of SaaS applications, cloud environments, and now AI tools — and the security and compliance teams responsible for controlling that data have almost no visibility into where sensitive data actually lives. A company might have PII scattered across Slack messages, Google Drive files, Zendesk tickets, Jira comments, Salesforce records, and employee laptops — with no systematic way to know what is there, who can access it, or whether it is being handled in compliance with GDPR, HIPAA, PCI DSS, or SOC 2 requirements.

The traditional approach — Data Loss Prevention (DLP) — was designed for the era of on-premise email and VPNs. Legacy DLP vendors (Symantec, McAfee, Forcepoint) built agent-heavy, network-centric systems that require extensive deployment, produce enormous false positive rates, and have essentially no coverage for modern SaaS tools.

The newer category — Data Security Posture Management (DSPM) — emerged to address cloud and SaaS data specifically, but most DSPM vendors focus on structured data in cloud databases and struggle with the unstructured text and document data that flows through SaaS tools. The gap is: who protects the PII in a Slack message, the SSN in a Zendesk ticket, the credit card number in an email body, or the source code snippet pasted into ChatGPT?

The GenAI dimension has added urgency. Employees are routinely pasting customer data, internal financial information, and proprietary code into ChatGPT, Claude, and Gemini. Organizations lack both visibility into what is being shared and the controls to prevent sensitive data from reaching third-party AI models. This is a new, fast-growing attack surface that legacy DLP cannot address.

---

## 2. Why This Problem Deserves a Company Now

Three developments have accelerated enterprise urgency since Strac's W22 founding:

First, the explosion of GenAI adoption has created a new class of shadow AI risk. Before ChatGPT's mass adoption in 2023, the risk of employees exfiltrating data via AI tools was theoretical. It is now routine and documented. Every enterprise with employees using public AI tools needs a control layer — and none of the legacy DLP vendors have credible GenAI coverage.

Second, regulatory pressure has intensified. GDPR enforcement actions have grown significantly in fine size and frequency. HIPAA violations are receiving higher scrutiny. State-level US privacy laws (CCPA, CPRA, and equivalents) have multiplied, creating a compliance patchwork that requires continuous data monitoring rather than point-in-time audits.

Third, MCP (Model Context Protocol) adoption by AI agents has created an entirely new attack surface: AI agents pulling documents, database records, and messages through MCP tool calls frequently encounter and pass through sensitive data as a side effect of their primary task. Strac is explicitly building MCP DLP — a category that did not exist 12 months ago.

---

## 3. What Customers Did Before

Before Strac, enterprises managing sensitive data in SaaS and cloud environments relied on:

- **Legacy DLP platforms** (Symantec DLP, McAfee Total Protection for DLP): High deployment cost, high false positive rate, near-zero SaaS coverage.
- **Manual compliance reviews**: Periodic audits where humans sample SaaS data for sensitive content. Non-scalable, point-in-time, and inevitably incomplete.
- **Native SaaS controls**: No unified view across tools and no content-level scanning for sensitive data types.
- **CASB solutions** (Netskope, Zscaler): Network-level visibility into which SaaS tools are being accessed, but limited content-level scanning.
- **SIEM and log analysis** (Splunk, Sumo Logic): After-the-fact detection of anomalous access patterns; not prevention-oriented.
- **Nothing**: Many companies in the $10M-$500M revenue range have no systematic SaaS data protection at all.

Customer testimonials confirm the status quo problem: Trivium had communication channels with no redaction capability; Seis had customer support conversations where sensitive data was submitted without their request or control; Zeta needed to handle SSNs without their engineering team directly touching them.

---

## 4. Product Mechanics

Strac's platform operates across five interconnected capabilities:

**1. Data Discovery and Classification:** Continuous scanning of SaaS apps (Slack, Gmail, Google Drive, Zendesk, Jira, Notion, Salesforce, etc.), cloud environments (AWS, Azure, GCP), and endpoints (Mac) using ML and OCR models. Handles structured text, unstructured documents (PDF, DOCX, JPEG, PNG, ZIP), and LLM prompts.

**2. DSPM (Data Security Posture Management):** After discovering sensitive data, automated remediation: revoke public/external sharing, apply classification labels, redact or mask sensitive fields, alert/block/delete data.

**3. DLP (Data Loss Prevention):** Prevention layer across SaaS, GenAI tools, browsers, and endpoints. Blocks PII, source code, credentials, and confidential data from being submitted to ChatGPT, Claude, Gemini, and similar tools.

**4. MCP Data Security (newest capability):** Intercepts MCP tool call responses to redact sensitive content before it reaches AI agents. Logs every MCP tool call. Discovers shadow MCP servers and detects prompt injection patterns.

**5. Endpoint Data Lineage:** Tracks corporate file origins and maintains lineage when files are renamed, copied, or edited. Blocks exfiltration to unauthorized destinations based on file origin rather than just content.

Deployment is described as agentless for SaaS integrations (API-based, no software installation) and integration takes minutes — a critical competitive claim given that legacy DLP deployments historically take months.

---

## 5. Key Wedge and Differentiation

**Breadth of integrations with production-ready depth**: Strac claims 40+ integrations across SaaS, cloud, GenAI, browser, and endpoints. Building and maintaining production-quality integrations at this breadth is an engineering moat.

**Agentless SaaS approach**: Legacy DLP required deploying agents on every endpoint and configuring network proxies. Strac's API-first approach dramatically lowers deployment friction. Customer testimonials explicitly reference integrations completing in a few minutes vs. months for legacy tools.

**GenAI and MCP coverage**: Strac appears to be one of the earliest purpose-built solutions for DLP across GenAI tools and MCP servers. First-mover advantage in a category where enterprise demand is accelerating rapidly.

**Founder depth**: Aatish Mandelecha's 11 years at Amazon building payments infrastructure and payment secure zone on AWS gives him direct experience with handling sensitive data at enterprise scale with rigorous security controls.

**Zero Data architecture**: The tokenization and proxy API approach means customers do not need to touch raw sensitive data — a meaningful trust signal for financial services customers.

---

## 6. Customer Profile

**Named customers (from testimonials):** UiPath (enterprise software, $1B+ ARR), Databricks (data platform, $10B+ ARR), thredUP (e-commerce), B Capital (VC firm), Crypto.com (crypto exchange).

**Target customer profile:**
- Enterprises and scale-ups in regulated industries: fintech, healthtech, legal tech, e-commerce
- Companies using GenAI tools at scale and needing governance controls
- Companies undergoing SOC 2, ISO 27001, PCI, or HIPAA audits where data discovery is a requirement
- Companies with significant customer support operations (Zendesk, Intercom, Slack) where sensitive data is submitted by customers without the company's control

The 6 open job postings suggest the company is growing and has the revenue to support hiring.

---

## 7. Business Model and Pricing

No pricing is publicly listed. Based on customer profile and competitive market:

- **Enterprise SaaS subscription**: Annual contracts, likely $50K-$500K ACV depending on company size and integration scope
- **Pricing dimensions**: Likely based on number of integrations enabled, data volume scanned, or number of users/endpoints covered
- **Module pricing**: Customers may purchase DSPM, DLP, GenAI DLP, or endpoint protection as separate modules with incremental pricing

The $3.5M seed round (July 2022, per GeekWire) was raised 4+ years ago. Given named customers of the caliber of Databricks and UiPath, the company likely has meaningful ARR, though whether the growth rate justifies the team size of 8 is the key unknown.

---

## 8. Competitive Landscape

**Legacy DLP vendors (losing share):**
- **Symantec DLP** (Broadcom): Market leader in legacy DLP but losing relevance as SaaS-native solutions emerge. Expensive, complex, agent-heavy.
- **Microsoft Purview**: Integrated with Microsoft 365, strong in Microsoft ecosystem, limited outside it. Growing through enterprise bundling.
- **Forcepoint, McAfee (Trellix)**: Similar legacy positioning.

**Cloud/SaaS-native DSPM:**
- **Securiti.ai**: Broad data security platform with strong DSPM; well-funded (Series C+).
- **Varonis**: Data security platform; public company ($5B+ market cap). Moving into cloud/SaaS.
- **Cyera, Sentra**: Purpose-built cloud DSPM; Cyera raised $300M at $1.4B valuation.

**GenAI DLP (emerging):**
- **LayerX Security**: Browser security with GenAI DLP; Series B funded.
- **Nightfall AI**: Cloud DLP with GenAI coverage; Series B funded. Direct competitor.
- **Metomic**: SaaS DLP focused; smaller.

The competitive landscape is heavily funded. Strac's differentiation is breadth of integrations (40+), agentless deployment simplicity, and early MCP/GenAI coverage. The risk is that larger players add similar capabilities faster than Strac can grow revenue.

---

## 9. Expansion Path

**Phase 1 (current):** SaaS DLP + DSPM for mid-market and enterprise. 40+ integrations. US-focused.

**Phase 2:** GenAI DLP and MCP security — the fastest-growing new segment. Already in product; the expansion is sales and marketing investment against this category.

**Phase 3:** Endpoint expansion beyond Mac (Windows support, mobile device management integration).

**Phase 4:** Data governance and compliance automation — automated regulatory reporting for GDPR, HIPAA, PCI, SOC 2.

**Phase 5:** International expansion — GDPR compliance requirements create strong demand in EU markets. UK, Germany, France are obvious targets.

**Strategic exit path:** Strac is a natural acquisition target for Palo Alto Networks, CrowdStrike, Zscaler, Varonis, or Microsoft that want to add SaaS DLP and GenAI governance to their portfolios.

---

## 10. What Is Missing from Public Data

- **ARR and growth rate**: Four years post-YC, the revenue trajectory is the most important missing data point. Are they at $1M, $5M, or $20M ARR?
- **Second founder status**: The description mentions a team but only Aatish appears in the YC founder listing.
- **Fundraising history beyond seed**: The $3.5M seed is disclosed; subsequent rounds are not.
- **Customer churn rate**: What is Strac's net revenue retention?
- **Accuracy metrics**: What are false positive and false negative rates across data types? False positives in DLP create significant employee friction.
- **Win rate against Nightfall and Cyera**: These are direct well-funded competitors.
- **MCP integration traction**: The MCP security capability appears very new. How many enterprise customers have activated MCP monitoring?

---

## 11. Founder Interview Questions

1. You are 4+ years post-YC with enterprise customers including Databricks and UiPath. What is your current ARR and net revenue retention? Are you growing at a rate that justifies a new round, or have you been building toward profitability?

2. Cyera raised $300M at a $1.4B valuation and Nightfall has raised $100M+ — both direct competitors. When Strac competes in an enterprise evaluation against one of these well-funded companies, what is the win rate and what is the most common deciding factor when you win?

3. Your agentless, API-first architecture is a key differentiation against legacy DLP. But for GenAI DLP and browser protection, you do need client-side components. How does this create complexity in your deployment model, and does it affect your minutes to integrate claim for those surfaces?

4. The MCP data security capability appears to be one of the earliest purpose-built solutions in this space. How many enterprise customers have activated MCP monitoring today, and what did the first MCP security incident look like — what sensitive data was flowing through MCP tool calls that the customer did not expect?

5. Your founder bio highlights 11 years at Amazon building payments infrastructure. What is the single most important thing you learned about enterprise security architecture at Amazon that shapes Strac's product decisions in ways that competitors without that background would miss?

6. False positive rates in DLP are historically a significant source of customer frustration — blocking legitimate content damages productivity and erodes trust. What is your false positive rate across major data types, and how do customers tune policies to balance security and usability?

7. Microsoft Purview is increasingly bundled into Microsoft 365 E5 licenses at no additional cost. For companies deep in the Microsoft ecosystem, this creates a good enough for free dynamic. How do you position against Purview, and which customer segments are most resistant to the Purview bundling argument?

8. You have 40+ integrations. Maintaining production-quality integrations with SaaS tools that frequently change their APIs is an ongoing engineering burden. What is the maintenance cost of your integration layer as a percentage of engineering resources, and how have API changes broken your integrations in production?

9. Several of your named customers (Crypto.com, thredUP, B Capital) span very different regulatory environments. How does Strac's classification and policy engine accommodate the different sensitive data types and remediation requirements across fintech, e-commerce, and investment management?

10. Strac would be a logical acquisition for Palo Alto Networks, CrowdStrike, Zscaler, or Varonis — all of whom want to add SaaS DLP and GenAI governance. Have you had inbound acquisition conversations, and is building toward acquisition or toward independent scale your primary strategic intent?
