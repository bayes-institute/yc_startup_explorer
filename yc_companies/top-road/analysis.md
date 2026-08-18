# Top Road â€” VC Investment Memo

**Batch:** W22 (Winter 2022) | **Stage:** Early / Seed | **Sector:** Developer Tools / Fintech / Generative AI Ecosystem
**Location:** Sydney, Australia | **Team Size:** 2 | **Website:** https://toproad.ai
**Founders:** Jeevika Makani (Co-Founder & CEO, ex-Fat Llama YC S17, Lendable), Celilsemi Sam Erkiner (Co-Founder, full-stack engineer)

---

## 1. Industry Reality and Underlying Pain

OpenAI launched the GPT Store in January 2024, enabling any ChatGPT user to build and publish custom GPT applications â€” no-code AI products built on top of the ChatGPT interface. Within months, the store accumulated hundreds of thousands of published GPTs created by individuals ranging from professional developers to subject-matter experts with no technical background. This was analogous to the early days of the iOS App Store, but with a critically lower barrier to creation: building a GPT requires no code, no deployment infrastructure, and no ongoing operations cost.

The problem that emerged immediately is the same one that plagued early mobile app developers before in-app purchase infrastructure matured: talented creators with real user demand had no mechanism to convert that demand into revenue. The GPT Store itself does not provide native subscription billing, paywall logic, or authenticated access control. OpenAI's own monetization program (revenue sharing based on engagement) was launched and then quietly reduced, leaving creators without a reliable first-party revenue mechanism.

A creator who builds a GPT serving 10,000 monthly users has, without additional tooling, exactly $0 in revenue from that product. The choices are: accept zero revenue and hope for engagement-based payouts, build a custom authentication and billing system from scratch (requiring developer skills and ongoing maintenance, estimated $5,000-$20,000 and 2-4 weeks of developer time plus ongoing maintenance), or abandon the channel entirely. For the significant portion of GPT creators who are subject-matter experts rather than developers â€” the Spanish tutor, the accounting educator, the legal research specialist â€” the third option is the default. This is the gap Top Road is solving: a no-code monetization and analytics layer that sits between creator and GPT Store.

---

## 2. Why This Problem Deserves a Company Now

The GPT Store represents a genuinely new distribution channel with specific properties that make creator monetization infrastructure valuable. First, scale of creator interest: a platform with tens of millions of users creates immediate demand from creators who want to capture a fraction of that attention. Unlike YouTube (AdSense), Substack (built-in subscriptions), or Gumroad (digital product sales), the GPT Store launched without any native creator monetization infrastructure. This gap is structural and intentional from OpenAI's design, at least in the short term.

Second, creator fatigue with custom development: the SaaS-ification of creator monetization is a proven category â€” Stripe, Paddle, Patreon, Substack, Memberstack, and dozens of others have built significant businesses enabling creators and communities to monetize audiences without engineering overhead. GPT creators are the next cohort of non-technical creators who need this infrastructure.

Third, timing of GPT Store maturation: the GPT Store is still early with limited ecosystem tooling relative to the creator population and the user base. This is the right moment to establish a leading position in the infrastructure layer â€” before either OpenAI builds it natively or a well-funded competitor establishes the category.


---

## 3. What Customers Did Before

GPT creators who wanted to monetize had three options before Top Road: (1) Accept zero revenue â€” publish the GPT publicly, accumulate users, and hope that OpenAI's revenue share program pays out meaningfully (it typically did not, and payouts were opaque and small). (2) Build a custom paywall â€” implement OAuth authentication, a payment processor (Stripe), and a server-side logic layer that checks subscription status before allowing a user to interact with the GPT. This requires backend development skills, ongoing infrastructure maintenance, and customer support for billing issues. (3) Use a linked external product â€” direct users to a separate website where they subscribe, then provide a link to a "private" GPT (shared via URL but not truly paywall-protected within ChatGPT). This is a leaky, suboptimal workaround that provides no real access control within the GPT Store interface. None of these options are accessible to non-technical creators.

---

## 4. Product Mechanics

Top Road provides a suite of no-code tools for GPT creators, marketed as "GPT Tools":

