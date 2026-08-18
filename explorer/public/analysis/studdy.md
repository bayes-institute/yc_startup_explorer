# Studdy -- Investment Memo

**Batch:** S23 | **Status:** Active | **Team:** 4 | **HQ:** San Francisco, CA
**Founded:** 2023 | **YC Partner:** Garry Tan

---

## 1. Industry Reality and Underlying Pain

The global private tutoring market is large -- estimated at over $200 billion annually -- and persistently unequal. Access to quality one-on-one tutoring correlates strongly with household income. Students from high-income families routinely receive personalized instruction that supplements classroom teaching; students from lower-income families do not. The consequence is documented and durable: learning gaps compound over time, performance differences in mathematics and quantitative subjects are measurable by middle school and predictive of long-term outcomes through college access and career trajectories.

AI tutoring has been attempted repeatedly over the past decade through adaptive learning platforms (Khan Academy, IXL, Duolingo Math, Photomath) and intelligent tutoring systems. The persistent failure mode of these tools is that they provide answers or step-by-step explanations without actually teaching -- a student who uses Photomath to check a homework answer may get the right number but learns nothing about the underlying process. The gap between AI that explains and AI that teaches is real: effective teaching requires the ability to understand where a specific student is confused, ask clarifying questions, try multiple explanation approaches, and give the student enough practice to build genuine facility rather than pattern-matching.

---

## 2. Why This Problem Deserves a Company Now

The capability step change in LLMs between 2022 and 2024 made it plausible -- for the first time -- that an AI could conduct a genuinely adaptive back-and-forth tutoring session rather than just presenting content. Specifically: the ability to detect from a student's written or spoken response where their understanding breaks down, and to reformulate an explanation accordingly, is now demonstrably achievable. The second enabling factor is multimodality: students can photograph their assignment, whiteboard problem, or textbook and get an interactive session built around their specific materials, rather than navigating a curriculum designed by someone else. The third factor is cost and accessibility -- an AI tutor operating at consumer price points makes personalized instruction accessible to students who previously had no access.

---

## 3. What Customers Did Before

Before Studdy, students with math or science difficulty had a limited set of options. At the high end: paid human tutors ($50-$150/hour), available in wealthy communities or through platforms like Wyzant and Tutor.com. At the middle: Khan Academy (free, comprehensive, but passive video and practice problems with no adaptive dialogue). At the commodity end: Photomath, Wolfram Alpha, and similar tools that give answers without teaching. A substantial number of students simply struggled through with limited help, relied on parents if parents had relevant knowledge, or gave up -- generating the persistent achievement gap that shows up in standardized test data. The common failure of existing tools was lack of genuine interactivity: every tool other than a human tutor was a one-way content delivery mechanism that could not respond to the specific confusion of a specific student.

---

## 4. Product Mechanics

The core interaction model is a whiteboard-based tutoring session. Students share their materials -- an assignment, a textbook problem, a practice exam -- which Studdy ingests immediately. The platform generates a personalized lesson and presents it on an interactive whiteboard, walking the student through the concept step by step. Crucially, the session is adaptive: students can ask questions at any point, and Studdy adjusts its explanation based on the student's responses, misconceptions, and learning pace. The description positions this as 1:1 help with anything, instantly -- unlimited sessions without scheduling or cost-per-session friction.

The technology stack includes advanced speech recognition (enabling voice interaction), text and image recognition (enabling photograph input of physical materials), and multilingual support (enabling access across language barriers that exclude non-English-speaking students from most EdTech tools). Student testimonials are direct: grade improvements from D to A, math concepts explained more clearly than by the classroom teacher, rapid mastery of missed classwork.

---

## 5. Key Wedge and Differentiation

The differentiation of Studdy is the whiteboard interaction model combined with genuine adaptivity of the session. Most EdTech tools present content; Studdy runs a session. The whiteboard format is pedagogically meaningful -- mathematical reasoning is inherently spatial and visual, and a whiteboard interface that shows work step by step mirrors how human tutors actually teach math. The speech integration is a second differentiator: students who struggle to articulate confusion in text can speak, which more closely approximates a natural tutoring conversation.

The multilingual capability is underemphasized in the marketing but may be the most strategically important differentiator for market expansion. A large fraction of the global student population learning in a second language has no access to quality tutoring in either their native language or the language of instruction. The ability to operate across languages is a wedge into markets (Latin America, Southeast Asia, Africa) where EdTech penetration is lower and where the cost of human tutoring is even more prohibitive relative to income levels.

---

## 6. Customer Profile

