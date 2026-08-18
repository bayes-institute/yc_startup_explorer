import os

BASE = r"C:\Users\udassag\OneDrive - MSCI Office 365\Desktop\yc\yc_companies"

def w(slug, content):
    path = os.path.join(BASE, slug, "analysis.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Written: {slug}")

# ── OUTLIT ──────────────────────────────────────────────────────────────────
outlit = """\
# Investment Memo: Outlit

**YC Batch:** W25
**Stage:** Early (2-person team)
**Location:** San Francisco, CA
**Tagline:** Customer Context for Agents
**Website:** https://outlit.ai/

---

## 1. Industry Reality and Underlying Pain

B2B SaaS companies have accumulated customer data across a sprawling archipelago of tools: CRMs hold deal history and account ownership, billing systems hold subscription and payment state, product analytics tools hold usage telemetry, support platforms hold ticket history, and communication tools hold relationship context. None of these systems were built to talk to each other in a semantically coherent way. The result is that customer identity is perpetually fragmented: the same company may appear as twelve different records across six systems, with mismatched email domains, different name spellings, separate workspace IDs, and conflicting ownership fields.

Human customer success managers have learned to live with this by performing manual reconciliation before every important touchpoint. Before a QBR, a CSM might spend two hours pulling data from five tabs. Before a renewal conversation, a RevOps analyst runs a spreadsheet join. This is expensive, error-prone, and does not scale. Humans can at least recognize that similarly named companies are the same customer; AI agents cannot.

As enterprises push AI into customer-facing workflows -- automated renewal outreach, churn-risk escalation, onboarding monitoring, expansion signal detection -- the fragmented identity problem becomes a hard technical blocker. An agent that calls a CRM API and a billing API will get two different representations of the same customer and have no principled way to know they are the same entity, which source wins in a conflict, or what changed. The result is that AI agents either produce confidently wrong outputs, or require so much defensive prompt engineering that they become slow and expensive. The model is not the bottleneck; the context layer is.

---

## 2. Why This Problem Deserves a Company Now

Three forces have converged to make this the right moment.

**Agentic AI is moving from demos to production workflows.** Enterprises are no longer piloting chatbots -- they are deploying agents that take real actions: update CRM records, send customer emails, open escalations, prepare QBR decks. These agents require resolved, evidenced customer state before they act, not a pile of API responses.

**The MCP protocol is standardizing tool access but leaving identity resolution unsolved.** MCP servers give agents a way to call tools, but calling a Stripe MCP and a HubSpot MCP does not tell the agent whether the customer in Stripe is the same as the company in HubSpot. Access is not assembly. The context layer that bridges tool access and usable customer state is the missing piece.

**Customer success teams are under pressure to do more with less.** SaaS companies face pressure on net revenue retention in a tighter market. CSM headcount is frozen or shrinking while account lists grow. The only way to cover every account is to delegate monitoring and preparation to AI -- which only works if AI has reliable customer context.

Outlit is building the layer between fragmented raw data and agent-ready customer state, a category they call customer context infrastructure. This is a timing play: too early two years ago when agentic workflows were not in production, and potentially too late in two years when larger platforms will attempt to own this space.

---

## 3. What Customers Did Before

Before Outlit, customer-facing teams handle fragmented customer data in several ways.

**Manual reconciliation by CSMs:** Pull data from four to six systems into a spreadsheet before each customer meeting or renewal. This consumes 30 to 50 percent of a CSM's time on non-relationship work.

**RevOps-built pipelines:** Engineering or RevOps teams write custom scripts that join Salesforce, Stripe, and Mixpanel on a shared identifier such as email domain or company name. These break every time a schema changes, a new field is added, or a new tool is adopted.

**CDP implementations:** Segment or Rudderstack collect events and customer identifiers, but CDPs are built for marketing activation downstream pipelines, not real-time agent-time reasoning with evidence and action boundaries.

**CRM as sole source of truth:** Treating the CRM as the authoritative record, ignoring that billing, product, and support data frequently contradict it.

**Ignoring the problem:** Many AI agent deployments pass raw API responses to the LLM and hope the model figures out reconciliation in the prompt. This works for simple cases and fails expensively in production.

---

## 4. Product Mechanics

Outlit operates in three layers.

**Ingestion and Identity Resolution:** Connects to tools a B2B SaaS company already uses -- Stripe, PostHog, Pylon, HubSpot, Slack, Gmail, Granola, and others. It resolves customer identity across mismatched records using probabilistic and rule-based matching on email domain, company name normalization, workspace IDs, and billing identifiers. The result is a unified customer graph where each real-world customer maps to exactly one logical entity regardless of how many system records represent them.

**Fact and Signal Extraction:** Takes unstructured interactions -- support tickets, Slack threads, email threads, call transcripts -- and extracts structured facts and signals: churn risk indicators, onboarding friction points, expansion signals, relationship health markers. Each fact carries an evidence chain pointing back to the source record and timestamp.

**Agent-Facing Interfaces:** Exposes the resolved customer context through CLI, MCP server, and REST API. An AI agent building a renewal playbook calls Outlit's MCP to get a structured customer profile -- billing status, usage trends, open support issues, recent conversation signals, action boundaries -- rather than calling five upstream APIs and reconciling the results itself. Outlit also includes an agent builder for teams that want Outlit to run the monitoring and action workflow directly, with configurable instructions, controls, and approval gates.

The enterprise tier adds SSO/SAML, audit logs, permissions and approvals, and source-level provenance tracing. SOC 2 Type II and ISO 27001 certifications are claimed. Outlit advertises a 30-minute time-to-value, suggesting a connector-first, no-configuration approach rather than requiring field mapping or workflow building.

---

## 5. Key Wedge and Differentiation

The core wedge is identity resolution as a service for AI agents. CDPs are built for marketing pipelines and event streaming, not agent-time reasoning. CRMs store human-entered account records but do not automatically incorporate billing, product usage, or unstructured conversation context. Data warehouses centralize storage but do not resolve which account an agent should act on or provide real-time queryable interfaces with evidence. Generic AI agent platforms handle orchestration but assume context is already available upstream.

Outlit's differentiation combines: automated identity resolution across heterogeneous SaaS tools, evidence-attached structured facts derived from unstructured interactions, agent-native interfaces through MCP and API, and action boundaries that prevent agents from acting on unresolved or evidentially weak data. The action boundary concept -- where the context layer tells the agent what it is and is not allowed to do given the current state of evidence -- addresses a real safety concern in agentic deployments and is particularly novel.

The 30-minute go-live claim, if substantiated, is a meaningful moat: it suggests pre-built connectors and automatic configuration that would be difficult for an enterprise data team to replicate without months of integration work.

---

## 6. Customer Profile

**Primary buyer:** Head of Customer Success, VP of Revenue Operations, or Chief Revenue Officer at a B2B SaaS company with 50 to 5,000 employees. Economic pain is most acute where annual contract values are high enough to justify CS attention, customer data spans three or more systems, and the company is already experimenting with AI agents in GTM workflows.

**Secondary buyer:** Enterprise IT or Security, for the compliance and governance features including SSO, audit logs, and SOC 2.

**Early adopter profile:** Series B through D B2B SaaS companies with dedicated CS teams but without engineering resources to build custom data pipelines. Companies that have already deployed an AI assistant but found it failed because it did not know the customer.

**Expansion within account:** Start with one workflow such as renewal monitoring. Expand to onboarding, expansion, and support as the customer graph proves reliable. The platform becomes stickier as more connectors are active and more workflows depend on the resolved identity layer.

---

## 7. Business Model and Pricing

Public pricing is not available. The likely model is a SaaS subscription based on one or more of: number of customer accounts monitored, number of connected data sources, number of active agent workflows, or seat count. Enterprise tier adds compliance and governance features at a premium.

API and MCP consumption pricing is plausible for teams that use Outlit as infrastructure rather than a managed agent, analogous to data API pricing models charged per query or per customer profile resolved.

The 30-minute setup claim suggests a self-serve or low-touch sales motion at the SMB end, while the enterprise page with "talk to founders" and "request security brief" CTAs indicates high-touch enterprise sales at the upper end. At two people (founders only), the company is almost certainly pre-revenue or in very early revenue stages with design partners.

---

## 8. Competitive Landscape

**Direct competitors:** Vitally, Gainsight, ChurnZero, and Planhat are CS platforms that aggregate customer health data, built for human CSMs rather than AI agents. They produce dashboards, not agent-queryable context objects. People.ai is a revenue intelligence layer focused on sales rather than customer success.

**Adjacent threats:** Salesforce Data Cloud and Einstein represent the most dangerous incumbent threat for companies already in the Salesforce ecosystem. HubSpot is moving toward unified customer views within their platform but siloed to HubSpot data. Segment (Twilio), if it adds agent-native interfaces and identity resolution, competes directly.

**Developer-layer threats:** LangChain and LlamaIndex provide agent memory and context management but are developer tools, not out-of-the-box business solutions with pre-built connectors and enterprise compliance.

**The primary competitive risk:** A larger platform bundles customer context resolution into their core offering and makes a standalone layer unnecessary for the majority of the market. This risk is highest from Salesforce, which already has the CRM relationship and is building the Data Cloud layer.

---

## 9. Expansion Path

**Near-term (0 to 18 months):** Deepen connector library, improve identity resolution accuracy, build out the agent builder so Outlit can own the workflow execution layer in addition to the context layer. Establish first paying enterprise contracts.

**Medium-term (18 to 36 months):** Expand from CS into adjacent GTM functions -- sales intelligence for reps preparing for calls, support for tickets with full customer context attached, revenue operations for forecast accuracy. Each new function uses the same underlying customer graph, increasing data network effects within an account.

**Long-term:** Become the authoritative customer data layer for an enterprise's entire AI stack. Every agent that touches a customer queries Outlit rather than hitting upstream APIs directly. At this scale, it is a platform business with high switching costs: the resolved identity graph is the moat, not the connectors.

**Geographic expansion:** The problem is not US-specific. English-language markets in the UK, Australia, and Canada are natural first expansions. Any B2B SaaS company globally faces the same data fragmentation problem.

---

## 10. What Is Missing from Public Data

- Revenue and traction: No ARR, customer count, or growth rate is publicly disclosed. Zero news coverage and zero job postings are consistent with a company still in design-partner mode.
- Connector depth: The website lists integrations but does not specify how many connectors exist, how deeply they integrate, or the maintenance burden as upstream APIs change.
- Identity resolution accuracy: The quality of the product hinges on resolution accuracy. No accuracy benchmarks or error rate data is public.
- Pricing: No public pricing. Business model and ACV are unknown.
- Founder backgrounds: Josh Earle and Leo Paz have minimal publicly available background information. Their prior experience in customer data, AI engineering, or enterprise sales is not visible from public sources.
- Agent builder maturity: Whether the dual positioning as both a context layer and an agent builder is a coherent strategy or premature expansion is unclear.
- Action boundary enforcement: Implementation details of how permissions are defined, enforced, and audited in practice are not public.

---

## 11. Founder Interview Questions

1. Walk me through the identity resolution algorithm in detail -- when two records from different systems might be the same customer, what signals do you use to make that judgment, and what happens when you are wrong?

2. What does your earliest design partner look like -- company size, tool stack, which workflow did you start with, and what measurable outcome have they seen from using Outlit?

3. You position Outlit as infrastructure for other agents via MCP and API and also as a managed agent itself -- which do you see as the primary go-to-market and how do you avoid channel conflict or product confusion between the two?

4. How does Outlit handle schema changes in upstream tools -- when Stripe or HubSpot updates their API or data model, what is the maintenance burden and who absorbs it?

5. Gainsight, Vitally, and ChurnZero are all building AI features into their CS platforms. Why will an enterprise choose a standalone customer context layer over an AI upgrade from their existing CS tool?

6. What does your 30-minute setup claim actually cover -- which connectors, how much data, and what is the experience for a customer whose data is dirtier or more complex than your prototype case?

7. What is the pricing model and what is your target ACV at which the unit economics of your current two-person team become viable?

8. Garry Tan is your group partner -- what specific advice or introductions has the YC relationship produced, and how are you leveraging the YC network for enterprise sales?

9. What is the evidence quality bar you require before an agent is allowed to act? How do you prevent an agent from taking a damaging action based on a false positive signal?

10. Where do you see the business in three years -- are you the infrastructure layer that every CS AI agent plugs into, or are you the CS AI agent itself, and how do you decide which direction to push?
"""

