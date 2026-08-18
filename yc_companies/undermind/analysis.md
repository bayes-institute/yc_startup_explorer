# Undermind -- Investment Memo

**Batch:** YC S24 | **Stage:** Early | **Location:** San Francisco, CA
**YC Partner:** Tom Blomfield

---

## 1. Industry Reality and Underlying Pain

Scientific research productivity is constrained by an information retrieval problem that has only worsened as the literature has grown. PubMed alone indexes over 37 million citations, with approximately 1 million new records added annually. Google Scholar covers an even broader base. The practical consequence is that researchers -- whether PhD scientists at universities, drug discovery teams at pharmaceutical companies, or clinicians trying to apply evidence to patient care -- cannot reliably find the most relevant literature for complex, multi-faceted questions.

Keyword search, the dominant paradigm since the 1990s, breaks down badly on complex scientific queries. A question like "what are the mechanisms by which mTOR inhibition interacts with autophagy in the context of triple-negative breast cancer resistance?" cannot be answered by matching keywords. It requires semantic understanding, knowledge of relevant biological concepts, ability to follow citation chains across subdisciplines, and synthesis across hundreds of papers. The result is systematic literature blindness: researchers miss relevant papers, replicate work already done, and miss important prior art.

In drug discovery, this has direct dollar consequences -- development programs can be delayed or terminated when late-stage literature review reveals a prior finding that should have been discovered earlier.

---

## 2. Why This Problem Deserves a Company Now

The transformer architecture and frontier LLMs have, for the first time, created AI systems that can read a scientific paper with genuine comprehension -- understanding figures, methodologies, nuances, and the relationship between claims and evidence. Prior attempts at semantic search in scientific literature (Semantic Scholar, Elicit, Consensus) made progress but are constrained by retrieval architectures that still rely heavily on embedding similarity rather than true adaptive exploration.

Undermind's core technical claim -- that their approach "mimics how a human researcher carefully discovers information" through adaptive exploration -- addresses exactly what prior systems could not do. The ability to follow citation trails and recognize when a query requires going deeper into adjacent subdisciplines is a qualitative step change.

---

## 3. What Customers Did Before

Researchers' pre-Undermind workflow for complex literature review was time-consuming and systematically incomplete. Multiple rounds of PubMed/Google Scholar keyword query refinement, manual scanning of hundreds of titles, following reference lists manually. A thorough literature review for a complex topic could take a senior researcher 20-40 hours and still miss relevant papers in adjacent fields.

Elicit and Consensus improved on keyword search but used embedding-based retrieval that still performed one-shot, non-adaptive retrieval. Better for simple queries, weaker on multi-faceted complex questions. Private-pay expert consultants were effective but not scalable.

The GSK quote is instructive: "This tool Undermind has the greatest impact compared across all GenAI solutions in our scientific space." This is not a researcher saying it is better than keyword search -- it is saying it is better than every other AI solution evaluated in their domain.

---

## 4. Product Mechanics

Undermind functions as an AI co-researcher for scientific literature. The workflow:

1. **Research description:** The user describes their research question in natural language. Undermind asks follow-up questions to precisely understand what is needed.
2. **Adaptive literature search:** The system reads and evaluates hundreds of papers, following citation trails iteratively until it has found the most relevant work. The adaptive exploration -- going deeper into a subfield when papers are relevant, broadening when the initial query is too narrow -- is the core technical differentiation.
3. **Collaborative refinement:** Users iterate on reports, dive into full texts, extract specific details, and refine their understanding.
4. **Living library:** Undermind monitors areas of interest and notifies users when new relevant papers are published -- turning one-time searches into ongoing surveillance of the literature.
5. **Verification and citation:** Every statement is traceable to inline citations with full-text access. Relevance scoring allows researchers to quickly assess whether a paper matches their specific question.

The claimed performance benchmark -- 10x better than Google Scholar on v1, with ongoing improvements -- is a specific, falsifiable claim that enterprise customers could verify before purchasing.

---

## 5. Key Wedge and Differentiation

The GSK deployment at 1,000+ scientists is the sharpest proof point and likely the most important reference for enterprise sales. Pharmaceutical companies are among the most demanding enterprise software buyers, with long procurement cycles, strict data security requirements, and high internal switching costs. Getting 1,000+ GSK scientists to adopt a new research workflow suggests the product provides measurable value that overcomes organizational inertia.

The technical differentiation -- adaptive exploration versus one-shot retrieval -- is the key wedge. Undermind's approach means the product gets better on hard questions, not just easy ones. As scientific questions get more complex, the advantage over keyword search and embedding-based retrieval compounds rather than converges.

The founding team's scientific credentials are a genuine differentiator. Both founders have PhDs from MIT in quantum physics/computing, with publications in Nature and Science. They understand what a researcher actually needs -- not as outside observers, but as people who spent years doing exactly this work. One founder's thesis was recognized by the American Physical Society as one of the top 4 theses in atomic physics in 2022.

---

## 6. Customer Profile

Undermind targets researchers who need to find very specific resources to solve high-stakes problems. Primary segments:

