# Keet -- Investment Memo

**Batch:** S24 | **Location:** New York City, NY | **Founded:** 2024 | **Team:** 2
**Tagline:** An app to generate courses on any topic

---

## 1. Industry Reality and Underlying Pain

Learning on demand -- the ability to quickly understand a new topic without committing to a textbook, full online course, or YouTube rabbit hole -- is something people attempt constantly and accomplish inconsistently. The existing alternatives are poorly matched to how people actually want to learn:

YouTube offers abundant content but no structure, no curriculum, and no retention mechanism. Wikipedia provides reference material not pedagogically designed for learning. Duolingo delivers an excellent format for language learning but is locked to one domain. Coursera and Udemy offer full courses that are far too long for curiosity-driven learning. Large language models like ChatGPT can answer questions but provide no structured learning path, no reinforcement, and no curriculum coherence beyond a single conversation.

The gap: there is no mobile-native product that generates a structured, interactive course on any arbitrary topic -- with the pedagogical elements (organized curriculum, short explainer videos, knowledge games, spaced reinforcement) that are known to produce retention rather than passive consumption. People want to understand how mRNA vaccines work, how options pricing is calculated, or how the Roman military organized campaigns -- at meaningful depth, with structure, in a format that builds knowledge progressively over days rather than delivering a flat summary. No good product exists for this.

---

## 2. Why This Problem Deserves a Company Now

AI-generated educational content has become coherent enough to serve as a genuine learning medium. Two years ago, AI-generated explanations were too prone to factual error and too stylistically flat to use as curriculum. The combination of strong foundation models with improved factual grounding, plus emerging text-to-video capabilities, means it is now feasible to generate curriculum-quality content on arbitrary topics at marginal cost.

Simultaneously, Duolingo success has proven that game-based reinforcement mechanics dramatically improve retention and daily active usage in mobile learning apps. Keet is applying the same pedagogical framework to an open-ended topic universe -- taking the mechanics that made Duolingo work for language and applying them to every subject a curious person might want to understand.

---

## 3. What Customers Did Before

People trying to learn a new topic before Keet would:

- Search YouTube and watch 3-5 videos of varying quality, then lose the thread when no curriculum existed to follow
- Start a Wikipedia article and follow links until overwhelmed by the reference format
- Download a Kindle book and abandon it after 30 pages when the depth exceeded the original motivation
- Prompt ChatGPT for a summary and receive a flat, poorly structured response with no curriculum logic and no retention mechanism
- Pay for a Coursera or Skillshare course that was 80% more detail than they needed and structured for credentialing rather than curiosity
- Give up and remain uninformed

The common failure mode was not lack of motivation -- it was lack of a product structure designed to convert curiosity into comprehension. Existing products were built for either entertainment (YouTube) or formal credentialing (Coursera), with nothing in between for motivated casual learning.

---

## 4. Product Mechanics

Keet is a mobile app (in private beta as of the crawl date) that:

1. Accepts a topic input from the user
2. Generates a structured course with a curriculum roadmap that mirrors a real educational curriculum
3. Delivers each lesson through short explainer videos
4. Reinforces learning through Duolingo-style games and quizzes after each lesson
5. Allows customization of depth, complexity, and narration style at course creation

Users receive two free courses upon sign-up, then purchase credits to generate additional courses. The structured roadmap and multi-lesson format differentiates Keet from single-question AI tutors -- it is designed for extended learning (days to weeks) rather than quick answers. Courses are portable and can be revisited after generation.

---

## 5. Key Wedge and Differentiation

The game layer is Keet primary differentiator at this stage. Any capable LLM can generate a course outline and explanatory text -- Keet bet is that Duolingo-style reinforcement mechanics (games, quizzes, structured progression) are what convert generated content into actual retained knowledge. This is a reasonable hypothesis supported by substantial evidence that game-based learning improves retention versus passive consumption. The research on spaced repetition and active recall is among the most robust in cognitive science.

The structured curriculum roadmap also differentiates from conversational AI tutors, which lose curriculum coherence after a few exchanges and do not scaffold knowledge progressively. Keet generates a learning arc -- not just answers.

If the explainer videos are genuinely AI-generated (text-to-video), this represents a significant technical investment that creates a content moat -- producing short, curriculum-accurate explainer videos at scale requires a capable multimodal pipeline that is not trivially replicable.

---

## 6. Customer Profile

Lifelong learners aged 25-45 who are motivated by curiosity and professional development. People who want to quickly understand topics adjacent to their profession -- the marketing manager who needs to understand ML fundamentals, the engineer who wants to understand corporate finance for a career transition, the parent who wants to learn the history their child is studying. Secondary: students supplementing formal education with self-directed topic deep-dives. Consumer product, B2C, likely global from launch given mobile app distribution. The product is inherently international since topic generation is not geography-dependent.

