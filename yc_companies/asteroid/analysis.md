# Asteroid -- VC Analyst Investment Memo

**YC Batch:** Winter 2025 | **Location:** San Francisco, CA | **Category:** Healthcare Automation / AI Agents
**Team:** 8 (David Mlcoch, CEO; Joe Hewett, CTO) | **Founded:** 2024 | **Website:** https://asteroid.ai
**Data Confidence:** High -- website fully crawled with pricing, features, security, and customer testimonials

---

## Industry Reality and Underlying Pain

Healthcare operations run on a patchwork of legacy systems that were never designed to communicate with each other. Electronic health records from Epic, Cerner, or Meditech operate through portal interfaces requiring manual navigation. Payer portals -- the systems through which providers submit claims, check eligibility, and manage prior authorizations -- are notorious for being browser-based, session-timed, and resistant to API integration. Legacy desktop systems like pharmacy management tools and lab information systems add additional layers of manual touchpoints.

The result is that healthcare organizations employ armies of staff whose primary job is to click through browser interfaces, copy-paste data between systems, and manually reconcile information across portals. Revenue cycle management teams, prior authorization coordinators, and eligibility verification staff spend the majority of their time on repetitive computer tasks requiring no clinical judgment but consuming enormous labor budgets. Industry estimates put US healthcare administrative costs at over $500 billion annually, with a substantial fraction attributable to manual portal work.

The pain is particularly acute because traditional integration approaches fail in this environment. EHR vendors sell API access at high price points with multi-year negotiation cycles, and even those APIs cover only a fraction of the functionality available through the browser interface. Payer portals, designed for human users rather than machines, have no APIs at all. RPA tools like UiPath and Automation Anywhere can automate some tasks, but they are brittle: a single interface change or session timeout breaks the automation.

## Why This Problem Deserves a Company Now

The timing thesis for Asteroid rests on two developments. First, computer-use AI models -- multimodal models capable of perceiving and interacting with graphical interfaces as a human would -- have reached sufficient reliability to handle complex multi-step browser workflows without constant supervision. The models of 2024-2025 made it feasible to build browser agents that can navigate payer portals, handle CAPTCHAs, manage session timeouts, and recover from errors in ways that rule-based RPA could never do.

Second, healthcare's regulatory and compliance requirements (HIPAA, SOC 2) have become achievable for startups with the right infrastructure choices. Asteroid's achievement of SOC 2 Type II certification and HIPAA compliance as a small team signals that the compliance barrier -- which previously protected incumbents -- is now crossable by well-organized startups.

## What Customers Did Before

Healthcare operations teams had three primary approaches before Asteroid. The first was pure manual labor: hiring billing specialists, prior auth coordinators, and eligibility checkers to navigate portals by hand. The second was traditional RPA: deploying tools like UiPath or Blue Prism with scripts maintained by internal IT teams, which worked until portal updates broke the scripts. The third was outsourcing to offshore business process outsourcing firms providing labor at lower per-hour cost but with quality control challenges.

None of these approaches scaled elegantly. Manual labor costs scale linearly with volume. RPA required ongoing maintenance and broke regularly. Offshore BPO introduced latency and quality variability into revenue-critical workflows. Asteroid's claim of handling 1M+ workflows annually with 99.9% uptime directly addresses the reliability gap that made earlier automation approaches inadequate.

## Product Mechanics

Asteroid provides a platform where users build, supervise, and scale AI agents that interact with browser interfaces, Linux command lines, and Windows desktop applications. The core product flow starts with the agent builder: a user describes or demonstrates a workflow (logging into a payer portal, entering a claim number, extracting eligibility information, recording it in a spreadsheet), and the platform converts this into an executable agent definition.

The agent runs in isolated execution environments -- sandboxed browser sessions, Linux VMs, or Windows environments provisioned per workload and torn down after completion. The platform supports up to 100 concurrent environments on the Scale plan, enabling a customer to run 100 simultaneous portal sessions in parallel. HIPAA-compliant BAAs are available on the Startup plan and above. Live supervision allows users to watch agents work in real time through session recording, pause agents at any point, require human approval before sensitive steps, and replay the complete audit trail.

## Key Wedge and Differentiation

Asteroid's core differentiation is the combination of HIPAA compliance with genuine multi-step browser automation. Most general-purpose browser automation tools (Browserbase, Steel, Stagehand) are not HIPAA compliant and were not designed for healthcare's specific compliance requirements. Traditional RPA vendors (UiPath, Automation Anywhere) offer compliance but use brittle rule-based automation that breaks with portal changes. Asteroid sits at the intersection: AI-powered (robust to variation) and healthcare-compliant (auditable, HIPAA-ready).

The customer testimonial from Meshed -- "Asteroid handled our most complex quoting use case on the first try with minimal setup. We have been using it ever since, and the reliability has been night-and-day" -- suggests the product genuinely delivers where alternatives failed. The 100+ pre-built integration templates further reduce setup friction for common healthcare workflows.

## Customer Profile

