# Investment Memo: Cogram

**Batch:** YC W22 | **Status:** Active | **Founded:** 2021 | **Team:** 15 | **HQ:** New York City, NY
**Investors:** Y Combinator, Initialized Capital, Elad Gil

---

## 1. Company Overview

Cogram is an AI-native software platform built specifically for the Architecture, Engineering, and Construction (AEC) industry. Founded in 2021, the company replaces decades-old project management and documentation workflows with purpose-built AI tools. The suite covers meeting minutes automation, field report generation, email management, RFI/submittal tracking, and an AEC-specific AI agent, all integrated into one platform. Cogram is backed by YC, Initialized Capital, and angel investor Elad Gil, and has achieved SOC 2 Type II certification.

---

## 2. Problem and Solution

**Problem:** The AEC sector runs on software built in the 1990s and early 2000s. These tools are expensive, require significant manual data entry, and treat AI as a bolted-on afterthought. Architecture and engineering projects generate enormous volumes of documentation: meeting notes, field observations, RFI logs, submittal reviews, and email correspondence. Manual handling of these documents introduces errors, delays, and liability risk. A missed action item or miscommunicated specification on a construction project can cost tens of thousands of dollars.

**Solution:** Cogram rebuilds these workflows from the ground up assuming AI is available. Engineers dictate observations on site and receive a formatted report in the firm template. Project managers review AI-processed RFI entries integrated with Procore rather than typing them manually. Email correspondence is filed automatically and becomes searchable across every project document. The platform positions itself as a true system of record, not a point tool.

---

## 3. Market Opportunity

The global AEC software market was valued at approximately $8-10 billion and is growing at a mid-single-digit CAGR. AEC firms employ millions of architects, engineers, and project managers in the US alone, most of whom generate and consume documentation daily. Autodesk, the dominant incumbent, has a market cap north of $50 billion -- validation that the space rewards deep vertical software. The AI-native layer sits on top of an already massive spend. Firms currently pay for both the legacy software and the labor to operate it; Cogram can justify pricing against both cost centers. A typical US architecture firm with 50 professionals likely spends $500K-$2M annually on software and documentation overhead.

---

## 4. Product

Cogram ships a modular, integrated platform with five primary products:

- **AI Agent:** Ask questions across any project document corpus using AEC-specific context.
- **Meeting Minutes:** Automate transcription and formatting of virtual and in-person meetings into firm-specific templates.
- **Field Reports:** Voice-dictated observations and photo capture, auto-formatted into standard templates.
- **Email Management:** AI filing, search, and retrieval across all project correspondence.
- **RFIs and Submittals:** Logging, review, and tracking, natively integrated with Procore.

Deployment is flexible: cloud, private cloud (Azure, AWS, GCP), or on-premises. The platform supports SAML SSO, role-based access controls, custom data retention, and data residency selection. No training on customer data is a key trust signal for firms with legal defensibility concerns. Cogram ships major updates every four weeks, an unusually high cadence for a vertical software company serving enterprise buyers.

---

## 5. Business Model and Pricing

Cogram uses a per-seat SaaS model with modular product selection:

- **Individual:** $79/month (AI Agent, Meeting Minutes, Field Reports; 14-day free trial)
- **Teams and Firms:** Custom per-seat pricing; includes all modules plus Email Management, RFIs, SSO

The individual plan serves as a self-serve acquisition funnel; the team plan is the primary revenue driver and requires a sales conversation. This land-and-expand model is well-suited to AEC firms where one power user on a project team can demonstrate ROI and pull in the broader team. Modular licensing reduces procurement friction.

---

## 6. Traction and Validation

- Named customers include CDH Partners, JacobsWyper Architects, Energyficient Systems, and KIRKOR Architects and Planners -- a diverse mix of architecture, MEP engineering, and energy firms.
- Customer feedback highlights AI accuracy (one principal reported the team was blown away by the accuracy and action item assignment), competitive positioning (firms seek to stay competitive with the largest players), and quality consistency across every geography.
- SOC 2 Type II certification signals enterprise-grade security and is a prerequisite for most AEC firm IT departments.
- 5 active job postings across Account Executive roles (East Coast, Central/West, UK) and Senior Product Engineers.
- Continuous 4-week shipping cadence maintained since 2021, with documented customer site visits and office calls.

---

## 7. Competitive Landscape

Direct competitors include:

- **Procore** ($1B+ revenue): the dominant construction project management platform, which Cogram integrates with rather than displaces. Procore is adding AI features but is constrained by its existing architecture.
- **Otter.ai and Fireflies.ai:** general-purpose meeting transcription tools without AEC context or workflow integration.
- **Autodesk Construction Cloud:** broad platform play; AI features remain nascent.
- **General LLM tools** (ChatGPT, Claude): used ad hoc by individuals, but lack templates, integrations, and security controls required for enterprise AEC.

Cogram moat is AEC-specific context combined with enterprise security posture. General tools will not replicate the Procore integration, AEC-specific templates, or the trust required for legally sensitive project documentation. The risk is that Procore or Autodesk builds natively into their platforms, but both have historically moved slowly on AI.

---

## 8. Team

**Alexander von Boetticher (Co-Founder):** Research background in theoretical physics (plasma turbulence, magnetic confinement fusion) at Oxford. High technical aptitude and comfort with complex, domain-specific problem structures.

**Ricardo Wolker (Co-Founder):** Limited public bio; LinkedIn profile active.

**Group Partner:** Nicolas Dessaigne (YC), former co-founder and CEO of Algolia. Relevant experience in B2B SaaS with technical buyer motions.

