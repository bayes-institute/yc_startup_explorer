# Investment Memo: Oneleet

**Batch:** S22 | **Stage:** Series A (post-raise) | **Category:** Security Compliance SaaS  
**Location:** Amsterdam, Netherlands | **Website:** https://www.oneleet.com  
**YC Partner:** Nicolas Dessaigne | **Team Size:** 65 | **Funding:** $33M (Oct 2025)

---

## 1. Industry Reality and Underlying Pain

Security compliance is a mandatory tax on any B2B software company that sells to enterprises, healthcare organizations, or regulated industries. Without SOC 2, ISO 27001, or HIPAA attestations, enterprise procurement teams will not evaluate a vendor regardless of product quality.

The tragedy is that the compliance process, as it has existed for years, is primarily security theater. The incumbent workflow: a startup hires a compliance consultant or uses a first-generation platform (Vanta, Drata, Secureframe), assembles policies, screenshots, and checkboxes, pays an auditor to rubber-stamp it, and walks away with a report that says almost nothing about whether the company is actually secure. Meanwhile, the actual attack surface remains unmonitored.

The result is a world where a company can be SOC 2 Type II certified and get breached the same week. The certification proved paperwork hygiene, not security maturity. This gap between compliance and actual security is the structural inefficiency Oneleet is attacking.

---

## 2. Why This Problem Deserves a Company Now

Four forces make this the right moment to build a new generation of compliance infrastructure:

- **First-generation platforms created a ceiling.** Vanta and Drata (both valued over $1B) trained the market to see compliance automation as a valid software category. But they also trained the market to see that a SOC 2 badge alone does not prevent breaches. Enterprise buyers are increasingly skeptical of compliance theater.
- **AI-assisted security tooling lowered the build cost.** Code scanning, attack-surface enumeration, and access review that previously required dedicated security teams can now be partially automated.
- **Enterprise AI adoption raised security scrutiny.** As companies integrate AI tools into sensitive workflows, their enterprise customers are applying more rigorous security reviews.
- **YC ecosystem as captive distribution.** Being the most popular platform in the YC community is a genuine distribution flywheel. YC alums refer each other, and the YC brand accelerates trust on both sides.

---

## 3. What Customers Did Before

Companies pursuing SOC 2 or ISO 27001 historically chose one of three paths:

1. **Consultant-led audits.** Big Four or specialized consulting firms ran the compliance process. Expensive ($30K-$150K+ per audit), slow (6-18 months), and produces a point-in-time artifact that immediately begins aging.
2. **First-generation compliance automation (Vanta, Drata, Secureframe).** These platforms connected to cloud providers and SaaS tools to automate evidence collection. Useful for reducing audit prep time but fundamentally limited: they checked boxes without testing actual security controls.
3. **DIY with Google Docs and spreadsheets.** Smaller companies assembled policy templates manually, tracked controls in spreadsheets, and hired a cheap auditor. Chaotic, error-prone, and left the company with no ongoing compliance posture.

All three approaches share the same flaw: they optimize for passing the audit, not for being secure.

---

## 4. Product Mechanics

Oneleet is an all-in-one platform that combines compliance automation with active security tooling:

- **Compliance workflow automation.** Standard evidence collection, policy management, and audit preparation for SOC 2, ISO 27001, HIPAA, PCI DSS, and GDPR. Connects to cloud environments, SaaS tools, and CI/CD pipelines to automatically pull evidence.
- **Code security scanner.** Scans the company’s actual codebase for vulnerabilities, not just policies about how code should be written. This is a meaningful addition that first-generation platforms lack.
- **Attack-surface management.** Enumerates and monitors the company’s external-facing infrastructure: domains, APIs, exposed services. Provides ongoing visibility rather than a point-in-time snapshot.
- **Access reviews.** Automated workflows to periodically review and revoke unnecessary access across SaaS tools and cloud environments.
- **Trust portal.** Customer-facing security portal where enterprise prospects can view the company’s compliance posture, certifications, and security questionnaire responses. Reduces time-to-close on enterprise deals.
- **Human expertise integration.** Bryan Onel’s background as a penetration tester for 10+ years is embedded in the product: Oneleet pairs automated tooling with human security judgment.