# ── OUTPAINT.COM ─────────────────────────────────────────────────────────────
outpaintcom = """\
# Investment Memo: Outpaint.com

**YC Batch:** W21
**Stage:** Growth (4-person team, 5+ years operating)
**Location:** New York City, NY
**Tagline:** AI that expands any video to fit any screen
**Website:** https://outpaint.com/

---

## 1. Industry Reality and Underlying Pain

Video has become the universal language of digital marketing, entertainment, and communication -- but screens have not converged. A piece of content filmed in cinematic 16:9 for television must also work as 9:16 vertical for Instagram Reels and TikTok, square for Instagram feed, ultra-wide for YouTube banners, and potentially IMAX 1.43 or 180-degree fisheye for immersive formats. Each format requires a different crop, different composition, and sometimes entirely different footage.

This multi-format requirement creates a severe production bottleneck for any organization that produces video at scale. The traditional solution is to shoot multiple versions during production -- expensive and logistically complex. The post-production solution is to hire editors to manually reframe and extend each clip, which can mean hours of work per format. For brands running performance-based ad campaigns, where a single winning UGC (user-generated content) clip may need to be reframed into 8 to 10 formats for CTV, social, and OTT placements, this becomes a genuine cost and velocity problem.

The emerging world of UGC-driven performance advertising has made this especially acute. Performance marketers may test 50 to 200 creative variants per month. When a UGC video wins in testing, they want to scale it across every channel immediately -- but the original creator filmed in 9:16, and CTV requires 16:9. The reshoot is not an option. The cost of professional reframing for every winning creative is prohibitive at scale.

---

## 2. Why This Problem Deserves a Company Now

**Generative AI for video has matured to production quality.** The technical capability to synthesize photorealistic video that seamlessly extends an original frame became commercially viable around 2020 to 2022. The models available in 2024 to 2026 can generate expanded video that preserves every original pixel and fills the surrounding frame with contextually appropriate, motion-consistent content.

**The CTV advertising market is growing rapidly.** Connected television ad spend is growing at 20 to 30 percent annually as streaming platforms open inventory to performance marketers. Performance ad buyers who built their creative processes around mobile-first 9:16 UGC video must now convert that inventory to 16:9 for CTV without rebuilding entire creative production workflows.

**Content libraries are enormous and growing.** Studios, brands, and media companies have years of legacy content filmed in one aspect ratio that has never been repurposed for modern formats. Batch reframing of large libraries represents a significant one-time revenue opportunity.

**The managed service model captures buyers who want outcomes, not tools.** By offering a send-and-receive service (send a video, get a reframed cut back) rather than just software, Outpaint captures customers who do not want to learn another editing tool and are willing to pay for the outcome.

---

## 3. What Customers Did Before

**Shoot multiple versions:** For professional productions, film the same scene multiple times with different framing. Expensive, logistically complex, requires advance planning.

**Manual reframing in editing software:** Use Adobe Premiere, DaVinci Resolve, or Final Cut Pro to pan, zoom, and crop within the original frame. Loses visual information at the edges; cannot add content that was not in the original shot.

**AI-assisted auto-reframe tools:** Adobe Premiere Auto Reframe and CapCut auto-crop identify and follow the subject but still crop the original frame rather than expanding it -- they cannot generate new content in the extended area.

**Outsource to offshore editing teams:** Use services via Fiverr or dedicated post-production vendors for manual frame extension. Slower, quality-variable, not scalable.

**Simply not repurpose content:** Accept that a 16:9 video will have black bars or cropped composition on vertical placements. Many brands do this, accepting suboptimal performance.

Outpaint's differentiation is the outpainting technique applied to video -- not cropping, but genuinely expanding the canvas while preserving every original pixel. This is technically harder than image outpainting due to the temporal consistency requirement across frames.

---

## 4. Product Mechanics

Outpaint operates a fully managed service model.

**Intake:** Customer sends a video file (any format, length, or resolution) or pastes a link, along with specification of the target aspect ratio, crop, or perspective.

**Processing:** Outpaint's AI models process the video, extending the canvas to the target dimensions while preserving the original footage pixel-for-pixel within the original bounds and generating temporally consistent, contextually appropriate content in the expanded region. The challenge -- and the technical moat if it works -- is maintaining consistency of the generated area across thousands of frames in a clip.

**Delivery:** Returns a seamless expanded video file in the customer's chosen format, ready to publish. No plugins, no timeline work, no editing on the customer's end.

**API access:** For high-volume customers such as brands and agencies, an API is available for automated pipeline integration -- enabling a brand to programmatically submit winning creative and receive all format variants without human intervention.

**Supported formats:** At minimum 16:9 (widescreen), 9:16 (vertical), square, IMAX 1.43, 180-degree fisheye, and 360-degree -- a broader format range than most competitors.

**Primary use cases:** Ad Reframe (converting winning UGC ads from 9:16 to 16:9 for CTV placement) and general video format expansion for social media, broadcast, and immersive media. The company launched previously as QuickVid with short-form video generation features before narrowing to the reframing focus, suggesting a deliberate period of product iteration.

---

## 5. Key Wedge and Differentiation

**Canvas expansion versus cropping:** The fundamental technical distinction is that Outpaint adds new visual content to the frame rather than repositioning the existing frame. Auto-reframe tools from Adobe and others crop and track -- they lose information. Outpaint synthesizes -- it preserves all original information and adds more. For compositions where the subject is centered and the brand cares about showing environmental context, this is not a marginal improvement.

**Managed service versus software:** By handling the processing rather than selling software, Outpaint removes the learning curve and quality assurance burden from the customer. For performance marketers who are not video editors, this is often the decisive advantage.

**Multi-format from one submission:** One video submission can produce output for any canvas, simplifying asset management compared to running separate tools per format.

**API for automation:** The API targets the high-volume segment -- large brands and agencies that run creative testing at scale and need format conversion to be a zero-friction pipeline step, not a human task.

---

## 6. Customer Profile

**Primary buyer (performance marketing):** DTC brands and performance marketing agencies running UGC-based paid social campaigns at scale, needing to convert winning creatives to CTV format without reshoot cost. Decision-maker: Head of Performance Marketing, Creative Director.

**Primary buyer (media and entertainment):** TV and film studios, OTT platforms, and sports organizations converting legacy or new productions to new aspect ratios for new distribution windows. Decision-maker: Post-production supervisor, VP of Content Operations.

**Secondary buyer:** Social media managers at brands repurposing video content across platforms without hiring editors.

**Enterprise and API buyer:** Brands and agencies processing 100 or more video conversions per month who want automated pipeline integration rather than manual submission.

---

## 7. Business Model and Pricing

No public pricing. Based on the service model and "book a call" CTA for all conversions, this appears to be a sales-assisted model. Likely pricing structures include per-video pricing based on length, resolution, and number of output formats; monthly subscription tiers based on volume; and enterprise and API custom contracts.

At 4 people and 5-plus years of operation (founded 2020, W21 batch), the company has had significant time to find product-market fit. The pivot from QuickVid to Outpaint.com and the reframing focus suggests the current product is the result of that iteration. Revenue visibility is limited from public data.

---

## 8. Competitive Landscape

**Direct AI video reframing competitors:**
- Adobe Premiere Auto Reframe: Smart subject-tracking crop. Does not expand the canvas; loses edge information. Accessible to Adobe subscribers already.
- CapCut and TikTok tools: Strong auto-crop features for UGC creators but not for brand-scale API-driven workflows.
- Runway ML, Pika, Kling AI: Generative video tools that can perform some outpainting tasks, but their primary product is video generation. Growing fast and well-capitalized.
- Google Veo and OpenAI Sora: Foundation models that could theoretically perform outpainting as a feature. Not productized for this specific workflow yet, but a significant latent threat.

**Managed service competitors:**
- Professional post-production shops: Manual editing, expensive, slow, but trusted for high-stakes projects.
- Offshore editing services: Cheap, slow, quality-variable.

**The primary competitive risk:** The generative video space is moving extremely fast. If a frontier model provider bundles high-quality aspect ratio conversion into a low-cost subscription, the standalone Outpaint.com service faces existential pricing pressure. The moat must come from quality, managed-service positioning, or API integration depth -- not the underlying model capability alone.

---

## 9. Expansion Path

**Near-term:** Deepen the API and enterprise sales motion for performance marketing agencies and large brands running CTV advertising. The CTV advertising market specifically -- converting UGC 9:16 to 16:9 -- is a high-value wedge with clear ROI: a brand that spends significantly on a winning UGC creator's content can invest modestly in reframing and unlock CTV distribution without an expensive reshoot.

**Medium-term:** Expand into adjacent video transformation workflows -- subtitle and overlay repositioning for new aspect ratios, color grading adaptation, tempo adaptation for platform-specific length requirements. Become a comprehensive video adaptation platform rather than a single-transformation tool.

**Long-term:** Either become the infrastructure API that creative platforms and ad tech companies call when their users need format conversion (embedded in Canva, Figma, or major social platforms), or move up-market into a full creative adaptation platform for enterprise brand studios competing with Celtra and Smartly on creative automation for paid media.

**Content library digitization:** Major studios and broadcasters have massive archives of legacy-format content needing conversion for new distribution contexts. One-time but large engagements.

---

## 10. What Is Missing from Public Data

- Revenue and customer count: No financial data is public. Five-plus years of operation with 4 people raises questions about growth trajectory.
- Quality benchmarks: The core claim of every original pixel preserved and seamless expansion has no public accuracy data, artifact rate, or third-party evaluation. Quality is the entire product.
- Processing time and cost per video: The economics of a managed AI video service depend heavily on compute cost versus revenue per video.
- Pivot history rationale: The company launched as QuickVid with multiple products before focusing on outpainting. The strategic reasoning and learnings are not documented publicly.
- API customer case studies: No public cases showing how the API is used at scale or what results brands achieve.
- Competitive differentiation versus Runway and Kling: As frontier models add outpainting capabilities, the technical moat needs clearer articulation.
- Founder team depth: 4-person team at a company 5-plus years old. Whether the team has deep AI research capability or is primarily go-to-market focused is unclear.

---

## 11. Founder Interview Questions

1. Your company has been running for 5-plus years and launched at least four distinct products across QuickVid and Outpaint -- what did each iteration teach you, and why is the current reframing product the one that will achieve scale?

2. How does your outpainting model handle the hardest cases -- fast motion, complex backgrounds, multiple moving subjects -- and what is your artifact or quality failure rate on real customer submissions?

3. Runway, Pika, Kling, and Google Veo are all building generative video capabilities that include outpainting as a feature. What happens to your business if a frontier model provider offers expand any video to any aspect ratio for a very low per-minute cost in 18 months?

4. What is the current revenue run rate and growth trajectory, and what do the unit economics look like -- cost per video processed versus revenue per video?

5. Describe your ideal enterprise API customer -- what does their workflow look like, how many videos per month, and what is the contract value?

6. You claim to preserve every original pixel -- walk me through technically how you ensure perfect fidelity of the source region, especially with lossy input codecs and re-encoding.

7. Who are your best three current customers and what measurable business outcome have they attributed to using Outpaint -- for example, reduction in production cost, CTV performance improvement, or time to market?

8. The managed service model has low switching costs -- what prevents a customer from using Runway or another tool next month if the output quality is similar?

9. What is your compute infrastructure and margin structure? As video processing is GPU-intensive, how do you maintain margins as volume scales?

10. Is the longer-term vision to remain a focused video reframing service, or to expand into a broader creative adaptation platform -- and how does that choice affect hiring, pricing, and fundraising strategy?
"""

