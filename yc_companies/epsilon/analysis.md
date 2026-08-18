# Epsilon - Investment Memo

**Batch:** W23 | **Stage:** Early / Pre-Series A | **Sector:** AI, Education, Productivity
**Location:** New York City, NY | **Team Size:** 2 | **Status:** Active
**Website:** epsilon-ai.com | **YC Partner:** Jared Friedman

---

## 1. Executive Summary

Epsilon is building an AI-powered search engine for academic and scientific research, enabling users to ask natural-language questions and receive cited answers sourced directly from peer-reviewed literature. The core value proposition -- compressing 20 hours of literature review into 20 minutes -- addresses a genuine and widely felt pain point among researchers, scientists, and evidence-based professionals. The product sits at the intersection of two durable trends: the explosive growth of published research (over 3 million papers per year) and the rapid maturation of retrieval-augmented generation systems capable of synthesizing that corpus intelligently.

The opportunity is real, but so is the competition. Elicit, Consensus, Semantic Scholar, and general-purpose frontier models (Perplexity, ChatGPT) all target adjacent or overlapping use cases. With a two-person team, no disclosed founder backgrounds, and no visible traction data, the investment case rests almost entirely on product differentiation and the team's ability to build a defensible niche before well-resourced incumbents close the gap.

**Verdict:** Conditional interest. Pass without evidence of meaningful traction and a clear differentiation narrative.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2022 |
| YC Batch | Winter 2023 |
| Team | 2 people |
| HQ | New York City, NY |
| Industries | Education, Productivity, AI |
| Website | https://www.epsilon-ai.com |
| Job Postings | 0 |

Epsilon was founded in 2022 and went through YC Winter 2023. The product is an AI search engine for scientific and academic researchers. Users enter a research question in plain English and receive a synthesized answer with citations drawn from peer-reviewed literature. Sample queries on the site span biomedical research, social science, and technology -- indicating broad cross-domain coverage rather than vertical specialization.

---

## 3. Problem and Market Opportunity

**The Problem**

Academic literature is growing faster than any individual researcher can track. PubMed alone adds over a million papers annually. A systematic literature review in life sciences can take weeks; an exploratory search across a novel domain can consume days of skilled researcher time. The existing toolset -- keyword search, citation graphs, manual reading -- was designed for a tractable corpus. It no longer is.

The pain affects PhD students and postdocs conducting literature reviews, industry researchers validating hypotheses, consultants synthesizing evidence, and knowledge workers in non-academic settings who need to engage with primary sources.

**Market Size**

The global market for academic research tools is estimated at $5-8B and growing. The adjacent enterprise market -- pharmaceutical and biotech R&D, financial analysts, legal researchers -- likely doubles the addressable pool. The most profitable near-term segment is SMB: small research teams, independent researchers, and corporate R&D in biotech or consulting, rather than price-sensitive individual students.

---

## 4. Product and Technology

The interface centers on a natural-language query box. Users enter a research question; the system returns a synthesized answer with inline citations to peer-reviewed sources. The product covers multiple domains: life sciences, social sciences, computer science, and physical sciences.

**Technology Stack (Inferred)**

The platform likely relies on: (1) a licensed or self-indexed corpus (Semantic Scholar, PubMed, Crossref, open-access full texts), (2) embedding-based dense vector retrieval over paper abstracts and full texts, and (3) a large language model for answer synthesis. The critical technical differentiation lies in retrieval quality, citation-grounding rigor, and synthesis accuracy.

**Technical Risks**

The core RAG-over-academic-corpus architecture is well-documented and replicable. The key question is whether Epsilon has built proprietary data pipelines, fine-tuned models for scientific language, or other structural advantages that a well-resourced competitor could not replicate quickly.

---

## 5. Business Model

Not publicly disclosed. Most likely structures:

1. **Freemium SaaS:** Free tier with query limits; paid subscription ($10-30/month) for unlimited access, PDF uploads, and project workspaces.
2. **Institutional licensing:** Enterprise sales to universities, research hospitals, and pharma. Higher ACV but longer procurement cycles.
3. **API access:** Selling retrieval and synthesis capability to developers building research-adjacent applications.

The fundamental challenge is academia's strong culture of free tools and significant institutional procurement inertia. Winning individual researchers is achievable but may not produce sufficient revenue at small team scale.

---

## 6. Traction and Milestones

No revenue figures, user counts, or growth metrics are publicly disclosed. The YC launch post confirms a public product launch by early 2023. Zero job postings suggest the company has not achieved the traction that would drive headcount growth.

The absence of any visible traction signal over 18 months post-YC is a meaningful concern -- it may indicate slow growth, a deliberate stealth posture, or a pivot in progress.

