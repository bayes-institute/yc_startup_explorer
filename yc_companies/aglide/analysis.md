# Aglide — VC Analyst Investment Memo

**YC Batch:** S23 | **Location:** London, United Kingdom | **Category:** Identity / Cybersecurity / SaaS
**Team:** 2 founders (6 employees) | **Founded:** 2023 | **Website:** https://aglide.com/
**Data Confidence:** Medium — YC profile is detailed with specific customers named; website crawled but minimal content available; multiple YC launch posts provide additional context

---

## Industry Reality and Underlying Pain

Every enterprise has a well-known identity problem that every CISO knows about but that the major identity providers have never fully solved: the gap between the apps managed through SSO and the apps that are not. Okta, Microsoft Entra, and other identity providers (IdPs) handle identity management well for applications that support SAML or OAuth 2.0 — modern SaaS tools like Salesforce, Slack, Workday, and Google Workspace. But a significant portion of enterprise software does not support these standards.

The "SSO tax" is widely hated: many SaaS vendors charge substantial premiums (sometimes $10K-50K/year additional) for their SAML/SSO integration tier, putting enterprise SSO out of reach for budget-conscious companies or for use cases that do not justify the premium. More fundamentally, an entire class of applications simply does not support SSO: banking portals and financial systems that predate modern identity standards, legacy internal applications built before OAuth existed, social media platforms, content management systems, shared operational accounts, and consumer web services used for business purposes.

These unsupported applications represent a serious security gap. When employees need to access a banking portal, a legacy system, or a shared social media account, they typically manage passwords outside the IdP — using personal password managers, sharing credentials via email or Slack, or using a shared spreadsheet (a security disaster). The IT team has no visibility into these accesses, no way to enforce MFA, no audit log of who accessed what and when, and no ability to immediately revoke access when an employee leaves. For shared accounts (like a company Twitter or AWS root account), the risk compounds: multiple people have the credentials, they cannot be easily rotated, and activity cannot be attributed to specific individuals.

This gap is particularly problematic for regulated industries (financial services, healthcare, legal) where audit requirements demand complete access logs for all systems.

## Why This Problem Deserves a Company Now

The timing for Aglide's founding in 2023 is driven by two converging forces. First, the SSO tax has become politically untenable. Security communities have been vocal about the practice of charging enterprises premium prices for basic security features, and the pressure has created a market for alternatives. Second, agentic identity technology — using AI agents to interact with applications that do not have APIs — has matured to the point where it is practical to create SSO-equivalent security controls for any web-accessible application, not just those that implement SAML.

This is the technical insight at the core of Aglide: instead of requiring the application vendor to implement SAML (which they may never do), Aglide uses an AI agent to navigate the application's login flow on behalf of the user, injecting the authentication in a way that is transparent to the application but governed by the enterprise's existing IdP. This "agentic identity" approach means Aglide works with any app out of the box without requiring a catalog of pre-built integrations or custom scripting.

## What Customers Did Before

Before Aglide, security and IT teams handled non-SSO applications through an unsatisfying set of options. The most common was accepting the security gap — employees managed their own credentials for non-SSO apps outside IT visibility. Some teams used shared password managers (1Password Teams, LastPass Enterprise) with shared vaults, which improved password security but provided no IdP integration, no MFA enforcement, and limited audit logging. Enterprise Privileged Access Management (PAM) tools like CyberArk or BeyondTrust were available for the most sensitive shared accounts but were expensive, complex to implement, and overkill for the typical banking portal or social media account use case.

The "SSO tax" applications — vendors who support SAML but charge premium prices for it — were either paid the premium (if the application was important enough) or left unmanaged (if the budget did not support it). Companies paying the SSO tax for twenty or thirty applications were spending significant incremental budget purely for the privilege of security compliance.

## Product Mechanics

Based on the YC company description, Aglide SSO uses "agentic identity technology" to connect non-standard and legacy applications directly to existing identity providers (Okta, Entra, OneLogin, Ping) without requiring app-side integration. The mechanism works by placing an agent between the user and the application — when a user accesses an application through Aglide, the agent performs the login flow on the user's behalf using the managed credentials, while the user authenticates to Aglide through their standard IdP (with MFA, Conditional Access, and other policies enforced).

Once connected, these applications behave like any other IdP-managed service: MFA is enforced at the Aglide layer, conditional access policies apply, RBAC controls who can access which applications, and every access is logged in Aglide's audit trail. For shared accounts (AWS root, social media), the actual credentials are stored encrypted in Aglide and never exposed to individual users — the agent handles the login, and users access the application through a session proxy without ever seeing the password.

The platform is described as "end-to-end encrypted" and "zero-trust," suggesting a strong emphasis on the security architecture of the credential management layer itself. The four YC launch posts indicate product evolution from "control your team's SaaS accounts" to "SSO without the SSO tax" to "Okta-level SSO without the SSO tax" to the current "connect every disconnected app to your SSO" framing — showing a sharpening of the positioning around the IdP integration use case.