# ── OUTPUT BIOSCIENCES ───────────────────────────────────────────────────────
output = """\
# Investment Memo: Output Biosciences

**YC Batch:** S21
**Stage:** Early-growth (8-person team, 4+ years operating)
**Location:** New York City, NY
**Tagline:** The foundation for the next era of biology
**Website:** https://www.outputbio.com/

---

## 1. Industry Reality and Underlying Pain

Drug discovery has one of the worst return-on-investment profiles of any industry: it takes 10 to 15 years and $2 to $3 billion on average to bring a single drug to market, with a clinical failure rate exceeding 90 percent. The vast majority of that failure occurs because our understanding of biology at the molecular level is incomplete. We do not know, with sufficient precision, how proteins fold and interact, how small molecules modulate those interactions, how those effects cascade through cellular systems, or why a compound that works in a mouse fails in a human.

The fundamental problem is that biological systems are extraordinarily complex and operate across multiple scales simultaneously -- from quantum-level molecular interactions to cellular signaling networks to whole-organism physiology. Current approaches address this complexity by specializing: structural biologists study protein shape, computational chemists model binding affinity, systems biologists model pathway dynamics, clinical researchers study patient outcomes. These disciplines rarely talk to each other in a formalized, machine-readable way. Each produces data in its own format with its own assumptions that cannot easily be integrated into a single unified model.

The result is that drug discovery remains heavily empirical and serendipitous: scientists generate and test hypotheses in cycles measured in months and years, with most hypotheses failing because the underlying biology was more complex than the model assumed. The promise of AI in drug discovery is to compress this cycle by building models that can reason over the full complexity of biological systems -- predicting not just whether a molecule will bind to a target, but whether that binding will have the desired downstream effect in the disease context of a real patient.

---

## 2. Why This Problem Deserves a Company Now

**Foundation model capability has reached a threshold.** The success of AlphaFold2 in 2020 demonstrated that deep learning could solve protein structure prediction at near-experimental accuracy -- a problem that had resisted 50 years of traditional approaches. This proved that biological complexity at the molecular level is, in principle, learnable from data. Output Biosciences is attempting to extend this into a system that reasons over biological interactions causally, not just correlationally.

**Biological data has reached scale.** The genomic revolution (cheap sequencing), protein structure databases (AlphaFold DB, PDB), molecular interaction databases, and decades of published experimental data have created training sets large enough to support foundation model approaches. Output specifically cites reasoning emerging from the molecules alone, suggesting their models learn biological principles emergently from molecular data rather than being hand-engineered with domain rules.

**The reasoning gap is unsolved.** Most current AI drug discovery tools are specialized predictors: they answer whether a molecule will bind to a protein or what the expression level of a gene is. Output Biosciences appears to be pursuing something more ambitious: models that can reason over biological interactions causally, enabling prediction of downstream effects that purely correlational models miss. This Mechanistic Reasoning framing positions them against tools like Schrodinger, Insilico Medicine, and Recursion -- which primarily offer improved prediction, not mechanistic understanding.

**Integrated AI labs are a defensible structure.** The model of building a fully integrated AI lab with proprietary models plus wet lab plus computational pipeline plus therapeutic programs creates synergistic advantages: models trained on internal experimental data, experiments designed by the models, and a continuous improvement loop that pure software companies cannot replicate.

---

## 3. What Customers Did Before

Output Biosciences describes itself as a fully integrated AI lab building its own therapeutic programs, not a platform that sells to pharma customers. The path traditional drug discovery takes:

**Target identification:** Often serendipitous or derived from academic research, with limited mechanistic understanding of why a target is disease-relevant.

**Hit finding:** High-throughput screening of large compound libraries (often more than 1 million compounds) to find binders. Expensive, slow, and produces many false positives.

**Lead optimization:** Medicinal chemists iteratively modify hit compounds using structure-activity relationships based on experimental feedback. Cycles of three to six months per iteration.

**ADMET prediction:** Late-stage computational prediction of absorption, distribution, metabolism, excretion, and toxicity -- often when expensive synthesis work has already been done.

AI tools from Schrodinger, Exscientia, Insilico, and Recursion have improved each of these steps incrementally. Output's claim is that their Mechanistic Reasoning models provide something qualitatively different: understanding of why a biological interaction occurs, enabling prediction of downstream effects that purely correlational models miss.

---

## 4. Product Mechanics

Public information is extremely limited -- the research page requires a login and the website is sparse. From what is available:

**Mechanistic Reasoning Models:** Output has built foundation models where reasoning over biological interactions at the molecular level emerges from the molecules alone. This suggests models trained on molecular interaction data (protein sequences, structures, small molecule properties, experimental binding and activity data) with an architecture that emphasizes interpretable, causal reasoning over molecular mechanisms. The "from the molecular level up to whole systems" language suggests multi-scale modeling: starting with molecular interactions and building up to cellular and system-level predictions.

**Fully Integrated Lab:** This typically means computational biology and AI model development in-house, wet lab capabilities for experimental validation of computational predictions, and a therapeutic program pipeline driven by the AI models -- with AI and biology informing each other in a closed loop.

**Research access:** The research page is gated behind email registration, suggesting Output is protecting early-stage findings while building a track record. This is common for AI biotech companies that do not yet want to publish before filing IP.

**Active hiring:** Eight open job postings at a company of 8 people (4-plus years old) suggests the company is transitioning from an early research phase to a scale-up phase with active drug programs.

---

## 5. Key Wedge and Differentiation

**Mechanistic Reasoning as a distinct paradigm:** Most AI drug discovery tools are discriminative -- they predict a property such as binding affinity or toxicity from molecular inputs. Output claims to build models that reason mechanistically, understanding the causal chain from molecular interaction to biological effect. If this works at the level claimed, it would enable prediction of off-target effects before synthesis, understanding of why a drug fails in a disease context even if it binds well to the target, and rational design of drugs that achieve specific downstream pathway effects.

**AGBI (Artificial General Biological Intelligence):** The company uses the term Artificial General Biological Intelligence to describe their ambition -- models that understand biology across all scales from molecules to whole systems. This is a bold long-term claim that, if achieved, would be transformatively valuable for drug discovery and biology research broadly.

**Fully integrated structure:** Unlike pure software AI companies that sell platforms or licenses, Output owns the entire stack from model to experiment to program. The models are continuously improved by real experimental results, and the therapeutic programs are designed by the most capable models available -- a self-reinforcing advantage over time.

---

## 6. Customer Profile

Output Biosciences appears to be primarily building proprietary drug programs rather than selling software or services to pharma. In this model:

**Primary near-term revenue source:** Research partnerships or licensing deals with large pharmaceutical companies. A pharma company might co-develop a drug candidate with Output in exchange for milestone payments and royalties, providing Output with non-dilutive capital while the pharma company gets access to novel biology.

**Primary long-term value creation:** IND filings and clinical programs based on Output's internally developed drug candidates, with the company either partnering at Phase 1 to 2 or advancing independently.

**Secondary potential:** Platform licensing to pharma or biotech for access to the Mechanistic Reasoning models and associated workflow, similar to how Schrodinger and Recursion generate platform revenue alongside their internal programs.

The eight open job postings could indicate hiring across computational biology, wet lab biology, and possibly early chemistry or clinical development roles -- suggesting the company is expanding capabilities across the full drug discovery spectrum.

---

## 7. Business Model and Pricing

For a fully integrated AI drug discovery company, the typical business model stages are:

**Stage 1 (likely current):** Equity-funded research with no revenue. Build models, identify targets, validate computationally, begin early experimental validation.

**Stage 2:** Research partnerships with pharma companies. Pharma pays for access to Output's models and co-develops specific programs. Revenue is milestone-based with upfront fees plus milestones and royalties.

**Stage 3:** Out-licensing of drug candidates at preclinical or Phase 1 stage. Early-stage out-licensing deals for AI-discovered drugs historically range from $50M to $500M in total deal value with $5M to $50M upfront.

**Stage 4 (long-term):** Platform licensing revenue similar to Schrodinger's SaaS model for computational chemistry tools.

The company has no public revenue data. No Crunchbase presence suggests limited disclosed funding, whether from equity rounds, grants, or pharma partnerships.

---

## 8. Competitive Landscape

**Direct competitors (AI-integrated biotech):**
- Recursion Pharmaceuticals: Publicly traded, more than $1 billion raised. High-content imaging approach to biological discovery; acquired Exscientia. Very well-capitalized.
- Insilico Medicine: AI-first drug discovery with in-house programs; first AI-designed drug in Phase 2 clinical trials. Pioneer of end-to-end AI drug discovery.
- Relay Therapeutics: Computationally-driven drug discovery focused on protein motion; publicly traded.
- Genesis Therapeutics and Valo Health: AI drug discovery with structural biology and generative chemistry focus.

**Platform competitors (selling tools to pharma):**
- Schrodinger: Physics-based computational chemistry platform with established enterprise relationships.
- BioNemo (NVIDIA): Foundation models for molecular biology made available to pharma as infrastructure.
- Isomorphic Labs (Google DeepMind spinout): Access to AlphaFold infrastructure and Google-scale compute.

**The existential competitive threat:** Isomorphic Labs has access to AlphaFold, Google-scale compute, and DeepMind talent. If they pursue the same mechanistic reasoning approach with superior resources, Output needs a significant head start in unique biological insights or experimental data to maintain differentiation.

---

## 9. Expansion Path

**Near-term:** Validate Mechanistic Reasoning models against published experimental data; file patents on novel biological insights generated by the models; establish first research partnership or grant funding.

**Medium-term:** Advance one to two internally developed drug candidates to IND stage; raise a Series A or B to fund IND-enabling studies; establish the track record that justifies pharma partnership conversations.

**Long-term (10-plus years):** Multiple drug programs in clinical development; platform licensing revenue from pharma; potential public offering or acquisition by large pharma if programs validate.

**Adjacent expansion:** The "from molecular level up to whole systems" framing suggests ambitions beyond small molecule drugs -- biologics such as antibodies and peptides, cell therapy target identification, and synthetic biology applications are all within scope of a true AGBI system.

---

## 10. What Is Missing from Public Data

- Founder identities: The company.yaml lists no founders, and the website provides no team information. This is highly unusual and makes evaluation very difficult.
- Scientific publications or preprints: A company claiming novel AI models for biology would typically publish research. No publications are visible, which may mean very early stage or deliberate stealth.
- Funding history: No disclosed rounds, no Crunchbase presence. Either bootstrapped, grant-funded, or in stealth fundraising.
- Drug programs: What specific diseases or targets is Output working on? Without this, it is impossible to assess the quality of the biology or the commercial opportunity.
- Validation data for Mechanistic Reasoning models: The core claim needs experimental or benchmark validation. None is public.
- Wet lab capabilities: "Fully integrated" implies experimental biology capability. Where and how large is the wet lab? What assays can they run?
- Distinction from AlphaFold ecosystem: How does Output's approach differ from or improve upon the AlphaFold-based tools now widely accessible?

---

## 11. Founder Interview Questions

1. Who are the founders and what are their backgrounds -- specifically, what is the mix of AI and ML research expertise and wet lab biology experience on the founding team?

2. What does Mechanistic Reasoning mean concretely -- can you give a specific example where your model predicted a biological outcome (such as a drug's mechanism of action or failure mode) that a purely correlational model would have missed, validated by experiment?

3. How do you define and measure AGBI progress -- what are the intermediate milestones between where you are today and a model that can reason over biology from molecular to whole-system scale?

4. What specific disease area or target class are you pursuing with your first internal program, and why?

5. You have 8 job postings at an 8-person company -- what roles are you hiring and what does the team look like 12 months from now in terms of size and expertise mix?

6. How does Output's approach differ from what Isomorphic Labs is building, and why would a pharma partner choose Output over a collaboration with Isomorphic?

7. What is your funding history and runway? How have you funded the research to date, and what milestones do you need to reach before your next fundraising event?

8. What are the earliest pieces of external validation -- benchmark performance, wet lab results, or partnership interest -- that you can share, and what do they demonstrate about the quality of your models?

9. Recursion, Insilico, and Exscientia all promised to compress drug discovery timelines, yet clinical success rates for AI-designed drugs remain similar to traditional approaches. What specifically does Output do differently that addresses the underlying biology problem rather than just the search efficiency problem?

10. What is the exit or value creation path you envision -- are you building toward an IPO, a pharma acquisition, or a licensing platform, and what milestone events would trigger each path?
"""

