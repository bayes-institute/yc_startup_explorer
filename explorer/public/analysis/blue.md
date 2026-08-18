# Blue — VC Analyst Investment Memo

**YC Batch:** S25 | **Location:** San Francisco, CA | **Category:** Hardware / AI / Productivity
**Team:** Omar Abdelaziz, Farhan Hossain, Peter Krogh (6 total) | **Founded:** 2024 | **Website:** heyblue.com
**Data Confidence:** Low — product is pre-launch (waitlist only), website is a single landing page, no revenue or customer data available publicly

---

## Industry Reality and Underlying Pain

Smartphones have become the primary computing surface for most people, yet the dominant interaction model — tap, scroll, navigate menus — has not meaningfully changed since 2007. Voice assistants (Siri, Google Assistant, Alexa) were supposed to solve this but became famous for failing at anything beyond simple lookup tasks. The gap between what people expect a voice assistant to do and what it actually can do has persisted for fifteen years. The underlying pain is not a lack of smart speakers or wake words — it is the absence of a system that can take durable, multi-step action inside real apps on your behalf. The phone contains the full surface area of a person's life — appointments, messages, financial tasks, follow-ups — but it still demands attention to operate. Every person carries a supercomputer they cannot delegate to.

## Why This Problem Deserves a Company Now

Three things converged in 2023–2024 that did not exist before. First, large language models capable of genuine multi-step reasoning became commercially viable. Second, on-device and edge inference matured enough to enable low-latency action without cloud round-trips for every step. Third, computer-use APIs and accessibility frameworks reached a state where an agent can operate arbitrary apps without requiring app-specific integrations. Omar Abdelaziz holds one of the earliest patents on LLM-based computer control and led Google Assistant's transition to this paradigm — the founder is not discovering this opportunity from the outside, he built the precursor technology inside the incumbent. The hardware angle (USB-C dongle) is a deliberate design choice: a dedicated processor offloads the agent compute from the phone's main chip, keeps latency low, and creates a tangible product that is sold, not subscribed to in the abstract.

## What Customers Did Before

Before Blue, smartphone users had four options: do the task themselves (the default for almost everything), use a limited voice command that only works with system-level integrations, hire a human assistant (only available to executives), or use desktop automation tools like Shortcuts or Zapier which require technical setup and break constantly. For the vast majority of people, the answer was simply to do it themselves. The psychological cost — switching context, unlocking the phone, navigating to the right app — is real but invisible because there is no alternative to compare against.

## Product Mechanics

Blue is a two-component system: a USB-C dongle that physically plugs into an iPhone, and an iOS companion app. The dongle appears to house dedicated compute for the agent runtime, enabling the system to handle requests without taxing the main processor or requiring an always-on network connection. The user speaks a request naturally; Blue interprets intent, opens the relevant app (any app already installed — no app-specific SDK required), navigates the interface via accessibility APIs and computer-use techniques, completes the action, and reports back. Critically, the user does not touch the phone during this process. Earlier YC launches reference a smart dictation keyboard as an intermediate product, suggesting the team shipped a simpler text-generation product first and is iterating toward full agentic control. This staged hardware approach reduces manufacturing risk while building distribution and user trust.

## Key Wedge and Differentiation

The team is the primary moat in the near term. Abdelaziz's patent portfolio in LLM-based computer use and his experience leading Google Assistant's LLM transition means the company has legal and technical depth that is genuinely rare. Hossain's manufacturing experience taking Apple Vision Pro from prototype to mass production addresses the most common point of failure for hardware startups — going from demo unit to shippable product at scale. Krogh's two decades of voice dialogue system design plus his Google DeepMind work on Gemini Live provides the UX layer that most AI hardware products get catastrophically wrong: conversation that actually works in real conditions. The dongle form factor is also a wedge — it occupies a physical position in the user's daily carry, signals commitment, and creates a product category (phone co-processor) rather than competing directly with Siri on Siri's own turf.

## Customer Profile

The initial target is productivity-oriented iPhone users who feel chronically behind — the person with 300 unread emails, the contractor who needs to send follow-ups but runs out of day, the professional who has a phone full of tasks and no time to execute them. The staffing analogy in the product copy (cleaner, bookkeeper, lawn service) targets people who already pay for household services and understand the value of delegation. This suggests initial positioning aimed at professionals with household income above $100K, not mass-market consumers.

