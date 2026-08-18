# Rastro — VC Analyst Investment Memo

**YC Batch:** S24 | **Location:** London, UK | **Category:** AI / Product Catalog Automation / Industrial Commerce
**Team:** 3 | **Website:** rastro.ai | **Group Partner:** Tom Blomfield

---

## Industry Reality and Underlying Pain

Product catalog management is one of the most unglamorous and underestimated bottlenecks in physical commerce. Distributors receive product data from hundreds of suppliers, each in their own format — Excel files, PDFs, EDI feeds, email price lists. A new product from a supplier reference sheet must be manually researched, mapped to internal taxonomy, enriched with missing fields (weight, dimensions, certifications), have images sourced or generated, and formatted into the ERP schema before a single sale can occur. Catalog teams of 5-50 people at mid-market distributors take days to weeks per product launch cycle. For distributors whose competitive advantage depends on time-to-market, catalog latency is a direct revenue cost.

## Why This Problem Deserves a Company Now

LLM-powered data extraction has crossed a production threshold for pulling structured specifications from unstructured PDFs, supplier websites, and natural language descriptions. Multimodal image generation enables white-background product images at near-zero marginal cost. Founders Baptiste Cumin (6 years as lead AI engineer on Shopify's 2-billion-SKU catalog) and Augustin Baudoin (Uber Eats enterprise catalog integrations for Europe's largest grocery retailers) bring rare operational knowledge of this problem at scale.

## What Customers Did Before

Manual catalog operations teams; PIM platforms (Akeneo, Plytix, Salsify) that store but don't populate data; data enrichment vendors (Salsify Fulfillment, Syndigo) optimized for brand-to-retailer, not distributor-to-internal-PIM; offshore data entry at $5-15/hour that reduces cost but not cycle time; EDI/B2B platforms (SPS Commerce) that assume structured clean data.

## Product Mechanics

Upload almost nothing — just a supplier reference and a price. Rastro's AI agents pull supplier feeds, PDFs, and websites to extract available product data. Map to customer's internal taxonomy using fuzzy matching. Fill missing fields by pulling from manufacturer websites and product databases. Generate product images if needed. Quality checks on completeness and consistency. Deliver enriched records in the customer's exact schema for their PIM, ERP, or ecommerce platform. Each enriched field cites its source — critical for regulated product categories (electrical components, chemicals) where incorrect specifications create liability.

## Key Wedge and Differentiation

Industrial-grade precision with traceable sourcing: each enriched field cites its source, each generation step is logged. Distributor and manufacturer focus — the upstream receiving 500 supplier feeds — a less-contested segment than the brand-to-retailer incumbents serve. UK/EU data compliance: files processed on AWS in UK/EU, deleted on request, never used to train models — addresses a specific objection from European industrial distributors.

## Customer Profile

Industrial and technical distributors in the UK and EU with $10M-$500M revenue, 5,000-200,000 SKUs, multiple supplier relationships, and a dedicated catalog team. Categories: electrical components, MRO, building materials, HVAC, industrial equipment. Buyer: Head of Product Data, Catalog Manager, or VP Operations.

## Business Model and Pricing

Pricing not disclosed. Likely per-SKU pricing (cost proportional to volume) or platform subscription with volume tiers. Given 3-person team and S24 batch, likely in early revenue with design partners. Sales motion is founder-led with proof-of-concept on real customer data.

## Competitive Landscape

PIM platforms (Akeneo, Salsify) store and distribute but don't solve upstream enrichment — Rastro potentially feeds into these. Syndigo/Salsify Fulfillment is brand-to-retailer, different problem. Offshore BPO teams are the primary status quo competitor. Custom in-house builds exist at large distributors (Grainger, RS Components) — Rastro targets the mid-market below this threshold.

## Expansion Path

Establish 5-10 anchor UK/EU industrial distributor customers; build case studies for a word-of-mouth, relationship-driven vertical. Expand into additional verticals (building materials, food service, medical devices). Add catalog monitoring (alerting when supplier data updates) and supplier portal tooling. US industrial distribution market is significantly larger — requires overcoming Syndigo/Salsify incumbents.

## What Is Missing from Public Data

Customer count and ARR (3-person S24 team, limited revenue data). Enrichment accuracy rates — for industrial products, incorrect specifications (voltage, pressure rating) can cause equipment failure. Percentage of records requiring human correction. Integration ecosystem — which ERPs and PIMs are production-ready. Data sourcing model legal and operational sustainability (web scraping).

## Founder Interview Questions

1. Baptiste, you spent 6 years on Shopify's catalog team managing 2 billion SKUs — what specific lesson from that experience most shaped Rastro's architecture, and what mistake did Shopify's internal tooling make that you're explicitly not repeating?
2. For a typical industrial distributor, what percentage of newly ingested supplier records can Rastro complete entirely without human review, and what does exception handling look like for the remainder?
3. How does Rastro handle situations where manufacturer-published specifications conflict with physical reality — and what liability framework exists for incorrect enrichment data that causes downstream harm?
4. What are the 3-5 ERP and PIM systems your first customers use, and are those integrations fully production-grade or still requiring customer-specific engineering?
5. Who are your first 3-5 paying customers, what are they paying, and how did you win them?
6. Web scraping at scale creates legal (ToS violations) and reliability risks — how is Rastro's data sourcing approach designed to be sustainable?
7. Tom Blomfield is your group partner — what has been his most specific contribution given his background is in banking, not catalog operations?
8. The largest US industrial distributors have internal catalog engineering teams — what revenue size of distributor is your sweet spot today?
9. How do you think about pricing — per SKU, per supplier feed, or platform subscription — and what drove that decision?
10. What would it take to build a defensible data moat — proprietary product data that no competitor can easily replicate — and what is your current strategy for accumulating that asset?