Subscription Paywall: A mechanism to restrict access to a GPT behind a subscription payment â€” only paying subscribers can interact with the full GPT. The tool works through some combination of GPT system prompt configuration, external link redirects, and API authentication, enabling the creator to collect payments without writing code. Installation is described as free with no coding required.

Email Collection: A tool to capture user email addresses from people who interact with the GPT â€” building an owned audience the creator controls independently of the OpenAI platform.

Whitelist / Access Control: A mechanism to limit access to specific whitelisted users â€” relevant for B2B use cases where a GPT is sold to a specific company or group rather than consumer subscribers.

The product targets the non-developer creator population: educators, consultants, subject-matter experts, and niche professionals who can build a valuable GPT but cannot or will not implement custom payment infrastructure. Blog content demonstrates the market clearly: case studies reference early GPT creators growing to $10K+/month in subscription revenue, step-by-step guides for how to monetize GPTs, and examples including a Kenyan scientist and an Angolan tech agency as early GPT monetization success stories.

---

## 5. Key Wedge and Differentiation

No-code simplicity: The core differentiation is radical accessibility. The GPT creator population skews heavily toward non-developers. Top Road's no-code positioning targets exactly this segment â€” creators who would otherwise have to choose between zero revenue and expensive custom development.

First-mover in a new distribution channel: The GPT Store is a genuinely new platform with limited ecosystem tooling. Being one of the first credible monetization tools for this ecosystem, backed by Y Combinator, provides early brand recognition and SEO advantages in a new category where search terms are just beginning to develop.

YC credibility: For a 2-person team in Sydney targeting a global creator market, YC credibility is a meaningful trust signal â€” particularly important when creators are deciding whether to route their subscription revenue through a new payment infrastructure tool they have never used before.

Global reach from day one: The GPT Store is inherently international. Blog content references case studies from Angola and Kenya â€” suggesting the product has traction in emerging markets where US-based tools often fail to penetrate. This geographic diversity could be a meaningful differentiator from tools that only support US-based creators and payment methods.


---

## 6. Customer Profile

Primary customer: A GPT creator who is a subject-matter expert (not a developer) with an existing GPT generating meaningful user interactions but no revenue. This includes online educators and tutors (language learning, accounting, exam prep), consultants and coaches who have encoded their frameworks into a GPT, niche professionals (lawyers, accountants, HR specialists) creating GPTs for their client base or professional community, and content creators with an existing audience who want to offer a premium AI product to their subscribers.

Secondary customer: Small development shops or "GPT agencies" building and monetizing multiple GPTs across different niches â€” a power-user segment that generates higher revenue per account.

B2B use case: Businesses that want to publish a GPT for employee use or client use with controlled access â€” the whitelist feature targets this segment specifically.

Geographic spread: The GPT Store is global, meaning Top Road's addressable customer base is inherently international from day one. Blog content references case studies from Angola and Kenya, suggesting the product has traction in emerging markets where US-based tools often fail to reach effectively.

---

## 7. Business Model and Pricing

Top Road's business model is not explicitly described in available public data. Based on the category, likely monetization approaches include: (a) SaaS subscription fee to creators (e.g., $29-$99/month) for access to the GPT Tools suite, (b) a revenue share/transaction fee â€” a percentage of subscription revenue flowing through the Top Road paywall (e.g., 2-5% in addition to payment processor fees), or (c) freemium with feature gating â€” free email collection tool, paid features for subscription paywalls and advanced analytics.

Market size consideration: The GPT Store creator ecosystem that would pay for monetization tools is a relatively niche market today. If there are 100,000 active GPT creators globally and 5% convert to paid Top Road customers at $49/month, that is approximately $2.9M ARR â€” a meaningful bootstrap business but not a standalone venture-scale opportunity without significant market expansion. The most important question about the business model is whether OpenAI's platform evolution will either (a) enable native monetization (reducing the need for Top Road) or (b) expand the addressable creator market large enough to justify the investment.

---

## 8. Competitive Landscape

Direct competitors: No dominant, category-defining competitor appears to exist in the GPT-specific monetization space. This is a new category with limited tooling. The absence of competition is either a signal of a real opportunity or a signal that the market is too small.

Adjacent / potential competitors: Memberstack, MemberSpace, Outseta â€” membership and access control SaaS tools for web products that could theoretically extend to GPT use cases but are not currently focused there. Gumroad, Patreon, Stripe â€” broader creator monetization platforms that do not integrate with the GPT Store specifically.

