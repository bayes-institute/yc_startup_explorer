# Investment Memo: Verbiflow

**Prepared by:** VC Analyst
**Date:** August 2026
**Batch:** YC W25
**Stage:** Pre-Seed / Seed
**Sector:** SaaS, Sales Tech, AI, Outbound Infrastructure

---

## 1. Executive Summary

Verbiflow is building outbound sequencing infrastructure for startups and growth teams, enabling multi-channel outreach across email, LinkedIn, and cold calls from a single platform. The key differentiation is an infrastructure-first positioning -- offering a developer SDK that allows agentic and programmatic build-out of outbound campaigns. Two-person team, YC W25, backed by partner Harj Taggar. The company targets a large and competitive market but has a credible wedge through the developer/agentic layer and vertical-specific playbooks. Recommend early-stage check with milestone gates.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2024 |
| Batch | YC W25 |
| Location | San Francisco, CA |
| Team Size | 2 |
| Website | verbiflow.com |
| Tagline | Outbound Sequencing Infrastructure for Startups |

Verbiflow provides a unified platform for outbound sales: email sequences, LinkedIn automation, cold call dialing, CRM synchronization, mailbox health management, and a shared reply inbox. The company blog and product direction signal a positioning as GTM-as-code -- treating outbound campaigns as programmable, repeatable infrastructure rather than manual marketing operations.

---

## 3. Problem and Market Opportunity

**The Problem**

Every growth-stage startup runs outbound sales, and nearly every one stitches together 5+ tools to do it (Apollo for lists, Instantly for email, HeyReach for LinkedIn, Nooks for calling, a CRM for record-keeping, Zapier to connect them). This fragmented stack creates: state synchronization failures (sequencer and CRM disagree on contact status), mailbox health degradation from uncoordinated sending, no unified reporting across channels, manual rebuild of ICP lists with every campaign cycle, and no programmatic interface for engineering-led GTM teams. The problem is particularly acute for early-stage startups where the founding team is doing sales directly and cannot afford dedicated RevOps infrastructure.

**Market Opportunity**

- The global sales engagement software market is 10B+ USD and growing at roughly 15% annually.
- The immediate ICP -- early-stage startups (pre-seed through Series B) -- numbers in the tens of thousands in the US alone.
- Adjacent expansion into agencies, growth consultancies, and larger sales teams at Series B+ represents a wider TAM.
- Pricing at 50-500 USD/month per customer gives a large volume of potential customers before ACV needs to scale.

**Why Now**

The rise of AI coding tools (Claude Code, Cursor, Codex) has created a cohort of technical founders who think in infrastructure and APIs rather than point-and-click tools. The agentic automation wave also creates structural demand for reliable sequencing primitives that AI agents can call programmatically. Verbiflow SDK-first approach is precisely timed to serve this cohort.

---

## 4. Product and Technology

**Core Platform**

- Multi-channel sequences: email, LinkedIn, cold calls in a unified flow.
- Mailbox health management: domain warming, deliverability monitoring, sending limits.
- Shared reply inbox: all responses from all channels in one view.
- CRM sync: every send, reply, and call attempt written back to the CRM automatically.
- SDK: programmatic access to all sequencing infrastructure, enabling Claude Code, Cursor, and custom agents to build and run campaigns.

**The Plays Framework**

Verbiflow has developed pre-built campaign blueprints for specific verticals. The security guard example demonstrates a sophisticated data pipeline: Census data + Google Maps scraping + Claude classification + review sentiment scoring + sequencing. This plays layer is a differentiated GTM motion -- Verbiflow builds the playbook once and sells the workflow to many customers in the same vertical.

**SDK-First Architecture**

The decision to ship a developer SDK before a native AI agent is architecturally significant. By building the SDK first, Verbiflow ensures that any AI agent (their own, Claude Code, or a customer custom agent) operates on the same reliable infrastructure. This avoids the common failure mode of AI sales tools that break when email deliverability, CRM sync, or reply routing fails.

**Performance Benchmark**

The company reports their SDK ran a standardized task in 31 seconds with zero retries versus 392 seconds and 4 retries for 10 Claude subagents -- a 1,165% speed advantage.

---

## 5. Business Model and Pricing

- Starter tier: small teams getting started, approximately 50 USD/month.
- Pro tier: teams running serious outbound volume.
- Scale tier: agencies and large organizations.

Credits-based model: contacts are consumed as credits; sending accounts (mailboxes, LinkedIn accounts) are addable as seats. This creates a usage-based expansion motion alongside seat-based growth. Low entry price minimizes friction for individual founders; natural expansion as teams grow (more contacts, more mailboxes, more seats). Agency tier creates a multiplier -- agencies running outbound for 10-50 clients represent concentrated, high-value accounts.

## 6. Traction and Social Proof

**Signals**

- YC W25 acceptance with Harj Taggar as group partner -- Harj is a senior YC partner with deep GTM software experience.
- Blog content dated June 2026, indicating active product development and content marketing post-batch.
- Named competitors (Nooks, Lemlist, Instantly, HeyReach) suggest competitive displacement narrative with real customer conversations.
- Published vertical plays (security guard firms) suggest real customer requests driving product roadmap.

**Gaps**

