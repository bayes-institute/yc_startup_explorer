# Tegore — VC Investment Memo

**Company:** Tegore
**Tagline:** Your new AI-powered math tutor
**Batch:** YC P25 (Spring 2025)
**Stage:** Pre-seed / Solo founder
**Location:** San Francisco, CA
**Website:** https://tegore.ai

---

## 1. Industry Reality and Underlying Pain

Math underperformance is a persistent, measurable, and expensive problem in American K-12 education. NAEP scores show that less than 30% of 8th graders are proficient in math. The root cause is not curriculum design — it is the delivery model. A single teacher managing 30 students cannot identify each student's misconception in real time, pause to address it, and keep the rest of the class moving. The result is students who absorb shallow procedural steps without conceptual grounding, then hit algebra or calculus and fail.

Private tutoring has always been the corrective mechanism, but it is inaccessible to the majority of students. A qualified math tutor in the Bay Area costs $80-$200 per hour. The wealthiest families can afford consistent 1:1 instruction; everyone else takes their chances with Khan Academy videos or free-form YouTube. The quality gap compounds over time: students who fall behind in Algebra I are statistically unlikely to catch up by Algebra II without meaningful intervention.

The deeper issue is engagement. Math anxiety is real and documented. Students who repeatedly encounter concepts they cannot master develop avoidance behavior. Most supplemental tools — including Khan Academy — deliver content passively or through rote drill, which does not break the anxiety cycle. A tutor who never gives up, never judges, and adapts its explanation style mid-conversation represents a fundamentally different interaction paradigm.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge to make the 2024-2025 window exceptional for this bet:

**Voice AI maturity.** The fidelity of conversational AI crossed a threshold in 2023-2024 that makes sustained back-and-forth dialogue feel natural rather than frustrating. Earlier attempts at AI tutoring (going back to Carnegie Learning in the early 2000s) were constrained by rule-based systems that could not handle unexpected student responses. Modern LLMs can interpret a student's confused phrasing, infer the specific misconception, and redirect — which is precisely what a human tutor does.

**Curriculum alignment as moat.** The shift to AI-native tutoring only works if the AI knows what to teach and in what sequence. Building a curriculum layer — Algebra I, Algebra II structured to state standards — is non-trivial and creates durable differentiation. Most AI tutors are general-purpose chatbots dressed in an education skin. A purpose-built system that follows a lesson plan, delivers interactive visuals, and checks understanding via dialectic teaching is a different product.

**Duolingo's proof of concept at scale.** Duolingo demonstrated that gamified, micro-session learning with a mascot and streak mechanics can drive daily engagement at hundreds of millions of users. Math is the next frontier. Duolingo has a math product but it is thin — mostly arithmetic and fractions. The Algebra gap is wide open.

**Post-COVID urgency.** Learning loss from the pandemic years has created a political and institutional mandate to find scalable remediation solutions. Schools are actively piloting ed-tech tools. A product that can show 85% mastery of polynomial division in a single 20-minute session has the kind of outcome data that gets a meeting with a district administrator.

---

## 3. What Customers Did Before

Before Tegore, the intervention stack for a student struggling with Algebra I looked like this:

- **Nothing:** The modal outcome. Students fell further behind, developed math anxiety, and were placed in remedial tracks.
- **YouTube / Khan Academy:** High-quality free content, but entirely passive. Students watch a video, feel like they understood, then fail the next problem set. There is no adaptive feedback loop.
- **Tutoring centers (Kumon, Mathnasium):** Effective but expensive ($150-$400/month), physically inconvenient, and paced to group schedules rather than individual need.
- **Private tutors:** Best outcomes but $80-$200/hour and extremely scarce for the subject matter at high school level. Supply-constrained.
- **In-class teacher:** Structurally unable to provide per-student attention in real time.

The school district channel added tools like DreamBox or Imagine Math, but teacher adoption has been inconsistent and student engagement data for those tools is weak. None of these alternatives replicate the core tutoring dynamic: a patient, adaptive expert who adjusts its explanation in response to the student's specific confusion.

