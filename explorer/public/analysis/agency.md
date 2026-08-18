# Agency — VC Analyst Investment Memo

**YC Batch:** W22 | **Location:** New York City, NY | **Category:** AI Security & Compliance / GRC Managed Services
**Team:** 50 employees | **Founded:** 2020 | **Website:** https://GetAgency.com
**Data Confidence:** High — detailed YC description; product architecture clear; website confirms service scope

---

## Industry Reality and Underlying Pain

Security and compliance have become table-stakes requirements for software companies selling to enterprises, government, and regulated industries. A company that wants to close a $200K enterprise deal with a large financial institution needs SOC 2 Type II. A company selling into defense needs CMMC 2.0. A healthcare data company needs HIPAA attestation. An AI company entering EU markets needs ISO 42001 and GDPR compliance. Each of these certifications requires not just checking boxes but running an ongoing security and compliance program: implementing controls, monitoring systems, collecting evidence continuously, managing third-party vendor risk, coordinating penetration testing, and preparing for and managing audit engagements.

The market's dirty secret is that GRC automation platforms — Vanta, Drata, Secureframe — solved the tooling layer but not the execution layer. They automate evidence collection and give organizations dashboards. But someone still has to interpret which controls apply, implement the fixes, manage the gaps, answer auditor questions, and run the ongoing program. That someone is either an expensive internal CISO (typically $200K-$400K/year fully loaded), a vCISO consultant billing $15,000-$40,000/month, or a founder trying to manage compliance as a side task while running a company. None of these are good solutions for a 30-person startup or a 200-person growth-stage company.

The problem compounds as companies scale and regulatory requirements expand. SOC 2 is no longer sufficient for many enterprise deals — ISO 27001 is required for European sales, CMMC 2.0 for defense contracts, FedRAMP for government, and the newly emerging ISO 42001 for AI governance. Each framework adds operational burden. The supply of qualified security professionals who can run multi-framework compliance programs is chronically insufficient, and they are among the most expensive technical hires in the market.

## Why This Problem Deserves a Company Now

Two shifts made this company possible in 2020 and increasingly valuable since. First, AI has made it feasible to automate the high-volume, repeatable work of compliance operations: reading security questionnaires, generating control narratives, classifying evidence, drafting policies, monitoring for anomalies across integrated systems. These are tasks that previously consumed a disproportionate share of a compliance professional's time. Second, the regulatory surface has expanded dramatically — AI governance requirements, state privacy laws, CMMC rollout across the defense supply chain, and EU AI Act compliance have created demand for compliance program management that vastly outstrips the supply of human expertise.

The timing of a licensed audit firm (Auditsuisse) being built alongside the preparation service is also significant: it allows Agency to capture value on both sides of the compliance transaction without the structural conflict of interest that would disqualify most firms from doing the same.

## What Customers Did Before

The pre-Agency alternatives were costly and inadequate. Companies hired external vCISO firms at $15,000-$40,000/month for advisory services that did not include hands-on execution — consultants tell you what to do but do not do it. Companies self-managed using Vanta or Drata and discovered that the platform handles evidence collection but requires security expertise to interpret results and drive remediation. Companies hired internal security staff and faced the challenge that a single hire cannot cover multiple frameworks, and onboarding takes 3-6 months before productivity. The result was a large middle market of companies that had real compliance requirements and no cost-effective way to meet them without sacrificing engineering or leadership time.

## Product Mechanics

Agency operates through two structurally separate products. Agency Comply is a managed security and compliance service where forward-deployed engineers operate Agency's proprietary AI platform on behalf of customers. The service covers end-to-end program management across whatever frameworks the customer requires — SOC 2, ISO 27001, CMMC 2.0, HIPAA, GDPR, FedRAMP, HITRUST, ISO 42001. Agency integrates with the customer's existing security stack (CrowdStrike, Okta, AWS, GCP) and their existing GRC platforms (Vanta, Drata) rather than replacing them. The AI orchestration layer sits above the customer's tools and executes the compliance program: implementing controls, collecting and classifying evidence, managing vendor risk assessments, coordinating penetration testing, and preparing audit packages.

Auditsuisse Assurance is a separately licensed CPA firm (US and Swiss licensed) that conducts independent SOC and global audits. Critically — and this is a key structural detail — Auditsuisse does not audit Agency Comply customers, preserving the auditor independence required by accounting standards. Auditsuisse uses its own AI platform to conduct audits faster than traditional firms, competing with A-LIGN, Schellman, Prescient Security, and eventually the Big Four for audit engagements.

## Key Wedge and Differentiation

