# authzed — VC Analyst Investment Memo

**YC Batch:** W21 | **Location:** New York City, NY | **Category:** Developer Tools, Security, Infrastructure, Open Source
**Team:** 31 (Jake Moshenko, Jimmy Zelinskie - CPO, Joseph Schorr) | **Founded:** 2020 | **Website:** authzed.com
**Data Confidence:** High — YC profile is detailed with strong founder narrative; multiple press mentions and Hacker News appearances confirm technical credibility and open source traction (SpiceDB); $12M raise in June 2024 with named customers OpenAI and Zoom confirms commercial traction.

---

## Industry Reality and Underlying Pain

Authorization — the system that determines whether a given user is permitted to perform a given action on a given resource — is one of the most universally required and most poorly implemented components in software engineering. Every application that handles user data and supports multiple users needs authorization. Yet authorization is consistently built from scratch by each application team, implemented as custom database queries, conditional logic scattered throughout application code, or simplistic role-based access control (RBAC) that becomes inadequate as application complexity grows.

The scale of the problem is visible in the frequency of authorization-related security incidents. Broken access control has been the number one vulnerability in OWASP's Top 10 Web Application Security Risks list since 2021 — ahead of injection attacks, cryptographic failures, and all other vulnerability classes. The practical manifestation of broken access control ranges from minor information disclosure (user A can see user B's profile data) to catastrophic data breaches where systemic authorization failures expose millions of user records.

The inadequacy of traditional authorization approaches is most visible in applications with complex sharing and permission semantics. Simple RBAC (Role-Based Access Control — assign users to roles, assign permissions to roles) works well for applications with a small number of user types and a uniform permission model. It breaks down when an application needs to express permissions like: "User A can view document D because they are a member of team T, which has been granted access to project P, which contains document D, except that user A's access is limited to read-only because they joined after the document was created as confidential." This kind of hierarchical, relationship-based permission logic is the norm in enterprise software, and RBAC cannot express it without unmanageable complexity.

Google encountered this problem at unprecedented scale and published a solution in 2019: the Zanzibar paper, describing Google's internal authorization system that powers consistent, low-latency permission checking across all Google products for billions of users. The Zanzibar paper described a relationship-based authorization model (ReBAC — Relationship-Based Access Control) that can express arbitrary permission graphs and check permissions in milliseconds at global scale.

authzed built SpiceDB, the open-source implementation of the Zanzibar paper, making this approach available to any company. The YC profile notes that SpiceDB became open source in October 2021 (per the Hacker News announcement), and the company has since built a commercial managed service (authzed.com) on top of the open-source foundation.

## Why This Problem Deserves a Company Now

The timing argument for authzed centers on three converging forces in 2020-2026. First, the complexity of authorization requirements has grown dramatically with the multi-tenant SaaS model. Modern SaaS products need to support organizations with complex hierarchical team structures, granular resource-level permissions, and real-time permission updates as team composition and resource access change. The permission models that were adequate for 2010-era web applications are insufficient for 2020-era enterprise SaaS.

Second, the AI application wave has created a new category of authorization problems. AI agents that act on behalf of users need permission scoping — a user's AI assistant should be able to take actions on the user's behalf but not more. The description in authzed's YC profile explicitly notes they are "securing AI at OpenAI, Zoom, and more" — this is not a coincidence. AI applications where agents have delegated authority to act are precisely the environments where fine-grained, dynamically evaluated authorization is most critical. An AI agent that incorrectly believes it has permission to access data it should not can exfiltrate information at machine speed rather than human speed, dramatically raising the stakes of authorization failures.

Third, the open source strategy has worked. SpiceDB has built a developer community and technical credibility that accelerates commercial adoption — developers who evaluate SpiceDB in personal or open source projects become internal advocates for authzed's managed service when they join enterprise engineering teams.

## What Customers Did Before

Before authzed, engineering teams implementing complex authorization had several imperfect options. They could implement custom authorization logic in application code — straightforward for simple cases, increasingly unmaintainable as permission models grow complex. They could use existing RBAC frameworks (Casbin, OPA — Open Policy Agent, AWS IAM-style policies) which require teams to implement their own policy evaluation engine and data store. They could build on top of their existing database with complex query patterns that check permissions through table joins — this is the most common approach but creates performance problems as the permission graph grows and consistency challenges across distributed systems.

The pre-authzed cost is measured in engineering time and security incidents. A well-resourced team building complex authorization from scratch spends 2-6 months of senior engineering time on the initial implementation and then ongoing maintenance as requirements evolve. The security risk of custom authorization implementations is evidenced by the frequency of authorization vulnerabilities in production applications.

## Product Mechanics

authzed's core product is SpiceDB — an open-source implementation of the Google Zanzibar relationship-based authorization model. SpiceDB is a database specifically optimized for storing and querying authorization relationships (user X can access resource Y because of relationship chain Z) and answering authorization questions ("Can user X perform action A on resource Y?") in milliseconds with consistency guarantees. SpiceDB uses a schema language called Zed to define the permission model, which allows developers to express complex permission graphs declaratively.

The commercial product (authzed Dedicated) is a managed version of SpiceDB — hosted infrastructure, SLAs, scaling, security certifications, and enterprise support on top of the open-source foundation. This managed service model allows authzed to capture commercial value from the open-source community without requiring enterprises to run their own SpiceDB infrastructure.

