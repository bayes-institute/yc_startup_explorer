# Activepieces -- VC Analyst Investment Memo

**YC Batch:** S22 (Summer 2022) | **Location:** San Francisco, CA | **Category:** Workflow Automation / Open Source / No-Code / Enterprise Software / AI
**Team:** 10 employees | **Founded:** 2022 | **Website:** https://www.activepieces.com
**Data Confidence:** High -- website extensively crawled including pricing page;
300,000+ builders stated on website; named enterprise customers include MoneyGram, Alan, and PostHog;
pricing tiers confirmed from crawled pricing page

---

## Industry Reality and Underlying Pain

Business workflow automation is a massive and persistent problem.
Every company has dozens of repetitive workflows that span multiple software systems:
when a new lead is added to HubSpot, send a Slack notification and create a task in Jira;
when an employee is onboarded in BambooHR, provision accounts in 12 other systems;
when a customer support ticket is resolved in Zendesk, update the CRM and send a follow-up email.
These workflows are manual today, costing thousands of hours of human time per year in most organizations.
The tools to automate them -- Zapier, Make (formerly Integromat), and Microsoft Power Automate -- exist
but have significant pain points that leave most organizations underserved.

Zapier is the dominant player but has two fundamental limitations: it is expensive at scale
(pricing can reach hundreds to thousands of dollars per month for high-volume workflows)
and it is closed-source (enterprises with strict data governance requirements cannot self-host it).
Make (Integromat) is cheaper but has a steep learning curve and less intuitive interface.
Microsoft Power Automate is deeply Microsoft-ecosystem-centric and difficult to use for non-Microsoft tools.
None of these tools were designed with AI natively integrated --
they were built for the pre-LLM world of deterministic, rule-based automation.

The enterprise IT governance problem is particularly acute.
Enterprise IT departments are uncomfortable with business users building automations that handle sensitive data
(customer PII, financial records, employee information) in a third-party SaaS platform
where data leaves the corporate perimeter.
Self-hosting is the solution, but the existing tools either don't support self-hosting
or make it technically complex and expensive.

## Why This Problem Deserves a Company Now

Three enabling conditions converged in 2022-2025.
First, the open-source distribution model has been validated for developer tools (VS Code, Postgres, Redis)
and is now being proven for business automation (n8n, Activepieces).
Enterprise buyers increasingly prefer open-source tools with self-hosting options
because they can inspect the code, modify it, and deploy it behind their firewall.
Second, AI -- specifically LLMs -- has changed what automation means.
Previously, automation was about connecting APIs according to fixed rules.
Now, automation can include reasoning steps: classify this email, extract these fields from this document,
decide which branch of the workflow to take based on natural language analysis.
Activepieces has integrated AI natively (chat-to-automation, AI agents as workflow steps)
rather than bolting it on as an afterthought.
Third, the no-code movement has expanded the universe of people who can build automations
from technical developers to business users (HR managers, finance analysts, marketers)
who want to automate their own workflows without IT involvement.

## What Customers Did Before

Before Activepieces, business teams had three main options:
Zapier (convenient but expensive and closed-source), n8n (open-source but developer-centric, steep learning curve),
or asking IT to build custom integrations (expensive, slow, and creates IT dependency for every change).
The Zapier-to-Activepieces switching motion is the most common:
a company hits Zapier's pricing ceiling as automation volume grows,
realizes they are paying for what is essentially infrastructure,
and switches to an open-source alternative where they can self-host and control costs.
The data governance trigger is the other conversion path:
a company processes sensitive data (healthcare, financial services, legal) and realizes
they cannot route that data through Zapier's cloud infrastructure.

## Product Mechanics

Activepieces is a workflow automation platform with three primary capabilities:
Flow automation (trigger-action workflows connecting 200+ integrations),
AI Agents (intelligent agents that can reason and make decisions within workflows),
and Tables (a structured data store for managing workflow state and data).
The product also exposes an MCP (Model Context Protocol) server interface,
indicating integration with the emerging agent framework ecosystem.
The chat-to-automation feature allows users to describe an automation in natural language
and have it generated automatically -- a significant UX advance over drag-and-drop flow builders.

The enterprise product layer includes Single Sign-On (SAML 2.0 and Google),
SCIM provisioning, Advanced RBAC, and choice between cloud or self-hosted deployment.
The self-hosted option enables deployment in environments with strict compliance requirements.

From the confirmed pricing page: Free plan at $0, Plus at $16/month billed annually,
Team at $166/month billed annually, and Ultimate at custom pricing.
An embeddable builder product allows SaaS companies to ship workflow automation
inside their own product, starting from $36K/year.