Named customers include Gemini (the crypto exchange) and The Motley Fool, both credible references for a security product.

## Key Wedge and Differentiation

The core differentiation is the agentic identity approach: working with any app out of the box without a pre-built integration catalog or custom scripting. Every competitor in the "extend SSO" space either maintains a catalog of pre-built connectors (which is expensive to build, always incomplete, and always behind new apps) or requires custom scripting (which requires engineering resources per app). Aglide's agent-based approach claims to handle any web-accessible app at launch, which is a fundamentally different scalability model.

The "SAML-less" positioning is also important: Aglide is not trying to convince vendors to implement SAML. It sidesteps the entire standard, making the vendor's cooperation irrelevant. This means legacy banking portals, consumer apps used for business, and applications that will never invest in enterprise SSO are all reachable.

The end-to-end encryption and zero-trust architecture is important for the trust model: customers are essentially handing Aglide their most sensitive credentials. The security architecture needs to be demonstrably strong to close enterprise deals.

## Customer Profile

The buyer is the CISO, VP IT, or Director of Security at a company with 100-2,000 employees that has deployed an IdP (Okta or Entra) and is experiencing the access gap for non-SSO applications. The evaluator includes IT operations (who manage access provisioning) and security (who manage policy and audit). The use case is most acute in financial services (where banking portal access needs audit trails), media companies (where shared social media credentials are a real risk), and companies with legacy internal applications.

Gemini (crypto exchange, with serious regulatory compliance requirements) and The Motley Fool (media company with likely many shared social media and content platform accounts) as named customers validate the customer profile.

## Business Model and Pricing

Pricing is not disclosed. The model is inferred to be annual SaaS contracts with per-user or per-application pricing. Enterprise pricing would scale with the number of users and the number of connected applications. The London-based team with 6 employees suggests early-stage revenue; the S23 batch vintage means the company has had time to develop initial traction.

## Competitive Landscape

The competitive landscape includes: Okta (which has a limited app catalog for non-SAML apps but nothing like Aglide's agent-based approach), Microsoft Entra Application Proxy (for internal apps), CyberArk and BeyondTrust (PAM solutions for privileged access), 1Password Business and Dashlane Business (password managers with team features but no IdP integration), and purpose-built SSO extension tools like Idaptive (now Cyberark), Saviynt, and Sgnl. The most direct competitors are tools like Cerby (which also focuses on non-standard app access management) and Adaptive Shield (SSPM focused).

What distinguishes Aglide is the agent-based approach that requires no integration catalog. Cerby, for comparison, builds integrations per application and maintains a catalog — Aglide's claim is that it works with any app without that catalog investment.

## Expansion Path

The natural expansion from the current position is to become the complete identity layer for all applications that enterprise IdPs cannot reach natively. This includes moving from web applications to desktop applications (internal legacy software that is not web-accessible), API-level integrations for developer tools, and eventually building the audit and compliance reporting layer that sits on top of the access logs to demonstrate compliance with SOC 2, ISO 27001, and regulatory requirements.

Internationally, the EU's NIS2 directive and DORA (Digital Operational Resilience Act) create compliance requirements for access management that could drive demand for exactly what Aglide provides, making European expansion natural from their London base.

## What Is Missing from Public Data

The crawled website content is minimal — the index page has no product detail beyond the description. The technical architecture of the agentic identity approach is not detailed publicly, which is understandable for security reasons but makes it difficult to assess the robustness of the approach. Revenue metrics and customer count beyond the two named references are not available. The pricing model is not disclosed. The specific list of application categories Aglide has tested and validated its approach against is not public.

## Founder Interview Questions

1. What is your current ARR and customer count, and what is the average number of apps connected per customer?
2. The agentic identity approach — AI agents performing login flows — what happens when an app updates its login UI, adds CAPTCHA, or implements bot detection? How robust is the agent against these challenges?
3. Gemini and Motley Fool are named customers — can you share what the specific use case was for each and what the annual contract value looks like?
4. The end-to-end encryption claim is critical for enterprise trust — what is the specific cryptographic architecture, and have you had an independent security audit of the credential management system?
5. Cerby has a similar focus on non-standard apps but uses a catalog approach — where do you win against Cerby in competitive evaluations, and where do you lose?
6. You mention both individual apps (banking portals, Discord) and shared accounts (AWS root, social media) — are these fundamentally different product use cases that require different sales motions, or are they the same buyer?
7. The SSO tax is a market driver, but the major SaaS vendors are slowly reducing or eliminating it under pressure — does your addressable market shrink if vendors like HubSpot or Zendesk start including SSO in base plans?
8. Your team is in London — how does that affect your go-to-market in the US, where most enterprise security buyers are concentrated?
9. What is the typical sales cycle length, and what are the most common objections you encounter from security teams evaluating whether to trust Aglide with their credentials?
10. What compliance certifications does Aglide hold (SOC 2, ISO 27001), and how critical are those to closing enterprise deals in your current customer base?
