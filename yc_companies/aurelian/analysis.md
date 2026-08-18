# Aurelian — VC Analyst Investment Memo

**YC Batch:** S22 | **Location:** Seattle, WA | **Category:** SaaS, GovTech, AI
**Team:** 45 (Max Keenan - CEO; James Liu - CTO) | **Founded:** 2022 | **Website:** aurelian.com
**Data Confidence:** High — YC profile is detailed with specific operational metrics; multiple crawled pages including main site, about, and solutions page; multiple press mentions in TechCrunch and local news with specific deployment details; NEA backing confirmed.

---

## Industry Reality and Underlying Pain

Emergency communications centers (ECCs), commonly known as 911 centers or Public Safety Answering Points (PSAPs), are the first point of contact for every emergency in the United States — a 240-million-call-per-year operation that runs on aging technology, insufficient staffing, and structural institutional inertia. The staffing crisis is the most acute symptom: the average emergency communications center is 30% understaffed nationwide, according to Aurelian's own description (a figure consistent with industry surveys from APCO International and NENA). In some urban centers, the vacancy rate exceeds 40%.

The causes of the staffing crisis are both structural and cyclical. Telecommunicator (dispatcher) work is intensely stressful — a six-hour shift of consecutive emergency calls, many involving trauma, produces cumulative psychological load that contributes to burnout and PTSD rates far above the general workforce. The training requirement is significant (typically 6-12 months of supervised training before a new hire can work independently), which means the cost of turnover is enormous. When centers are understaffed, remaining telecommunicators are asked to work mandatory overtime on already-demanding schedules, which accelerates burnout and attrition — a vicious cycle.

The technology infrastructure of most PSAPs is also severely dated. Many centers run on CAD (Computer Aided Dispatch) software systems that are 15-20 years old, designed before smartphones, before location services, and before voice AI. The physical phone handling system, the radio dispatch system, and the CAD system are often from different vendors that do not integrate cleanly. A telecommunicator answering a 911 call must simultaneously monitor multiple screens, follow memorized protocols, speak with a caller who may be panicking, coordinate with field units on radio, and document the incident in the CAD system — all in real-time with no margin for error.

The second critical dimension of the problem is call volume composition. According to Aurelian's description, 60-80% of calls to emergency communications centers are non-emergencies: noise complaints, barking dogs, parking disputes, general welfare checks, and administrative inquiries. These calls consume the same telecommunicator time and attention as genuine emergencies, diluting the capacity available for the calls that actually matter.

## Why This Problem Deserves a Company Now

Several conditions converged in 2022 to make AI-powered emergency communications assistance viable. First, large language models became sufficiently capable to conduct coherent, responsive voice conversations — not just keyword matching but genuine contextual dialogue. This was not true in 2020. Second, the staffing crisis became severe enough that PSAPs were actively seeking technology solutions rather than waiting for the hiring pipeline to clear — a crisis creates demand for solutions that were previously deferred. Third, PSAP budgets received significant increases through the COVID relief bills and subsequent public safety infrastructure investment, giving centers the financial capacity to purchase technology solutions they could not previously afford.

Aurelian's founders identified a specific non-obvious insight: that the non-emergency call category is actually the right initial wedge, not the emergency calls themselves. AVA (the non-emergency AI agent) addresses a volume of calls that have clear routing logic, are emotionally lower-stakes, and do not require the split-second life-or-death judgment that emergency call handling requires. This reduces the regulatory and liability risk of the initial product substantially while still solving a real operational problem.

The press coverage validates real deployments: TechCrunch's August 2025 article documents specific PSAP deployments; local news articles from Columbia Basin Herald (October 2024) and Grant County (May 2024) describe AVA operating in real public safety environments. The Kalamazoo County article (December 2024) describes ongoing use. These are not proof-of-concept pilots but operational deployments with public documentation.

## What Customers Did Before

