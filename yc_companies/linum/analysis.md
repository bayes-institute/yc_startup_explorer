# Investment Memo: Linum

**Batch:** W23 | **Stage:** Seed | **Team:** 2 | **Location:** San Francisco, CA
**Website:** https://www.linum.ai | **YC Profile:** https://www.ycombinator.com/companies/linum

---

## 1. Industry Reality and Underlying Pain

Generative video is one of the most computationally demanding and technically challenging frontiers in AI. The ability to generate high-fidelity, controllable video from a text prompt has been the subject of significant research and commercial investment, driven by demand from filmmakers, advertisers, game studios, social media creators, and enterprise content teams. However, the field remains dominated by well-capitalized players — OpenAI (Sora), Google DeepMind (Veo), Runway, Pika, and Stable Video Diffusion — with deep infrastructure investments and large research teams.

The underlying pain that creates space for an independent research lab is the gap between what exists and what content creators actually need: fine-grained controllability over motion, temporal consistency, style coherence, and the ability to generate video that behaves predictably given specific inputs. Current models often produce impressive demos but fail on production use cases where consistency, duration, and adherence to precise prompts are required. There is also a significant gap in the open-weight space — much of the frontier video generation research is proprietary, leaving the developer and research community underserved.

---

## 2. Why This Problem Deserves a Company Now

The text-to-video market has experienced a step-change in technical viability over 2022-2025, driven by advances in diffusion models, flow matching, and transformer-based video architectures. However, the field is far from solved. Key unsolved problems — long-form coherence, physics-consistent motion, fine-grained prompt adherence, efficient inference — represent genuine research opportunities.

More importantly, the commercial demand for AI video generation is growing faster than the supply of capable models. Industries including advertising, film pre-production, game asset generation, social media, and corporate training content are all actively seeking workflow-integrated AI video tools. A research lab that achieves model quality competitive with commercial alternatives, and that publishes openly, can attract the talent, partnerships, and distribution that a proprietary-only approach cannot.

The two-person lab model is viable in this space because foundational model research requires depth of expertise more than headcount — a small team with the right training background can make disproportionate progress relative to larger teams operating in bureaucratic research organizations.

---

## 3. What Customers Did Before

Content creators and enterprise buyers have been patching together a fragmented solution stack: Runway for short-form video generation, Pika for quick social clips, Adobe Firefly Video for integration with existing Creative Cloud workflows, and Sora for high-quality but access-limited generation. None of these tools offers full control over model behavior, none are open-weight for fine-tuning, and all require accepting the commercial constraints of closed API providers.

For researchers and developers, the gap is more acute: there are almost no high-quality open-weight text-to-video models that can be fine-tuned on domain-specific data. Stable Video Diffusion is limited in quality; AnimateDiff requires significant prompt engineering and produces inconsistent results at scale.

---

## 4. Product Mechanics

Linum describes itself as "a two-person research lab training text-to-video models from scratch." The public-facing product is deliberately minimal at this stage: a research website with updates, releases, and technical writeups documenting their model training progress and architectural choices.

The core technical activity is training video generation models from the ground up — not fine-tuning existing open-source models, but developing novel architectures and training procedures optimized for video generation quality and efficiency. The tagline "type text, dream video" describes the intended end-state user experience.

The research-first, releases-driven approach suggests a strategy of building scientific credibility and open-source community before commercial productization — analogous to how Stability AI built community adoption before monetizing. However, with only a minimal public web presence and no visible product beyond the research blog, the commercial strategy remains unpublicized.

---

## 5. Key Wedge and Differentiation

The wedge for Linum, if it plays out, is training quality combined with architectural novelty. Building from scratch rather than fine-tuning gives the team full control over the model architecture, training data, and optimization targets — the prerequisites for genuine technical differentiation.

The founders bring relevant academic credentials: Sahil Chopra co-wrote a graduate-level LLM course at Stanford and pursued cognitive science and AI/linguistics research; Manu Chopra applied offline reinforcement learning to healthcare optimization at UC Berkeley. The combination of language model understanding and RL/optimization thinking is an unusual pairing for a video generation lab and may produce architectural ideas that pure vision-model researchers miss.

As a two-person lab publishing openly, Linum also plays in the open-source credibility game — releases build community, attract collaborators, and create distribution that is impossible to buy.

---

## 6. Customer Profile

At the current early stage, Linum does not appear to have a commercial customer profile defined. The research lab positioning suggests the current primary stakeholder is the AI research community and ML practitioners who would use or fine-tune open-weight video models.

When Linum transitions to commercial mode, the most likely initial customers are:
- **AI application developers** building video generation into their own products who need a licensable, customizable model
- **Enterprise creative teams** at advertising agencies, film studios, or game studios seeking to integrate text-to-video into production workflows
- **Platforms** seeking to embed generation capabilities without building their own model infrastructure