**What Would Demonstrate Traction**
- Monthly active users with 30/60/90-day retention curves
- Free-to-paid conversion rate
- Institutional contracts or pilots
- Customer testimonials with quantified time savings

---

## 7. Competitive Landscape

| Competitor | Positioning | Key Strength |
|---|---|---|
| Elicit | AI research assistant, systematic reviews | Deep literature review workflows, academic trust |
| Consensus | AI search with claim extraction | Yes/no scientific claim focus, clean UX |
| Semantic Scholar | Free academic search (Allen Institute) | Massive corpus, institutional credibility, free |
| Perplexity | General AI search with citations | Speed, broad adoption, frontier model quality |
| ChatGPT / Gemini | General LLMs with research features | Ubiquity, rapidly improving citation features |
| ResearchRabbit | Citation network exploration | Visual graph-based discovery, grad student retention |
| Scite.ai | Citation context and reliability scoring | Unique citation quality signal |

The competitive landscape is dense and accelerating. General-purpose frontier models are eroding defensibility of any pure AI search for research positioning. The core risk is being caught between general-purpose AI (faster for casual research) and specialized workflow tools (stickier for professional users).

---

## 8. Team Assessment

**Known:** Two-person team. No founder bios are listed in the available data. YC partner is Jared Friedman -- a strong signal of YC confidence.

**Unknown:** Domain expertise in information retrieval, NLP, or academic research workflows is not verifiable. Prior startup experience is unknown.

**Assessment:** Team size is appropriate for current stage. The absence of publicly available founder information is unusual and limits assessment of founder-market fit.

---

## 9. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Commoditization by frontier AI models | High | Build workflow depth; focus on citation accuracy general models cannot match |
| Thin monetization in academic market | High | Pivot to enterprise/institutional buyers with procurement budgets |
| Low retention from one-and-done queries | Medium | Build project workspaces, saved searches, and collaboration features |
| Corpus access and licensing costs | Medium | Secure open-access data relationships; build proprietary indexing pipeline |
| Team size limiting execution speed | Medium | Ruthless prioritization; avoid feature sprawl |
| No obvious network effect | Medium | Consider community features such as shared searches or collaborative annotation |

---

## 10. Investment Thesis

**Bull Case**

Research productivity is a massive and growing pain point. The global volume of published literature is increasing at an accelerating rate. If Epsilon can demonstrate retention among power users -- research scientists, PhD students, biotech analysts -- and develop a credible path to institutional or enterprise sales, the TAM is meaningful. A tight vertical focus on life sciences could create defensible expertise and corpus depth that general-purpose AI tools cannot replicate.

**Bear Case**

The window for undifferentiated AI search for research is closing fast. Frontier AI labs are investing heavily in citation-grounded search. Elicit and Consensus are further along and better known. With a 2-person team and no visible traction 18 months post-YC, the risk of being too early and too small to compete is significant.

**Key Value Inflection Points**
- Evidence of paid conversion and strong retention in a specific user segment
- An institutional or enterprise contract
- A technically defensible moat: proprietary corpus or fine-tuned models for scientific synthesis
- Team expansion signaling growth confidence

---

## 11. Recommendation

**Pass (pending traction data).** Epsilon addresses a genuine problem in a large and growing market. However, competitive intensity, thin traction signal, absent founder information, and commoditization risk from frontier AI models make this a difficult conviction investment at this stage. Revisit if meaningful traction data materializes or the team demonstrates a clear vertical focus with strong user retention.

---

## Founder Questions

1. What is your current monthly active user count, and what does your free-to-paid conversion rate look like? What is your average retention at 30, 60, and 90 days?

2. Why will a researcher use Epsilon over Elicit, Consensus, or Perplexity Academic? What is the one thing your product does materially better than all three, and how do you prove it to a skeptical user in the first session?

3. How are you accessing the academic corpus? Which data sources do you index, and do you have full-text access or abstract-only? What is your coverage relative to competitors?

4. General-purpose frontier models are rapidly improving citation-grounded search. What is your theory of differentiation in a world where frontier AI does good-enough research search for free?

5. Who is your target customer in 12 months -- individual researchers, academic institutions, or enterprise? What evidence do you have that this segment will pay, and at what price point?

6. What is your biggest technical advantage? Have you fine-tuned models on scientific language, built proprietary retrieval infrastructure, or developed novel citation-grounding methods?

7. Walk us through the most surprising thing you learned from talking to researchers that changed your product direction.

8. You are a team of two. What are the one or two things you are building right now, and what are you deliberately not building? How do you decide?

9. Have you had any inbound interest from universities, pharma companies, or research institutions for enterprise pilots? What has been the barrier to closing those?

10. If you had to pick one vertical -- life sciences, social science, engineering, or something else -- to go deep on, which would you choose and why? What would going deep look like for Epsilon?
