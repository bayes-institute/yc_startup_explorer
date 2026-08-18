# Willow â€” VC Investment Memo

**Batch:** P25 (Spring 2025) | **Stage:** Seed | **Location:** San Francisco, CA | **Team:** 7 | **Sector:** AI Productivity, Voice Interface, Consumer/Prosumer

---

## 1. Industry Reality and Underlying Pain

Knowledge workers spend an estimated 28% of their workday writingâ€”emails, Slack messages, documents, meeting notes, AI prompts. For professionals who communicate intensively (executives, lawyers, doctors, writers, software engineers using AI coding tools), this fraction is even higher. The keyboard, unchanged in fundamental design since the 1870s, remains the primary human-computer interface despite being significantly slower than speech for most people.

The average speaking rate is 130-150 words per minute. The average typing speed is 40-60 words per minute. For experienced typists, perhaps 80 WPM. The productivity gap is 2x to 3x, and it compounds across every written communication. For a knowledge worker who generates 2,000-3,000 words of written output daily, this represents 45-90 minutes of recoverable time.

Voice dictation has existed as a concept since Dragon NaturallySpeaking launched in 1997, but broad adoption has consistently failed for three reasons: transcription accuracy was insufficient, causing more time spent correcting errors than saved; the interface was clunky and required explicit voice commands to punctuate and format; and it produced unformatted, stream-of-consciousness output that required significant post-processing. The LLM revolution changes the third constraint fundamentally. With a capable language model in the loop, raw speech can be transformed into formatted, contextually appropriate, tonally calibrated written outputâ€”a thought-in, message-out paradigm.

---

## 2. Why This Problem Deserves a Company Now

Three developments converge to make 2025 the right moment:

First, speech recognition quality has crossed a practical threshold. Whisper-class models achieve word error rates below 5% across standard accents, and specialized voice AI can adapt to individual speakers rapidly. The accuracy problem that killed consumer dictation for 25 years is now largely solved.

Second, LLMs provide the post-processing layer. Raw dictation output can be automatically reformatted, corrected for verbal tics, adjusted for tone and context (email vs. Slack vs. AI prompt), and restructured to match the user's established writing style. This is qualitatively different from any previous dictation product.

Third, AI workflow adoption is creating a new use case. Software developers and knowledge workers who heavily use AI coding assistants (Cursor, Claude, ChatGPT) are already accustomed to conversational, natural language input as a way to direct AI tools. Voice is the natural extension of this workflowâ€”speaking a prompt rather than typing it.

---

## 3. What Customers Did Before

Before voice-first productivity tools reached the current level of quality, heavy writers and communicators managed through:

- **Typing everything** â€” the baseline, inefficient but familiar
- **Dragon NaturallySpeaking** â€” the legacy dictation software leader; functional but expensive, requires training, Windows-centric, and UX that feels dated
- **Apple Dictation / Google Voice Typing** â€” built into the OS but produces unformatted transcripts, requires manual correction, no personalization
- **Voice memos** â€” speak a thought, then manually transcribe. Good for capture, bad for production output.
- **Otter.ai / Fireflies** â€” meeting transcription tools, not general writing productivity tools
- **Personal assistants or EAs** â€” high-end executives outsource writing to human assistants, which is expensive and creates privacy concerns

None of these solutions delivered the speak naturally, get a polished output experience with minimal friction.

---

## 4. Product Mechanics

Willow functions as a system-wide voice interface for Mac (with Windows and iPhone recently added):

**Dictation mode** â€” standard voice-to-text with built-in intelligence. Key technical claims: 200ms latency (near-real-time), 3x faster output than typing, automatic formatting and punctuation. Works across all apps without mode-switching.

**Scribe mode** â€” the higher-value feature. Takes rough spoken intent and produces a context-aware, formatted, ready-to-send response. This is the thought-in, message-out paradigm that genuinely differentiates from transcription products.

**Personalization** â€” the system learns the user's writing voice, vocabulary, and stylistic preferences over time. Custom dictionaries for industry-specific terminology. This creates compounding value and switching costs.

**Cross-app integration** â€” works in Gmail, Slack, Notion, ChatGPT, Chrome, and essentially any text input field on the operating system. No mode-switching or app context required.

**Privacy architecture** â€” explicitly marketed as secure, which is a prerequisite for professional adoption, especially in legal, healthcare, and finance contexts.

---

## 5. Key Wedge and Differentiation

Willow's wedge is the AI prompting workflowâ€”power users of AI coding tools and LLM interfaces are already habituated to expressing intent in natural language, making them ideal early adopters for voice input. A developer working in Cursor who can speak their next AI prompt instead of typing it gets immediate, tangible value.

From this technical early adopter base, Willow expands to the broader knowledge worker population.

Differentiators:

- **Scribe mode (intent-to-output)** â€” transforms rough speech into polished text, not merely transcribing. This is the feature that makes Willow a productivity tool rather than a convenience feature.
- **Personalization depth** â€” learns individual writing voice and vocabulary, creating compounding value that generic OS dictation cannot replicate.
- **Latency** â€” 200ms claimed latency is near-instantaneous. Any perceptible lag breaks the flow state that makes voice productive.
- **Cross-app universality** â€” works everywhere, not just in specific applications. Critical for workflow adoption.
- **Mac-first focus** â€” Mac users index heavily toward creative professionals, developers, and executivesâ€”the premium productivity buyer.

---

## 6. Customer Profile

