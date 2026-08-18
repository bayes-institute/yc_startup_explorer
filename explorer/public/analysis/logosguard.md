# Investment Memo: LogosGuard

**Batch:** F25 | **Stage:** Pre-seed | **Team:** 2 | **Location:** San Francisco, CA
**Tagline:** The sensitive data redaction layer for AI
**Website:** https://logosguard.com | **YC:** https://www.ycombinator.com/companies/logosguard

---

## 1. Industry Reality and Underlying Pain

Enterprise AI tool adoption has dramatically outpaced AI governance. Employees across industries are pasting customer PII, internal source code, API credentials, protected health information (PHI), and material non-public information (MNPI) into ChatGPT, Claude, and Gemini daily -- often accidentally, always irreversibly. The moment a prompt is submitted to a consumer AI tool, the data has left the organizational perimeter. Traditional security controls cannot recall it.

The scale of the problem became publicly visible in April 2023 when Samsung engineers inadvertently pasted proprietary semiconductor source code and internal meeting notes into ChatGPT. Samsung subsequently banned AI tools internally -- a pattern that has repeated at dozens of major organizations. The ban approach fails because it drives shadow AI usage and sacrifices competitive productivity advantage. The ChatGPT Enterprise approach prevents training data use but does nothing to prevent the submission of sensitive data in the first place.

Compliance teams are caught between two untenable positions: allow AI tool use and accept data leakage risk, or ban AI tools and accept competitive disadvantage. Neither is acceptable. What is missing is a pre-submission control layer.

---

## 2. Why This Problem Deserves a Company Now

**Regulatory pressure is crystallizing.** GDPR enforcement around AI tools is active. The EU AI Act imposes data governance requirements on AI system operators. HIPAA enforcement for PHI submitted to consumer AI tools is an open legal question with significant downside risk. Financial services regulators (SEC, FINRA, MiFID II) have issued guidance on AI tool use and record-keeping obligations. Compliance teams that had a wait-and-see posture in 2023 are now being asked by legal and board members for active controls.

**The incumbent DLP tools are not solving this.** Network DLP requires TLS inspection to see HTTPS content, which introduces performance degradation and creates trust issues with employees. Legacy DLP from Symantec, Broadcom, and Forcepoint was built for file transfer and email, not browser-based AI tool prompts. The deployment timeline for network DLP is months; LogosGuard deploys in days.

**Browser extension DLP is a newly viable category.** Chrome extension APIs now provide robust content script hooks into major AI tools input fields. The browser is where 90%+ of employee AI usage happens. A browser-first approach is faster to deploy, less invasive than network monitoring, and can provide in-context user coaching that network DLP cannot.

---

## 3. What Customers Did Before

Organizations have used four inadequate approaches:

**Blanket bans:** Unenforceable without monitoring infrastructure, drives shadow IT, sacrifices productivity. Common in healthcare and regulated finance, routinely ignored.

**ChatGPT Enterprise licenses:** Prevents OpenAI from using conversations for training and adds admin controls, but does not prevent employees from submitting sensitive data. The data still leaves the corporate environment.

**Network DLP:** Weeks-to-months deployment, requires TLS inspection for encrypted AI traffic, generates high false positive rates for knowledge work content, provides no user coaching at the moment of action.

**Training and policy documents:** Effective for raising awareness, completely ineffective at the moment an employee copies a client email into ChatGPT without thinking about what is in it. Accidental leakage is the dominant pattern.

---

## 4. Product Mechanics

LogosGuard operates across two deployment surfaces:

**Consumer browser extension:** A Chrome extension that runs locally without requiring an account or server-side processing. When a user pastes or types content containing sensitive data into a supported AI tool (ChatGPT, Claude, Gemini), the extension detects sensitive spans in real time, highlights them for the user, proposes a redacted version with typed placeholders ([NAME], [ACCOUNT], [ADDRESS], [MRN]), and lets the user review and approve before submission. The AI receives the placeholder-substituted prompt and produces a working response. Real values never leave the device. The detection model is downloaded from Hugging Face and cached locally; no prompts are sent to LogosGuard servers.

