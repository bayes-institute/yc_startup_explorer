# Million — Investment Memo

**Batch:** W24 | **Stage:** Early / Pivot | **Sector:** AI Agent Verification / Developer Tools / AI Training Data | **Location:** San Francisco | **Team:** 5

---

## 1. Industry Reality and Underlying Pain

AI coding agents — GitHub Copilot, Cursor, Devin, SWE-agent, Claude Code — can write code at remarkable speed. The bottleneck is no longer generation; it is verification. A coding agent can produce a working implementation of a new feature in minutes, but ensuring that implementation is correct, performant, secure, and does not break existing functionality requires the same careful review process that human-written code demands. Tests pass or fail, but tests have incomplete coverage, tests themselves can be wrong, and tests say nothing about performance characteristics, subtle logic errors, or interactions with the broader system.

This verification gap is what keeps coding agents from running autonomously for hours or days on complex tasks. Without reliable verification, the agent must loop back to a human at every decision point: "Did this change break anything? Is this implementation correct? Is this performance acceptable?" The human review bottleneck eliminates most of the productivity gain from agent-generated code. The promise of the long-horizon autonomous coding agent — one that can take a feature specification and return a working, reviewed, tested implementation — depends on solving verification first.

In the web development domain specifically, performance verification is a particularly acute pain. React applications accumulate performance debt silently: unnecessary re-renders, large bundle sizes, unoptimized components, and memory leaks that are invisible until they cause a user-facing problem. No tool currently provides continuous, automated performance verification that tells an agent "this change made rendering 40% slower" or "this component now re-renders 12 times when it should render once."

---

## 2. Why This Problem Deserves a Company Now

**Frontier labs are actively searching for better evaluation.** The major AI labs (Anthropic, OpenAI, Google DeepMind) are investing heavily in reinforcement learning for coding, and RL requires high-quality reward signals. The quality of the training environment — the benchmark, the evaluation criteria, the realistic task distribution — directly limits model quality. Labs that have access to better, more realistic evaluation environments for web development tasks will produce better coding models. Million is building these environments.

**SWE-bench is showing its limitations.** SWE-bench (the dominant coding benchmark, created at Princeton) was a significant advance when it launched, but its task distribution is narrow, its test suite is imperfect, and high scores on SWE-bench do not reliably predict real-world coding performance. The market needs the next generation of more realistic, domain-specific coding benchmarks. ReactBench is Million's entry into this gap.

**Web development is the largest software category.** There are more web developers than developers in any other single category. React is the dominant framework for web development. Building the definitive benchmark for web development tasks — ReactBench — addresses the largest single subdomain of software engineering.

**Open-source developer tools create distribution.** React Scan and React Doctor are open-source tools with genuine developer traction (the site claims developers have run them to find and fix issues in web apps). These tools create an installed base and a reputation that is useful for credibility with both individual developers (potential product customers) and frontier AI labs (potential evaluation environment customers).

---

## 3. What Customers Did Before

**For individual developers and engineering teams (React Scan / React Doctor use case):**
- React DevTools (Meta, free): The standard debugging tool for React, but oriented toward inspection, not automated diagnosis. Does not provide automated performance scanning or actionable recommendations.
- Sentry performance monitoring: Tracks real-user performance metrics but does not identify the specific React component responsible or provide automated remediation guidance.
- Manual profiling: React DevTools profiler records renders and identifies slow components, but requires manual triggering and manual interpretation. Does not run continuously.
- Lighthouse (Google, free): Automated web performance scoring, but page-level, not component-level. Does not understand React rendering behavior.

**For AI labs (ReactBench use case):**
- SWE-bench: The current standard, but not web-development-specific and showing limitations.
- HumanEval and BigCodeBench: Narrower algorithmic tasks, not representative of real software engineering.
- Internal benchmarks: Large labs build proprietary evaluation environments but cannot share them, creating a commons problem. A shared, credible, third-party benchmark addresses this.
- Scale AI and Surge AI: Human-annotated datasets for coding tasks, but expensive and not in the RL environment format that training requires.

---

## 4. Product Mechanics

Million is best understood as two parallel products with a shared technical foundation:

**Developer tools (current revenue, if any):**
- **React Scan:** Real-time performance scanner that highlights components causing unnecessary renders, identifies performance bottlenecks, and provides actionable diagnosis. Described as running continuously as a development overlay on live applications. The "Grammarly for performance" framing positions it as always-on rather than requiring explicit triggering.
- **React Doctor:** Diagnostic tool for identifying and fixing issues in React web apps. The relationship to React Scan (complementary vs. overlapping) is unclear from public data.
- **Million.js (legacy):** The company's original product — a virtual DOM replacement for React that achieved significant performance improvements without code changes. This had genuine open-source traction (reportedly 15K+ GitHub stars) but has been largely superseded by the current product direction.

