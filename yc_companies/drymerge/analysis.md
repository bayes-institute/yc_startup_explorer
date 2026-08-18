# Investment Memo: DryMerge

**YC Batch:** W24
**Stage:** Seed ($2.2M raised, Sep 2024)
**Location:** San Francisco, CA
**Team Size:** 4
**Founded:** 2023
**Website:** drymerge.com

---

## 1. Executive Summary

DryMerge builds AI agents that automatically keep CRM records up to date by continuously monitoring email, calendar events, and call transcripts. The product eliminates the manual data-entry burden that causes CRM hygiene to degrade across most sales and customer-success teams — a problem software vendors have failed to solve for decades. The company raised a $2.2M seed round in September 2024, operates a self-serve freemium SaaS model, and has 70+ integrations and a growing list of named customers.

---

## 2. Problem

CRM systems like Salesforce and HubSpot are only as valuable as the data within them, and that data is only as good as the discipline of the people who maintain it. Sales representatives universally regard CRM data entry as low-value overhead. Logging a call, updating a deal stage, recording a contact title change, or noting a commitment made in email all require time and attention that sales reps allocate away from selling. The result is systemic CRM decay: stale contact records, missing deal context, missed follow-ups, and management dashboards that do not reflect reality.

CRM vendors have attempted fixes — email logging, calendar sync, activity capture — but these still require deliberate configuration and periodic maintenance. Third-party tools like Gong and Clari capture call intelligence but do not write it back to CRM records in a comprehensive way. The gap between data existing somewhere in the communication stack and data being correctly recorded in CRM remains wide and expensive.

---

## 3. Solution and Product

DryMerge AI agents run continuously in the background, monitoring email inboxes, calendar entries, and call transcripts. When the agent detects information relevant to a CRM record — a contact's job change, a meeting outcome, a commitment made in email, a deal stage change — it updates the CRM automatically.

Key characteristics:
- **Passive operation:** Works without user interaction. Users do not need to change behavior.
- **Integration breadth:** 70+ pre-built connectors covering Gmail, Outlook, Google Calendar, Salesforce, HubSpot, Pipedrive, Gong, Aircall, Dialpad, Fathom, Grain, and more.
- **Plain-English automation:** Non-technical users describe a business process; the agent executes it across integrated tools.
- **Self-serve onboarding:** Freemium entry point allows individual users to connect accounts and see value before engaging sales.

---

## 4. Market Opportunity

The CRM software market is approximately $65B annually, growing at 12-15% per year. The realistic SAM for DryMerge is any B2B company with a sales or customer success team using a modern CRM — conservatively 200,000-500,000 companies in the U.S. alone. Average contract values range from $3,000/year for SMBs to $500,000+/year for enterprise.

The platform's broader use case — general business process automation via plain-English AI agents — extends the TAM to the $10B+ workflow automation market currently served by Zapier and Make.

---

## 5. Business Model and Pricing

DryMerge operates a tiered SaaS model:

| Tier | Price | Volume |
|------|-------|--------|
| Free | $0/month | 10 tasks/month |
| Individual | $25/month | 500 tasks/month |
| Business | Contact sales | 5,000+ tasks/month, 5+ seats |
| Enterprise | Contact sales | Unlimited tasks and seats |

The task-based model creates natural land-and-expand dynamics: as teams increase automation coverage, usage grows, driving upgrades. Business and Enterprise tiers — which require sales contact — represent the primary revenue opportunity, likely priced at $10,000-$100,000+ ARR for mid-market and enterprise accounts.

Two pricing pages exist (CRM-specific and platform-generic), suggesting active packaging experimentation between the CRM product and the general automation platform.

---

## 6. Traction and Customers

DryMerge raised a $2.2M seed round in September 2024, covered by TechCrunch, indicating sufficient early traction to close institutional capital within nine months of YC W24. Named customers visible in product imagery include ContextLogic (Wish parent), Onyx, Fern, Altai, and Cartage.

The TechCrunch review noted the product is great "when it works" — a qualifier that signals early-stage reliability issues acknowledged publicly, which is an important diligence flag.

Two open job postings at the time of data collection indicate controlled growth mode rather than aggressive scaling.

---

## 7. Team

**Samuel Brashears (CTO/Co-Founder):** Engineering background at Cerebras Systems (AI chip infrastructure) and Hive AI (applied AI). This combination of low-level AI infrastructure and applied AI product experience is well-suited for building reliable agentic systems that must operate continuously in production environments.

