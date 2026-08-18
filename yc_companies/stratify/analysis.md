# Investment Memo: Stratify

**Batch:** P25 | **Status:** Active | **Team:** 2 | **Location:** San Francisco, CA
**Website:** https://www.trystratify.com | **YC Profile:** https://www.ycombinator.com/companies/stratify

---

## 1. Industry Reality and Underlying Pain

User research is the discipline that sits between a product team's assumptions and reality. Done
well, it prevents the chronic waste of building features that users do not want or cannot use --
a problem estimated to cost the software industry hundreds of billions of dollars annually when
accounting for failed product launches, wasted engineering cycles, and misallocated roadmap
priority.

The structural problem is that traditional user research is slow, expensive, and hard to scale.
A traditional qualitative study -- recruiting participants, screening, scheduling, conducting
interviews, transcribing, coding, and synthesizing -- takes 4-6 weeks minimum and costs
$15,000-$50,000 per study when engaging a research agency, or requires a dedicated internal
researcher headcount that smaller companies cannot afford. As a result, most product decisions are
made without meaningful user input, relying instead on quantitative analytics (what users do, not
why they do it) or internal intuition.

The other half of the problem is response depth. Quantitative surveys (SurveyMonkey, Typeform) are
cheap and fast but shallow -- closed-ended questions cannot probe the underlying motivation behind
a behavior. The follow-up question -- why did you do that? -- is precisely what surveys cannot ask
in context, and what trained interviewers ask naturally.

---

## 2. Why This Problem Deserves a Company Now

The timing catalyst is the convergence of conversational AI quality and agentic workflow
orchestration. For AI-moderated interviews to work, the AI must handle three things that were not
possible at scale before 2023: conducting a naturally flowing conversation that does not feel
robotic, asking intelligent follow-up questions based on what the participant just said, and
synthesizing insights across hundreds of transcripts simultaneously.

The second timing factor is the speed at which product teams are expected to ship. The rise of
AI-assisted development has dramatically compressed development cycles. The bottleneck has shifted
from engineering to validation. A research tool that keeps pace with accelerated development
cycles -- delivering insights in hours rather than weeks -- fills a gap that did not exist at
scale before.

Third, the supply of human UX researchers has not kept pace with the explosion of product teams.
Hiring researchers who can conduct high-quality qualitative interviews at scale remains expensive
and slow. Automated AI research tools address the supply constraint directly.

---

## 3. What Customers Did Before

Product teams, marketing teams, and UX researchers have historically managed the user research
problem through:

- **Research agencies and consultancies:** Full-service qualitative research engagements costing
  $15,000-$80,000 per study, taking 4-8 weeks from briefing to findings. Suitable for high-stakes
  strategic decisions but too slow and expensive for ongoing product development cycles.
- **In-house user research teams:** Dedicated researchers conducting moderated usability tests and
  user interviews. Reserved for companies with $50M+ in revenue; smaller companies cannot afford
  full-time researchers.
- **Survey platforms (Typeform, SurveyMonkey, Qualtrics):** Cheap, fast, and high-volume but
  structurally limited to closed-ended or open-text responses. Cannot probe dynamically or adapt
  to unexpected answers.
- **Unmoderated usability testing tools (UserTesting, Maze, Lookback):** Allow users to complete
  tasks while recording their screen and voice. Closer to qualitative depth but not fully
  conversational -- the prompts are scripted, not adaptive.
- **Direct customer calls (ad hoc):** Product managers and founders conducting informal interviews
  with customers, which are directionally useful but inconsistent and hard to synthesize across a
  large sample.

---

## 4. Product Mechanics

Stratify operates as an end-to-end AI user research platform covering recruitment, interview
execution, and synthesis.

The workflow:

- **Research guide configuration:** Researchers configure an interview guide -- the topic,
  objectives, and initial questions -- through the platform. This is analogous to writing a
  discussion guide for a human interviewer.
- **Participant recruitment:** The platform recruits participants at scale. The exact recruitment
  mechanism (panel, customer list import, or third-party panel integration) is not fully specified
  publicly, but the platform claims to handle recruitment as part of the workflow.