The primary customer is a student in secondary school or early college, most acutely motivated when struggling with a specific subject (most often math) and facing an upcoming test or assignment deadline. The consumer app model means the student is often also the buyer (if they have independent payment capability) or the prompter of a parental purchase. Secondary customers are parents who discover the product through their child's school performance struggles. The consumer EdTech market has notoriously difficult acquisition economics -- LTV is often low (students age out), CAC through paid channels is high, and virality through word of mouth among students does work but is slow relative to B2B sales.

---

## 7. Business Model and Pricing

Pricing is not explicitly disclosed in public materials, but the consumer app model with try-it-free entry suggests a freemium or subscription model. Consumer EdTech benchmarks suggest paid tiers typically run $10-$30/month for individual students. The unlimited 1:1 lessons language implies a flat-rate subscription rather than per-session pricing. International markets -- particularly where purchasing power parity makes $20/month less accessible -- may require localized pricing to capture the addressable market the multilingual feature unlocks. B2B2C via school districts or universities is a natural channel extension that would dramatically improve unit economics but requires a different product configuration (rosters, classroom management, curriculum alignment).

---

## 8. Competitive Landscape

The AI tutoring space has attracted significant capital. Key competitors: Khan Academy Khanmigo (Socratic AI tutor built into Khan Academy, backed by substantial nonprofit grants and free to users -- a formidable low-cost competitor); Photomath and Mathway (answer-giving tools, not tutors, but widely used); Chegg (study help with AI integration and a large existing user base, though suffering subscriber decline as free AI alternatives improve); Synthesis (founded by Elon Musk, math-focused, premium-priced); and direct competition from ChatGPT and Claude used by students directly -- GPT-4o and similar models can already conduct reasonably effective tutoring sessions without a dedicated EdTech wrapper, which is the most significant competitive pressure on all AI tutoring products.

---

## 9. Expansion Path

The nearest expansion paths are: subject expansion beyond math into science, humanities, and test preparation; language expansion to build out the multilingual go-to-market systematically; and institutional channels (school districts, tutoring centers, community colleges) that provide B2B unit economics and brand credibility. A longer-term path is curriculum alignment -- producing a product that maps to specific standards (Common Core, IB, GCSE, etc.) so that schools can use it as a supplementary teaching tool. Internationally, markets with high private tutoring spend (South Korea, Japan, India, China) and a cultural premium on academic performance represent the largest TAM for AI tutoring if regulatory and localization hurdles can be navigated.

---

## 10. What Is Missing from Public Data

Revenue, user count, engagement metrics, and churn rate are not disclosed. Studdy has no press coverage, which is notable for a consumer app and may indicate limited user scale or a deliberate stealth growth strategy. The team of 4 is thin for a consumer EdTech company that needs to compete on both AI model quality and product distribution. The founder bios are sparse: Michael Lam is co-founder and CEO with limited additional background disclosed; Alex Lanzoni is a self-taught engineer with 13 years of experience. The absence of domain expert background (educator, learning scientist) in the founding team is a question for a company positioning on pedagogical quality. Whether the product produces durable learning gains -- not just satisfying sessions -- is not evidenced in public materials and is the central defensibility question.

---

## 11. Founder Interview Questions

1. What are your core engagement and retention metrics -- DAU/MAU ratio, average sessions per week per active user, and 30/60/90-day retention -- and how have those changed over the past six months?

2. The consumer AI tutoring space is being directly disrupted by students using ChatGPT and Claude as tutors without paying a subscription. What data do you have on why students choose and stick with Studdy over free alternatives, and how do you think about that competitive threat structurally?

3. Khan Academy Khanmigo is free for students and backed by substantial philanthropic funding. How do you compete with a free product from the most trusted brand in free education?

4. You mention multilingual support prominently. Which non-English markets have you actively launched in, and what is the revenue contribution and engagement behavior from international versus US users?

5. Durable learning gain -- the student actually learning the material, not just getting through the homework -- is the pedagogically meaningful outcome. Do you have any data on pre/post performance improvement for students who use Studdy over time, or any studies comparing Studdy to control groups?

6. What is your current paid subscriber count and monthly revenue, and what does the funnel look like from app download to active free user to paid conversion?

7. How does the engineering team approach the core AI challenge of detecting when a student has genuinely understood a concept versus surface-level pattern matching, and what model architecture underlies the adaptive tutoring session?

8. The B2B2C channel -- selling through school districts, tutoring centers, or universities -- would dramatically change your unit economics. Have you explored institutional sales, and if not, what is the reasoning for staying consumer-direct at this stage?

9. EdTech companies routinely see seasonality driven by academic calendars. What does your usage curve look like across the school year, and how do you manage the business through summer troughs?

10. With a team of 4 and the consumer EdTech market becoming increasingly competitive, what is the insight or capability you have that well-funded competitors (Chegg, Khan Academy, Synthesis) cannot replicate in the near term?