- **Pharmaceutical R&D scientists:** Drug discovery teams who need systematic literature coverage to identify prior art, understand competitive landscape, and design experiments. GSK is the anchor. Other large pharma (Pfizer, Novartis, AstraZeneca) and biotech (Genentech, Regeneron) are natural adjacent targets.
- **Academic researchers:** The 50 million monthly PubMed/Google Scholar users represent a large TAM, though individual academics have lower willingness to pay. The PLG motion likely feeds enterprise deals.
- **Clinical researchers and physicians:** Doctors making treatment decisions for complex cases (rare diseases, refractory cancers) need systematic literature synthesis.
- **Machine learning and AI researchers:** Tracking a fast-moving field with thousands of papers published monthly.
- **Finance / investment researchers:** Analysts tracking emerging technologies or specific scientific domains.

---

## 7. Business Model and Pricing

No public pricing is disclosed. For a product targeting individual researchers and enterprise teams, a freemium-to-paid model is likely with tiered individual and enterprise pricing. The GSK deployment at "1,000+ scientists" suggests enterprise ARR that would be meaningful -- at even $500/user/year (below-market for enterprise software), 1,000 users at one customer represents $500K ARR. The data network effects are strong: each user query generates training signal for improving relevance modeling, creating a competitive moat that compounds with usage.

---

## 8. Competitive Landscape

- **Elicit:** Well-funded AI research assistant focused on scientific literature. Uses structured extraction and summarization. Strong on specific empirical questions; less strong on complex open-ended research requiring adaptive exploration.
- **Consensus:** AI-powered search for scientific claims. Focused on consensus-finding across papers rather than deep single-topic research.
- **Semantic Scholar (Allen Institute):** Strong semantic search, free, well-indexed. Lacks the adaptive reasoning and synthesis layer.
- **Scite.ai:** Citation analysis and reference checking. Complementary rather than directly competitive.
- **Perplexity / ChatGPT + search:** General-purpose AI with web search. Known for hallucination on scientific claims and inability to access full paper texts reliably.
- **Clarivate / Web of Science / Scopus:** Incumbent database providers with enterprise relationships but legacy search UX.

Undermind's key claim -- 10-50x better performance on complex queries -- implies a structural difference from Elicit and Consensus, not just incremental improvement. The GSK endorsement provides external validation.

---

## 9. Expansion Path

The natural expansion sequence runs from individual researchers to enterprise teams to full organization deployment at pharmaceutical, biotech, and academic institutions.

Beyond literature search, adjacent opportunities are substantial: grant writing assistance (using literature command to help write proposals and identify field gaps); regulatory submission support (systematic literature review required for FDA submissions); competitive intelligence for biotech investors; and drug repurposing (systematic cross-domain literature search to identify existing compounds with potential in new indications).

The company's expansion within GSK -- starting with a pilot and growing to 1,000+ scientists -- is a template for how enterprise pharmaceutical accounts should be managed.

---

## 10. What Is Missing from Public Data

- **Revenue and ARR:** No public figures. The GSK deployment is the only named enterprise reference.
- **Team size:** Listed as null in the data -- unknown how many people are working on this.
- **Full-text access model:** Whether Undermind has licensing agreements with publishers (Elsevier, Springer, Wiley) for full-text access or relies on open-access papers and preprints. This has major implications for coverage and potential licensing costs.
- **Hallucination rate:** Scientific claims require extremely high accuracy. The false positive rate on cited claims is not disclosed.
- **Technical architecture details:** How the adaptive search works at a mechanistic level -- whether it is a multi-agent loop, RAG architecture, or something novel -- is not described.
- **Performance benchmarks:** The "10-50x better" claim is stated but not publicly benchmarked against Elicit or Consensus on a standardized test set.

---

## 11. Founder Interview Questions

1. You have 1,000+ GSK scientists using Undermind -- what is the total ARR from GSK, and how many other enterprise pharmaceutical or biotech customers do you have? What does the pipeline look like?

2. The "10-50x better than traditional keyword search" claim is central to your pitch -- how do you benchmark this, and can you share the methodology? Has any independent third party reproduced the benchmark?

3. Full-text access to papers is essential for the depth of literature review you describe. Do you have publisher licensing agreements in place, and if so, what does that cost structure look like as a percentage of revenue?

4. Both founders are MIT-trained physicists with deep research experience. Have you faced any challenges in translating that scientific credibility into enterprise sales credibility with biology-focused pharma R&D teams? How did you build trust in a domain outside your PhD training?

5. What is your current team size and composition? Given you are targeting sophisticated pharma enterprise buyers, what does your sales and customer success organization look like?

6. Elicit has raised significant capital and has strong brand recognition in the research tools space. For a customer evaluating both products, what is the specific scenario where Undermind wins, and what is the scenario where you would recommend Elicit instead?

7. The adaptive exploration approach -- where the system iteratively follows citation trails and expands search scope -- is computationally intensive. What does your cost per research query look like, and how does that scale with enterprise usage?

8. Hallucination in scientific contexts is extremely dangerous -- a false citation in a drug discovery context could derail a program. What is your false citation rate in practice, and what architectural choices have you made to minimize it?

9. The "living library" feature that notifies users of new relevant papers is a strong retention mechanism. What is your current daily active user rate among paying subscribers, and what does engagement look like over a 90-day customer lifecycle?

10. You are currently focused on scientific research, but finance users are already paying. Is there a version of Undermind that serves systematic literature review for legal, policy, or business research -- and if so, are you deliberately staying narrow, or is multi-domain expansion part of the roadmap?
