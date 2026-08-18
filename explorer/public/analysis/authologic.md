# Authologic — VC Analyst Investment Memo

**YC Batch:** W21 | **Location:** Warsaw, Poland | **Category:** Fintech, Identity Verification, KYC/AML
**Team:** 33 (Jarek Sygitowicz; Krzysztof Klimczak - CEO; Marek Rogozinski - CTO) | **Founded:** 2020 | **Website:** authologic.com
**Data Confidence:** High — YC profile provides detailed founder backgrounds; crawled website yields rich product information including specific product names (OmniID, OmniPanel), market framing (eIDAS 2.0, AI fraud), and clear competitive positioning. Oct 2024 funding news ($8.2M round) confirms commercial traction.

---

## Industry Reality and Underlying Pain

Identity verification is the foundational compliance requirement for every regulated business that onboards customers digitally — banks, fintechs, crypto exchanges, insurance companies, healthcare platforms, and increasingly any company processing significant financial transactions. The regulatory landscape (KYC — Know Your Customer, AML — Anti-Money Laundering, eIDAS in Europe) mandates that businesses verify the identity of their customers before allowing them to transact. The specific methods required and accepted vary dramatically by country: some jurisdictions accept video-based biometric verification; others rely on government-issued digital ID schemes; others on banking data through open banking APIs; and others still on combinations of these.

The problem Authologic solves is the integration hell of this regulatory patchwork. A European fintech launching in three countries simultaneously must integrate with a different identity verification provider in each market, negotiate separate contracts, maintain separate compliance postures, and monitor three different vendor relationships. Each integration takes 2-4 months of engineering time and requires ongoing maintenance as regulatory requirements evolve. A global fintech expanding across ten European markets faces this problem ten times over.

The company's crawled website captures the pain precisely: "Every new market is another integration nightmare. New country. New eID scheme. New vendor. New contract. New compliance requirements. New maintenance overhead." This is not hyperbole — companies in the YC network who have tried to expand digitally across Europe consistently describe identity verification integration as one of the most painful technical and compliance challenges they face.

The AI fraud dimension is equally significant. The website notes that "44% of fraud now involves AI-generated content. Synthetic identities. Fabricated documents. Faces that don't exist." The proliferation of generative AI has qualitatively changed the document fraud landscape — the same deepfake technology that powers entertainment applications can generate convincing fake ID documents and biometric faces that fool traditional optical character recognition and static image comparison systems. This creates new demand for identity verification methods that are more robust than document scanning alone.

## Why This Problem Deserves a Company Now

The single largest enabling condition for Authologic's current product momentum is the EU's eIDAS 2.0 regulation, which mandates that every EU member state issue digital identity wallets to citizens by 2026-2027. The European Digital Identity Wallet framework will make government-issued digital IDs available through smartphones for all 440 million EU citizens, and will require businesses operating in EU markets to accept these digital IDs for identity verification. This is a regulatory mandate that will create enormous demand for platforms that can integrate with diverse national digital ID wallet implementations in a standardized way.

Authologic's positioning as a platform that connects "past, present, and future of identity" is specifically designed around this transition. They already support existing eID methods and are building ahead of eIDAS 2.0 adoption. Early integration capability creates a first-mover advantage as regulated businesses scramble to comply.

The second enabling condition is the proliferation of private digital wallets. Apple Wallet (supporting digital driver's licenses in US states), Google Wallet (similar), and Samsung Wallet are all adding digital identity credential capabilities. The website explicitly notes that Authologic connects to "EUDI and Apple, Google and Samsung Wallet" alongside traditional biometrics and document verification. This multimodal capability is increasingly necessary as the industry moves toward wallet-based identity.

The third condition is the AI fraud threat. Traditional KYC vendors built their solutions around optical document verification and liveness detection designed to defeat human fraudsters. The AI-generated identity fraud wave requires fundamentally different defenses — specifically, verification methods that rely on cryptographic proof (like digital ID wallets, which cannot be forged because they are cryptographically signed by the issuing government) rather than optical pattern matching.

## What Customers Did Before

Before Authologic, European fintechs had three options for identity verification. First, use a single global identity verification vendor (Jumio, Onfido, Persona) for all markets, accepting that these vendors' country coverage varies and their local compliance expertise is imperfect. Second, integrate with local identity verification specialists in each market — there are dozens of country-specific providers across Europe, each with deep local expertise but limited geographic scope. Third, build their own integrations with government eID systems, banking APIs, and biometric providers — a significant engineering investment that is difficult to maintain as regulations change.

The result of these alternatives is that identity verification was either inconsistent across markets, expensive to maintain, or required ongoing large-scale engineering investment. Conversion rates suffered because each different verification flow introduced new friction. Compliance risk was elevated because maintaining current knowledge of evolving KYC/AML requirements across multiple jurisdictions requires legal and compliance expertise that most fintechs do not have in-house.

## Product Mechanics

Authologic's flagship product is OmniID, described as "One API. Every wallet. Every eID. Every market." The product functions as an orchestration and aggregation layer that sits between the business's application and the diverse landscape of identity verification methods. A business integrates once with Authologic's API and can then verify customer identity using any combination of available methods: EUDI digital wallets, Apple/Google/Samsung Wallet digital IDs, biometric video verification, banking data verification (using open banking to confirm that a customer controls a bank account in their name), and traditional document verification.

The verification flow is configured based on the customer's risk profile: a high-risk transaction might require multiple verification methods, while a low-risk onboarding can proceed with a single method. The "flexible definition of verification scenarios based on the risk profile" mentioned in the YC description is the risk-based approach that modern KYC frameworks require.

OmniPanel is the analytics and monitoring dashboard that gives businesses real-time visibility into verification performance — conversion rates by method, error rates, fraud signals, and compliance audit trails. The website notes "Measure eID performance with real-time OmniPanel analytics. No more blurry photos or manual checks."

Privacy architecture: Authologic uses Zero Knowledge Proofs for age verification and humanity verification "without exposing the underlying data." This is a technically sophisticated approach that allows a business to confirm that a customer is over 18 without receiving the customer's actual date of birth — the verification happens, but the sensitive data never leaves.

## Key Wedge and Differentiation

Authologic's primary wedge is European-first eID specialization. Unlike US-headquartered KYC vendors (Jumio, Onfido, Persona) who built their products around US and international document scanning, Authologic has built its platform specifically for the European eID landscape, which is structurally different: government-issued digital IDs, open banking verification, and the complex eIDAS regulatory framework are all European-specific capabilities that require deep local expertise and regulatory relationships.

The eIDAS 2.0 positioning is a significant strategic bet. If the EU's digital identity wallet mandate executes on schedule (which has historically been uncertain for EU tech mandates), Authologic's early investment in wallet connectivity creates a first-mover advantage that will be difficult for US-headquartered competitors to replicate quickly.

The privacy-by-proof architecture (Zero Knowledge Proofs) is both a genuine technical differentiator and a sales argument in the GDPR context where minimizing personal data retention is a regulatory virtue rather than just a PR claim.

## Customer Profile

Authologic's customers are regulated businesses that onboard customers digitally: fintech companies, banks, crypto exchanges, insurance companies, and increasingly any company building digital services that require identity verification. The buyer is typically a Chief Compliance Officer or Head of Operations at a fintech, working with the engineering team for integration. Evaluation is driven by: country coverage (can Authologic verify customers in all the markets we operate?), conversion rate (what percentage of customers complete verification successfully?), regulatory compliance posture (does Authologic's approach satisfy our regulatory obligations in each jurisdiction?), and integration simplicity (how long does it take to go live?).

