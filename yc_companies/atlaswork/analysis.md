# Atlas — VC Analyst Investment Memo

**YC Batch:** S22 | **Location:** New York City, NY | **Category:** AI Contract Automation / LegalTech
**Team:** 2 | **Founded:** 2022 | **Website:** https://atlaswork.ai
**Data Confidence:** High — website, API documentation, MCP server documentation, and about page were all available and detailed

---

## Industry Reality and Underlying Pain

The contract lifecycle is one of the most consistently dysfunctional processes in modern business operations. A typical contract workflow involves drafting (often from a template), circulating for review, chasing signatures via email, manually filing the executed copy, updating the CRM, notifying the team, and then remembering to track renewals — all of which are largely manual, error-prone, and deeply unpopular tasks that fall between the natural ownership of sales, legal, and operations. No one in the organization considers "chasing signatures" their job, yet it is something every organization does every day at significant friction and cost.

The direct costs are measurable: deals delayed because a signature is stuck in an inbox, contracts lost in email threads when a salesperson leaves, renewals missed because no system was tracking the 12-month auto-renew clause. The indirect costs are larger: the mental overhead of managing contract status across multiple threads, the compliance risk of relying on email chains as the record of what was agreed, and the opportunity cost of sales reps spending time on administrative follow-up rather than pipeline development.

What makes this problem particularly acute in the current moment is the rise of AI agents. Agents drafting agreements is now table stakes — Claude and ChatGPT can produce a solid NDA in seconds. But "get it signed" has remained a human problem. The agent can write the contract but cannot send it to DocuSign, track whether the counterparty has opened it, remind them after three days of silence, file the signed copy to HubSpot, or alert the account manager that the agreement is complete. The gap between AI-drafted and AI-executed contract workflows is the precise gap Atlas fills.

## Why This Problem Deserves a Company Now

The timing argument for Atlas is straightforward and strong. The proliferation of AI coding and workflow agents in 2023 and 2024 created a category of power users — developers and operators working primarily through AI chat interfaces like Claude, ChatGPT, and Cursor — who want to execute the full workflow from within the AI interface without switching to a browser-based tool. Atlas's decision to offer both an MCP server and a REST API positions it precisely for this use case: an agent can draft a contract, fill in the parties and terms, send it through Atlas, track signing, and file the result, all without a human touching DocuSign or Adobe Sign.

The rise of MCP (Model Context Protocol) as a standard for agent-tool integration in late 2024 creates a specific window. Atlas is an early mover in offering contract signing as an MCP tool, which means it has an opportunity to become the default signing tool for the AI-native workflow layer before incumbents build comparable integrations.

## What Customers Did Before

Before Atlas, organizations managed contract workflows through a combination of DocuSign or Adobe Sign for the signature layer, email for coordination and follow-up, CRM fields or Salesforce for deal tracking, and a shared drive or document management system for filing. This stack works tolerably well for high-volume, standardized agreements — but it requires the human to orchestrate across four to five different tools. The workflow is also completely opaque to AI agents, which cannot easily trigger DocuSign from within a chat interface without custom API integration work that most teams never do.

Smaller organizations often bypassed even this fragmented stack, emailing PDFs back and forth and using paper trails as the record of agreement — a practice that creates significant compliance and discovery risk. Teams using newer AI tools often simply pasted contracts into Claude, asked it to fill in the template, then copied the output into a DocuSign envelope manually — a workflow that Atlas automates end-to-end.

## Product Mechanics

Atlas operates in three access modes: a web dashboard, API integration, and an MCP server. In the dashboard, a user uploads or pastes a contract template, specifies the participants (name, email, role), and Atlas automatically detects signature fields, creates an envelope, and sends signing links to each participant in sequence. The signed copy is then automatically filed to a connected CRM, a folder, or both, with team notifications triggered via webhook or email.

The API (documented at api.atlaswork.ai) provides full programmatic control of the envelope lifecycle: create, send, remind, void, poll status, extract structured data from completed agreements, and list templates. API keys follow a standard Bearer token format. The API also supports idempotency keys on write endpoints, which is a thoughtful engineering detail that prevents duplicate sends in retry scenarios — a sign that the team has thought carefully about reliability in production API use.

The MCP server (at mcp.atlaswork.ai/mcp) uses Streamable HTTP over OAuth 2.1 with PKCE and dynamic client registration. Connecting from Claude, ChatGPT, or Cursor requires only pasting the endpoint URL — the OAuth flow handles authentication automatically. The MCP tools expose the full contract lifecycle: create from text or template, get signing status, remind signers, void agreements, extract structured data from completed documents. The UX decision that a human must click "Send" before any signer receives email — even when called from an agent — is a deliberate safety gate that Atlas has built in, reducing the risk of accidental contract dispatch.

The template system allows organizations to define standard agreement templates with named roles (counterparty, witness, advisor) and prefill keys, enabling agents to instantiate an agreement with a simple role-assignment call rather than regenerating the document each time.

## Key Wedge and Differentiation

