# Investment Memo: InventoryQuant

**Batch:** Winter 2026 (W26)
**Stage:** Pre-seed / YC
**Location:** San Francisco, CA
**Team Size:** 1
**Website:** https://www.inventoryquant.com
**Analyst:** Internal | Date: August 2026

---

## 1. Executive Summary

InventoryQuant automates the inventory and contents processing workflow for the insurance industry -- specifically targeting public adjusters, restoration contents companies, and insurance carriers. The core product converts a video or audio walkthrough of a loss site into a submission-ready contents inventory report: capturing items from video, transcribing spoken descriptions, pricing replacements from retailer databases, and generating XactContents or PDF output. The founder, Sander Schulhoff, is an award-winning AI researcher who wrote the first widely-adopted guide on prompt engineering (LearnPrompting.org) and ran HackAPrompt, the first large-scale generative AI red-teaming competition. He brings unusual AI research depth to a domain problem that is well-defined, painful, and structurally resistant to change. The company is extremely early (solo founder, W26 batch), but the vertical is compelling: insurance contents processing costs billions in manual labor annually with negligible existing automation. Conviction: moderate, highly contingent on rapid early customer validation.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2025 |
| Batch | YC Winter 2026 (W26) |
| Sector | Insurance, AI, Claims Automation |
| Team | 1 (solo founder) |
| Key Product | AI-powered insurance contents inventory from video/audio walkthroughs |
| YC Partner | Diana Hu |
| Revenue Stage | Pre-revenue (assumed) |

InventoryQuant addresses the contents inventory step of insurance claims processing -- one of the most labor-intensive, error-prone, and time-consuming tasks in the property claims workflow. The product enables adjusters or restoration professionals to record a video or audio walkthrough of a loss site, upload it to InventoryQuant, and receive a fully priced, submission-ready inventory report -- without manual transcription, pricing research, or report formatting.

---

## 3. Problem

Insurance contents claims require a precise inventory of every damaged or lost item: description, quantity, make/model, and replacement cost. This process is deeply manual and costly:

**The manual inventory workflow is broken:** A typical contents claim walkthrough generates a site visit, handwritten or voice-recorded notes, hours of manual transcription into spreadsheet format, extensive retailer price research (tab after tab across Amazon, Walmart, Home Depot), and a final report compilation -- all before the adjuster can even review and negotiate. A single substantial claim can take a full workday of administrative work.

**Volume and cost are significant:** Hundreds of thousands of property claims involve contents inventories annually in the US alone. Public adjusters, restoration companies, and insurance carriers collectively spend billions of dollars a year and thousands of years of man hours on this process.

**Growing claims volume creates structural pressure:** Climate change is increasing the frequency and severity of catastrophic property events (hurricanes, wildfires, flooding). Each event generates large volumes of claims simultaneously, creating surge capacity challenges for adjusters already struggling with linear headcount constraints.

**Existing tools do not solve the core problem:** XactContents (Verisk/Xactware) is the industry-standard output format but is not an AI-powered inventory tool -- it is a pricing database and report template. Adjusters still do the walkthrough, transcription, and item matching manually. No widely-adopted AI tool automates the walkthrough-to-report pipeline.

---

## 4. Solution

InventoryQuant's core product is a four-step automated pipeline:

**Step 1 -- Video/Audio Capture:** The adjuster records a walkthrough of the loss site using any device. They narrate items out loud. InventoryQuant handles background noise, multiple speakers, and self-corrections.

**Step 2 -- AI Transcription and Parsing:** The platform transcribes audio and parses it into structured line items: item description, quantity, dimensions, and distinguishing characteristics. No manual data entry.

**Step 3 -- Automated Pricing:** InventoryQuant searches major retailer databases to find replacement products matching each line item. Prices are pulled from live retail sources, providing defensible, current market replacement values.

**Step 4 -- Report Generation:** The system outputs a completed XactContents-compatible report or PDF, including all item data, quantities, and pricing -- ready for submission without additional formatting.

The claimed outcome is a reduction from hours of manual work to approximately two minutes from walkthrough recording to priced, submission-ready inventory. The product leverages multimodal AI (video analysis for item detection, speech-to-text for narration, and LLM-based parsing for structured extraction).

---

## 5. Market Size

**TAM:** The US property insurance market processes approximately 6 million property damage claims per year. A subset requiring contents inventory may be 1-2 million claims annually. At $100-500 per claim, the US TAM is $100M-1B. Global markets (UK, Australia, Canada) multiply the opportunity.

**Structural cost displacement:** If a contents inventory takes 4-8 hours of adjuster time at $100-200/hour burdened cost, the industry spends $400-1,600 per claim on contents processing labor. InventoryQuant offers a 10-100x cost reduction -- a straightforward ROI calculation for insurance carriers and restoration firms.

---

## 6. Business Model