## Business Model and Pricing

Not yet public. The hardware dongle creates a one-time revenue event plus potential ongoing subscription for the app and cloud services component. The most natural analogy is the Rabbit R1 or Humane AI Pin model (hardware purchase plus subscription), but Blue's advantage over those products is that it does not replace the phone — it augments it, which lowers the adoption barrier dramatically. A $99–$199 dongle with a $9.99–$19.99/month subscription would be consistent with the market positioning and would create a blended LTV meaningful enough to support direct-to-consumer paid acquisition. Enterprise licensing (IT departments deploying Blue for executives) is a plausible adjacent motion.

## Competitive Landscape

The primary competitive frame has three layers. First, platform incumbents: Apple (Siri), Google (Assistant/Gemini), and Samsung (Bixby) all have voice agents deeply integrated into their respective OSes. Their structural disadvantage is exactly what makes Blue viable — they cannot take aggressive cross-app action without breaking privacy policies and regulatory commitments they have already made. Second, AI hardware startups: Rabbit R1, Humane AI Pin, and Meta Ray-Ban glasses all attempted to reimagine the phone interaction model. Rabbit and Humane both struggled with latency, reliability, and requiring users to give up their existing devices. Blue's dongle approach avoids all three problems. Third, software-only agents: Claude, ChatGPT iOS apps, and emerging agentic layers can perform some of the same tasks but lack the dedicated hardware compute and persistent always-on activation model Blue is building toward.

## Expansion Path

Near-term: iPhone only, waitlist conversion to first hardware batch. Medium-term: iterate on agent reliability and add more app-specific fine-tuning as the model learns individual user workflows. The natural expansion is to Android (USB-C universal), which roughly doubles the addressable market. Enterprise is a credible upsell — an IT-managed fleet of Blue dongles for an executive team is a high-ACV contract. Longer-term, the dongle could evolve into a wearable that does not require physical attachment to the phone, tracking the broader ambient computing trend. If the agent model is strong enough, the hardware becomes a distribution channel for a cloud AI service — the real asset is the agent capability, and the dongle is the acquisition vehicle.

## What Is Missing from Public Data

Revenue and waitlist size are entirely unknown. It is unclear whether the smart dictation keyboard launch was a revenue-generating product or purely for distribution and learning. The dongle's manufacturing partner, cost of goods, and supply chain are not disclosed. There is no public information on app compatibility breadth — whether Blue actually works reliably across diverse third-party apps or only on a curated short list. The regulatory situation around automated app interaction (particularly for banking, healthcare, and communication apps) is not addressed. It is also unknown whether Apple will eventually close the accessibility API surface that Blue appears to rely on, which is the single largest platform risk.

## Founder Interview Questions

1. What is the actual latency from spoken request to completed action for a representative three-step task (e.g., find the email from John about the contract, extract the deadline, and add it to my calendar) — and what percentage of the time does it succeed without user correction?
2. How does Blue navigate the Apple platform risk — specifically, what happens if Apple restricts the accessibility API surface Blue relies on, and have you had any informal conversations with Apple about this?
3. The dongle form factor implies a manufacturing supply chain. Who is your manufacturing partner, what is your projected COGS at 10K units, and what is the lead time from order to ship?
4. The earlier YC launch referenced a smart dictation keyboard. Was that a shipping product with paying customers? What did you learn from it?
5. What is the waitlist size, and what have early testers said is the most surprising thing Blue gets right versus the most frustrating thing it gets wrong?
6. On-device versus cloud compute: where does the actual inference happen, and what are the privacy implications for users whose app interactions are potentially being processed off-device?
7. You have three technical cofounders with very different backgrounds (LLM/AI, hardware/manufacturing, voice dialogue). How do you make product decisions when these disciplines pull in different directions?
8. What is the monetization model and how did you arrive at it — is there evidence from analogous hardware plus subscription products that validates the price point you are considering?
9. Apps like banking, healthcare, and legal services have explicit terms of service prohibiting automated third-party access. How does Blue handle this legally, and have you had any conversations with these platforms?
10. If Apple ships a meaningfully improved Siri with cross-app agentic capability in a future iOS release, how does your roadmap change?