The buyer for Asteroid is typically the head of revenue cycle, VP of operations, or CIO/CTO at a healthcare organization. The end user is the operations team -- billing specialists, prior auth coordinators, and eligibility checkers -- who would otherwise perform these tasks manually. The primary use cases are revenue cycle management (claim submission, eligibility verification, prior authorization) though the platform handles any browser-based workflow.

The customer base appears to include health tech companies building automation into their own products (as indicated by the positioning for developers and operations teams) as well as direct healthcare provider organizations. The developer channel -- where Asteroid is used as infrastructure for other health tech products -- is a particularly valuable distribution path because it embeds Asteroid into other companies' products rather than requiring direct sales to health systems.

## Business Model and Pricing

Asteroid uses a credit-based pricing model where credits are consumed by runtime, LLM usage, and proxy costs, making the model directly usage-aligned. The Individual tier is free with top-up credits. The Startup tier is $330/month with a 10% credit bonus on the monthly commitment, including 25 concurrent environments and a HIPAA BAA. The Scale tier is $1,150/month with a 15% credit bonus, 100 concurrent environments, and a money-back guarantee on scoped workflows. Enterprise tiers are custom with dedicated AI engineer support.

This pricing structure is well-designed: the credit bonus rewards commitment without creating a lock-in penalty for scaling back. The money-back guarantee at the Scale tier reduces procurement risk. The enterprise tier positions Asteroid as a managed service provider for larger health systems.

## Competitive Landscape

Asteroid competes across two dimensions. On the general browser automation side, Browserbase, Steel, and similar developer-focused browser infrastructure tools lack HIPAA compliance and healthcare-specific integrations. On the RPA side, UiPath, Automation Anywhere, and Microsoft Power Automate are the incumbents: compliant and enterprise-grade but brittle. Olive AI (which shut down in 2023 after raising $830 million) was a venture-backed healthcare RPA player that collapsed, suggesting both the scale of the opportunity and the difficulty of execution. Cohere Health and other prior authorization automation companies address specific workflow slices but are not general-purpose platforms.

Asteroid's position between the AI browser agent tools (general, not compliant) and the RPA incumbents (compliant but brittle) is a genuine gap, particularly as computer-use AI models improve and drive down the cost of building robust browser agents.

## Expansion Path

The natural expansion from current position is deepening the library of pre-built healthcare integrations beyond the current 100+ to cover more payer portals, EHR workflows, and government payer systems. The next logical step is moving from executing workflows on behalf of customers to embedding Asteroid agents as an OEM integration into clinical operations platforms. International expansion to healthcare markets with similar portal fragmentation (Canada, UK's NHS ecosystem, European national health systems) represents a longer-term opportunity.

The platform architecture -- supporting Linux, Windows, and browser environments -- also opens non-healthcare verticals like insurance, financial services, and government where similar portal-heavy workflows exist. The healthcare beachhead provides compliance credibility to expand into adjacent regulated industries.

## What Is Missing from Public Data

Revenue and customer count figures are not disclosed. The claim of "1M+ workflows per year" is an activity metric but does not reveal average contract value or customer count. The "hundreds of teams" phrasing is vague. The specific EHR systems and payer portals covered by the 100+ pre-built integrations are not listed publicly. Technical details about handling the most challenging portal scenarios (multi-factor authentication, CAPTCHA rotation, session management) are not publicly available. The proportion of revenue from developer/health tech companies versus direct healthcare providers is unknown.

## Founder Interview Questions

1. You claim 1M+ workflows per year -- what is the breakdown between healthcare-specific workflows (prior auth, eligibility, claims) and general browser automation, and what is the average workflow value in terms of time saved or revenue recovered?

2. Olive AI raised $830M and failed at a similar hypothesis -- what specifically did they get wrong, and what makes your approach fundamentally different rather than iteratively better?

3. Your pricing starts at $330/month for Startup but enterprise is custom -- what does a typical annual contract value look like for a mid-size health system or health tech company?

4. How does your agent handle the most brittle failure modes: CAPTCHAs, multi-factor authentication on payer portals, and session timeouts that require re-login mid-workflow?

5. The developer/health tech company channel (embedding Asteroid into other products) seems strategically important -- what percentage of current revenue comes through this OEM/integration path versus direct to healthcare operators?

6. Your pre-built integrations cover 100+ systems -- how do you maintain these integrations when portals update their interfaces, and what is the team's capacity for maintenance versus new integration development?

7. HIPAA compliance is a key differentiator -- have you had customers go through security reviews with their compliance or legal teams, and what were the most difficult questions to answer?

8. Computer-use AI models (Anthropic, OpenAI) are core to your product -- how exposed are you to pricing changes or capability deprecations from these API providers, and do you have model-agnostic architecture?

9. The Meshed case study mentions your most complex quoting use case succeeded on the first try -- what made that use case complex, and how did Asteroid handle it compared to what the customer had tried before?

10. What is the path to owning the outcomes rather than just the labor -- for example, moving from charging for automation time to charging a percentage of revenue recovered or prior authorizations approved?
