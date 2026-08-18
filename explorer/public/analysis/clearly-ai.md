# Clearly AI — VC Analyst Investment Memo

**YC Batch:** S24 | **Location:** Seattle, WA | **Category:** Security & Privacy AI / DevSecOps / Enterprise Software
**Team:** 12 (Emily Choi-Greene, Joe [co-founders]) | **Founded:** 2024 | **Website:** https://clearly-ai.com
**Data Confidence:** High — website provides specific customer case study (Ericsson Enterprise Wireless Solutions: 50–80% review time reduction), outcome metrics (85% something, 300+ reviews completed), and specific product capabilities. Founder backgrounds verified (Amazon, Moveworks). No ARR or customer count disclosed.

---

## Industry Reality and Underlying Pain

Every technology company that ships software touches security and privacy reviews — the formal process of evaluating a new feature, product change, or system integration for security risks and privacy compliance implications. At a company like Amazon or Google, this means dedicated security review teams staffed by engineers and lawyers who evaluate design documents, threat models, and data flow diagrams against security standards (OWASP, NIST), privacy regulations (GDPR, CCPA, HIPAA), and internal policies. At a mid-market company, it means the security team — often just 2–5 people — is asked to review every significant product change with insufficient bandwidth to do it well.

The structural problem has worsened significantly in the past five years. AI has dramatically accelerated the pace of software development: teams are shipping features faster, testing more variations, and deploying to production more frequently. Every product change that touches user data, external integrations, or authentication pathways requires a security and privacy review — meaning the number of reviews required has grown proportionally with the pace of development, while security team headcount has not kept up. The result is a bottleneck: security teams reviewing so many requests that review quality declines, timelines lengthen, or entire categories of smaller changes escape review entirely.

The "80% of security reviews are the same" observation that Emily and Joe likely internalized at Amazon reflects an important structural reality: most security and privacy risks that appear in software changes are not novel — they are recurrences of known vulnerability patterns (SQL injection via untrusted input, SSRF via URL parameters, excessive data collection, missing consent mechanisms). A system trained on an organization's prior reviews and security standards can identify most of these patterns automatically, flagging the common risks and allowing human security reviewers to focus on the genuinely novel cases — the 20% that require expert judgment.

## Why This Problem Deserves a Company Now

Three forces converge to make 2024 the right moment. First, LLMs are now capable of reading design documents, code, and data flow diagrams and identifying security and privacy risks with sufficient accuracy to be useful as a first-pass filter — reducing false negatives while dramatically reducing the review time required from human experts. Second, AI-assisted development has made the review bottleneck acute: when developers ship 3x more features, the security review queue backs up proportionally, creating organizational pain that security leaders feel acutely and can quantify. Third, regulatory pressure has increased across privacy (EU AI Act, state-level privacy laws in the US, GDPR enforcement acceleration) and security (SEC cybersecurity disclosure rules, CISA requirements), increasing the stakes of inadequate review processes.

The founders' backgrounds are directly enabling: Emily and Joe were at Amazon and Moveworks doing security reviews — building the experience of the security reviewer, not just observing it. They understand what makes a security review useful versus performative, which risk categories matter versus which are theoretical, and how security teams actually work. The "product we wish we had" framing in the company description is strong evidence of authentic founder-market fit.

## What Customers Did Before