The Oct 2024 funding round of $8.2M validates meaningful commercial traction for a W21 company — 4 years post-YC batch is a long time to still be at $8.2M raise if revenue is not compelling.

## Business Model and Pricing

No specific pricing is disclosed. Identity verification SaaS companies typically price on a per-verification basis ($.50-$5 per verification depending on method complexity and volume), with volume discounts for high-volume customers. Platform subscription fees for access to the OmniPanel and API may also apply. The multiple verification methods will likely have different per-verification costs reflecting their underlying integration costs. At scale, this model is very attractive — a single large fintech doing millions of customer verifications per month generates substantial recurring revenue.

## Competitive Landscape

Authologic's primary competition comes from three directions. First, global KYC platforms: Jumio, Onfido (now Entrust), Persona, and Veriff are well-funded, globally known, and have significant sales capacity. Their weakness is weaker European eID integration depth, particularly for national digital ID wallet schemes. Second, European specialists: companies like IDnow, iDenfy, and Signicat provide European-first identity verification but are primarily single-method (biometric or banking) rather than the multi-method aggregation that Authologic offers. Third, open banking identity providers: Tink (now Visa), Plaid (US), and TrueLayer use banking data for identity but lack the biometric and document verification layers.

The eIDAS 2.0 transition creates a genuine window for Authologic to establish market leadership in European digital identity wallet acceptance before US competitors fully enter the market.

## Expansion Path

From Eastern and Central European expertise (the company is Warsaw-based), the expansion runs through Western Europe (Germany, France, UK) and then to non-EU markets with developing digital identity infrastructure (Middle East, Southeast Asia). Product expansion includes extending the Zero Knowledge Proof architecture to additional use cases (professional credential verification, age verification for consumer platforms) and building deeper AML compliance tools on top of the identity layer.

## What Is Missing from Public Data

Specific ARR figures and customer counts are not disclosed. The list of specific countries supported is not publicly documented. The pricing model is not disclosed. The specific technical implementation of ZKP-based verification (which ZKP scheme, which identity attributes) is not described. The $8.2M round investors beyond the tech.eu article mention are not identified.

## Founder Interview Questions

1. What is the current ARR, and how has it grown since the W21 batch?
2. Which specific EU member state digital identity wallets are you currently integrated with, and what is your readiness for the full EUDI wallet rollout?
3. What is the average conversion rate improvement that customers see when switching from a previous single-method verification provider to Authologic's multi-method approach?
4. The 44% AI-generated fraud statistic is cited prominently — are you specifically seeing synthetic identity attacks against your customers, and what detection methods are you using?
5. What is the pricing model — per verification with volume tiers, monthly platform fee, or something else?
6. How does the Zero Knowledge Proof implementation work for age verification — which ZKP scheme (zk-SNARKs, zk-STARKs) and which identity attributes does it apply to?
7. Krzysztof's background is in AML at Toyota Financial Services and Societe Generale — how does that AML expertise specifically translate into the product?
8. What are the primary blockers to adding new country eID integrations — regulatory approvals, technical integration work, or commercial agreements with government identity providers?
9. How do you handle situations where a government digital ID wallet goes down or is not accepted in a specific jurisdiction — what is the fallback mechanism?
10. The $8.2M round was raised in October 2024 — what is the use of funds, and what milestones does that capital allow you to reach before the next round?