Atlas's key insight is that contract execution needs to be a first-class citizen in the AI agent tool layer, not an afterthought. While DocuSign and Adobe Sign have APIs, they were not designed to be invoked by AI agents — their OAuth flows are complex, their APIs are verbose, and they have no MCP server or llms.txt. Atlas was designed from the start to be AI-agent-native, which creates an asymmetric advantage for the AI-native workflow use case.

The founders' background is also a relevant wedge. Both Shaan Franchi and Avi Singh previously co-founded Accountable, an AI-based accounting automation platform for enterprise property managers — a domain where contract workflows (leases, vendor agreements, management contracts) are high-frequency and high-stakes. This means Atlas was built with operational domain knowledge rather than purely a technology thesis.

The moat over time is network and template lock-in: once an organization has built its standard contract templates in Atlas and integrated the API into its sales CRM or agent workflows, switching cost is meaningful.

## Customer Profile

The primary buyers are operations-heavy teams at growth-stage companies: sales teams sending order forms, HR teams issuing offer letters and NDAs, property managers sending management agreements, and startup founders signing investor term sheets and SAFEs. The user is typically the operations lead, the sales manager, or the technical PM who is building out the company's AI workflow stack. The evaluation is usually self-serve (Atlas offers 5 free agreements), making the initial conversion frictionless, with expansion through volume and API usage.

The most compelling use case, based on the website's workflow examples, is sales deal closing — where a prospect says yes and the team needs a signed order form in hours rather than days. The second compelling use case is AI-agent-driven workflows: a team using Claude or Cursor as their primary work interface can now send, track, and file contracts without leaving the AI session.

## Business Model and Pricing

Atlas offers 5 free agreements on signup, suggesting a freemium entry with conversion to paid tiers based on volume. Specific pricing tiers are not disclosed on the public website. The most logical model is a tiered subscription based on agreement volume per month, with API access available at higher tiers and enterprise pricing for teams needing custom template libraries, advanced CRM integrations, or white-label capabilities. (Inference.) The MCP server integration is likely a premium feature to drive upgrades from the free tier.

## Competitive Landscape

The primary competitor is DocuSign, which holds dominant market share in enterprise e-signature and has recently launched its own AI features. Adobe Sign is the second incumbent. HelloSign (acquired by Dropbox) serves the SMB segment. PandaDoc differentiates on document creation and sales proposals. All of these incumbents have APIs but were not designed to be AI-agent-native, and none has an MCP server that enables seamless integration from Claude or ChatGPT.

Among newer entrants, companies like Documenso (open-source DocuSign alternative) compete on price. The specific AI-agent-native positioning of Atlas — particularly its MCP server and the explicit design for agent-driven workflows — is genuinely differentiated in the current market. The risk is that DocuSign builds MCP integration, which is a straightforward engineering effort for a well-resourced team.

## Expansion Path

The natural expansion path from AI-native contract execution is contract intelligence: once Atlas has a corpus of executed agreements, it can offer analytics on deal terms, renewal tracking, and clause-level extraction that creates a contract management layer on top of the signing layer. From there, Atlas could expand into pre-signature AI negotiation assistance — flagging non-standard terms, suggesting market-rate adjustments — which would create a full contract lifecycle product. Geographic expansion to non-English contract templates is a natural product extension. The MCP server architecture also positions Atlas to become a universal signing integration for any AI agent platform that adopts the MCP standard.

## What Is Missing from Public Data

Revenue figures and customer count are not public. The team is listed as 2 people at the time of the YC profile, which raises questions about engineering depth and customer support capacity for a product with a live API and MCP server. It is unclear how many active template libraries exist in the system or what integration depth has been achieved with specific CRM platforms. Webhook support for async notifications (as opposed to polling) is mentioned indirectly in the documentation but not fully specified. The pricing structure is not public.

## Founder Interview Questions

1. The MCP server is a technically sophisticated addition — what percentage of your current customers access Atlas via MCP versus REST API versus the dashboard, and how is that split shifting over time?

2. DocuSign has enormous enterprise sales motion and brand trust — in the deals you have won so far, what was the specific reason the customer chose Atlas over DocuSign, and how often does your AI-agent-native positioning directly cause you to win?

3. You describe yourselves as a team of 2 — how are you managing customer support, infrastructure reliability, and new feature development simultaneously, and what does the team look like at Series A?

4. The free tier includes 5 agreements — what is your paid conversion rate from free, and what is the typical trigger event that causes a free user to upgrade?

5. The website lists Gold House Ventures, Amino Capital, Builders VC, and Goodwater Capital as logos — are these investors or customers, and what does that relationship look like?

6. Contract execution inherently involves sensitive legal documents — what is your data handling, retention, and security architecture, and have you gone through any third-party security audits?

7. What is your current gross revenue and MoM growth rate, and what is the breakdown between self-serve API customers and enterprise sales-assisted customers?

8. The human-must-click-Send safety gate is a thoughtful design decision — have any customers requested fully autonomous dispatch, and how are you thinking about the risk of removing that gate as agents become more trusted?

9. You previously co-founded Accountable for enterprise property managers — how much of your current customer base is in the property management vertical versus other verticals, and was that intentional?

10. The MCP standard is relatively new — what happens to your competitive position if DocuSign or Adobe Sign ships an MCP server in the next 12 months?