# ── OUTRIVAL ─────────────────────────────────────────────────────────────────
outrival = """\
# Investment Memo: OutRival, Inc.

**YC Batch:** W19
**Stage:** Growth (15-person team, 7+ years operating)
**Location:** Miami, FL
**Tagline:** Outbound AI Agents for Education, Insurance, and Travel
**Website:** https://outrival.com/

---

## 1. Industry Reality and Underlying Pain

Enterprises in education, insurance, and travel share a common revenue problem: their business model depends on initiating millions of proactive conversations with potential or existing customers, at exactly the right moment, to convert interest into enrollment, a policy into a sale, or a browsed itinerary into a booking. The economics of these industries hinge on conversion rates and contact rates that human sales and outreach teams cannot sustain at the scale required.

**Higher Education Admissions:** Universities receive tens of thousands of inquiries per year but have admissions counselor-to-prospect ratios that make personalized follow-up impossible. A student who inquires and does not hear back within 48 hours is likely to enroll elsewhere. First-generation students, adult learners, and career-changers require more touchpoints, more financial aid guidance, and more personalized engagement than traditional students. Most admissions offices handle this with bulk email campaigns and overworked counselors.

**Insurance:** Insurance carriers, MGAs (managing general agents), and TPAs (third-party administrators) need to contact thousands of inbound leads, cross-sell to existing policyholders, and reach out proactively at renewal time. Licensed producers are expensive; contact rates with cold calling are low; compliance requirements add friction. The gap between lead volume and licensed staff capacity is enormous.

**Travel:** Hotels, travel agencies, and tour operators need to convert browsing intent into bookings, handle pre-trip changes, and manage high-volume customer service around itinerary questions. Human agents on hold queues are expensive and slow, and customers increasingly expect instant responses.

Across all three verticals, the underlying problem is the same: proactive outbound communication at scale -- calls, texts, and emails -- requires human labor that is expensive, hard to hire, hard to train, and difficult to sustain at volume, yet the conversion opportunity is highest in the first minutes and hours after a prospect signals intent.

---

## 2. Why This Problem Deserves a Company Now

**Conversational AI has crossed the phone-voice quality threshold.** As recently as 2022, AI voice agents were clearly robotic -- detectable within seconds, leading to call abandonment. By 2024 to 2026, large language models combined with advanced text-to-speech produce voice conversations that are difficult to distinguish from humans in a phone context. This removes the primary objection from both prospects (degraded experience) and enterprise buyers (brand risk).

**Outbound conversation economics are transforming.** A human SDR or admissions counselor making outbound calls costs $60,000 to $80,000 per year in salary and benefits, can make 80 to 120 calls per day, and achieves 5 to 15 percent contact rates. An AI agent can make unlimited concurrent calls, achieve similar or better contact rates, and cost a fraction of human labor -- enabling enterprises to scale outbound to the full prospect population rather than a sampled portion.

**Vertical specialization matters.** Generic voice AI platforms (Bland AI, Vapi, Retell) provide infrastructure but leave the buyer to build compliance scripts, integration with vertical-specific CRMs, and domain-specific conversation flows. OutRival's vertical focus positions them to deliver pre-built, compliant, integrated solutions rather than requiring buyers to assemble their own.

**Founder domain expertise from Career Karma:** Founders Ruben Harris and Timur Meyster built Career Karma, which was acquired by Climb Credit in September 2025. Building and exiting a company in the education and workforce training space gives them domain credibility and relationships specifically in higher education admissions -- their first and primary vertical.

---

## 3. What Customers Did Before

**Higher Education:**
- Manual counselor outreach: Call every inquiry from a list. Contact rates of 10 to 20 percent, counselors burning out, inconsistent follow-up quality.
- CRM-driven drip email campaigns: High volume, low conversion, no real-time responsiveness.
- Chatbots on websites: Answer FAQs passively; do not initiate proactive outreach or conduct real conversations.
- Third-party enrollment support services: Companies like EAB, Liaison, and Ruffalo Noel Levitz offer enrollment management consulting and technology, but at high cost and long implementation timelines.

**Insurance:**
- Dialer-based SDR teams: Human teams with power dialers, high cost, compliance risk, high staff churn.
- Email drip sequences: Low conversion on stale leads; do not restart the conversation in real time.
- Third-party lead follow-up vendors: Outsourced lead nurturing with questionable quality and compliance risk.

**Travel:**
- Call centers: Expensive, often offshore, long hold times, inconsistent quality.
- Live chat: Requires human agents on the other end; not scalable for the volume of travel browsing intent.
- Email booking abandonment campaigns: Low urgency, low conversion.

The common thread: high-value, time-sensitive outbound conversations at scale are either prohibitively expensive (human labor) or too low-quality to convert (batch email and passive chatbots).

---

## 4. Product Mechanics

OutRival builds AI agents that conduct outbound calls, send texts, and write emails on behalf of enterprise customers.

**Agent configuration:** Enterprise customers define the persona, script guidelines, compliance requirements, and conversation goals for each agent type. Examples include:
- Admissions Assistant: Engages students from inquiry to enrollment, answers questions, sends follow-ups
- Financial Aid Advisor: Handles tuition, aid, and billing queries
- Outbound Qualify (insurance): Converts marketing responses and inbound inquiries into live conversations with licensed producers
- Booking Assistant (travel): Answers trip questions, finds itineraries, secures bookings
- Patient Intake Assistant (healthcare): Completes pre-visit tasks

**Multi-channel execution:** Agents can call, text, and email -- adapting the channel to prospect preference and context. A prospect who does not answer a call gets a text; a prospect who replies to an email gets a follow-up call.

**CRM and system integration:** Agents are connected to the enterprise's existing CRM and workflow systems to pull contact lists, log conversation outcomes, and trigger downstream actions such as scheduling campus visits or routing qualified insurance leads to licensed producers.

**Go-live in under 2 weeks:** This claim suggests a product designed for rapid deployment with pre-built integrations for common vertical-specific tools, rather than requiring extensive custom engineering.

**Scale:** The company claims millions of proactive conversations monthly, suggesting multiple large enterprise customers running high volumes.

---

## 5. Key Wedge and Differentiation

**Vertical depth over horizontal breadth:** OutRival competes against horizontal voice AI platforms by providing pre-built, compliance-aware, vertically-integrated solutions. An admissions office does not want to hire an AI engineer to build a FERPA-compliant enrollment conversation workflow on top of a generic API -- they want a vendor who already knows how Slate works, what FERPA requires, and what questions students typically ask about financial aid.

**Founder domain expertise:** Career Karma gave Harris and Meyster years of direct experience in the higher education enrollment and workforce training market. They understand the buyer, the compliance environment, and the typical pain points in a way that a horizontal platform cannot replicate from a product perspective alone.

**Two-week deployment speed:** Enterprise software that deploys in two weeks is a meaningful differentiator against traditional enrollment management systems that take 6 to 18 months to implement.

**Multi-vertical expansion reduces single-vertical risk:** By operating in education, insurance, and travel simultaneously, OutRival reduces dependency on any single vertical's regulatory or market dynamics. The insurance vertical launch in April 2026 signals they are successfully executing the multi-vertical playbook.

---

## 6. Customer Profile

**Higher Education:**
- Admissions offices at 4-year universities, community colleges, and for-profit training programs
- Buyer: VP of Enrollment or Chief Enrollment Officer
- Key metric: Cost per enrolled student; improvement in enrollment yield rate
- Decision trigger: Counselor capacity constraints; competitive pressure from enrollment decline

**Insurance:**
- Carriers, MGAs, and TPAs running outbound lead follow-up for personal or commercial lines insurance
- Buyer: VP of Sales, Head of Distribution, or Chief Marketing Officer
- Key metric: Cost per qualified lead; contact rate on inbound leads; conversion rate
- Decision trigger: Lead volume exceeding human capacity; licensed producer recruitment difficulty

**Travel:**
- Hotels, travel agencies, tour operators, cruise lines
- Buyer: VP of Sales, Director of Reservations, or Head of Customer Experience
- Key metric: Booking conversion rate; cost per booking; CSAT
- Decision trigger: Call center cost reduction; handling volume spikes during peak seasons

**Secondary (emerging):** Healthcare (patient intake assistant) appears on the website, suggesting a fourth vertical in exploration.

---

## 7. Business Model and Pricing

Public pricing is not disclosed. The likely model is a monthly or annual SaaS subscription based on conversation volume (number of calls, texts, or emails sent), number of agent deployments, or a base platform fee plus usage. Enterprise pricing likely includes implementation fee, monthly platform fee based on volume tier, and custom enterprise contracts for large institutions with guaranteed SLAs.

At 15 employees in Miami with the need to sustain sales, engineering, and operations, the company likely needs $1.5M to $3M ARR minimum to operate sustainably, with growth toward a $5M to $15M ARR range for a Series A or B narrative. The insurance vertical launch in April 2026 suggests active new revenue streams being developed.

The two-week go-live positioning is consistent with a product priced at $30,000 to $200,000 ACV -- enough to justify enterprise sales but accessible enough to avoid a lengthy procurement cycle.

---

## 8. Competitive Landscape

**Horizontal AI voice platforms:**
- Bland AI, Vapi, Retell AI: API-first voice AI platforms that provide infrastructure. Lower cost per conversation but require significant engineering and domain expertise to build production-ready vertical workflows.
- Synthflow, Air AI: Similar infrastructure-layer voice AI products.

**Vertical-specific competitors (education):**
- EAB Navigate: Market leader in enrollment management technology; now adding AI features. Deep existing relationships with thousands of universities. Well-resourced incumbent.
- Element451: AI-first CRM for higher education admissions focused on AI-driven student engagement.
- Mongoose Research: Conversational texting platform specifically for higher ed focused on text-based AI rather than voice.

**Vertical-specific competitors (insurance):**
- Hi Marley: AI text platform for insurance claims communication. Focused on inbound claims, not outbound sales.
- Capacity and Ushur: Insurance automation platforms with voice and chat AI components.

**Key competitive dynamic:** EAB represents the most dangerous incumbent threat in higher education -- they have existing relationships with 1,500-plus universities and the resources to build AI voice features. OutRival must win on deployment speed, cost, and conversation quality before EAB AI becomes production-ready.

---

## 9. Expansion Path

**Near-term:** Deepen education penetration with the Admissions Assistant; establish the insurance vertical (launched April 2026) with initial carrier and MGA customers; explore travel and healthcare as additional verticals.

**Medium-term:** Build a self-serve or low-touch tier to capture smaller institutions that cannot afford EAB but face the same enrollment challenges. Expand internationally -- enrollment challenges are not US-specific.

**Long-term platform play:** Become the multi-channel outbound AI agent platform that owns the category across regulated industries where trust, compliance, and domain expertise matter. The common thread across education, insurance, and travel is high-stakes conversations where the agent needs to be knowledgeable, compliant, and conversion-focused.

**Career Karma relationship:** Climb Credit's acquisition of Career Karma (September 2025) could create a channel for OutRival into Climb Credit's portfolio of career training institutions -- a natural extension of the higher education vertical.

---

## 10. What Is Missing from Public Data

- Revenue and traction: No ARR, MRR, customer count, or growth rate is public. The company has been operating since 2018 with 15 employees -- whether this reflects disciplined growth or slow scaling is unclear.
- Conversation volume and quality: The claim of millions of proactive conversations monthly needs context -- is this across all customers combined, or per customer? What is the human-detection rate and call abandonment rate?
- Regulatory compliance details: TCPA, FERPA (education), state insurance regulations, and GDPR all apply depending on vertical and geography. How OutRival handles consent, recording disclosures, and regulatory audits is not public.
- Unit economics per conversation: AI voice calls have meaningful compute costs (LLM inference + TTS + telephony). What is the cost per conversation and how does it compare to pricing?
- Customer case studies: No public case studies with measurable outcomes.
- Insurance vertical maturity: The insurance launch was April 2026. How many customers, at what ACV, and with what early results?
- Career Karma relationship: How does that history inform OutRival's strategy, relationships, and any ongoing obligations or non-compete considerations?

---

## 11. Founder Interview Questions

1. You built and sold Career Karma -- what specific relationships, domain knowledge, or distribution advantages did that experience give you for OutRival's higher education business, and how many of your current education customers came through that network?

2. Describe your largest current customer: which vertical, how many conversations per month, what measurable enrollment or revenue outcome have they achieved, and what is the ACV?

3. How do you handle the TCPA and state-specific regulatory compliance for outbound AI voice calls in insurance -- specifically, what consent mechanisms are required and how do you document them for each state?

4. EAB has relationships with 1,500-plus universities and is adding AI features. What is your strategy for competing with them when a Chief Enrollment Officer is evaluating options?

5. Your under-two-weeks to go live claim -- walk me through what that implementation actually involves, and what is the most common reason an implementation takes longer than expected?

6. What is the current MRR or ARR, and what is the breakdown by vertical? How fast is the insurance vertical growing since the April 2026 launch?

7. How does OutRival's voice quality and naturalness compare to Bland AI and Vapi? What specific technical advantages do your agents have in producing natural, converting conversations?

8. What percentage of your conversations result in a prospect explicitly identifying the agent as AI, and how do you handle that moment in the conversation? What is your policy on agent disclosure?

9. The travel vertical seems less developed than education and insurance -- what is the customer acquisition approach for travel and what early proof points do you have?

10. Where do you see OutRival in three years -- are you the AI admissions platform for higher education, a multi-vertical outbound AI platform, or something else, and what is the fundraising and hiring plan to get there?
"""