---

## 5. Key Wedge and Differentiation

Oneleet’s wedge is the claim that compliance and actual security are inseparable, and that a platform solving only compliance leaves customers exposed. The differentiated bet:

- **Security-first framing attracts a different buyer.** CTOs and CISOs who have been burned by compliance theater are receptive to a platform that promises real security outcomes, not just checkbox completion.
- **Founder credibility as a penetration tester.** Bryan Onel has 10+ years of experience as a pen tester. He has personally exploited the gaps that SOC 2 certifications leave open. This practitioner credibility is hard to fake and resonates strongly with security buyers.
- **YC community network effects.** Being the preferred platform in the YC community creates referral density that is difficult for a non-YC competitor to replicate.
- **Second-generation tooling depth.** Code security scanning and attack-surface management built natively into a compliance platform represents a genuine product investment that first-generation platforms would need to build or acquire to match.

---

## 6. Customer Profile

**Primary ICP:** B2B SaaS startups (Series A to Series C, 10-200 employees) pursuing their first or second SOC 2 audit, typically triggered by an enterprise customer requiring it as a procurement condition. These companies want to move fast, do not have a dedicated security team, and need both the compliance output and enough actual security tooling to survive a customer security review.

**Secondary ICP:** Companies that already have a SOC 2 from a first-generation platform (Vanta, Drata) and are dissatisfied with the security posture they actually achieved. Oneleet can sell a real security upgrade narrative to these churn candidates.

**Tertiary ICP:** YC-backed companies specifically, given Oneleet’s position as the preferred platform in the YC community.

Buyer persona: CTO or VP Engineering at early/growth-stage B2B SaaS company, responding to a specific enterprise compliance requirement. Decision typically made within 30-60 days of the trigger event.

---

## 7. Business Model and Pricing

Oneleet operates on a SaaS subscription model. Specific pricing is not publicly disclosed, but the category norm and company stage suggest:

- **Base platform fee:** Annual subscription covering compliance framework access, evidence collection, and policy management. First-generation platforms in this space range from $10K-$30K/year for mid-market.
- **Audit partnership:** Oneleet likely has relationships with qualified security assessors to provide the actual certification, either as a referral fee arrangement or bundled offering.
- **Premium features:** Attack-surface management, code scanning, and access reviews likely command premium tier pricing.

At a $33M raise with 65 employees, Oneleet is in a revenue range consistent with several million in ARR and growth-stage unit economics. The team size suggests simultaneous investment in product engineering and sales capacity.

---

## 8. Competitive Landscape

- **Vanta (est. $1.6B valuation):** The category leader. Broad integration ecosystem, strong brand recognition. Primary weakness: compliance-first without genuine security depth. Oneleet’s clearest attack vector.
- **Drata (est. $2B valuation):** Similar to Vanta. Strong in evidence collection and workflow automation. Same structural weakness on actual security posture.
- **Secureframe:** Positioned similarly to Vanta and Drata. Generally considered third in the first-generation category.
- **Thoropass (formerly Laika):** Combines software with human auditor services. Closer to Oneleet’s hybrid model but less emphasis on active security tooling.
- **Wiz / Orca Security:** Cloud security posture management tools that overlap with attack-surface management but are not compliance-focused. Enterprise-oriented with a different buyer motion.

Oneleet is positioned as a second-generation challenger to Vanta and Drata. The category is large enough (multiple billion-dollar outcomes) to support multiple winners, but the sales cycle is competitive and incumbents have real switching costs once companies are embedded in their compliance workflows.

---

## 9. Expansion Path

**Phase 1 (Current):** Dominate YC community, expand across the broader startup ecosystem. Win on real security messaging against Vanta and Drata. Build toward $10-20M ARR on the compliance automation base.

**Phase 2:** Move upmarket to mid-market (200-2,000 employees). These buyers have more complex compliance requirements (multiple frameworks, multiple regions), dedicated security staff who care about actual security posture, and larger contract values.