**Enterprise suite (browser extension + desktop app):** The enterprise browser extension adds admin policy configuration (warn / redact / block / allow actions), policy scopes by data class, user/team, AI tool, and time window, SSO integration, and structured audit logging. Policies are written once in the LogosGuard admin console and propagated across all covered AI tool origins.

The enterprise desktop app extends the same policy engine to native AI clients (ChatGPT Desktop, Claude Desktop) and command-line AI tools using OS-level paste/type/upload hooks -- surfaces the browser extension cannot reach. Coverage matrix: macOS Sonoma+, Windows 11+.

Audit logs capture user, AI tool, policy ID and version, data classes detected, action taken, and timestamp. Prompt content is explicitly not retained in the audit log, by design, preventing the audit system from becoming a second exposure surface. Logs export to SIEM platforms.

---

## 5. Key Wedge and Differentiation

**The consumer extension creates a bottom-up enterprise pipeline.** Individual employees who install the free consumer extension become internal champions for enterprise procurement. This is the proven Dropbox/Slack/Zoom GTM pattern applied to security tooling -- unusual in the DLP market, which is traditionally top-down.

**Days to deploy vs. months to deploy is a decisive enterprise sales argument.** Network DLP has a notoriously painful deployment process. LogosGuard browser extension deploys via existing enterprise extension management (Chrome Browser Cloud Management, Intune) and is live in days.

**Privacy-preserving audit log design.** The deliberate decision not to retain prompt content in the audit log directly addresses the objection that a DLP tool becomes a second data exposure surface. This is architecturally sound and will resonate with CISOs who have seen DLP tools themselves become breach vectors.

**The semantic redaction approach preserves AI utility.** Rather than blocking AI use or forcing users to manually scrub prompts, LogosGuard substitutes placeholders so the AI still receives a working prompt and returns a useful response. This is the only approach that maintains AI productivity value while removing the data exposure -- blocking approaches kill adoption.

---

## 6. Customer Profile

**Enterprise buyer (primary revenue driver):** CISO or VP Security at companies in regulated industries -- financial services (banks, asset managers, insurance), healthcare (hospitals, health systems, pharma), legal (law firms, legal departments), and technology companies handling customer PII at scale. The economic buyer is security/compliance leadership; the internal champion is often a privacy counsel, compliance officer, or head of IT security who has been asked by their board or legal team to produce an AI governance policy with real controls. Company size: 500+ employees with active AI tool adoption and an existing compliance function.

**Consumer user (distribution and brand):** Individual professionals in regulated fields using AI tools personally -- physicians, attorneys, accountants, financial advisors. Privacy-conscious consumers who recognize the risk of pasting personal information into AI tools. These users seed enterprise procurement and validate the detection model at scale.

---

## 7. Business Model and Pricing

**Consumer extension:** Likely free (freemium acquisition). No pricing page for consumer tier; the CTA is Try for Free. This is the distribution engine.

**Enterprise pricing:** Not publicly disclosed. Industry-comparable browser DLP pricing is $10-30/seat/month with volume discounts, implying an ACV of $120K-$360K for a 1,000-seat deployment. The enterprise desktop app and potential private LLM hosting product are likely premium add-ons or separate SKUs.

The enterprise deployment has strong expansion revenue dynamics: initial deployment covers the AI tool set available at contract signing; as employees adopt new AI clients (native desktop apps, new browser-based tools), coverage expansion drives upsell conversations.

---

## 8. Competitive Landscape

| Competitor | Approach | Key Gap vs. LogosGuard |
|---|---|---|
| Microsoft Purview | Endpoint DLP, M365-native | Limited to Microsoft AI surfaces; no coverage of ChatGPT, Claude, Gemini |
| Nightfall AI | Cloud API-based DLP | Developer-facing API, not end-user browser layer; requires code integration |
| Cyberhaven | User behavior analytics + data lineage | Broader exfiltration detection scope; not AI-specific; network-layer dependent |
| Symantec / Forcepoint DLP | Network-layer DLP | Months to deploy; blind to HTTPS without TLS inspection; no in-context coaching |
| Prompt Security | AI-specific browser DLP | Direct competitor; well-funded but less privacy-preserving audit architecture |
| Harmonic Security | Browser DLP for AI tools | Direct competitor; similar positioning but different detection approach |