The existential competitive risk is OpenAI itself. If OpenAI builds native subscription monetization into the GPT Store (which is in their long-term interest), the rationale for Top Road's existence diminishes significantly. OpenAI has the data, the platform control, and the revenue-sharing relationship with creators to build this natively. Additionally, the GPT Store has specific constraints on what third-party tools can do within the ChatGPT interface â€” any policy change could break Top Road's core functionality overnight.

---

## 9. Expansion Path

Phase 1 (current): Establish the leading monetization tool for GPT Store creators; build brand recognition; accumulate creator relationships and payment volume data.

Phase 2: Expand to adjacent AI app ecosystems â€” Claude Projects, Gemini Gems, or other AI assistant platforms that launch creator/developer distribution channels. The core product capability (no-code subscription paywall + analytics for AI app creators) is transferable across platforms.

Phase 3: Broaden from GPT tools to a general "AI app monetization" platform â€” as AI models are increasingly deployed through custom front-ends, plugins, and specialized applications, the infrastructure for monetizing these applications becomes a larger market.

Phase 4: Build an analytics and benchmarking layer that provides creators with insights across their entire AI product portfolio. Data products layered on top of the payment infrastructure create defensibility and recurring value.

Geographic expansion: The blog content already references African creators â€” suggesting the product may have unexpected traction in markets where US-based tools are harder to access. This geographic angle is worth exploring as a distribution differentiator.

---

## 10. What Is Missing from Public Data

The technical implementation of the paywall within the GPT Store is not clearly explained in public content. GPT Store has specific limitations on what custom behavior is possible, and the mechanism by which Top Road restricts access without native platform support is a critical technical detail not publicly documented. Pricing for Top Road's own product is not listed on the website or in crawled content â€” the FAQ page content was not retrievable. Revenue, customer count, and payment volume are entirely unspecified. The company is a 2-person team based in Sydney with a W22 YC batch (early 2022, before the GPT Store launched in January 2024), which means the company likely pivoted to this product from something else. The original product concept from the W22 batch period is unknown. The blog content about early GPT creators earning $10K+/month appears to be sparse with no article body in crawled content. OpenAI's stated plans for native creator monetization represent a direct threat, and the company's strategy for that scenario is not publicly described.


---

## 11. Founder Interview Questions

1. The W22 batch predates the GPT Store by nearly two years â€” what was Top Road's original product concept in early 2022, what prompted the pivot to GPT monetization tools, and how does the current business compare to where you expected to be when you applied to YC?

2. The core technical question: how exactly does your paywall work within the GPT Store interface? OpenAI has policies about GPT behavior and the ability to require external authentication â€” walk us through the precise mechanism by which you restrict access to a paid GPT and what happens if OpenAI changes those policies.

3. OpenAI's competitive risk is significant â€” if they build native subscription monetization into the GPT Store, your primary use case disappears. How are you thinking about that scenario, and what is your hedging strategy (multi-platform support, adjacent product lines)?

4. You have two people. What is your current ARR, how many paying creators are using the product, and what is the monthly growth rate of new creator sign-ups?

5. The blog content references GPT creators earning $10K+/month â€” how common is this outcome among your creator base, and what does the distribution of creator revenue look like (median, 75th percentile, top 10%)?

6. Your FAQ page and pricing are not publicly listed. Walk us through your pricing model â€” what do creators pay to use GPT Tools, what is the take rate on subscription revenue, and how do you structure contracts with creators who are generating significant payment volume?

7. The case studies you mention involve creators from Angola and Kenya â€” who is your average customer by geography, and why do you think you have traction in markets that most developer tools companies do not prioritize?

8. With only two founders and no disclosed external team, what does the operational architecture look like â€” are you fully software-automated for onboarding, billing, and customer support, or are there manual processes in your workflow?

9. What is the biggest thing that has surprised you about the GPT creator market â€” a behavior or constraint you did not anticipate when you started building for this ecosystem?

10. If the GPT Store ecosystem grew 10x in the next 18 months but OpenAI simultaneously launched its own subscription monetization feature, what does your company look like in that scenario â€” do you have a business, and if so, what does it compete on?