**Phase 3:** Enterprise compliance programs. Fortune 1000 companies running multi-framework compliance programs (SOC 2 + ISO 27001 + PCI + HIPAA simultaneously). This requires enterprise-grade integrations, dedicated customer success, and audit firm partnerships.

**Phase 4 (Platform vision):** Continuous security monitoring as a subscription. Once the compliance engagement is complete, the attack-surface management and code scanning tools create a reason for ongoing subscription beyond the annual audit cycle.

The EU market (GDPR, NIS2, DORA) is increasingly demanding its own compliance certifications beyond SOC 2 and ISO 27001. The Amsterdam base is a natural advantage for European regulatory compliance expansion.

---

## 10. What Is Missing from Public Data

- **Revenue and growth rate.** With $33M raised and 65 employees, the company is spending aggressively. Whether ARR is pacing ahead of or behind this burn level is critical to assessing health.
- **Churn and renewal rates.** Compliance is an annual cycle; renewal is the test of whether customers found real value or just a checkbox. First-time SOC 2 customers who do not get enterprise deals may not renew.
- **Differentiation durability.** Vanta and Drata are well-funded and can add code scanning and attack-surface management features. What is Oneleet’s moat once the incumbents close the feature gap?
- **Sales motion and payback period.** Enterprise security sales have long cycles. Understanding the typical sales cycle length, average ACV, and payback period is essential.
- **Auditor relationship economics.** How does Oneleet handle the auditor relationship? Does it partner with qualified security assessors, provide auditors, or refer out? The economics of this piece are opaque and important.
- **International expansion readiness.** Oneleet is headquartered in Amsterdam. ISO 27001 is more prevalent in Europe; SOC 2 is more prevalent in the US. Managing multi-region compliance requirements at scale is operationally complex.

---

## 11. Founder Interview Questions

1. Vanta and Drata have combined raised over $500M and have significant market share. You describe yourself as the second generation of compliance automation. Can you show us a customer case study where a company had a Vanta SOC 2 and then experienced a breach or near-breach that Oneleet would have caught? What is the specific security gap you close that first-generation platforms leave open?

2. Most popular in the YC community is a strong signal, but YC companies are not a representative sample of the compliance buyer market. How does your win rate and sales cycle compare inside versus outside the YC community, and what does that tell you about your go-to-market beyond the YC network?

3. Bryan, your background as a penetration tester is central to the company’s identity. How is that practitioner knowledge embedded in the product itself, not just in marketing, in ways that competitors cannot replicate by hiring a few security engineers?

4. You raised $33M in October 2025. What milestones did you commit to with that capital, and how are you tracking against them? What is your current ARR and growth rate?

5. Attack-surface management and code security scanning are product areas where well-funded companies like Wiz, Snyk, and Semgrep compete. Why would a customer buy this capability from a compliance platform rather than from a dedicated security tool? Where is your scanner genuinely better than the competition?

6. Compliance is an annual event; customers have a natural renewal decision point every year. What is your gross revenue retention rate, and what is the primary reason customers churn? Is the churn primarily we got our SOC 2 and do not need you anymore or something else?

7. You have 65 people. What is the split between engineering, sales, and customer success, and how is that headcount evolving with the $33M? Are you profitable on a cohort basis with customers you closed 18+ months ago?

8. The EU market (GDPR, NIS2, DORA) is increasingly demanding its own compliance certifications beyond SOC 2 and ISO 27001. You are based in Amsterdam: is there a specific European regulatory compliance angle you are building toward that US-headquartered competitors will find harder to pursue?

9. How does Oneleet handle the auditor relationship? Do you have staff auditors, partner with qualified security assessors, or refer out? What is the economics of that piece of the business, and is it a margin driver or drag?

10. If a well-resourced competitor, say Vanta with $150M in the bank, shipped a code scanner and attack-surface management tool tomorrow and repriced to compete directly, what is the customer’s reason to stay with Oneleet? What is the switching cost, and how are you building it?