The structural moat is the vertical integration of both sides of the compliance transaction. Agency prepares companies for audits through Agency Comply. Auditsuisse conducts audits for other companies. No direct competitor has built both a managed compliance preparation service and a licensed audit firm simultaneously. GRC platforms (Vanta, Drata) are tools, not services. Traditional vCISO firms are advisory, not hands-on operators. Traditional audit firms (A-LIGN, Schellman) do not offer managed preparation services. Laika (YC S19) offers compliance-as-a-service but does not have a licensed audit firm.

The AI orchestration claim — a "cybersecurity and GRC orchestration layer powering a suite of AI systems that execute end-to-end security and compliance operations" including "BYODs, contractor fleets, and multi-party systems. Things that GRC automation platforms cannot do" — describes an execution capability that extends beyond what Vanta or Drata can automate. The key distinction is that Agency's AI can take action, not just surface information.

## Customer Profile

Agency targets startups through enterprises in high-stakes sectors: AI companies, defense contractors, aerospace, fintech, and healthcare. These are organizations where compliance is a revenue enabler — they cannot close enterprise deals without it — not just a cost center. The buyer is typically a CEO, CFO, Head of Legal, or General Counsel at a Series B-D company ($10M-$100M ARR) that has outgrown self-managed compliance but has not yet justified a full-time CISO. The service is delegative by design: customers do not run the compliance program, they receive status and approve actions.

## Business Model and Pricing

Agency Comply operates on a recurring managed services contract. Pricing is not publicly disclosed but is inferred to be in the range of $5,000-$25,000 per month depending on framework scope and company size — positioned below traditional vCISO rates while delivering broader execution. Auditsuisse generates audit fee revenue from engagements that are competitively priced against traditional CPA firms. The two revenue streams serve different customers but reinforce each other's market positioning.

## Competitive Landscape

The managed compliance space includes Laika (compliance-as-a-service, YC S19), Strike Graph, and traditional vCISO practices at Coalfire, NCC Group, and boutique security firms. None have a licensed audit entity. The audit market is dominated by A-LIGN, Schellman, Prescient, and the Big Four — all slow to adopt AI and priced above mid-market access. Vanta and Drata continue expanding their managed services features but remain primarily tool companies, not service companies with engineering accountability for outcomes.

## Expansion Path

Each new compliance framework (FedRAMP, EU AI Act, HITRUST) represents an additional service tier for Agency Comply. FedRAMP is the highest-value near-term target — federal contracts require it, preparation is a 12-18 month engagement, and very few firms can deliver it efficiently. Internationally, Auditsuisse's Swiss licensing opens European audit markets for GDPR, EU AI Act, and ISO 27001 engagements that US-licensed firms cannot serve directly. As AI governance requirements mature globally, the ISO 42001 practice becomes a differentiator for AI company customers.

## What Is Missing from Public Data

Pricing not disclosed. Customer count and ARR not published. Specific AI platform architecture not described. The mechanisms for maintaining auditor independence between Agency Comply and Auditsuisse are not publicly detailed. FedRAMP authorization track record not confirmed publicly.

## Founder Interview Questions

1. The independence wall between Agency Comply and Auditsuisse is essential for audit credibility. How do you operationally enforce it, and has it ever created sales friction when a prospect wants both services?
2. GRC platforms like Vanta have been moving toward managed services. How are you watching Vanta's service roadmap, and at what point does their move upstream threaten your differentiation?
3. What is the average time from Agency Comply contract start to a customer completing their first audit, and how does that compare to the self-managed path?
4. The forward-deployed engineer model creates a human-in-the-loop requirement. What is your current ratio of engineers to customers, and how does the AI layer reduce that ratio over time?
5. CMMC 2.0 is rolling out across the defense supply chain — a massive compliance requirement for tens of thousands of companies. How large is your CMMC practice today, and what does that addressable market mean for Agency?
6. Have any of your customers completed FedRAMP authorizations through Agency Comply? FedRAMP is uniquely complex — how does your platform handle the 3PAO assessment coordination?
7. Your YC description mentions capability for BYODs and contractor fleets — environments that GRC platforms cannot handle. What specifically enables Agency to manage compliance in these environments?
8. What is Auditsuisse's current audit volume — how many SOC 2 audits completed in the last year — and how does your AI-enabled audit timeline compare to traditional firms?
9. The insurance and liability implications of a breach at a company that hired Agency for security management are significant. What are your contractual liability limits, and how do you manage that risk?
10. You are building during a period when AI governance requirements are crystallizing globally. How is the ISO 42001 practice developing, and do you have early enterprise customers specifically seeking AI compliance coverage?