- **AI-moderated interviews:** The AI conducts interviews designed to feel natural and
  conversational. The AI picks up on interesting responses and asks follow-up questions
  dynamically, adapting to each participant's communication style. The platform claims
  participants often forget they are speaking with AI.
- **Real-time synthesis:** Transcription, theme identification, and insight extraction occur in
  real time as interviews run. Researchers can observe emerging patterns without waiting for
  batch processing.
- **Actionable outputs:** Insights are surfaced in a format that connects directly to product
  decisions -- feature validation, onboarding friction identification, roadmap prioritization.

The platform explicitly serves three buyer personas: product teams, marketing teams, and UX teams
-- each with distinct use cases (feature validation, message testing, usability research,
respectively).

---

## 5. Key Wedge and Differentiation

Stratify's wedge is the **combination of recruitment, interview, and synthesis in a single
automated workflow**. Existing tools require researchers to stitch together separate platforms
for each phase -- a panel for recruitment, a usability tool for interviews, a qualitative
analysis tool (Dovetail, Aurelius) for synthesis. Stratify's integrated pipeline eliminates
that workflow friction.

The secondary differentiator is the **conversational quality of the AI interview itself**. If
the AI genuinely asks good follow-up questions and adapts to unexpected answers, it produces
qualitatively richer data than any survey tool can. This is the core technical bet: that LLMs
are now good enough at open-ended conversation to replicate the most valuable part of a human
interviewer's skill set.

The third differentiator is **speed**. The platform claims to go from research planning to
actionable insights in hours. This unlocks use cases (pre-sprint validation, same-week feature
testing) that were previously impossible within a product development timeline.

Stratify's founders -- two Stanford CS graduates with AI research backgrounds -- are
well-positioned to execute on the technical core. Pratham Hombal won hackathon awards
specifically for voice agents, which is the closest pre-existing skill to the interview AI
challenge.

---

## 6. Customer Profile

**Primary buyers:** Product managers, UX researchers, and marketing managers at B2B and B2C
tech companies building digital products.

**Firmographic profile:**
- Early-to-mid-stage startups (20-500 employees) without dedicated research staff but with a
  product and engineering team moving fast
- Enterprise product teams with dedicated UX research functions looking to scale research
  capacity without proportional headcount growth
- Marketing teams conducting ongoing message testing and campaign validation

**Pain severity signals:** Product teams that have recently shipped a feature that failed in
production, teams running A/B tests without understanding why the winning variant won, and teams
with a roadmap prioritization dispute that needs external validation.

**Buying motion:** The platform is self-serve (accessible at platform.trystratify.com) --
suggesting a PLG motion. Individual product managers and researchers can start using it without
procurement. The demo request flow and enterprise-facing product team page suggest an upmarket
motion layered on top.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Given the self-serve platform access and the research tool
market norms, likely structures include:

- **Per-study or per-interview pricing:** Charging per research session or per participant,
  making the ROI comparison to a $20,000+ agency study immediately favorable.
- **Subscription tiers:** Monthly seat-based subscriptions for teams conducting ongoing
  research, with credits for interview volume.
- **Panel access fees:** Separate pricing for participant recruitment if the platform maintains
  its own panel.

The P25 vintage (Spring 2025) with a two-person team suggests the company is very early --
likely pre-revenue or in early paid pilots.

---

## 8. Competitive Landscape

**Direct AI competitors:**
- **Synthetic Users, Voiceform, Marvin AI:** Emerging AI user research tools with overlapping
  positioning. The space is crowded with early-stage players betting on the same hypothesis.
- **UserTesting (now part of Momentive):** Dominant player in unmoderated usability testing
  with AI overlay features being added. Significant distribution advantage but product built
  on the pre-AI paradigm.
- **Maze, Lookback, Optimal Workshop:** Established UX tools in specific research niches with
  large existing user bases.

**Adjacent players:**
- **Dovetail, EnjoyHQ, Aurelius:** Qualitative research synthesis and repository tools -- not
  interview platforms, but the synthesis layer that Stratify is building into its product.
