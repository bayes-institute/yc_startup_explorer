# Investment Memo: Reclaim Protocol
**Cryptographic Verification Infrastructure | YC W21 | Hyderabad, India**

---

## 1. Industry Reality and Underlying Pain

Identity and credential verification is a foundational function of the modern digital economy. Education verification (did this candidate actually graduate from this university?), employment verification (does this applicant currently work where they claim?), income verification (does this user earn what they say?), and retail loyalty verification (does this shopper qualify for this discount?) are all trust decisions that businesses must make continuously, at scale, across a global user base.

The traditional verification industry - incumbent players like CLEAR, Experian, LexisNexis, The Work Number (Equifax), and a constellation of document verification vendors - was built on a pre-digital architecture: manual document review, database lookups from centralized repositories, and human auditing. This model has three persistent structural problems.

First, it is expensive. Traditional employment and education verification costs $10-$50 per check, making it economically prohibitive for high-frequency or consumer-scale use cases.

Second, it is slow. Manual document review takes hours to days. Database lookups are faster but limited to the data that exists in those databases - which systematically excludes users in countries, employers, or institutions not covered by the incumbent data providers.

Third, it creates liability. Every time a verification provider collects and stores a copy of a user's documents, ID scans, or sensitive personal data, both the provider and their enterprise customer accumulate data liability. Breaches at verification vendors have exposed millions of records.

The market also fails systematically for global users. The Work Number covers U.S. employment data. Most verification vendors are built around document-centric workflows that fail for the billions of people in emerging markets whose credentials exist in online systems rather than physical documents.

---

## 2. Why This Problem Deserves a Company Now

Two technological shifts converge to make Reclaim Protocol's approach viable now.

**HTTPS attestation and zero-knowledge cryptography at practical cost**: The core technical innovation is the ability to prove that data was authentically fetched from a specific HTTPS source (a university portal, an employer intranet, a government database) without exposing the underlying private data. This uses TLS attestation combined with selective disclosure - the user proves that their university says they graduated, without the verifier ever seeing the raw university data. The cryptographic primitives required have matured in the last several years to the point where they are practically deployable in production systems.

**AI fraud resistance requirements**: The proliferation of AI-generated documents, deepfake IDs, and synthetic identity fraud has made traditional document-centric verification increasingly unreliable. A scanned diploma or uploaded employment letter can now be convincingly fabricated by commodity AI tools. Cryptographic verification - where the proof comes from an authentic HTTPS session with the source institution rather than from a document the user provides - is structurally immune to this class of fraud. The verification cannot be faked because it requires an actual authenticated session with the source institution.

**Global coverage demand**: The emergence of global marketplaces, remote work across borders, and fintech products serving underbanked populations has created strong demand for verification that works outside the U.S. and Western Europe. Traditional vendors cannot serve this demand. Reclaim Protocol's approach works wherever the source institution has an online portal - which, increasingly, means virtually everywhere.

---

## 3. What Customers Did Before

Enterprises needing verification capabilities faced a limited and unattractive set of options:

**Traditional verification vendors** (The Work Number, HireRight, First Advantage): Database-backed employment and education verification. High cost ($15-$50 per check), slow (hours to days for manual verifications), low conversion (requiring candidates to actively provide documents or consent to database queries that may not cover them), and limited global coverage.

**Document upload and review**: Users upload photos of diplomas, pay stubs, employment letters. Subject to forgery, requires manual review or document AI (itself vulnerable to increasingly sophisticated fakes), and creates document storage liability.

**Email to HR or institution**: The verifier emails the candidate's former employer or university to confirm employment or enrollment. Extremely slow (days to weeks), reliant on the institution responding, and does not scale.

**Honor system**: For lower-stakes verifications (loyalty program discounts, student pricing, professional group access), many companies simply did not verify because the cost and friction exceeded the value. This enabled systematic fraud and abuse.

Reclaim Protocol's 45%+ conversion rate claim is directly benchmarked against these alternatives. Traditional document upload workflows convert at 20-30% because users abandon when asked to photograph and upload documents. Reclaim's flow converts at over 45% because users authenticate with a system they are already logged into - no document hunting, no uploading.

---

## 4. Product Mechanics

Reclaim Protocol's technical architecture is built on HTTPS attestation with selective disclosure:

