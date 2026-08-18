# Investment Memo: Delfino AI

**Batch:** S22 | **Status:** Active | **Location:** San Francisco, CA | **Team Size:** 2
**Website:** https://www.delfino.ai/

---

## 1. Executive Summary

Delfino AI is building generative AI voice agents that automate the repetitive, time-intensive phone calls that healthcare provider offices must make to payors (insurance companies) for prior authorizations, eligibility verifications, and claims status checks. The company sits at the intersection of two high-conviction trends: the 50B+ annual drag of US healthcare administrative burden and the rapidly maturing AI voice agent technology stack. With a founding team combining deep clinical domain expertise (PharmD + Harvard MBA, Stanford PhD Biology/Biomedical Informatics) and genuine insider understanding of the payor-provider phone call problem, Delfino is attacking a painful, high-frequency workflow with strong product-market fit potential. The company operates lean at two people, which limits traction visibility but signals tight capital discipline.

---

## 2. Company Overview

Delfino AI automates administrative phone calls that provider offices place to insurance companies -- prior authorizations, benefit verifications, referral requests, and claims follow-ups. A typical medical practice spends 13+ hours per physician per week on prior authorization alone. Delfino's AI handles the call, navigates IVR trees, speaks with payor representatives, and returns structured results back to the provider workflow without a human staff member spending 30-90 minutes on hold.

The company was founded in 2021, went through YC Summer 2022, and remains active in stealth mode. An early pivot from a consumer health application ("Be Golden") toward B2B healthcare administrative automation indicates founder adaptability.

---

## 3. Problem

Healthcare administrative overhead is among the most entrenched inefficiencies in the US economy. Prior authorization alone costs the industry an estimated 5B annually. Provider offices employ entire teams of billing and authorization staff whose primary job is calling insurance companies. These calls share characteristics that make them ideal for AI automation: high volume and frequency (dozens to hundreds of payor calls per week per practice), highly standardized content (predictable scripts repeated across thousands of patients), high labor cost (at 0-40/hr fully loaded), and error-prone manual transcription of payor responses. Despite significant EHR and RCM investment, the payor-provider phone call remains stubbornly human-dependent. Most existing RCM automation addresses EDI with payors that support it; the long tail of phone-call-only interactions is largely untouched.

## 4. Solution

Delfino AI deploys generative AI voice agents that autonomously place, navigate, and complete administrative calls to insurance payors: (1) read structured data from the provider workflow (patient demographics, NPI, insurance ID, CPT/ICD codes); (2) dial the payor phone system, navigate IVR trees, and wait on hold; (3) engage with live payor representatives or automated systems; (4) transcribe and structure the response into the provider system of record. The core technical challenge and potential moat lies in reliably navigating the enormous variety of payor phone systems, handling unexpected conversational branches, and extracting structured data from unstructured verbal responses -- all while meeting HIPAA compliance requirements for protected health information.

---

## 5. Market Opportunity

**Total Addressable Market:** The US healthcare administrative market exceeds 50B annually, with prior authorization specifically estimated at 5B in industry costs. The payor-provider communication layer represents a large and structurally underautomated segment.

**Serviceable Market:** US physician practices, hospitals, and specialty care groups dependent on phone-based payor communications. Approximately 230,000 physician offices operate in the US. At 00-1,000/month per practice, even 1% penetration yields 00-230M in ARR.

**Tailwinds:** CMS and state regulators are tightening prior authorization requirements; workforce shortages in medical billing are driving automation urgency; the AI voice agent technology stack (ASR, TTS, LLMs) has matured dramatically since 2022; a16z and Lightspeed published bullish AI voice agent theses in 2024-2025.

---

## 6. Business Model

Delfino's likely model is SaaS or per-transaction pricing charged to provider organizations: per-call pricing (fee per completed authorization or eligibility check, tied to value delivered), seat-based SaaS (monthly fee per billing staff seat replaced), or platform fee plus variable usage. The ROI case is strong: a medical assistant earning 2/hr spending 5 hours/day on payor calls generates roughly ,750/month in direct labor cost. An AI agent delivering equivalent outcomes at 00-1,000/month represents clear and immediate savings, creating pricing power.

---

## 7. Traction

Limited public information is available. Observable signals include: company has maintained active status through 2026, suggesting ongoing development and likely early customer engagement four years after founding; 3 open job roles signal active hiring and product momentum; an early pivot from "Be Golden" (consumer inflammation monitoring) to B2B administrative automation indicates founder adaptability. The stealth posture is consistent with a company in enterprise pilot mode carefully managing its go-to-market before broader announcement.

---

## 8. Team