**Primary user (B2C/prosumer):** Executives, founders, and knowledge workers who generate high volumes of written communication. MacBook-using professionals who already invest in productivity tools (Notion, Raycast, Linear, etc.).

**Power user case:** Software engineers using AI coding toolsâ€”Cursor, Claude, GitHub Copilotâ€”who want to dictate prompts rather than type them. This is a high-NPS, technically influential user base that drives organic word-of-mouth.

**Emerging B2B case:** Companies that want to deploy voice productivity across their team, particularly in roles with high communication output (customer success, sales, legal, medical documentation).

**Geography and demographics:** English-speaking markets first, with multilingual support likely a near-term expansion. Mac-using professionals in the US, UK, Canada, Australia.

---

## 7. Business Model and Pricing

Specific pricing is not publicly available, but the go-to-market signals suggest:

- **Freemium model** â€” try it free at WillowVoice.com is the explicit CTA. Free tier with limited usage drives viral adoption.
- **Individual subscription** â€” monthly or annual plan for power users, likely in the $10-$25/month range based on comparable productivity tools.
- **Team/business tier** â€” centralized billing, admin controls, usage analytics. This unlocks SMB and enterprise budget pools.

The freemium-to-paid funnel is the right motion for this category. Voice productivity is a habit that needs to be built before users pay for it. With a team of 7 and 4 open job postings, Willow appears to be in active commercial development.

---

## 8. Competitive Landscape

Voice productivity is a category with both legacy incumbents and AI-native entrants:

- **Dragon Professional** (Nuance/Microsoft) â€” the legacy market leader for professional dictation. Strong in regulated industries but outdated UX and Windows-centric. A genuine displacement opportunity.
- **Apple Dictation** â€” free, built in, but no LLM layer, no personalization, basic accuracy. Competitive for casual use only.
- **Superwhisper** â€” direct AI-native Mac competitor with similar positioning. Has a strong early adopter following among developers. The primary direct competitor to track.
- **Wispr Flow** â€” another AI-native voice productivity tool with similar functionality. Well-reviewed in developer communities.
- **OpenAI / Anthropic voice modes** â€” primarily conversational, not writing-tool-focused. Risk: if these assistants gain system-level integration, they compete on the AI prompting use case.

The direct competitive risk is fragmentation among AI-native Mac voice tools. The winner in this category will be determined by which product best solves the personalization and accuracy problem at scale, and which captures the initial power user base that drives word-of-mouth.

---

## 9. Expansion Path

**Near-term:** Windows general availability (in progress), iPhone app with voice-to-text for mobile communications. Expand use case coverage to more apps.

**Medium-term:** Team and enterprise plans with centralized management. Target specific verticals where voice productivity has regulatory or workflow fit: healthcare (clinical documentation), legal (contract drafting notes), executive communications.

**Long-term:** Voice as the primary interface for AI-augmented workflows. As AI coding assistants, writing assistants, and research tools proliferate, voice becomes the natural input layer that spans all of them.

**Platform potential:** API layer for developers building voice-first applications; licensing the personalization engine to enterprise productivity suites.

---

## 10. What Is Missing from Public Data

- **Daily active users or user count** â€” no public metrics on adoption
- **Retention data** â€” the critical question for consumer productivity tools is whether users maintain the habit after initial adoption
- **Accuracy benchmarks** â€” the 200ms latency and 3x faster claims are not independently validated
- **Pricing details** â€” no public pricing page with specific tier structures
- **Competition differentiation depth** â€” how specifically does Willow differ from Superwhisper or Wispr Flow in the areas that matter most to users?
- **Revenue model clarity** â€” is this primarily B2C, prosumer, or building toward enterprise?
- **Second founder** â€” Allan Guo is listed as sole founder; the team of 7 suggests co-founders or early team members who are not publicly profiled

---

## 11. Founder Interview Questions

1. What is your current daily active user count, monthly active user count, and DAU/MAU ratio? What percentage of users who try Willow free for 14 days convert to a paid plan?

2. The 200ms latency claim and 4x productivity claim are central to the product promise. How are these measured, over what sample of users and usage scenarios, and what is the methodology?

3. Superwhisper and Wispr Flow are direct competitors with similar positioning for Mac power users. What do users who have tried both tell you about why they stay with Willow? What is your primary retention driver?

4. The Scribe mode (rough intent to polished output) is the highest-value feature. How does it handle contextâ€”does it understand the thread you are replying to in Gmail, the document you are editing, the AI prompt you are building? Walk me through the technical architecture.

5. Voice productivity requires a habit change, not just a product install. What does your onboarding funnel look like, and at what point in the user journey do you see the largest dropoff? What intervention has the biggest impact on activation?

6. Privacy is explicitly marketed as a feature. What is your actual data handling architectureâ€”is speech processed on-device, in the cloud, or hybrid? Where are user audio and transcripts stored, and for how long?

7. The AI prompting workflows use case is interestingâ€”developers speaking to Cursor or Claude. What share of your current user base is primarily using Willow for AI prompt dictation versus general writing productivity, and how does retention differ between these cohorts?

8. You are Mac-first but Windows is coming. Is that a technical constraint (OS-level audio hooks are different) or a market prioritization decision? When does Windows GA ship?

9. Team is 7 people post-YC. What roles are you hiring for, and what does the current team breakdown look like between engineering, design, and go-to-market?

10. What is the biggest thing you have learned about user behavior since launching that surprised you most and changed your product roadmap?