**AI training infrastructure (strategic bet):**
- **ReactBench:** A benchmark and evaluation environment for coding agents working on real web development tasks. Provides the task distribution, test suite, and reward signal that AI labs need to train and evaluate coding models on web development. Likely includes both static benchmark tasks (like SWE-bench) and interactive RL environments.
- **Training datasets and RL environments:** Custom datasets of web development tasks, annotated with correct solutions, performance metrics, and quality criteria. These are the labeled training data and simulation environments that labs use for reinforcement learning.
- **Moka (proof-of-concept):** A 104K-parameter Go-playing model distilled from KataGo, running in 101KB in the browser. This is not directly related to the core product thesis but demonstrates the team's ability to build, train, and deploy small, efficient models — a capability potentially useful for in-browser verification tools.

---

## 5. Key Wedge and Differentiation

**Domain expertise depth in React and web performance.** Aiden Bai is described as "a huge web performance and React internals nerd" — and the history of Million.js (a project that required deep understanding of React's virtual DOM architecture to build a faster replacement) validates this. This is not surface-level expertise. Building the definitive benchmark for web development tasks requires knowing what "good" looks like at a granular level, which is exactly what the founding team has.

**Open-source installed base.** React Scan and React Doctor are tools that developers install, run, and recommend to colleagues. This creates a word-of-mouth distribution channel and establishes Million's credibility in the React developer ecosystem. A benchmark company with no developer credibility does not get taken seriously by labs; a company with developer tools adoption does.

**Elite angel network.** The investor list reads like a who's-who of the developer tools and AI infrastructure ecosystem: Scott Wu (Cognition/Devin), Amjad Masad (Replit), Evan You (Vue.js), David Cramer (Sentry), Matt Biilmann (Netlify), Nikita Shamgunov (MotherDuck), Theo Browne (create-t3-app), and others. This network provides distribution (these investors can introduce Million to their own engineering teams), credibility (labs are more likely to engage with a benchmarking company that has the confidence of known technical operators), and advice.

**Benchmark as standards infrastructure.** SWE-bench's success demonstrates that the company that defines the benchmark defines the conversation. If ReactBench becomes the canonical evaluation for web development AI capabilities, every lab running it is a recurring customer and a validation stamp.

---

## 6. Customer Profile

**Two distinct customer segments:**

**Segment 1 — Developers and engineering teams (React Scan / Doctor):**
- Individual React developers who want continuous performance monitoring in development.
- Frontend engineering teams at companies with React-heavy applications.
- Companies running performance-sensitive web apps (e-commerce, consumer-facing SaaS) where rendering performance affects conversion rates.

**Segment 2 — Frontier AI labs (ReactBench):**
- Anthropic, OpenAI, Google DeepMind, Meta AI — all are training coding agents and need high-quality evaluation environments.
- AI coding tool companies (Cursor, Cognition, GitHub) who need to evaluate their agents' web development capabilities.
- Research labs and universities studying coding AI capabilities.

The two segments are strategically connected: developer tool adoption validates the quality of the benchmark (labs trust benchmarks that real developers use), and lab adoption validates the company's credibility with developers.

---

## 7. Business Model and Pricing

No pricing is publicly disclosed. Possible models:

**Developer tools revenue:**
- Freemium: React Scan and Doctor are likely free for individual developers, with paid plans for teams (advanced analytics, CI/CD integration, team dashboards).
- Enterprise: Performance monitoring as a paid service for larger engineering organizations.

**AI training infrastructure revenue:**
- Benchmark licensing: Labs pay to run ReactBench as part of their evaluation infrastructure. One-time or recurring license fee.
- Dataset licensing: Custom web development training data sold to labs as one-time purchases or data subscriptions.
- RL environment API: Hosted interactive environments where labs can run agent training at scale, billed by compute time or evaluation runs.

The data and benchmark business, if successful, would be higher-margin and more defensible than the developer tools business. Labs have large budgets for training data and evaluation infrastructure.

---

## 8. Competitive Landscape

**For developer tools (React Scan / Doctor):**
React DevTools (Meta, free) is the primary reference point — anything must justify its existence next to the official tool. Sentry performance monitoring has enterprise traction. Vercel Analytics monitors web vitals. The differentiation is the automated, actionable, always-on character of React Scan versus the manual inspection model of React DevTools.

**For AI training benchmarks (ReactBench):**
SWE-bench is the incumbent standard. HumanEval, BigCodeBench, and LiveCodeBench are adjacent. Scale AI and Surge AI provide human-annotated data but not benchmarks or RL environments. No well-known competitor occupies the web-development-specific AI benchmark category.

**The strategic question:** Is this a developer tools company or an AI training infrastructure company? These are very different businesses with different buyers, different sales motions, and different competitive dynamics. The developer tools business is B2C/PLG with high volume and low ACV; the benchmark business is B2B with low volume and potentially very high ACV (a frontier lab paying for exclusive benchmark access and custom training data could be a seven-figure deal). Clarity on which path is primary would sharpen the competitive analysis significantly.

---

## 9. Expansion Path

**Near-term:** Expand ReactBench to cover more realistic task types — complex multi-component features, accessibility compliance, security vulnerability remediation, performance optimization tasks. Depth of the benchmark increases its value to labs and its defensibility against imitation.

**Medium-term:** Expand beyond React to other major frontend frameworks (Vue, Svelte, Angular) and backend web frameworks (Next.js API routes, Node.js). This widens the addressable market for both developer tools and benchmark licensing.

**Long-term:** Become the canonical evaluation infrastructure for web development AI capabilities — the company that every lab runs before claiming their model is good at web development. This is an ambitious but achievable position given the first-mover advantage and domain expertise.

**Model distillation as a product:** The Moka experiment (distilling a 104K-parameter Go model that runs in 101KB in the browser) suggests interest in ultra-small model deployment. If Million can apply this to web performance analysis — a tiny model that runs in the browser and continuously evaluates render performance — this would be a genuinely novel product in the developer tools space.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count.** No ARR, developer tool user count, or lab customer figures are disclosed.
- **ReactBench adoption.** Whether any frontier lab has formally adopted ReactBench, licensed it, or contributed to it is not public. This is the single most important signal for the B2B data/benchmark thesis.
- **Strategic clarity.** The current public positioning encompasses open-source developer tools, AI training datasets, RL environments, and a Go model demo. The coherence of these under a single company strategy is not obvious. A clear primary thesis — "we are the AI training data company for web development" or "we are the React performance monitoring company" — would make the business more legible.
- **React Scan and Doctor traction.** Specific numbers — GitHub stars, daily active users, teams using it in CI — are not disclosed. The site claims developers have "run it to find and fix issues" but gives no quantitative indication of scale.
- **Relationship with the angel network.** Whether Scott Wu (Cognition) has used ReactBench to evaluate Devin, or whether Amjad Masad (Replit) has deployed React Scan in Replit's development environment, would be strong validation signals that are not publicly visible.
- **Million.js legacy.** The original product (React virtual DOM optimizer) had significant open-source traction. Understanding whether that user base has been retained, converted, or lost as the company pivoted is important for evaluating GTM.

---

## 11. Founder Interview Questions

1. Your company description says you believe verification unlocks long-horizon coding agents — is the core business thesis ReactBench (selling evaluation environments to AI labs) or React Scan / Doctor (selling developer performance tools), and why are both under the same company?

2. Has any frontier AI lab (Anthropic, OpenAI, Google, Meta) formally adopted ReactBench as part of their model evaluation infrastructure, and if so, what does that relationship look like and what are they paying?

3. You have an extraordinary angel investor list including Scott Wu, Amjad Masad, and Evan You — have any of these investors become customers or introduced you to lab customers, and what has the warm network actually produced in terms of business outcomes?

4. Million.js had significant open-source traction (15K+ GitHub stars) — how many of those users have followed you to the current React Scan / Doctor products, and is the Million.js user base a distribution advantage for your current products?

5. React Scan claims to be "Grammarly for performance" — what is the actual daily or monthly active user count, and what is the conversion rate from free individual use to paid team subscription?

6. The Moka experiment (a 104KB Go model in the browser) is technically impressive but not obviously connected to your core thesis — what did building it teach you, and does it inform any current product direction?

7. SWE-bench defined the conversation around AI coding capabilities — what specifically makes ReactBench a better or more realistic evaluation than SWE-bench for web development tasks, and what evidence do you have that labs agree?

8. You have 5 people and 0 open job postings — what are your 5 people working on, and what would your next hire be if you had the resources?

9. Your description says you are "on a mission to fix the web" — concretely, what does the web look like in 5 years if Million succeeds, and what role does Million play in that outcome?

10. The frontier AI labs you want to sell training data and benchmarks to are also potential competitors — they could build internal web development evaluation infrastructure that makes ReactBench irrelevant. How are you thinking about this risk, and what makes your external benchmark defensible against internal equivalents at Anthropic or OpenAI?