The founding team is 2 people, total team of 4. YC partner is Jared Friedman, with deep background in developer tools and technical founding teams — an appropriate match for a platform-oriented company. The small team is a risk but also a positive signal of capital efficiency.

---

## 8. Competitive Landscape

- **People.ai:** Enterprise CRM activity capture and revenue intelligence. Well-funded (~$100M+), enterprise-focused, heavy implementation, expensive.
- **Clari:** Revenue operations platform with AI-assisted CRM data capture. Similar enterprise profile.
- **Gong / Chorus:** Strong on call data but do not comprehensively cover email/calendar or write back to CRM fields in the way DryMerge targets.
- **Zapier / Make:** Much broader integration libraries but require user-defined workflows and lack passive AI-driven triggers.

DryMerge's differentiation: passive always-on operation with CRM-specific accuracy and breadth of data sources (email + calendar + calls). Risk: Salesforce, HubSpot, and Gong all have financial incentive and engineering capacity to build similar functionality natively.

---

## 9. Key Risks

**Native CRM feature risk:** Salesforce Einstein, HubSpot AI, and Microsoft Copilot for Sales are actively building auto-logging features. If they ship reliable auto-record-update capabilities, the standalone DryMerge value proposition narrows significantly.

**Reliability and accuracy:** CRM is high-stakes data. An AI agent that updates records incorrectly — assigning the wrong contact, misclassifying a deal stage, overwriting accurate data — can create more damage than the problem it solves. The TechCrunch qualifier flags this as an unresolved product risk.

**Data privacy and access:** DryMerge requires access to email inboxes and calendars. Enterprise buyers will require SOC 2, GDPR, and potentially HIPAA compliance — significant investment to satisfy with a team of 4.

**Positioning complexity:** DryMerge simultaneously markets as a CRM automation product and as a general automation platform. These are different buyers with different evaluation criteria, which can dilute GTM effectiveness.

**Integration maintenance:** Supporting 70+ integrations with a team of 4 is operationally demanding. Any integration breaking in production directly affects customer CRM data.

---

## 10. Investment Thesis

The core insight behind DryMerge is sound: the value of CRM is destroyed by the human behavior required to maintain it, and the solution is to remove the human from the loop entirely. This is a more ambitious and correct framing than incremental CRM data capture tools.

The integration breadth (70+ connectors) is a meaningful moat. Building and maintaining reliable two-way integrations with Salesforce, HubSpot, Gong, Aircall, and dozens more represents substantial engineering investment that gets more valuable with each additional customer.

Bull case: DryMerge becomes the persistence layer for enterprise communication data — the system that ensures everything said, written, and committed across email, calendar, and calls ends up correctly recorded where decisions get made.

Bear case: Large CRM vendors ship native auto-logging that is good enough for most customers within 18-24 months, and DryMerge finds itself competing on price against infinite-resource incumbents with captive install bases.

---

## 11. Overall Assessment

**Conviction:** Medium
**Recommended Action:** Engage with focused diligence on reliability metrics, enterprise deal pipeline, and roadmap for defensibility against native CRM features.

DryMerge is solving a real and expensive problem with a technically credible approach. The seed raise and named customers indicate early validation. Primary diligence concern: timing risk (can DryMerge build a durable position before large CRM vendors close the gap?) and reliability (is the product accurate enough for enterprise CRM use cases today?).

---

## Founder Questions

1. What is your current ARR and MRR, and how has revenue grown since the seed round closed in September 2024?

2. How do you measure CRM update accuracy, and what is your current precision and recall on automated record updates? Have incorrect updates created customer problems?

3. The TechCrunch review noted the product is great when it works. What were the primary reliability issues at launch, and what has changed since?

4. You have both a CRM-specific product and a general automation platform. How do you think about the relationship between these — is CRM the flagship use case forever, or is the general platform the long-term product?

5. Salesforce Einstein, HubSpot AI, and Microsoft Copilot for Sales are investing heavily in automated CRM data capture. What is your specific plan for maintaining differentiation as these native features mature?

6. What does your enterprise sales pipeline look like, and what is the typical sales cycle from first contact to signed contract at the Business or Enterprise tier?

7. You have 70+ integrations maintained by a team of 4. What is your integration reliability and uptime, and how do you manage the operational overhead?

8. Walk us through your data security architecture. How do you handle customer email and calendar data, and what certifications do you hold or are working toward?

9. What does the ideal customer profile look like — company size, industry, and tech stack — that produces the best retention and expansion outcomes?

10. Are you thinking about a developer or API-first distribution motion given your platform positioning, and if so, what does that look like?