- **Qualtrics, SurveyMonkey:** Survey platforms adding conversational AI features. Large
  distribution, but survey-first DNA makes it difficult to replicate conversational depth.

**Moat assessment:** The space is still early and not yet consolidated. The winner will likely
be determined by interview quality (does the AI produce insights that lead to better product
decisions?) and distribution (who reaches the most PM and UX buyer personas).

---

## 9. Expansion Path

**Near-term (1-2 years):** Establish a repeatable, high-quality AI interview product that
product teams trust for high-stakes validation decisions. Build a case study library
demonstrating specific product outcomes. Grow through PLG -- product managers discovering
the tool and expanding within their companies.

**Medium-term (2-4 years):** Expand into enterprise UX research teams, where the opportunity
is scaling research capacity rather than replacing expensive agency studies. Build integrations
with the product development workflow (Jira, Linear, Figma) so research insights connect
directly to where product decisions are made.

**Long-term (4+ years):** Stratify accumulates a proprietary dataset of user research
responses across hundreds of companies and product categories. This dataset becomes the
foundation for benchmarking (how does user sentiment for your onboarding compare to category
benchmarks?) and predictive modeling. The ultimate expansion is into continuous research --
persistent AI-moderated panels that track user sentiment and behavior changes over time, sold
as a subscription intelligence product.

---

## 10. What Is Missing from Public Data

- **Revenue and customer metrics:** Company is P25 vintage with two founders -- likely
  pre-scale. No public ARR, customer count, or growth rate.
- **Interview quality validation:** The central product claim -- that participants often forget
  they are speaking with AI and that the AI asks better follow-up questions than human
  interviewers -- needs empirical validation with inter-rater reliability data.
- **Recruitment mechanism specifics:** How Stratify recruits participants -- own panel,
  third-party integration (Prolific, Respondent), or customer-supplied users -- is a critical
  question for research validity.
- **Completion and dropout rates:** What percentage of participants invited to an AI interview
  actually complete it, and how this compares to human-moderated interview completion rates.
- **Customer retention:** In a PLG model, whether users who conduct one study return for
  subsequent studies is the key habit-formation signal.
- **Pricing and unit economics:** Without any public pricing, it is impossible to assess
  whether the business model is viable at the target customer segment.

---

## 11. Founder Interview Questions

1. What is your current empirical evidence that the AI interview quality produces insights
   that lead to better product decisions? Can you walk me through a specific case where a
   Stratify-generated insight changed a product team's decision in a way they would attribute
   directly to the research?

2. Participants often forget they are speaking with AI -- what specifically is the AI doing
   in the conversation that creates that experience? What are the most common moments where
   the illusion breaks, and how are you addressing them?

3. How does recruitment work? When a researcher sets up a study, who exactly participates --
   a panel you maintain, a third-party panel integration, or the researcher's own customer
   list? How do you ensure participants match the target user profile?

4. The competitive space is getting crowded -- Synthetic Users, Marvin AI, UserTesting AI
   features, and others are all targeting the same buyer. What is your thesis for why
   Stratify wins versus each of these alternatives specifically?

5. What is your current revenue and customer count? Who are your first paying customers and
   how did you acquire them?

6. The PLG motion implies bottom-up adoption. What is your activation rate -- of researchers
   who sign up, what percentage conduct their first complete study within 7 days?

7. Pratham won hackathon awards for voice agents. Is the interview modality primarily voice
   or text? What informed that choice, and what is the dropout rate difference between voice
   and text interviews?

8. You serve three distinct personas: product teams, marketing teams, and UX teams. Each has
   different research methodologies and success criteria. How are you making the product
   excellent for all three versus spreading thin across segments?

9. What happens when an AI interview produces a finding that turns out to be wrong -- a false
   insight that a product team acted on and later discovered was an artifact of the AI's
   conversation style rather than a real user need? How do you think about accuracy and
   quality control?

10. Siddhartha conducted research at Stanford HAI. How has your academic research background
    specifically shaped the product? Are there research methodologies from the academic UX
    world that you are bringing into the product that competitors are missing?