**Sneh Patel (Founder):** PharmD plus MBA from Harvard Business School. Prior experience at McKinsey and an NEA-backed startup. As a licensed pharmacist, Patel has personally experienced the prior authorization burden Delfino automates -- a rare combination of clinical credibility, strategy training, and startup operations experience.

**Kimberly McManus (Founder):** BS from MIT, Master's in Biomedical Informatics and PhD in Biology from Stanford. Led a data science team at 23andMe. Published 10+ papers in genomics, healthcare, and machine learning. Holds one patent with three pending. McManus brings an unusually strong technical AI/ML foundation for a company at this stage, with research depth directly applicable to healthcare voice AI.

**Assessment:** Differentiated founding team with rare combination of insider clinical knowledge and elite computational biology credentials. The main concern is team size -- two people in 2026, four years after founding, warrants probing on revenue trajectory and product maturity.

---

## 9. Competition

**Direct:** Cohere Health (AI-powered prior authorization, 0M+ Series B), Infinitus Systems (voice AI for healthcare calls, acquired by GE Healthcare), Notable Health (AI for healthcare admin automation, 00M+ raised).

**Indirect:** Experian Health and Availity (traditional RCM platforms), horizontal voice AI platforms (Bland AI, Vapi, Retell) adding healthcare templates.

**Differentiation:** Delfino's angle is specifically on the phone call workflow that EDI and traditional RCM automation miss. As the voice AI infrastructure layer commoditizes, Delfino's moat must rest on the healthcare domain layer and a proprietary dataset of payor IVR trees, response patterns, and edge cases accumulated over thousands of calls.

---

## 10. Risks

1. **Regulatory and HIPAA complexity:** Handling PHI in AI voice interactions requires HIPAA BAAs with all infrastructure vendors and ongoing compliance investment.
2. **Payor countermeasures:** Insurance companies actively discourage automation through bot detection and IVR complexity.
3. **Sales cycle:** Healthcare provider groups have long procurement cycles with IT, compliance, and clinical leadership buy-in required.
4. **Team scale:** A two-person team in 2026 raises questions about growth velocity and achieved product-market fit.
5. **Technology commoditization:** Horizontal voice AI platforms are rapidly commoditizing the underlying call infrastructure.
6. **Pivot history:** The shift from consumer health to B2B admin automation indicates early product uncertainty that warrants probing.

---

## 11. Investment Thesis

**Bull case:** Delfino has identified one of the most painful, high-frequency, and underserved workflow problems in healthcare and is building AI that eliminates it. The founding team's credentials are exceptional and domain-specific. If the product reliably handles 60-70% of routine prior auth and eligibility calls without human intervention, the ROI case for provider offices is immediate and defensible. Accumulating a proprietary dataset of payor IVR trees and response patterns creates a durable moat that horizontal platforms cannot easily replicate.

**Bear case:** Four years after founding, the team is still two people with no visible public traction. Healthcare automation is littered with companies that discovered the sales cycle, compliance requirements, and payor countermeasures to be more formidable than anticipated. Well-funded competitors are attacking the same prior auth problem from multiple angles.

**Verdict:** Compelling problem, excellent founders. The stealth posture and four-year timeline warrant significant diligence on current revenue, customer pipeline, and product reliability before forming a conviction.

---

## 10 Founder Questions

1. **Traction:** What is your current ARR or MRR, and how many provider organizations are using the product in production? What does your revenue trajectory look like over the last 12 months?

2. **Pivot rationale:** You started with "Be Golden" and are now building B2B healthcare admin automation. What specifically did you learn that drove that pivot, and how confident are you in the current direction?

3. **Product reliability:** What is your call completion rate -- the percentage of payor calls where the AI successfully obtains the needed information without human handoff? How does this vary by payor?

4. **Payor countermeasures:** How do you handle payors that actively detect and block automated callers? What is your strategy as payors invest more in bot detection?

5. **HIPAA and compliance architecture:** How is PHI handled in the voice pipeline? Have you completed a formal HIPAA risk assessment and do you have signed BAAs with all infrastructure vendors?

6. **Sales motion:** Who is your economic buyer -- the practice manager, billing director, or CFO? What is your typical sales cycle length from first contact to go-live?

7. **Integration depth:** Which EHR and practice management systems are you natively integrated with? How much custom integration work is required per new customer?

8. **Competitive differentiation:** Infinitus was acquired by GE Healthcare, Cohere has raised 0M+, and horizontal voice AI platforms are adding healthcare features. Why will Delfino win?

9. **Team and hiring:** The team is still two people four years after founding. What has limited hiring, and what does the org look like 12 months from now if you raise a round?

10. **Unit economics:** What does it cost to process a single prior authorization call end-to-end, and what do you charge per call or per seat? What does gross margin look like at current volume?