- No public revenue, MRR, or customer count disclosed.
- Two-person team is early -- product completeness and support capacity are risk factors.
- Competitive set is well-funded (Instantly raised 10M+ USD, Nooks raised 22M USD).

---

## 7. Team

**Kashyab Ambarani -- Co-Founder**

Limited public bio beyond co-founder role. Active on X (@kashyabja). Likely technical given the SDK-first product direction.

**Rishi Mahadevan -- Co-Founder**

Prior experience in enterprise software based on LinkedIn profile characteristics.

**Assessment**

A two-person team is the highest execution risk for this company. The outbound software space requires continuous iteration across deliverability, CRM integrations, channel APIs (LinkedIn in particular is notoriously restrictive), and customer support. The founders will need to hire aggressively post-raise. The YC network and Harj Taggar specific experience with B2B SaaS go-to-market will be critical support.

---

## 8. Competitive Landscape

| Competitor | Funding | Strength | Weakness vs. Verbiflow |
|---|---|---|---|
| Instantly | 10M+ USD | High email volume, deliverability | No native CRM sync, no LinkedIn, no calls |
| Lemlist | Bootstrapped | Personalization, email-focused | Limited scale, no programmatic SDK |
| HeyReach | 5M USD | LinkedIn-native | Single channel, no email or calls |
| Nooks | 22M USD | Parallel dialing, AI call features | Weak email + LinkedIn layer, no SDK |
| Apollo | 100M+ USD | List building, basic sequences | Enterprise-heavy, weak deliverability tools |
| Outreach / Salesloft | 300M+ USD | Enterprise CRM-native | Too expensive and complex for startups |

Verbiflow white space is the intersection of: (a) multi-channel in one platform, (b) developer SDK for programmatic access, (c) startup-friendly pricing, and (d) pre-built vertical playbooks. No single competitor occupies all four.

---

## 9. Investment Thesis

**Bull Case**

1. The multi-tool outbound stack is a real pain point for every startup -- Verbiflow is building the solution every technical founder wishes existed.
2. SDK-first architecture positions the company as infrastructure for the agentic GTM wave, not just another sequencer competing on features.
3. The plays model creates a recurring content and product development flywheel -- build one vertical play, sell to many, expand library.
4. Harj Taggar backing provides not just capital but GTM SaaS pattern recognition and network.
5. Low price point enables rapid customer acquisition; ACV expansion is structurally embedded in the model.

**Why This Could Be a Venture-Scale Outcome**

If Verbiflow captures 5,000 paying teams at 200 USD/month average = 12M USD ARR. If the SDK becomes the standard API for AI-driven GTM automation, enterprise and agency expansion could push ARR to 50-100M USD. Comparable exits: Salesloft (2.3B USD), Outreach (4.4B USD).

---

## 10. Key Risks and Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| LinkedIn API restrictions (automation bans) | High | Compliant safe-send limits; account rotation; LinkedIn-aware sequencing |
| Email deliverability deterioration | High | Active mailbox health management is core product feature |
| Two-person team execution capacity | High | Must hire immediately post-raise |
| Well-funded competitors (Nooks, Apollo) | Medium | SDK/infrastructure wedge is differentiated; startups prefer lightweight tools |
| CRM integration complexity | Medium | Focus on HubSpot-native startups initially; Salesforce later |
| Commoditization of AI sequencing | Medium | Infrastructure moat vs. feature-level competitors |

---

## 11. Deal Terms and Recommended Action

**Recommended Action:** Advance to diligence; request demo of SDK and live campaign dashboard.

**Key Diligence Items:**
1. Current MRR and number of paying customers; month-over-month growth.
2. Churn rate and primary cancellation reasons.
3. LinkedIn API compliance status -- have any accounts been banned?
4. SDK adoption: how many customers are using the API vs. the UI?
5. Named reference customers for a call.

**Valuation Context:** Two-person team, early stage, competitive market -- expect 6-12M USD post-money SAFE. YC batch typically commands 15-20M USD cap, but competitive dynamics here warrant negotiation.

---

## 10 Founder Questions

1. **Revenue**: What is your current MRR and how many paying customers are on the platform? What has month-over-month growth looked like since launch?

2. **LinkedIn risk**: LinkedIn actively restricts automation tools. How are you managing API compliance, and have any customer accounts been restricted or banned as a result of using Verbiflow?

3. **SDK adoption**: Who is using the SDK, and what are they building with it? What was the most surprising use case a customer built on top of Verbiflow infrastructure?

4. **Churn**: What is your monthly churn rate, and what is the most common reason customers cancel?

5. **Plays economics**: Walk me through the unit economics of building a new vertical play. How long does it take to build, and what revenue does a new play generate?

6. **Competitive displacement**: Name the last three customers who chose Verbiflow over a competitor. Which competitor were they replacing, and what was the deciding factor?

7. **CRM integration depth**: Which CRMs do you currently integrate with? What happens if a customer CRM fails to sync -- how does the system recover?

8. **Agentic roadmap**: The blog mentions a future Verbiflow agent built on the SDK. What is the timeline, and how does the agent differ architecturally from just using Claude Code plus the Verbiflow SDK?

9. **Team expansion**: You are two people. What are the first three hires and in what order? What does the organizational structure look like at 1M USD ARR?

10. **Infrastructure moat**: If Instantly or Apollo built a developer SDK tomorrow, why would the next 100 customers still choose Verbiflow?