- **Per-claim pricing:** Charge per inventory report generated -- most natural model for public adjusters and restoration companies
- **Subscription:** Monthly/annual plan with included claim volume for regular users
- **Enterprise licensing:** Annual contract for insurance carriers or large restoration firms
- **XactContents integration:** Potential distribution partnership with Verisk/Xactware

A public adjuster who saves 4 hours per claim at $100-200/hour would willingly pay $50-200 per processed claim -- a clear ROI threshold.

---

## 7. Competitive Landscape

| Competitor | Approach | Weakness vs. InventoryQuant |
|---|---|---|
| XactContents (Verisk) | Pricing database + report template | Requires manual item entry; no automation |
| CoreLogic Contents | Similar to XactContents | Same structural weakness |
| Manual + spreadsheet | Industry status quo | Zero automation |
| Generic AI transcription (Otter, Rev) | Audio transcription only | No insurance domain context, pricing, or report output |

The competitive moat opportunity is the end-to-end automation: video/audio to structured inventory to retail pricing to XactContents export. No identified competitor does all four steps. The primary competitive risk is a large incumbent (Verisk, CoreLogic, Mitchell) building this capability.

---

## 8. Team Assessment

**Sander Schulhoff -- Founder**

- **LearnPrompting.org:** Wrote the first comprehensive, widely-adopted guide to prompt engineering -- a standard reference resource in the AI community
- **HackAPrompt:** Organized and ran the first large-scale GenAI red-teaming competition, demonstrating thought leadership at the AI frontier
- **Award-winning AI researcher:** Recognized credentials in the AI research community

The AI technical capability to build the core product is clearly present. The key question is whether Schulhoff has domain depth in insurance claims workflows. As a solo founder, he will need to develop or hire this domain expertise quickly.

---

## 9. Traction & Go-to-Market

**Disclosed traction:** Limited -- W26 batch, founded 2025. No named customers disclosed, no ARR figures available. The product website is live with a demo experience.

**GTM approach:** Target independent public adjusters and small restoration contents companies first (lowest procurement friction); demonstrate ROI clearly; leverage XactContents compatibility to reduce adoption friction; reach adjusters through insurance adjuster forums, NAPIA, and restoration industry associations (RIA, IICRC).

---

## 10. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Solo founder -- bandwidth and resilience risk | High | Prioritize first hire; leverage YC network for domain expert |
| No insurance domain expertise evident | High | Hire or partner with experienced adjuster or insurance operations expert |
| Verisk/XactContents builds similar AI features | High | Develop carrier relationships independently; consider distribution partnership |
| Carrier approval requirements slow market penetration | Medium | Focus on independent public adjusters first |
| AI pricing accuracy -- retail database matching errors | Medium | Manual review UI for disputed items; build accuracy track record |
| Insurance regulatory environment -- AI in claims | Medium | Frame as adjuster tool, not claims decision engine |

---

## 11. Investment Thesis & Recommendation

**Thesis:** InventoryQuant targets a genuine, large-scale operational pain point in the insurance industry with almost no existing AI-driven automation. The contents inventory workflow is ripe for disruption: entirely manual, labor-intensive, error-prone, and structurally separated from the AI tools transforming adjacent areas. The founder brings world-class AI research credentials.

**Recommendation:** Conditional positive with significant early-stage risk. Key unknowns: insurance domain expertise, early customer validation, and ability to navigate insurance industry sales dynamics as a solo founder. Investment conviction increases significantly with: (1) evidence of paying customers; (2) domain advisor with insurance claims background; (3) XactContents compatibility validation with a carrier.

---

## Founder Questions

1. What is your direct experience with insurance claims workflows -- have you spoken with public adjusters, restoration contents specialists, or insurance carriers in depth, and what surprised you most about the workflow?

2. XactContents is the industry standard output format, owned by Verisk. Have you tested your output against the XactContents specification, and is there a carrier acceptance process for third-party tools generating XactContents files?

3. The demo shows visual item detection from video. How accurate is visual detection relative to audio narration -- and what happens when the two conflict? What is your error rate on item identification?

4. Your target customers are public adjusters and restoration contents companies. What is the typical claim volume per customer (claims per month), and at what per-claim price would a public adjuster have a clear positive ROI?

5. Insurance carriers often need to approve third-party software in claims workflows. Have you spoken with any carriers about their requirements for using InventoryQuant output?

6. You are a solo founder with a strong AI research background but limited insurance operations background. How are you building domain expertise quickly?

7. Verisk and CoreLogic have the incumbency advantage in claims processing software. What is your read on whether they would partner, acquire, or build competing features?

8. Climate change is increasing catastrophic property event frequency. How does InventoryQuant perform in post-catastrophe surge scenarios where an adjuster has dozens of claims simultaneously?

9. What is your pricing model hypothesis, and have you tested it with any prospective customers?

10. What milestone would you need to achieve before raising a Seed round, and what is your plan if early customer adoption is slower than expected?