# ── OUTROVE / SAPIEN ─────────────────────────────────────────────────────────
outrove = """\
# Investment Memo: Sapien (formerly Outrove)

**YC Batch:** S25
**Stage:** Very early (2-person team)
**Location:** San Francisco, CA
**Tagline:** Synthetic populations for decisions
**YC Slug:** outrove / Product Brand: Sapien
**Website:** https://www.asksapien.ai/

---

## 1. Industry Reality and Underlying Pain

Every significant business decision -- which product to launch, what price to set, which marketing message to run, what policy to implement -- ultimately depends on predicting how real people will respond. The market research industry exists to answer this question and has historically offered two primary tools: surveys and focus groups.

Both suffer from the same fundamental flaw: stated preference is not revealed preference. When researchers ask people what they would do, people answer in ways that are socially acceptable, logically consistent, and pleasing to the researcher -- not in ways that actually predict their future behavior. A consumer who says they would pay $30 for an aluminum-free deodorant will, when standing in the grocery aisle, buy the $8 conventional option. This gap between stated and revealed preference -- well-documented in behavioral economics for decades -- makes traditional market research chronically overconfident and frequently wrong.

The problem is compounded by survey scale and representativeness. A standard consumer survey reaches 500 to 2,000 respondents, takes 4 to 8 weeks to field, costs $50,000 to $500,000, and often reaches a convenience sample that overrepresents easily-surveyed demographics. Focus groups amplify the problem further: 8 to 12 people in a room, susceptible to groupthink, facilitator bias, and social desirability effects. Neither method provides the segmentation granularity that modern decision-making requires.

Sapien's core claim is that they can model how real audiences behave -- not just what they say -- by building AI agents calibrated to actual behavioral data (transactions, records, cancellations, purchase history) rather than self-reported intent. The benchmark case study is compelling: human conjoint research estimated an aluminum-free deodorant claim was worth plus $1.97 in price premium; Sapien estimated plus $0.49; the observed shelf premium was approximately plus $0.03. Sapien was 4.2 times closer to market reality than the human conjoint study.

---

## 2. Why This Problem Deserves a Company Now

**LLM capability enables unprecedented persona simulation at scale.** The ability to ground AI agents in real behavioral data and run them through decision scenarios at scale -- 1,000 consumer profiles evaluated in minutes -- was not computationally or economically feasible before foundation models. Earlier simulation approaches such as agent-based modeling and discrete choice models required extensive hand-coding and produced brittle, narrow outputs.

**Behavioral calibration is newly possible.** The combination of (1) interview data capturing qualitative reasoning about why people switch, stay, trade down, or walk away, (2) behavioral data capturing revealed preference such as what people actually bought and canceled, and (3) LLM-based agents that can embody both dimensions creates a simulation capability meaningfully different from older approaches. The key innovation is grounding the synthetic population in real behavioral evidence, not demographic stereotypes.

**The market research industry is ripe for disruption.** The global market research industry is estimated at $90 to $100 billion annually. It is dominated by slow, expensive, human-labor-intensive methods. The industry has not fundamentally innovated on research methodology in decades. McKinsey, Ipsos, Nielsen, and similar players run surveys and focus groups for Fortune 500 clients at prices inaccessible to mid-market companies, and the outputs are often too slow and too aggregate to inform fast-moving decisions.

**Decision velocity is increasing.** Product cycles have accelerated. Performance marketing requires weekly or monthly creative testing decisions. Pricing adjustments happen in real time. A research method that takes 6 weeks and $200,000 per study cannot keep pace with a decision-making environment that requires actionable intelligence in days.

**Synthetic data and privacy constraints are converging.** Regulatory constraints on data collection (GDPR, CCPA, cookie deprecation) are making behavioral data harder to collect, while demand for behavioral insight is increasing. Synthetic populations calibrated to real data but not representing real individuals offer a privacy-preserving path to behavioral insight at scale.

---

## 3. What Customers Did Before

**Survey panels (Qualtrics, SurveyMonkey, Ipsos):** Online surveys at scale. Fast relative to traditional research but still subject to stated preference bias. Results in days to weeks; $5,000 to $50,000 depending on sample size and complexity.

**Conjoint analysis:** A more sophisticated survey technique that forces trade-off choices to infer preference weights. More predictive than simple surveys but still self-reported; requires specialized methodology expertise; takes weeks and costs $20,000 to $100,000-plus.

**Focus groups:** 8 to 12 people, qualitative, very susceptible to bias. $5,000 to $20,000 per group; often used for creative and messaging research.

**A/B testing:** Actual behavioral testing in live markets. Gold standard for revealed preference, but requires a product that is already live, a user base large enough to run the test, and time to accumulate statistical significance. Cannot test hypothetical scenarios.

**Consumer panels (Nielsen, IRI):** Longitudinal tracking of actual purchase behavior in panel households. Expensive ($100,000 to $1 million-plus), proprietary, available only to large enterprises.

The fundamental gap across all these methods: none can tell you quickly and cheaply how a specific new segment -- a market you have never studied, a configuration that has never existed -- would respond to a decision you are about to make.

---

## 4. Product Mechanics

Sapien's system operates in four layers based on public information.

**Layer 1 - Reasoning Corpus:** 100,000-plus first-person interviews capturing why people switch, stay, trade down, or walk away in their own words. This is the qualitative behavioral reasoning layer -- the "why" behind decisions. This corpus is presumably segmented, tagged, and used to train the behavioral models that power each synthetic persona.

**Layer 2 - Behavioral Calibration:** Observed behavioral data that corrects stated intent -- how people actually talk, choose, and act. This is the critical layer distinguishing Sapien from demographic-stereotype-based AI personas. The calibration data includes actual transaction records, purchase patterns, and behavioral signals that the synthetic agents must match. This is what allowed Sapien to estimate plus $0.49 when conjoint said plus $1.97 -- the calibration forced the models to reflect the constraint that price sensitivity in actual purchase behavior is far stronger than stated willingness-to-pay.

**Layer 3 - Ground Truth Records:** Transactions, records, and hard outcomes -- what people bought, paid, canceled, and came back for. These serve as the validation layer; any persona's outputs must be consistent with the aggregate behavioral record of real people in that segment.

**Layer 4 - Live Signal (on-demand interviews):** For segments or markets not well-represented in the existing interview corpus, Sapien fields real people -- new primary research -- to calibrate the models. This creates a feedback loop where novel decisions can be studied even for underrepresented audiences.

**Output:** Rather than a dashboard or an average number, Sapien delivers a prediction of what will happen -- segmented by audience -- and a recommendation for the decision most likely to win. The case study applied this to deodorant claim value, but the same methodology applies to pricing research, product launch decisions, campaign messaging tests, and policy impact modeling.

**Delivery model:** The website shows a "bring the decision you are about to make" framing and a "book a call" CTA. This suggests a project-based engagement model rather than a self-serve tool -- the current stage appears to be a managed research service.

---

## 5. Key Wedge and Differentiation

**Behavioral calibration, not demographic impersonation:** The most common criticism of AI-based market research is that AI personas are stereotypes -- they model what a typical person should say based on training data biases, not how real people in that segment actually behave. Sapien's differentiator is grounding each persona in real behavioral evidence: 100,000-plus interviews capturing qualitative reasoning, combined with transaction records and purchase data that force the models to match actual behavior. The case study result (4.2 times closer to shelf reality than human conjoint) is the proof point that needs to be replicated across more studies.

**Prediction over description:** Most market research tells you what people think. Sapien claims to predict what people will do -- including the gap between those two things. This is a materially more valuable output for decision-makers.

**Speed and cost:** Simulate 1,248 consumer profiles across 8 claims in minutes rather than fielding a 2,000-person survey over 6 weeks. The cost advantage enables research velocity that was impossible before.

**Segmentation at scale:** Rather than a single average response, Sapien can show how each segment responds differently -- enabling granular decision-making across product, pricing, and messaging dimensions simultaneously.

**Founder track records:** Ahmed ElShireef (previously co-founded Lothgha at $500K ARR and Cira Robot, a UN-recognized robot doctor) and Saif Elhager (built AiHello, an ad tech SaaS that hit 7 figures ARR) both have demonstrated track records of building revenue-generating businesses. This is unusual at the S25 stage and suggests strong execution capability.

---

## 6. Customer Profile

**Primary buyers:**
- Consumer brand companies (CPG, retail, DTC): Pricing decisions, product claim validation, new product launch testing. The deodorant case study is a direct example. Decision-makers: VP of Marketing, Head of Consumer Insights, CMO.
- Agencies and consultancies: Market research agencies serving brand clients; strategy consultancies advising on pricing and product. These are channel partners as much as direct customers.
- Private equity and investment firms: Market sizing, competitive landscape analysis, consumer response to portfolio company decisions before committing capital.
- Governments and policy organizations: Testing policy interventions before rollout. Sapien explicitly mentions governments as customers.

**Secondary buyers:**
- Pharmaceutical companies: Patient adherence, medication choice modeling, healthcare policy impact.
- Technology companies: Product feature prioritization, pricing page optimization, geographic expansion planning.

---

## 7. Business Model and Pricing

No public pricing. Based on positioning and the "book a call" CTA, the current model appears to be project-based research engagements. Typical market research project pricing suggests $5,000 to $50,000 per engagement depending on complexity, number of segments studied, and depth of analysis required.

**Potential evolution toward SaaS:** As the platform matures, a subscription model where clients run multiple studies per month becomes attractive. This would look like $2,000 to $10,000 per month for mid-market clients and $10,000 to $50,000 per month for enterprise.

**API and platform licensing (longer-term):** Agencies and consultancies who want to offer AI synthetic research under their own brand could license Sapien's models and data as a platform.

At two founders and S25 stage, the company is almost certainly pre-revenue or in early project-based revenue with a handful of design partners.

---

## 8. Competitive Landscape

**Direct AI synthetic population competitors:**
- Synthetic Users, Delphi, Persona.ai: Various AI persona and synthetic user research tools. Most use LLMs to simulate demographic personas without strong behavioral calibration -- exactly the stereotyping problem Sapien claims to solve.
- Remesh: AI-augmented research tools focused on processing real human survey responses faster rather than simulating synthetic populations.
- Quantilope: Modern survey platform with conjoint and max-diff methodology built in; faster than traditional research but still based on stated preference.

**Traditional market research incumbents:**
- Ipsos, Nielsen, Kantar, IDEO: Large firms with established client relationships, massive proprietary panels, and decades of methodological credibility. Slow to innovate, expensive, but deeply trusted.
- Qualtrics, SurveyMonkey: Survey software at scale. Faster and cheaper than agencies but still stated preference.

**Behavioral data providers:**
- Numerator (formerly InfoScout): Purchase receipt panel data; actual behavioral data at scale. A potential complement or competitor depending on how Sapien sources its calibration data.
- NielsenIQ: Retail measurement and consumer panel. Expensive proprietary data.

**The critical question:** Where does Sapien's behavioral calibration data come from, and is it proprietary? If the ground truth records are from proprietary sources that Sapien collected directly, that is a hard-to-replicate moat. If they rely on data that others can replicate, the calibration advantage is more fragile.

---

## 9. Expansion Path

**Near-term:** Build the case study library across multiple verticals and claim types. Every successful prediction validated against real-world outcomes is both a sales tool and a calibration improvement. The aluminum-free deodorant case is one; the company needs a dozen more across different categories and decision types.

**Medium-term:** Develop self-serve or lighter-touch interfaces for mid-market companies that cannot afford $50,000 research projects but make product and pricing decisions that a lower-cost simulation could inform. Build out the on-demand interview capability to allow clients to commission new interview data for segments not yet in the corpus.

**Vertical focus:** CPG and retail is a natural first vertical (proven case study; clear pricing and product claim use cases). Insurance, financial services, and healthcare all have high-stakes decisions where prediction quality is worth significant spend. Government and policy is high-value but long-sales-cycle.

**Data network effect:** Every engagement adds to the behavioral calibration database. More real-world validations improve the models. Over time, Sapien's models become more accurate because they are trained on more real-world behavioral evidence -- a genuine data moat if the calibration data is proprietary.

**Platform for agencies:** Research agencies are potential channel partners -- they can offer Sapien-powered synthetic research to their clients under their own brand, providing Sapien with distribution in exchange for white-label licensing.

---

## 10. What Is Missing from Public Data

- Data sourcing: Where do the 100,000-plus interviews come from -- proprietary interviews Sapien conducted, licensed data, or publicly available? How was the behavioral ground truth data (transactions, purchase records) acquired, and is it proprietary?
- Accuracy track record beyond one case study: The aluminum-free deodorant case is compelling but a single data point. How many other prediction-versus-reality comparisons exist, across how many verticals and decision types?
- Revenue and customer count: No ARR or customer data is public.
- Pricing model: No public pricing; unclear whether current engagements are project-based, retainer, or design partnerships without payment.
- Technical architecture: What models power the synthetic populations -- fine-tuned frontier models, custom-built agents, or something else? How is behavioral calibration implemented technically?
- Segment coverage: What consumer segments, geographies, and product categories does the corpus cover? What are the current gaps?
- Founder backgrounds in research methodology: ElShireef and Elhager have strong business-building credentials but no visible background in market research methodology. How do they defend the validity of their simulation approach to a skeptical Chief Insights Officer at a major CPG company?

---

## 11. Founder Interview Questions

1. The aluminum-free deodorant case study is compelling -- can you share three to five more examples where Sapien's prediction was validated against real-world outcomes, across different verticals and decision types, and what was the accuracy in each case?

2. Where does your behavioral calibration data come from -- specifically the transaction and purchase records you describe as ground truth? Is this proprietary data Sapien owns, licensed data, or data acquired from partners?

3. Traditional market researchers will challenge the methodology: why should a Fortune 500 Chief Insights Officer trust an AI simulation of consumer behavior over a 2,000-person primary survey? What is your methodological defense?

4. Walk me through the technical architecture of a Sapien simulation -- what models are being used, how are the personas instantiated, and how does behavioral calibration actually constrain the model outputs?

5. What is the current pricing per engagement, and what is the average deal value of your first customers or design partners?

6. You describe serving companies, governments, and investors -- which of these three is your primary go-to-market, and why?

7. Synthetic user research tools already exist and are criticized for stereotyping. How do you demonstrate to a potential customer -- concretely and quickly -- that Sapien's behavioral calibration makes it meaningfully more accurate than those tools?

8. What does the research corpus look like -- 100,000-plus interviews sounds large, but what categories, geographies, and demographics are represented, and where are the current gaps that would require fielding new live interviews?

9. Both founders have built businesses that reached 6 to 7 figure ARR in prior ventures. What is the timeline you expect to reach early meaningful revenue with Sapien, and what does the product need to look like by then?

10. If a large market research firm (Ipsos, Kantar) or survey platform (Qualtrics) decided to build a synthetic population capability with their existing behavioral data assets and client relationships, how does Sapien maintain a competitive advantage?
"""

w("outlit", outlit)
w("outpaintcom", outpaintcom)
w("output", output)
w("outrival-inc", outrival)
w("outrove", outrove)

print("All 5 memos written successfully.")