PSAPs before Aurelian handled non-emergency calls through the same telecommunicator workforce as emergency calls — there was no distinction in the handling process. Some PSAPs have established separate non-emergency phone lines (10-digit numbers rather than 911) with slightly different staffing, but these still require human answering. Others have implemented basic IVR (Interactive Voice Response) systems that play recorded messages and route calls, but these systems cannot handle the natural language of callers who are frustrated or do not know how to navigate a menu system.

The alternative of simply not answering or letting calls go to voicemail is not acceptable for public safety communications — a caller who cannot reach a dispatcher may have a genuine emergency that they described imprecisely. The existing workaround is to answer everything, which means non-emergency calls directly compete for telecommunicator attention with life-threatening emergencies.

## Product Mechanics

Aurelian operates two distinct products that are designed to work together. AVA is a conversational AI agent that answers non-emergency calls. When a non-emergency call comes in, AVA answers it, conducts a natural language conversation to understand the nature of the call, routes the call to the appropriate department or provides information, triages the call to determine if it is actually an emergency, and resolves it without human intervention if possible. If AVA detects that the call is actually an emergency mid-conversation, it transfers the caller to a live telecommunicator and passes along all gathered information (caller location, nature of incident, key statements) directly into CORA.

CORA is an on-screen AI assistant for emergency call-takers. During a live emergency call, CORA displays real-time SOP (Standard Operating Procedure) checklists relevant to the incident type, provides smart reminders for information that needs to be captured (location, callback number, number of people involved), and delivers contextual guidance as the call unfolds. CORA receives the handoff from AVA seamlessly — when AVA transfers a call, CORA already has the context, so the telecommunicator does not need to restart the information-gathering process from scratch.

The solutions page explicitly describes the integrated workflow: AVA handles non-emergencies and screens calls, CORA supports telecommunicators on genuine emergencies, and the two products work together to give "telecommunicators the time, clarity, and support they need to deliver better outcomes on every call."

The website notes that Aurelian "is live in centers across the country, answering thousands of non-emergency calls every day" — a specific, quantified deployment claim that is corroborated by the local news coverage.

## Key Wedge and Differentiation

Aurelian's strategic insight is the two-sided approach: rather than trying to replace emergency call handling (which carries enormous liability risk and requires the most difficult AI capability), they reduce the volume pressure on telecommunicators by handling non-emergencies (the 60-80% of calls that do not require human judgment) while simultaneously improving the quality of emergency call handling through real-time guidance (CORA). This is a more sophisticated framing than "AI answering 911 calls" — it is specifically designed to augment human telecommunicators rather than replace them.

The CORA product creates a deeper integration with center workflows than a standalone non-emergency answering system. By embedding in the actual emergency call handling process, CORA creates stickiness: once a center's SOPs are loaded into CORA and telecommunicators are trained on it, switching costs are meaningful. The AVA-to-CORA handoff integration specifically — where context gathered by AVA is automatically surfaced in CORA — is a workflow innovation that competitors cannot easily replicate without both products.

The NEA backing provides credibility and capital for the enterprise government sales cycle, which is slow and relationship-intensive. A team of 45 at this stage suggests significant sales, customer success, and compliance infrastructure, which is necessary for government contract work.

## Customer Profile

Aurelian's customer is the PSAP: the governmental entity that operates emergency communications. The buyer is typically the Emergency Communications Director or 911 Director, with involvement from the County Manager or City Administrator for budget approval. Government procurement is slow (typical enterprise government sales cycles of 6-18 months), requires competitive bidding processes for contracts above threshold amounts, and involves multiple stakeholder groups (unions representing telecommunicators, elected officials concerned about liability, legal counsel reviewing AI use policy).

The union dimension is particularly important. Telecommunicators in many jurisdictions are represented by labor unions that have legitimate concerns about AI systems potentially displacing workers or being used to justify reduced staffing. Aurelian's messaging explicitly positions both products as augmenting rather than replacing telecommunicators — this is both a product philosophy and a political necessity for selling into unionized public safety environments.