The team of 15 spans product engineering (Berlin/Remote), sales (NYC, Atlanta, Chicago, Austin, London), and growth. Hiring in London signals a European market push.

---

## 9. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Platform dependency on Procore | Medium | Multi-integration strategy; Cogram functions without Procore |
| Autodesk/Procore builds native AI | High | Speed to market, switching costs, SOC 2 moat |
| Slow AEC enterprise sales cycles | Medium | Self-serve individual plan creates bottom-up entry |
| Small team (15) for multi-product platform | Medium | Modular architecture; 4-week cadence shows execution discipline |
| Customer data sensitivity and legal liability | Low-Medium | SOC 2 Type II, no AI training on data, on-prem options |
| Geographic expansion (UK) execution risk | Low | Hiring locally; AEC has similar workflow patterns globally |

---

## 10. Investment Thesis

Cogram is executing the classic vertical AI SaaS playbook in a sector that is both enormous and deeply underserved by modern software. The AEC industry is one of the least digitized major sectors of the global economy, despite handling trillions of dollars of projects annually. The incumbents (Autodesk, Procore, Bentley) are large, slow, and burdened by legacy architecture. Cogram enters via workflow automation -- the least controversial and most immediately ROI-positive AI application -- while building toward a comprehensive system of record.

The combination of AEC-specific context, Procore integration, enterprise security posture, and a self-serve-to-enterprise motion is difficult to replicate quickly. At 15 people with named enterprise customers, a demonstrated 4-week shipping cadence, and backing from credible investors, Cogram has de-risked the question of whether the product works. The remaining question is whether the team can scale go-to-market in a relationship-driven industry before larger players respond.

---

## 11. Verdict and Recommendation

**Conviction Level: MODERATE-HIGH**

Cogram is a well-constructed vertical AI bet with clear product-market fit signals, enterprise security credentials, and a defensible workflow moat. The AEC market is large enough to support a significant independent company. The primary investment risks are competitive response from Procore/Autodesk and the inherent slowness of AEC enterprise sales cycles. Both are manageable. The UK hiring suggests the team is thinking ambitiously about TAM.

**Recommend:** Further diligence on ARR growth rate, net revenue retention, average contract value, and sales cycle length.

---

## 10 Founder Questions

1. **What is your current ARR and growth rate over the past 12 months?** Understanding the revenue trajectory and whether the business is growing at venture scale.

2. **What is your average contract value (ACV) and net revenue retention (NRR)?** These metrics determine whether the land-and-expand motion is working and whether customers are deepening usage over time.

3. **How long is your average sales cycle, and where do deals most often stall?** AEC enterprise procurement can be slow; understanding the bottlenecks helps assess scalability of the sales motion.

4. **What is your biggest product gap versus what customers are asking for?** Reveals product roadmap discipline and whether the team is hearing the right signals from the field.

5. **How do you think about the relationship with Procore as integration partner or eventual competitor?** Procore will likely build more AI features; the strategic posture here is critical.

6. **What is the primary customer objection to adoption, and how do you overcome it?** Understanding friction in the sales process reveals both market and product risk.

7. **Who is your typical champion inside a firm, and how do you reach the economic buyer?** Knowing whether BIM managers, PMs, or principals drive adoption shapes GTM strategy significantly.

8. **Have you seen any customer churn, and what drove it?** Churn insights are as informative as growth for assessing product-market fit quality.

9. **What is the plan for the UK market expansion, and why now?** The AEC market varies by country in building codes, workflows, and regulation; the thesis for this specific market matters.

10. **How do you think about the risk that Autodesk or Procore builds what you do directly into their platforms?** This is the existential competitive question; the founders clarity of thinking here is a key diligence signal.

---

## 3. Market Opportunity

The global AEC software market was valued at approximately $8-10 billion and is growing at a mid-single-digit CAGR. AEC firms employ millions of architects, engineers, and project managers in the US alone, most of whom generate and consume documentation daily. Autodesk, the dominant incumbent, has a market cap north of $50 billion -- validation that the space rewards deep vertical software. The AI-native layer sits on top of an already massive spend. Firms currently pay for both the legacy software and the labor to operate it; Cogram can justify pricing against both cost centers. A typical US architecture firm with 50 professionals likely spends $500K-$2M annually on software and documentation overhead.

---

## 4. Product

Cogram ships a modular, integrated platform with five primary products:

- **AI Agent:** Ask questions across any project document corpus using AEC-specific context.
- **Meeting Minutes:** Automate transcription and formatting of virtual and in-person meetings into firm-specific templates.
- **Field Reports:** Voice-dictated observations and photo capture, auto-formatted into standard templates.
- **Email Management:** AI filing, search, and retrieval across all project correspondence.
- **RFIs and Submittals:** Logging, review, and tracking, natively integrated with Procore.

Deployment is flexible: cloud, private cloud (Azure, AWS, GCP), or on-premises. The platform supports SAML SSO, role-based access controls, custom data retention, and data residency selection. No training on customer data is a key trust signal for firms with legal defensibility concerns. Cogram ships major updates every four weeks, an unusually high cadence for a vertical software company serving enterprise buyers.

---

## 5. Business Model and Pricing

Cogram uses a per-seat SaaS model with modular product selection:

- **Individual:** $79/month (AI Agent, Meeting Minutes, Field Reports; 14-day free trial)
- **Teams and Firms:** Custom per-seat pricing; includes all modules plus Email Management, RFIs, SSO

The individual plan serves as a self-serve acquisition funnel; the team plan is the primary revenue driver and requires a sales conversation. This land-and-expand model is well-suited to AEC firms where one power user on a project team can demonstrate ROI and pull in the broader team. Modular licensing reduces procurement friction.