The authorization checking is designed for high-throughput, low-latency performance — applications can check permissions in every API request without introducing meaningful latency. The "consistent" permission checking design addresses a specific distributed systems problem: in a system where permissions can change (a user's role is revoked) and the application is distributed across many servers, ensuring that every server immediately sees the updated permission state is architecturally non-trivial. The Zanzibar model addresses this through a "new enemy" problem solution — authzed ensures that stale cached permissions cannot be used to grant access that should have been revoked.

## Key Wedge and Differentiation

authzed's primary wedge is SpiceDB — the open-source implementation of Zanzibar. Open source provides distribution at negligible marginal cost and creates a developer community that drives both technical improvement and commercial lead generation. The Zanzibar paper's credibility (Google uses this for all their products) gives authzed's implementation a technical credibility that a proprietary approach would not have. Jake Moshenko and the founding team met at Google's API team and have direct experience with the distributed systems problems that authorization at scale creates.

The AI security positioning is timely. The description "Authorization Infrastructure securing AI at OpenAI, Zoom, and more" is a significant marketing claim — having OpenAI as a customer in the authorization infrastructure space lends enormous technical credibility and suggests the product handles genuinely demanding, high-scale requirements.

The differentiation from OPA (Open Policy Agent, CNCF project) is architectural: OPA evaluates policies (rules), while SpiceDB stores and queries relationships (data). These are different mental models for authorization, with the relationship-based model being more natural for the kind of "can user X access resource Y through relationship chain Z" questions that modern SaaS applications ask.

## Customer Profile

authzed's customer is a software engineering team at a company that is building a product or service with complex permission requirements. The buyer is typically a senior engineer or engineering manager who owns the authorization infrastructure for their application. Enterprise customers include companies like OpenAI and Zoom — which are both known for complex multi-user, multi-tenant products with sophisticated permission requirements.

The evaluation process is primarily technical: developers explore SpiceDB documentation, write a schema for their permission model, and test whether the query performance and consistency guarantees meet their requirements. The open-source path-to-adoption (try SpiceDB, then upgrade to authzed Dedicated) means the initial evaluation is self-service and low-friction.

## Business Model and Pricing

authzed's commercial model is based on authzed Dedicated — managed SpiceDB infrastructure. The pricing model is likely consumption-based (relationships stored, permission checks per second) plus a base platform fee for the managed service infrastructure. Enterprise support contracts would add additional revenue. The $12M June 2024 raise (from SiliconANGLE coverage) with 31 employees suggests meaningful ARR but not yet at the scale of Series B enterprise software companies — inference: likely in the $3-8M ARR range based on team size and funding history, though this cannot be confirmed from public data.

## Competitive Landscape

authzed operates in an emerging market with limited direct competitors. OPA (Open Policy Agent, backed by Styra) takes a different architectural approach (policy evaluation rather than relationship querying). AWS IAM, Azure AD, and GCP IAM provide authorization infrastructure for their respective cloud platforms but are not applicable for application-layer authorization across arbitrary resources. Permit.io and Oso are newer competitors in the authorization infrastructure space. The indirect competitive pressure comes from companies building their own Zanzibar-inspired implementations internally rather than using SpiceDB.

The largest risk is not from direct competitors but from cloud providers: if AWS, Azure, or GCP build a native Zanzibar-compatible authorization service, they would have significant distribution advantages among customers already on those platforms.

## Expansion Path

From application authorization infrastructure, the expansion runs in two directions. First, the AI security market: as AI agents proliferate, authorization systems that can scope agent permissions, audit agent actions, and revoke permissions in real-time become a security product rather than just a developer infrastructure tool. This is a higher-value positioning that the existing customer list (OpenAI) validates. Second, compliance and governance: the audit trail capabilities of a centralized authorization system have direct value for regulatory compliance (SOC 2, HIPAA, GDPR) and would support expansion into governance, risk, and compliance (GRC) tooling for enterprise customers.

## What Is Missing from Public Data

Specific ARR and customer count are not disclosed. The SpiceDB GitHub star count and contribution metrics (which would indicate community traction) are not captured in the available data. The specific use case at OpenAI and Zoom is not described — whether these are small departmental deployments or core infrastructure is unknown. The pricing model for authzed Dedicated is not publicly documented. The competitive response from cloud providers (AWS, Azure, GCP) to the authorization infrastructure space is not discussed.

## Founder Interview Questions

1. What is the current ARR, and what is the split between managed service (authzed Dedicated) and enterprise support contracts?
2. OpenAI and Zoom are named customers — what specifically are they using authzed for, and at what scale (relationships stored, checks per second)?
3. How is the SpiceDB open-source community growing — what are the GitHub stars, monthly active users, and the funnel from open-source user to paid customer?
4. The AI security positioning is prominent — beyond OpenAI, are you seeing demand specifically from AI companies for agent permission scoping?
5. How do you differentiate from OPA (Styra) in customer conversations, and do you frequently encounter OPA as a competitive incumbent?
6. What is the managed service pricing model — consumption-based, flat subscription, or tiered by usage?
7. The founders met at Google's API team — what specifically did working on Google APIs teach you about authorization that informed SpiceDB's design?
8. Are you seeing demand from companies that want to migrate from existing RBAC implementations to SpiceDB, and what does that migration process look like in practice?
9. How do you think about the risk of AWS or Azure building a native Zanzibar-compatible authorization service that captures the managed infrastructure market?
10. With the June 2024 $12M raise, what are the specific milestones you are targeting before the next funding event?