---

## 4. Product Mechanics

Tegore is delivered as a web application (mobile coming) and is built around a named mascot — Noor — that embodies the "tutor who never gives up" positioning.

The product architecture as described:

- **Curriculum-aligned lesson plans:** Each session targets a specific mathematical concept (e.g., Polynomial Long Division). The lesson plan structures the dialogue, not a free-form chat. This means the AI is teaching, not just answering questions.
- **Voice + interactive visuals:** The lesson is delivered via voice (lowering reading-level friction) and supplemented by interactive visual elements. This multimodal approach addresses different learning styles and makes abstract concepts tangible.
- **Dialectic teaching:** Rather than lecturing, the system checks understanding by asking questions — the Socratic method. The student must produce an answer or explanation, which forces active cognitive engagement rather than passive consumption.
- **Classroom and consumer tracks:** There is a B2B2C school channel (multiple Bay Area classrooms already using it) and a planned consumer product modeled on Duolingo's engagement mechanics.

The Spring 2025 San Mateo County pilot achieved 85% of students mastering polynomial division in one 20-minute session. That is a striking early outcome data point if validated at scale.

---

## 5. Key Wedge and Differentiation

The wedge is the classroom channel. By partnering with Bay Area high school math teachers, Tegore gets:

1. **Validation data** — real student performance metrics in a controlled setting, which are credible to both enterprise buyers (districts) and institutional investors.
2. **Curriculum refinement** — teacher feedback tightens lesson plans toward standards, which makes the consumer product more effective.
3. **Distribution** — a teacher who believes in the product will recommend it to parents, who represent the consumer TAM.

The differentiation rests on three pillars:
- **Mastery framing** (not quiz or gamification but genuine Socratic dialogue toward a specific learning outcome)
- **Voice-first interaction** (reduces typing friction for middle schoolers; creates emotional connection through a named persona)
- **Curriculum specificity** (Algebra I and II following school standards means the product knows what to teach, in what order, and how to assess it)

The nearest comparable — Duolingo Math — is shallow on upper math and does not do voice-led Socratic tutoring. Khan Academy's Khanmigo chatbot is interesting but sits inside a text-heavy ecosystem built for passive consumption. Neither competitor has the classroom validation data that Tegore is building.

---

## 6. Customer Profile

**Primary (B2B2C — Schools):**
- High school math teachers in California public schools
- Districts seeking scalable math remediation tools, particularly post-COVID
- Charter school networks with performance accountability (higher propensity to try new tools)

**Secondary (Consumer — Direct to Parent/Student):**
- Parents of 8th-12th graders struggling in algebra, precalc, or calculus
- Households earning $80K-$200K who would pay for private tutoring but face access or cost constraints
- Test prep adjacent (SAT math section is a natural expansion)

The consumer profile mirrors Duolingo's core: intrinsically motivated learners or parents purchasing on behalf of a child. The behavioral loop (short sessions, mascot, progress tracking) is designed to drive daily engagement.

---

## 7. Business Model and Pricing

Public pricing is not disclosed, but the likely model based on analogues:

**Institutional (B2B):** Per-seat or per-school licensing to districts, potentially through state ed-tech procurement processes. Average contract size at early stage: $5K-$50K per school depending on deployment scope.

**Consumer (B2C):** Freemium model with a paid subscription tier (likely $10-$20/month), consistent with Duolingo Plus pricing. The consumer model scales with user acquisition, not sales cycles.

At this stage Tegore is likely in pilot/free phase with schools and has not yet monetized at scale. The path to revenue is classroom adoption to consumer word-of-mouth to direct-to-consumer subscription.