LogosGuard is building a real category, not a feature. The enterprise AI DLP space is early -- most enterprise procurement conversations are first-generation. First movers with well-designed products have significant advantage in defining the category and locking in initial enterprise contracts.

---

## 9. Expansion Path

**Data class expansion:** Source code and proprietary algorithms, MNPI (unreleased financials, M&A data), legal work product, and regulated financial data are high-value additions to the current PII/PHI/credentials detection set. Each new data class expands the applicable regulatory compliance surface.

**Financial services vertical:** FINRA Rule 4370, SEC Regulation S-P, and MiFID II record-keeping requirements create a natural vertical. Financial services surveillance platforms already consume audit logs from communications monitoring; LogosGuard logs feeding those same pipelines is a natural integration.

**Private LLM hosting:** The product roadmap references a private LLM offering for workflows that cannot leave the organizational perimeter. This is a premium, high-margin product for highly regulated organizations (defense contractors, government agencies, certain healthcare workflows) that cannot use any external AI API.

**EU market:** GDPR enforcement around AI tools is more active in the EU than the US, and EU enterprise buyers face more acute regulatory pressure to implement AI data governance controls. The EU AI Act compliance narrative is compelling and differentiating.

---

## 10. What Is Missing from Public Data

- **Detection accuracy metrics:** No published false positive or false negative rates for any data class. This is the most important technical metric -- a DLP tool that generates frequent false positives will be disabled by users; one with frequent false negatives creates false security.
- **Pricing structure:** No enterprise pricing page or rate card.
- **Customer logos and case studies:** No enterprise customer references available publicly. Early-stage expected, but the absence makes it impossible to assess ICP fit.
- **Local detection model:** The browser extension references a Hugging Face model cached locally. Model name, size, accuracy, and latency impact are not disclosed.
- **Enterprise backend architecture:** Whether the enterprise backend is cloud-hosted SaaS, a VPC deployment option, or an on-prem offering is unclear -- this significantly affects enterprise security review timelines.
- **Founder backgrounds:** Abel John and Sukrut Oak have minimal public information beyond their YC profiles.

---

## 11. Founder Interview Questions

1. What is the false positive rate on the consumer browser extension today across each data class (PII, PHI, credentials, account numbers), and how do you measure detection quality without seeing user prompts?

2. Samsung ChatGPT leak was the watershed moment that created enterprise awareness of this problem -- how many of your inbound enterprise conversations start with that reference, and what does the current sales cycle look like in terms of length and stakeholders involved?

3. Your audit log deliberately does not retain prompt content -- has any enterprise security team pushed back on that design, wanting fuller logs for incident investigation, and how do you handle that objection?

4. Walk me through the enterprise backend architecture -- when the browser extension enforces a redact rule, is the detection happening locally in the browser or are the text spans being sent to a LogosGuard server for classification?

5. How do you handle AI tools beyond the documented set -- specifically Cursor, GitHub Copilot, internal ChatGPT wrappers, and emerging AI tools your enterprise customers employees start using next quarter?

6. Describe the bottom-up motion: are individual employees installing the consumer extension and generating inbound enterprise leads, or is the pipeline primarily enterprise-first outbound?

7. Microsoft Purview is expanding its DLP coverage to AI surfaces -- is that a partner or threat scenario for LogosGuard, and how do you think about enterprises that are already Purview customers?

8. What is the detection model powering local scanning -- a fine-tuned NER model, a quantized LLM, or a rule-based system with ML enrichment -- and what is the latency impact at typing speed on a mid-range M2 MacBook?

9. Financial services is an obvious vertical given the regulatory density -- which specific regulations are prospects citing most frequently (FINRA, SEC Reg S-P, MiFID II, DORA), and does that shape your near-term product roadmap?

10. How are co-founder responsibilities divided between Abel and Sukrut -- who owns sales and customer conversations, and who owns the detection model and engineering architecture?