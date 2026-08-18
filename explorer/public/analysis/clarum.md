# Clarum — VC Analyst Investment Memo

**YC Batch:** W24 | **Location:** San Francisco, CA | **Category:** Private Markets AI / Investment Intelligence / FinTech
**Team:** 2 | **Founded:** 2023 | **Website:** https://clarum.ai
**Data Confidence:** Medium — website provides clear product description and positioning; mentions "founding cohort of GPs and LPs" suggesting early customers; SOC 2 Type II certification confirmed; no ARR or customer count publicly disclosed.

---

## Industry Reality and Underlying Pain

Private capital firms — private equity, venture capital, private credit, and hedge funds — manage trillions of dollars in assets through a knowledge work process that is paradoxically information-rich and insight-poor. A firm that has been investing for 20 years has evaluated thousands of deals, conducted deep diligence on hundreds, and generated deal memos, partner notes, diligence reports, and portfolio monitoring documents that collectively represent enormous institutional knowledge. That knowledge, however, is locked in file servers, email threads, and the memories of partners who may have since left the firm.

The specific questions that private capital decision-makers most need to answer — "What have we seen in this sector before and what do our historical returns look like?", "What were the red flags we identified in our best and worst investments?", "Which portfolio companies share the same supplier or customer concentration risk?", "What terms did we accept in our last 20 deals of this type?" — are impossible to answer systematically from existing systems. Documents are not queryable; institutional memory is not transferable; historical patterns are not connected to current decisions.

This creates a structural decision quality problem: private capital firms make better investments when they can learn from their history, and they almost never can. Junior analysts are hired who don't have access to the firm's institutional knowledge. Partners who evaluated a sector five years ago leave, taking their memory with them. Due diligence on a new deal rarely systematically incorporates what the firm learned from monitoring prior deals in the same sector.

The secondary problem is process fragmentation. Due diligence at a private equity firm involves generating checklists, tracking document receipt, scoring companies against investment criteria, modeling financial scenarios, and producing investment committee materials. These processes differ by firm — each has developed its own way of working over decades — and involve manual coordination across deal teams, external advisors, and portfolio company management. The operational overhead is significant and error-prone, with documents tracked in spreadsheets and status maintained through email.

## Why This Problem Deserves a Company Now

The enabling technology is the combination of high-quality document ingestion (LLMs can now read and extract meaning from dense legal documents, financial models, and management presentations) and retrieval-augmented generation at scale (a system can now meaningfully query thousands of documents to answer questions that previously required human synthesis). Before LLMs, building a searchable institutional knowledge base required either an expensive custom database (with manual tagging and structure) or a semantic search system that produced mediocre results on the specific language of investment documents.

The W24 timing is also shaped by a competitive dynamic: as more large private equity firms build proprietary data science capabilities (the Blackstones and KKRs of the world), mid-market and emerging managers realize they are at an analytical disadvantage and are actively looking for AI tools that can level the playing field without requiring a 20-person data science team.

The SOC 2 Type II certification is a meaningful milestone for a 2-person team: it demonstrates that Clarum has invested in the security infrastructure that institutional investors require before sharing proprietary deal documents with a third-party platform. This removes a major objection in enterprise financial services sales.

## What Customers Did Before

Before Clarum, private capital firms managed their institutional knowledge through a combination of document management systems (SharePoint, Dropbox, iManage), proprietary databases (DealCloud, Affinity for CRM), and human capital retention. Partners were the institutional memory — firms stayed close to their senior people, arranged lengthy handovers when partners left, and suffered significant knowledge loss when departures happened without preparation.

Due diligence process management was handled through a combination of deal tracking software (DealRoom, Intralinks, Datasite for virtual data room management), Excel checklists maintained by associates, and email coordination. The synthesis of diligence findings into investment committee materials was a manual writing exercise by deal teams. Portfolio monitoring required periodic financial model updates, board meeting prep, and operational reviews — all manually managed against a calendar and document folders.

## Product Mechanics

Clarum provides an AI intelligence layer for private capital firms, with two integrated capabilities. The institutional knowledge layer ingests every document a firm has created or received — deal memos, diligence reports, portfolio monitoring reports, partner notes, external market research — and structures it into a queryable model of how the firm operates. This enables natural language querying across the firm's entire document history: partners can ask questions like "what have we seen in healthcare IT that underperformed our expectations and why?" and get synthesized answers drawn from actual prior deal materials.

The process automation layer learns how each individual firm conducts diligence — what checklists it uses, what templates it fills, how it scores companies against investment criteria — and automates those processes end-to-end. The "everything is individualized (checklists, templates, scoring models) and adapts as your process changes" positioning is important: unlike generic document management or deal flow platforms, Clarum learns each firm's specific way of working rather than forcing firms to adopt a standardized process.