The small team size and research focus make an enterprise direct sales motion implausible in the near term; API access or model licensing are more likely initial monetization paths.

---

## 7. Business Model and Pricing

No commercial business model or pricing is publicly disclosed. Linum appears to be in a pre-revenue research phase, consistent with a W23 batch company that has remained in stealth/research mode for over two years.

Possible future business models include:
- **Inference API:** Pay-per-second of generated video, analogous to Runway's pricing
- **Model licensing:** Commercial licenses for enterprise use of the open-weight models
- **Fine-tuning-as-a-service:** Custom model training on proprietary datasets for enterprise customers
- **Vertical application:** A consumer or prosumer video generation product competing directly with Runway and Pika

---

## 8. Competitive Landscape

The text-to-video space is among the most competitive in generative AI:

| Competitor | Scale | Model Type | Open? |
|---|---|---|---|
| OpenAI Sora | Large lab | Proprietary | No |
| Google Veo | Large lab | Proprietary | No |
| Runway | Well-funded startup | Proprietary API | No |
| Pika | Well-funded startup | Proprietary API | No |
| Stability AI (Stable Video) | Mid-size | Open-weight | Yes |
| Wan Video / HunyuanVideo | China labs | Open-weight | Partial |
| Kling / MiniMax Video | China labs | Proprietary/API | Partial |

The honest competitive reality is that Linum, as a two-person lab, is outgunned in compute and team size by every player on this list. The bull case depends on their research producing a model that is either significantly more efficient to train/run, uniquely strong on controllability, or becomes the leading open-weight option through early community adoption.

---

## 9. Expansion Path

The natural progression for a research lab in this space is:
1. **Research phase (current):** Train models, publish results, build academic and developer credibility
2. **Open-weight release:** Publish model weights to build community and distribution
3. **API launch:** Offer inference API for developers and businesses
4. **Commercial tiers:** Enterprise licensing, fine-tuning services, or a consumer product
5. **Vertical focus or acquisition:** As the space consolidates, focus on a specific vertical or become an acquisition target for a larger platform

The two-person team is a constraint and a focus mechanism — it forces prioritization on model quality over go-to-market. If the models deliver, there are multiple paths to scale.

---

## 10. What Is Missing from Public Data

- **Model quality benchmarks:** There is no public evaluation of Linum's models versus competitive alternatives. Without seeing generated video samples or quantitative benchmarks, it is impossible to assess the technical trajectory.
- **Training infrastructure:** What compute resources does Linum have access to? A two-person lab training video models from scratch requires significant GPU budget.
- **Revenue and commercial plans:** There is no disclosed revenue, pricing, or commercial timeline. The company has been active since 2022, raising questions about why commercialization has not begun.
- **Strategic positioning:** Is Linum building toward an API product, a consumer application, or positioning for acquisition?
- **Team longevity signal:** Two founders, no employees, no job postings after 3+ years of operation is an unusual profile. Understanding why the team has not grown is critical context.
- **Momentum:** No news coverage, no launch announcements, no observable product — understanding what has been happening inside the lab over the past 2+ years is essential.

---

## 11. Founder Interview Questions

1. It has been over two years since your W23 batch — walk me through honestly where the model quality is today versus what you expected at this point, and what has taken longer than anticipated.

2. What is your current GPU budget and compute access situation — are you self-funding compute, have you secured partnerships with cloud providers, or are you working with sponsored compute from the research community?

3. Can you show me generated video samples from your current best model, and how do you benchmark that against Runway, Pika, or the best open-weight alternatives like HunyuanVideo?

4. You have been a two-person team since founding — why have you chosen not to hire, and at what milestone (technical or financial) do you plan to expand the team?

5. The open-weight strategy for video generation is potentially powerful for distribution, but requires significant compute to train and makes it difficult to charge for access once weights are released — how are you thinking about the tension between open release and commercial monetization?

6. Sahil's background is in LLMs and cognitive science of language, and Manu's is in RL and bioengineering — how do those specific backgrounds translate into a concrete technical advantage in video generation architecture design?

7. What would you do with $2M of additional funding — specifically, how much would go to compute, how much to hiring, and what milestones would that funding enable?

8. Are there any potential partners or acquirers who have expressed interest in your work, and how do you think about the acquisition scenario versus building an independent company?

9. The competitive set in text-to-video includes Runway (valued at $1.5B+) and well-funded Chinese labs with massive compute advantages — what is your concrete plan to produce a model that competes on quality without matching their resources?

10. If your current model training approach is not working — if you reach a quality ceiling below what commercial viability requires — what is your Plan B, and is there a pivot available within the video generation space that does not require starting over?