---

## 7. Business Model and Pricing

Freemium with credits. Two free courses on sign-up, then credit purchases to generate additional courses. This is a consumption-based model where each course generation incurs AI inference cost that Keet must cover through credit revenue. Pricing for additional credits is not disclosed, but likely $5-$20 per course bundle.

The risk with a credit model is poor monetization -- users exhaust free courses, do not see enough value to pay, and churn. Conversion from free to paid in consumer learning apps typically runs 2-8%. A subscription model might drive higher lifetime value for frequent learners. The current credit model may be a testing phase to determine willingness-to-pay before settling on a final pricing architecture.

---

## 8. Competitive Landscape

- **Duolingo:** Dominant in gamified language learning with 500M+ users and significant capital. Has launched Duolingo Max with AI features; has not generalized beyond language learning yet. Direct competitive threat if they expand topic universe.
- **Coursera / Udemy:** Long-form structured courses; not AI-generated; not on-demand for arbitrary topics; built for formal credentials not curiosity.
- **Brilliant.org:** Math and science specific; game-based learning; not generalized across topics.
- **Khan Academy Khanmigo:** AI tutor for educational content; more conversational, less structured; aimed at K-12.
- **Synthesis:** AI-driven learning for K-12; high subscription price; not adult consumer.
- **YouTube Learning:** No structure, no retention mechanism, free with massive distribution.

The critical competitive question is whether generated content quality is sufficient to deliver genuine learning outcomes without factual errors. AI hallucination in educational content is a known risk -- a user who learns incorrect information from a Keet course and later discovers the error will churn immediately and leave negative reviews.

---

## 9. Expansion Path

**Enterprise and L&D:** The most significant revenue expansion would be corporate learning and development (L&D) licensing. A company that needs to train 500 employees on a new regulation, technical standard, or internal process could use Keet to generate a deployment-ready course in hours rather than commissioning custom content development (which typically costs $5,000-$50,000 per course-hour). This B2B motion would dramatically increase ACV and provide more predictable revenue than consumer credits.

**Education institution partnerships:** Schools, bootcamps, or professional certification bodies could use Keet to generate supplementary curriculum on demand, providing distribution and institutional validation simultaneously.

**Instructor tools:** A creator economy layer -- allowing subject matter experts to generate and publish courses on their specific expertise -- could combine Keet AI generation with human expert validation, solving the accuracy problem while scaling content production.

**Language localization:** The same course generation pipeline that works in English could localize learning to dozens of languages, dramatically expanding the addressable market in non-English speaking markets.

---

## 10. What Is Missing from Public Data

- How explainer videos are generated -- fully AI-generated (text-to-video), narrated slides, or sourced from a third-party video library
- Factual accuracy rate for generated course content and quality assurance mechanism
- Private beta completion rates -- what percentage of users complete a full course and what is the drop-off point
- Conversion rate from free (2 courses) to paid credits
- Average revenue per user per month
- Specific course topics that are most commonly generated (reveals the true use case)
- Whether the company has iterated on the original "APIs for any website" YC launch description (which suggests a significant pivot to education)
- Waitlist size and growth trajectory

---

## 11. Founder Interview Questions

1. How are the explainer videos generated -- are they fully AI text-to-video, AI-narrated slide presentations, or sourced from a library of human-created video assets?

2. What is your factual accuracy rate for generated course content, and how do you handle topics where AI hallucination could cause real harm -- medical, legal, financial, or historical topics where errors are not benign?

3. What do your private beta completion rates look like -- what percentage of users complete a full course, where does drop-off occur within courses, and how do completion rates differ by topic category?

4. The credit model means users pay per course -- what is your conversion rate from free (2 courses) to paid, and what is the average revenue per paying user per month?

5. How does Keet course generation handle topics where the correct curriculum structure is genuinely contested or unclear -- who decides what the right learning path looks like for a given topic?

6. Duolingo has 500M+ users, massive brand equity in gamified learning, and capital to generalize beyond languages if they choose -- how do you build sufficient user base and brand defensibility before Duolingo decides to expand the topic universe?

7. Your YC launch page describes "Keet -- APIs for any website," which is a completely different product from an AI course generator -- what was the original product, when did you pivot, and what did you learn from the first version?

8. What topics have generated the most courses in beta, and does the demand pattern suggest this is primarily a curiosity and entertainment product, a professional development tool, or a student supplement -- because the go-to-market strategy differs significantly across those segments?

9. How do courses remain accurate over time as underlying facts change -- do users regenerate courses when subjects evolve, and does Keet have a mechanism for flagging or updating outdated generated content?

10. Given both founders are Cornell CS with no stated background in education, pedagogy, or content creation -- how have you validated the specific learning design choices (curriculum structure, game types, reinforcement mechanics, video length) with cognitive science or education domain experts?