**Unit economics risk:** Consumer ed-tech has notoriously high CAC and churn. The mascot and dialectic engagement mechanics are designed to improve retention (mirroring Duolingo's streak system), but this will be the central operational question over the next 12-24 months.

---

## 8. Competitive Landscape

| Player | Approach | Weakness vs. Tegore |
|---|---|---|
| Khan Academy / Khanmigo | Text-based chatbot layered on video content | Passive consumption model; no voice; no mastery-based Socratic loop |
| Duolingo Math | Gamified drill, arithmetic/basic math | Shallow on Algebra+; no adaptive dialogue |
| Photomath | Step-by-step problem solver | Solves problems for students; undermines learning |
| Carnegie Learning | Adaptive math platform for districts | Expensive, complex to deploy, no consumer angle |
| Mathnasium / Kumon | In-person tutoring centers | Expensive, geographically constrained |
| Synthesis | Problem-solving curriculum | Not math-tutoring focused; different age band |

The white space Tegore occupies — voice-led, Socratic, curriculum-aligned, Algebra-focused — appears to be genuinely underserved. The risk is that a well-resourced player (Google, Duolingo, Khan Academy) enters this specific configuration.

---

## 9. Expansion Path

**Near-term (Year 1-2):**
- Deepen Bay Area school partnerships; collect mastery data across multiple concepts
- Launch consumer product with freemium subscription
- Expand curriculum from Algebra I/II to Geometry, Precalculus, AP Calculus

**Medium-term (Year 2-4):**
- Pursue district-level contracts in California (LAUSD, SFUSD) via ed-tech procurement channels
- Internationalize: high demand for algebra tutoring in India, South Korea, and Latin America
- Expand to SAT/ACT math prep — strong willingness to pay

**Long-term:**
- Noor as a platform: the mascot and dialectic engine could extend to other STEM subjects (physics, chemistry)
- B2B to institutions beyond K-12 (community colleges, adult numeracy programs)
- Data asset: longitudinal student performance data is valuable for curriculum research and potentially for adaptive textbook publishers

---

## 10. What Is Missing from Public Data

- **Revenue / monetization model:** No pricing page, no indication of whether any school is paying. The company may still be entirely in pilot/free mode.
- **Retention and engagement metrics:** The 85% mastery stat for one session is compelling. What happens to daily active usage over 30 and 90 days?
- **Founder background detail:** Ende Shen's LinkedIn bio is thin ("Building Tegore"). Prior experience in education, AI, or consumer growth is unclear — critical for a solo founder pursuing both B2B school partnerships and a consumer product.
- **Curriculum depth:** How many lesson plans exist today? Scaling Socratic dialogue across dozens of distinct mathematical concepts requires significant content engineering.
- **Voice AI tech stack:** Is the voice layer proprietary, built on an API (Eleven Labs, OpenAI TTS), or something else? Cost per session matters for unit economics.
- **Classroom feedback quality:** The two teacher testimonials reference creativity but not measurable outcomes. Independent validation beyond one pilot class would strengthen the case.

---

## 11. Founder Interview Questions

1. The San Mateo County pilot showed 85% mastery of polynomial division in 20 minutes — how was mastery defined and assessed, and have you replicated that outcome across different concept areas and student ability levels?

2. You are pursuing both a school B2B channel and a consumer product simultaneously as a solo founder. Which do you consider the primary business, and what is your sequencing rationale?

3. What does your background look like before Tegore — specifically, what curriculum design, AI/ML, or consumer product experience are you drawing on?

4. How does the dialectic teaching engine handle a student who gives a consistently wrong answer — does it escalate to an alternative explanation, and how was that logic developed?

5. What is the cost per student session (compute + infrastructure), and what subscription price would produce positive unit economics at realistic retention rates?

6. Duolingo Math exists and is backed by hundreds of millions in capital. What is your specific defensive strategy if Duolingo decides to build voice-led Socratic tutoring for Algebra?

7. How are you acquiring your current classroom users — through direct teacher outreach, district procurement, or some other mechanism — and what is the conversion rate from pilot to continued use?

8. The consumer product is framed as a Duolingo for Math, implying daily habit formation. What is your streak/engagement mechanic, and what early engagement data do you have?

9. What is the path from a California pilot to 100 schools — does it require state ed-tech certification, district procurement committees, or can individual teachers adopt independently?

10. If you raised a $2M seed round today, what would the headcount plan and 18-month milestones look like — and at what point does the company need a second founder or a specialized hire?