## Key Wedge and Differentiation

The primary wedge is the combination of open-source (MIT license) with genuine enterprise capability.
n8n is the other major open-source workflow automation tool,
but n8n is more developer-centric with a more complex interface for non-technical users.
Activepieces is explicitly positioned as suitable for business users (HR, finance, marketing, sales)
with IT oversight -- the dual positioning of user-friendliness plus enterprise control.
The embeddable builder product is a strategic differentiator:
it positions Activepieces as infrastructure for other SaaS products
that want to add workflow automation to their own platform without building it from scratch.
This B2B2B distribution is similar to how Stripe embedded payments into other products,
creating a revenue stream with potentially favorable unit economics.
The AI-native architecture -- designed from 2022 with AI as a native component,
not bolted on -- is a differentiator versus Zapier and Make which added AI features after the fact.

## Customer Profile

Activepieces serves two primary customer profiles.
The first is the individual developer or small team (Free and Plus tiers) who needs automation
without paying Zapier prices -- often a startup, small business, or individual power user.
The second is the enterprise IT/operations team (Team and Ultimate tiers)
building automation infrastructure for their organization with governance requirements.
Named enterprise customers include MoneyGram (financial services), Alan (European health insurance),
and PostHog (developer analytics).
The embeddable builder product targets SaaS companies (likely Series A-C)
that want to add workflow automation as a product feature without building it from scratch.

## Business Model and Pricing

Pricing is explicitly confirmed from the crawled pricing page:
Free: $0 forever, daily credits, unlimited flows for one user;
Plus: $16/month (billed annually), 3x the credits, up to 5 users;
Team: $166/month (billed annually), unlimited users, enterprise controls;
Ultimate: Custom pricing, yearly credits sized to usage, SCIM, dedicated workers, audit logs;
Embed: From $36K/year, credit-based for embedding into other products.

The credit-based pricing model: flow runs cost 1 credit, agentic actions cost 1 credit,
AI model calls cost 2-20 credits depending on model tier.
Extra credits beyond the plan cost $0.007 per credit.
Customers can also bring their own AI keys for $1/credit, enabling cost control on AI-heavy workflows.

## Competitive Landscape

Zapier is the dominant incumbent with deep integration network and strong brand recognition.
Its weaknesses are pricing at scale and lack of self-hosting.
Make (Integromat) is a cheaper European alternative but harder to use.
n8n is the primary open-source competitor, also MIT licensed and self-hostable,
but more developer-centric and with less AI-native design.
Microsoft Power Automate serves the Microsoft-centric enterprise.
Zapier Interfaces (new product) and Merge.dev compete on the embeddable automation layer.

## Expansion Path

The embeddable builder product is the highest-leverage expansion:
every SaaS company that embeds Activepieces becomes a distribution partner.
This is how Stripe expanded from direct merchant sales to powering thousands of SaaS platforms.
The AI agent capabilities position Activepieces to compete in the autonomous agent market
where workflows reason about what to do next, not just connect APIs.
Geographic expansion into Europe and Asia, where data sovereignty laws make self-hosting even more attractive,
is a natural path.

## What Is Missing from Public Data

ARR and paying customer count are not disclosed.
The split between self-hosted and cloud users is not available.
The embeddable builder product traction (number of SaaS companies using it) is not disclosed.
Churn rates and net revenue retention are not available.

## Founder Interview Questions

1. What percentage of your 300,000 builders are on paid plans versus free,
and what is the primary trigger for free-to-paid conversion?

2. The embeddable builder starts at $36K/year --
how many SaaS companies are currently using it, and what is the average contract value?

3. MoneyGram, Alan, and PostHog are named customers --
what are the specific use cases that drove adoption, and are these cloud or self-hosted deployments?

4. n8n is your primary open-source competitor --
what is the most common reason customers choose Activepieces over n8n, and vice versa?

5. What is your churn rate, and do you see correlation between churn and billing surprise events
from the credit-based pricing model?

6. What percentage of new flows are being created via chat versus manual drag-and-drop,
and how does the quality of chat-generated flows compare to manually built ones?

7. How do you handle the non-determinism of LLM steps in business-critical workflows
where reliability is paramount?

8. What is your current NRR (net revenue retention), and what is the primary expansion motion
within existing enterprise customers?

9. The MIT license means competitors can fork and use your code --
has any competitor forked Activepieces, and how do you think about the risk of large tech companies
building on your open-source foundation?

10. What is your path to $10M ARR, and what are the specific bets in product and go-to-market
that will get you there?