1. **User initiates verification**: The user opens a Reclaim-powered verification flow within the enterprise's application.
2. **Source authentication**: The user authenticates with the relevant source institution - their university's student portal, their employer's HR system, a government tax portal, a retail loyalty program database.
3. **Cryptographic proof generation**: During the authenticated HTTPS session, Reclaim Protocol captures a cryptographic proof that: (a) the session was genuine (authenticated with the real institution's server), and (b) specific claims within that session are true.
4. **Selective disclosure**: The proof reveals only the verified claim - not the underlying private data. The enterprise customer learns that the claim is verified without seeing the user's full profile, salary data, GPA, or other personal information stored in the source system.
5. **Verification delivered**: The enterprise receives a cryptographic proof that is tamper-proof and source-authenticated. The proof cannot be fabricated without access to the source institution's private key.

Key properties of this architecture:
- **AI-fraud resistant**: Cannot be faked with AI-generated documents because the proof requires a genuine HTTPS session with the source institution.
- **Privacy-preserving**: Neither Reclaim Protocol nor the enterprise customer sees private data beyond the specific claim verified. No database of personal information is created.
- **Zero database liability**: Because no personal data is stored, there is no breach risk for either the enterprise or Reclaim Protocol.
- **Global by default**: Works wherever the source institution has an HTTPS-accessible system.

---

## 5. Key Wedge and Differentiation

The primary differentiation is the combination of high conversion, low cost, and privacy-preservation - three properties that traditional verification vendors cannot simultaneously deliver.

Traditional vendors deliver low conversion (document friction), high cost ($15-50/check), and data liability (they store copies of sensitive documents). Reclaim delivers 45%+ conversion, sub-$1 cost ($0.10 at enterprise scale), and zero data liability. This is not an incremental improvement - it is a structural inversion of the trade-offs.

The fraud resistance claim is increasingly important. As AI-generated document fraud proliferates, cryptographic proof from source institutions becomes the only verification method that remains reliably trustworthy. Reclaim is positioning itself ahead of a trend that is accelerating: the collapse of document-based verification in the face of AI-generated fakes.

The global-first architecture addresses the most underserved segment of the verification market. Major incumbents have deep U.S. and Western European coverage but thin international data. Reclaim's approach works equally well in India, Brazil, Nigeria, or Indonesia as in the U.S. - creating a meaningful wedge in markets that incumbents cannot serve.

---

## 6. Customer Profile

**Enterprise buyers**: Large companies running programs that require user eligibility verification at consumer scale. Specific segments include:

- **Retail and e-commerce**: Companies running employee discount programs, student pricing, military discounts, or loyalty tier verification.
- **Fintech and lending**: Income and employment verification for loan underwriting. Near-real-time verification from the employer's HR system has direct impact on conversion rates and fraud loss.
- **HR and talent platforms**: Background check companies, hiring platforms, and HR software that need education and employment verification as part of the hiring workflow.
- **Gig economy platforms**: Platforms that need to verify professional licenses, certifications, or employment history for contractor onboarding.
- **B2C platforms with discounts or special access**: Gaming platforms, streaming services, software companies, and retailers that offer student or professional discounts.

**Named customer evidence**: The company description notes that large enterprises with billions of dollars of revenues use Reclaim - but no specific enterprise names are disclosed in public materials.

**Founder signal**: Sriharsha Karamchati describes himself as a content creator with 5M+ audience who handles growth. This suggests a two-sided marketing strategy reaching both enterprises (B2B sales) and end users (consumer-facing content).

---

## 7. Business Model and Pricing

**Transparent, usage-based pricing**:

- **Free tier**: 25 verifications per month at no cost. Enables developers and small companies to test and integrate.
- **Standard**: $1 or less per verification.
- **Enterprise**: From $0.10 per verification at scale. This is 99%+ cheaper than traditional verification vendors at comparable accuracy.

The pricing model creates a strong value proposition: even at $0.10/verification, Reclaim is capturing substantial margin over the marginal cost of serving a cryptographic proof, while offering customers dramatic savings versus incumbents charging $15-50/check.

**Revenue math**: At enterprise pricing of $0.10-$1.00/verification, a single large enterprise running 1 million verifications per year generates $100K-$1M ARR. With large enterprises as the customer base, the per-customer revenue potential is meaningful.

**Total raised**: $10M Series A. For a 17-person team in Hyderabad with India-level operating costs, this is a substantial runway and implies deliberate capital efficiency.

---

## 8. Competitive Landscape

**Equifax / The Work Number**: Dominant U.S. employment verification database. High cost, slow, U.S.-centric. No cryptographic proof.

**HireRight / First Advantage**: Traditional background check and verification vendors. Manual review, document-centric, expensive, slow, and limited to their database coverage.

**Persona**: Modern identity verification platform using document scanning and biometrics. Addresses the UX problem but remains document-centric and therefore vulnerable to AI document fraud. Higher cost than Reclaim.

**Stripe Identity / Onfido / Jumio**: Identity document verification platforms. Document-based, creates data liability, does not cover employment or education verification without additional integrations.

**Truework**: Employment verification via direct data exchange with HR systems. Similar concept to Reclaim but more focused on the U.S. lending market and without the cryptographic/ZK architecture.

Reclaim Protocol's cryptographic approach is genuinely differentiated from the document-verification incumbents. The most direct competition comes from other ZK-based identity protocols, but none have demonstrated Reclaim's production scale, conversion rates, or enterprise traction.

---

## 9. Expansion Path

**Verification category expansion**: The current focus is education, employment, and retail loyalty. Adjacent categories include income verification (for lending), professional license verification (for regulated professions), government benefit eligibility, financial account verification, and insurance claims validation.

**Financial services deepening**: The lending and underwriting market has both the largest per-verification willingness to pay and the most acute need for fraud-resistant verification. Penetrating financial services would dramatically increase ARPU.

**Developer platform**: The open-source nature of the protocol (GitHub listed) creates the possibility of a community-built library of verifiable sources. If third-party developers contribute attestation modules for new institutions and data sources, the coverage network grows without proportional Reclaim engineering cost.

**Web3 and on-chain identity**: Reclaim Protocol has architecture that is naturally compatible with blockchain-based identity systems. Zero-knowledge proofs from real-world HTTPS sessions can feed into smart contracts, DeFi protocols, and on-chain reputation systems.

**White-label and embedded**: Rather than selling to enterprises directly, Reclaim could power the verification capabilities of HR platforms, background check companies, and identity providers who embed it and resell.

---

## 10. What Is Missing from Public Data

- **Named enterprise customers**: The claim of large enterprises with billions of dollars of revenues is compelling but unverified without names.
- **Verification volume**: How many verifications are processed monthly or annually? This is the most direct proxy for revenue at the disclosed pricing.
- **Source institution coverage**: How many universities, employers, and retailers are supported today? Coverage breadth is the primary adoption barrier.
- **Regulatory status**: HTTPS attestation operates in a legal gray area in some jurisdictions. Has the company obtained legal opinions on compliance with GDPR, CCPA, and sector-specific regulations (e.g., FCRA for employment verification in the U.S.)?
- **Technical architecture depth**: The ZK/HTTPS attestation approach has real technical risk around TLS session handling and assumptions about TLS integrity.
- **Conversion rates by category**: Is the 45%+ conversion rate consistent across education, employment, and loyalty verification, or does it vary significantly by use case?
- **Competitive dynamics against Truework**: Truework has raised significant funding and addresses a similar market. How does Reclaim win against Truework in head-to-head evaluations?

---

## 11. Founder Interview Questions

1. Can you name three enterprise customers and walk through the specific use case, verification volume, and impact on their fraud rates or conversion metrics? The large enterprises with billions in revenue claim needs grounding.

2. The core technology depends on TLS attestation - the assumption that an authenticated HTTPS session with a source institution constitutes reliable proof of the data within that session. What is the most sophisticated attack vector against this assumption, and how are you mitigating it?

3. How many source institutions - universities, employers, government portals - can Reclaim Protocol attest to today? What is the coverage rate (percentage of users whose institution is supported) for your largest enterprise customers?

4. U.S. employment verification is governed by the Fair Credit Reporting Act (FCRA), which has specific requirements for permissible purpose and adverse action procedures. Have you obtained legal opinions on FCRA compliance, and how does your privacy-preserving architecture interact with FCRA requirements?

5. Your co-founder Sriharsha handles growth and has a 5M+ content creator audience. What is the actual customer acquisition channel mix - is enterprise sales the primary motion, or is there a meaningful inbound/content-driven component?

6. Truework has raised significant funding to build a network of direct employer integrations for employment verification. How do you compete with their approach in the U.S. lending market, and what is your win rate against them in head-to-head evaluations?

7. The $0.10 enterprise price point is dramatically below traditional verification vendors. What does your gross margin look like at this price, and what is the marginal cost of serving a single cryptographic proof?

8. You describe the protocol as open-source and have a public GitHub. How do you think about the open-source versus proprietary balance - could a competitor fork your work and compete directly using your own codebase?

9. What is the realistic path to U.S. financial services adoption? FCRA, GLBA, and state-level regulations create specific compliance requirements for credit-related verifications. What is your regulatory roadmap for this segment?

10. Five years from now, do you see Reclaim Protocol as a standalone verification business, as infrastructure embedded in a much larger identity ecosystem, or as a protocol with a token/network economics model? How does the Web3 optionality in the architecture factor into the long-term business model?