Before tools like Clearly AI, security and privacy review processes at technology companies were almost entirely manual. The standard workflow involved a developer submitting a design document or change request to the security team, the security team assigning a reviewer, the reviewer spending hours or days reading the document, consulting security frameworks, checking the change against a mental model of known vulnerabilities, and writing up findings — often in a Google Doc or JIRA ticket. This process was slow (2–4 week queues were common at high-growth companies), inconsistent (reviewer quality varied, and fatigue led to corners being cut on later reviews in a queue), and undocumented (institutional knowledge about prior security decisions lived in reviewers' heads, not in structured databases).

More sophisticated companies had invested in security review tooling — custom-built intake forms, risk scoring frameworks, threat modeling templates — but these were static checklists that required human interpretation rather than automated reasoning. Static analysis tools (Snyk, SonarQube, Semgrep) caught code-level vulnerabilities but didn't address design-level security decisions or privacy implications. Legal/privacy teams did separate DPIA (Data Privacy Impact Assessment) reviews for privacy, further fragmenting the process.

The Ericsson case study — "cut review times by up to 80%" — quantifies what this fragmentation cost: if security reviews took 5 days, Clearly AI reduces that to 1 day. For a company with 50 reviews per month, that's 200 person-days saved monthly, or roughly 2–3 FTE-equivalent capacity freed for higher-value security work.

## Product Mechanics

Clearly AI is a security and privacy review automation platform that integrates with the tools developers and security teams already use (JIRA, Confluence, GitHub, Slack) to pull context, conduct automated analysis, and generate review findings. The platform's workflow: a developer submits a change for review (or one is automatically triggered by a pull request or JIRA ticket), Clearly AI pulls the relevant context (design documents, code diffs, data flow diagrams, prior related reviews), runs automated threat modeling and privacy impact analysis against the organization's security standards and regulatory requirements, triages the risk level, and generates a structured review with specific findings, citations to applicable standards, and recommended mitigations.

Human security reviewers interact with the platform to review the AI findings, add context, approve or escalate, and build the institutional review record. The "brain behind operations" description from the Ericsson quote suggests the platform is managing the review workflow (routing, tracking, status updates) in addition to the analytical work.

The specific metrics from the website — "50–80%" review time reduction, "85%" (metric unclear from truncated description), "300+" reviews completed — indicate meaningful production deployment and documented outcomes. The Ericsson customer at enterprise scale provides a reference that would be compelling for other enterprise security teams evaluating the product.

## Key Wedge and Differentiation

The key technical differentiation is the combination of contextual ingestion (pulling from where teams already work — JIRA, Confluence, GitHub) and organization-specific learning (building a model of the organization's prior review history, security standards, and risk tolerance). A security review tool that starts from generic frameworks produces findings that security teams immediately recognize as generic and ignore. A tool that has learned the organization's specific context — "we use GraphQL and have a specific pattern for input validation that the security team has approved" — produces findings that are relevant and actionable.

The "connect, customize, and automate at enterprise scale" positioning suggests Clearly AI has invested heavily in enterprise integration infrastructure. This is the correct product investment for selling into large companies: the integration with an enterprise's specific security toolchain is both the implementation challenge and the switching cost moat once deployed.

The founders' prior experience as security reviewers at Amazon — one of the world's most rigorous security review environments — means they understand both the technical requirements (what threats matter, how to model systems) and the organizational requirements (how security teams make decisions, what findings they act on versus ignore). This domain depth is hard to replicate without the same lived experience.

## Customer Profile

Clearly AI's primary customer is a technology company or enterprise technology team with a formal security review process that is experiencing capacity constraints. The Ericsson case study suggests mid-to-large enterprise is the current go-to-market focus — companies with significant engineering teams, formal security programs, and dedicated security engineering staff who are the day-to-day users of the platform.

The buyer is the Head of Security, CISO, or VP of Engineering who owns the security review process and feels the bottleneck acutely. The user is the security engineer or privacy engineer who conducts reviews and can benefit directly from automated first-pass analysis. Companies in regulated industries (financial services, healthcare, telecommunications like Ericsson) have particularly strong regulatory incentives for rigorous review processes and are willing to pay for automation that improves review quality and documentation.

## Business Model and Pricing

Clearly AI is a B2B SaaS company with enterprise subscription pricing. (Inference — no pricing publicly available.) Security and compliance software for large enterprises typically prices on a combination of seats (number of security reviewers), review volume, or a platform fee. Given the Ericsson enterprise reference, ACV likely ranges from $50,000 to $500,000+ for enterprise customers. The ROI case is clear and quantifiable: if Clearly AI saves a 10-person security team 50% of their review time, that's 5 FTE-equivalents of engineering capacity freed — at $200,000/engineer fully loaded cost, $1M/year in saved capacity supports a software price of $100,000–$300,000/year.

## Competitive Landscape

The security review automation space is emerging. Static analysis tools (Snyk, Semgrep, SonarQube) address code-level vulnerability detection but not design-level security reviews or privacy assessments. GRC (Governance, Risk, and Compliance) platforms (Vanta, Drata, SecureFrame) automate compliance certification workflows but not the technical security review process. Threat modeling tools (ThreatModeler, IriusRisk) address one component of security review but require significant manual configuration. AI security tools (ArmorCode, Veracode's AI-augmented scanning) focus on application security scanning.

No directly comparable product — a platform that automates the end-to-end security and privacy design review workflow with LLM-driven analysis — appears to have significant market presence. This represents genuine white space but also market education risk: buyers may not have a budget line for "security review automation" because the category doesn't exist as a recognized software category yet.

## Expansion Path

The natural expansion from security and privacy design reviews is to adjacent review types: vendor security assessments (evaluating the security posture of third-party vendors), penetration test report analysis (triaging and tracking findings from pen tests), and regulatory compliance gap analysis (assessing how a system or process maps to specific regulatory requirements like GDPR Article 30 or HIPAA security rules). Each of these review types has similar characteristics to design reviews — document-intensive, requiring pattern recognition against known frameworks, and amenable to AI augmentation.

Geographic expansion to EU markets, where GDPR compliance requirements make privacy review automation particularly valuable, would build on the regulatory compliance use case.

## What Is Missing from Public Data

ARR and customer count are not disclosed beyond the Ericsson reference. The "85%" metric from the website is cut off and unclear (85% reduction in risk? 85% reviewer satisfaction? 85% false positive rate?). The technical approach to integration security — how Clearly AI handles the sensitive security information it processes — is not described publicly. The founders' full team composition (12 people is significant for a S24 company) is not described.

## Founder Interview Questions

1. What is your current ARR and how many enterprise customers are live on the platform, beyond Ericsson?

2. The "85%" metric on the website — what does that number represent, and how was it measured?

3. Security review content is extraordinarily sensitive — security findings, vulnerability descriptions, architectural details — how do you handle data security for the content that flows through Clearly AI, and what is your data isolation architecture?

4. Ericsson is a very large enterprise ($25B revenue, 100,000+ employees) — how did you win that account as an early-stage company, and what was the sales cycle?

5. The LLM-generated security findings will have false positives and false negatives — what is your measured accuracy on automated findings, and how do your human security reviewer users calibrate their trust in the AI's outputs?

6. Security teams are famously skeptical of automated tools — how do you handle the objection from a senior security engineer that "an AI can't do security reviews as well as a trained human"?

7. Your platform "pulls context from where your teams already work" — which integrations are live (JIRA, GitHub, Confluence, etc.), and how long does it take to integrate with a new enterprise's existing toolchain?

8. Privacy reviews (DPIA, data minimization assessments) and security reviews have different regulatory requirements and different stakeholders — do your users treat these as separate workflows, and how does your platform handle the distinction?

9. AI-assisted development is accelerating the volume of code changes requiring review — have you seen customers' review volumes increase as they adopt AI coding assistants (GitHub Copilot, Cursor), and does that drive urgency for your platform?

10. You and your co-founder met while working on an Alexa security review at Amazon — what specific insight from doing hundreds of security reviews at Amazon most shaped the product design of Clearly AI?