The "founding cohort of GPs and LPs" mentioned on the website suggests Clarum has been built in close collaboration with real private capital firms, with those early customers serving as product development partners who shaped the specific workflows and query capabilities.

## Key Wedge and Differentiation

Clarum's key differentiation is the individualization of the intelligence layer to each firm's specific process and history. This is the opposite of a generic document search or a one-size-fits-all due diligence checklist — it is a system that understands this firm's specific investment criteria, this firm's specific risk factors, and this firm's specific historical patterns. The more documents a firm ingests and the more the system learns about how the firm works, the more valuable and specific the answers become.

The SOC 2 Type II certification at a 2-person founding stage is a meaningful signal: it suggests the founders understand that institutional trust is the primary purchasing hurdle in private capital technology, and they have made the investment to clear that hurdle early. Most 2-person companies at this stage do not have enterprise security certification.

## Customer Profile

Clarum's customers are private equity firms, venture capital funds, and LPs — specifically those that have accumulated meaningful deal history (5+ years of operation) and have felt the institutional knowledge loss that comes with partner departures or the analytical disadvantage that comes from not being able to synthesize their own history. Firm size likely ranges from emerging managers ($100M–$1B AUM) through established mid-market PE ($2B–$20B AUM). The buyer is typically a Managing Partner or COO who owns both the investment process and the technology/operations budget.

The "GPs and LPs" targeting suggests Clarum serves both fund managers (who generate the deal memos and diligence) and institutional investors in those funds (who receive reports and conduct their own due diligence on managers), though these are quite different use cases that may require different product configurations.

## Business Model and Pricing

Clarum is a B2B SaaS company with enterprise subscription pricing. (Inference — no pricing publicly available.) Private capital technology products typically price in the range of $50,000–$500,000 per year for established firms, with pricing scaling based on AUM, number of users, or document volume. Given the 2-person team and early stage, current contracts are likely in the $20,000–$100,000 annual range as the product is refined through early customer relationships.

## Competitive Landscape

Clarum competes with a growing set of private markets AI tools. Benchmark (W23) focuses specifically on investment firms with similar knowledge infrastructure positioning. Visible Alpha and Alphasense provide market and financial data intelligence but not internal document intelligence. Affinity, DealCloud, and 4Degrees provide CRM and deal tracking but not document intelligence. Cobalt and Carom serve private market reporting and monitoring. None appear to combine individualized process automation with institutional document intelligence in the way Clarum describes.

## Expansion Path

The natural expansion from single-firm intelligence is to multi-firm data network effects: if Clarum can aggregate anonymized, aggregated insights from across its customer base (what terms are typical in healthcare IT deals, what operational KPIs distinguish outperforming portfolio companies in this sector), it becomes a market intelligence provider in addition to a firm-specific intelligence provider. This would create network value that compounds with each additional customer — making the platform more valuable as it grows.

## What Is Missing from Public Data

Customer count, ARR, and the identity of the founding cohort firms are not disclosed. The specific query accuracy and hallucination rate on institutional document questions — the most important quality metric — is not benchmarked publicly. The specific LLM architecture and how Clarum handles document confidentiality when ingesting sensitive deal documents are not described. The team composition (beyond "2 people") and founder backgrounds are not described on the website.

## Founder Interview Questions

1. What is the identity and profile of your founding cohort of GPs and LPs, and what specific use cases are they using Clarum for today?

2. You describe Clarum as "learning how each firm works and adapting as your process changes" — technically, how does the system learn firm-specific process and maintain that learning as processes evolve?

3. Private capital firms are extremely protective of their deal documents and institutional knowledge — what happens to a firm's data if it stops being a Clarum customer?

4. The "self-updating knowledge base connecting dots no analyst could" is the most compelling claim — can you give a specific example of an insight a partner got from Clarum that they could not have gotten from reading the underlying documents?

5. SOC 2 Type II at 2 people is unusual and expensive — what drove you to pursue this certification so early, and what was the investment required?

6. The "GPs and LPs" positioning covers two very different use cases — are your current customers primarily fund managers using Clarum for deal work, or LPs using it for manager due diligence, and which do you believe is the better product-market fit?

7. What is your current ARR, and how many firms are live on the platform?

8. Private equity firms vary enormously in their processes — how do you handle the firm whose due diligence process is structured around a 50-year-old tradition that doesn't map to any template?

9. Who are the founders, and what is your specific background that made you the right team to build institutional knowledge infrastructure for private markets?

10. The private markets software category has seen several well-funded companies (Affinity, DealCloud, Visible Alpha) without clear category leadership — what is your theory of why Clarum succeeds where prior knowledge management tools for investment firms have been underwhelming?