## Business Model and Pricing

Government SaaS in the public safety space typically uses annual contract pricing based on PSAP size (number of positions, call volume, or geography served). The pricing model is almost certainly a subscription fee per center, potentially tiered by call volume or number of lines handled. Given the government procurement context, multi-year contracts with upfront payments are common and provide revenue predictability. The presence of a 45-person team and NEA backing suggests meaningful ARR (inference: likely in the $5-20M range based on team size and investor profile), though specific financials are not public.

## Competitive Landscape

Aurelian operates in a space with limited direct competitors. RapidSOS provides a data intelligence platform for PSAPs that connects emergency calls to rich data from connected devices, but does not provide AI call handling. Motorola Solutions (through its Callyo and PremierOne products) provides PSAP technology but has not meaningfully entered the AI call handling space. Mark43 provides cloud-native CAD software. Carbyne provides a caller location and data platform. None of these offer the combination of non-emergency call handling AI and real-time dispatcher assistance that Aurelian provides.

The most significant competitive risk is from the large PSAP technology incumbents (Motorola Solutions, Zetron, Intrado) building AI call handling into their existing installed-base platforms. These vendors already have relationships with most major PSAPs and could add AI features to existing contracts. However, their product development velocity is typically slow, and the specificity of Aurelian's PSAP-workflow knowledge represents a meaningful head start.

## Expansion Path

From the initial non-emergency call handling and dispatcher assistance products, Aurelian's expansion path has several clear directions. First, deepening integration with CAD systems to allow CORA to pre-fill incident records automatically from call content. Second, predictive analytics: using call history to predict volume patterns, staffing needs, and incident types by geography. Third, post-call quality assurance: using AI to review call recordings and flag protocol deviations or training opportunities. Fourth, expansion from 911 centers to adjacent public safety communications contexts: fire department dispatch, hospital emergency coordination, and law enforcement non-emergency lines.

Geographic expansion within the US is largely a function of having enough sales capacity to work through the slow government procurement process in each jurisdiction — the product already works, the challenge is the sales cycle.

## What Is Missing from Public Data

Specific revenue figures and ARR are not disclosed. The number of PSAPs currently live (versus in contract or implementation) is not specified beyond "across the country." The accuracy rates of AVA in correctly identifying emergency versus non-emergency calls — a critical safety metric — are not publicly disclosed. The specific CAD systems that CORA integrates with (there are many PSAP CAD vendors) are not listed. The unionization landscape and any union agreements or objections encountered during deployment are not discussed publicly.

## Founder Interview Questions

1. How many PSAPs are currently live with AVA or CORA, and what is the average monthly non-emergency call volume handled per deployed center?
2. What is the false negative rate for AVA — the percentage of calls that AVA incorrectly classifies as non-emergency when they are in fact emergencies, and how do you handle those situations?
3. How do you navigate union relationships at centers where telecommunicators are union-represented, and have you encountered formal labor opposition to Aurelian?
4. What is the typical government procurement timeline from initial contact to go-live, and how are you working to compress that cycle?
5. The CORA product requires loading center-specific SOPs and protocols — how do you manage the variation in SOPs across different PSAPs and jurisdictions?
6. What specific CAD systems does CORA currently integrate with (e.g., Motorola PremierOne, Tyler New World, Mark43), and how does the integration work technically?
7. With NEA as a backer and a team of 45, what is the current ARR, and what is the target ARR to raise your next round?
8. What is the most common objection from PSAP directors who have chosen not to deploy Aurelian, and how are you working to address it?
9. How do you think about the long-term liability question — if AVA misroutes a call that turns out to be a genuine emergency, who bears the legal liability?
10. Are there state or federal regulations governing AI use in emergency communications that you have needed to work around or advocate for changing?
