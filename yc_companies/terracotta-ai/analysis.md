# Terracotta AI — VC Investment Memo

**Batch:** YC S23 | **Status:** Active | **Location:** Not disclosed | **Team:** 3 | **Founded:** 2023

---

## 1. Industry Reality and Underlying Pain

Infrastructure as Code (IaC) has become the default practice for managing cloud infrastructure at any company operating at meaningful scale. Terraform, OpenTofu, and CDK-TF allow engineering teams to define cloud resources — servers, databases, networking, IAM policies, storage buckets — in version-controlled code. This creates a powerful abstraction: infrastructure changes go through the same pull request review process as application code.

But the review process itself has not kept pace with the complexity of IaC changes. Infrastructure pull requests are fundamentally different from application code PRs in ways that create serious risk:

**Blast radius is asymmetric.** A bug in application code may cause a feature to fail. A bug in a Terraform change can delete a production database, expose a storage bucket to the public internet, or create an IAM role with overly broad permissions — often irreversibly, or at great cost to recover from.

**Reviewers lack the full context.** IaC changes interact with existing cloud state in ways that are not visible in the diff alone. A seemingly minor variable change may have cascading effects across multiple resources. Reviewers reading a diff cannot easily see what the actual cloud state will look like post-apply.

**Cost surprises are common.** Provisioning a new RDS instance or ElastiCache cluster can add thousands of dollars per month to a cloud bill. Without automated cost impact analysis, these changes are approved without awareness of their financial implications.

**Security misconfigurations are easy to introduce.** The Open Web Application Security Project (OWASP) and cloud security reports consistently show that IaC misconfiguration is one of the leading causes of cloud security incidents — S3 bucket exposure, permissive security groups, and leaked secrets embedded in Terraform variables.

The problem compounds as organizations scale. A 20-engineer team making 5 Terraform PRs per week creates 260 changes per year that need thorough review. No human reviewer can maintain consistent vigilance across all of them.

---

## 2. Why This Problem Deserves a Company Now

Three converging forces make 2023–2025 the right window:

First, the adoption of IaC has reached a tipping point. Terraform (and its open-source fork OpenTofu) are no longer niche tools — they are the de facto standard at companies from 10-engineer startups to Fortune 500 enterprises. The population of teams generating Terraform PRs is large and growing.

Second, LLMs have become capable enough to reason about infrastructure configurations with sufficient accuracy to generate useful, contextual feedback. The challenge with IaC review is not just pattern-matching known bad patterns (which static analysis tools can do) but understanding the semantic intent of a change and its interaction with existing state — a task that benefits from the broad reasoning capability of large language models.

Third, the regulatory and compliance environment has tightened. SOC 2, ISO 27001, HIPAA, and PCI DSS all require documented evidence of infrastructure change control processes. Terracotta's PR review output serves double duty as audit-ready documentation of what was reviewed and approved before a change was deployed.

---

## 3. What Customers Did Before

Engineering teams managing IaC today rely on a patchwork of approaches, none of which fully addresses the problem:

- **Human PR review:** Senior engineers review Terraform PRs, but this is time-consuming, inconsistent, and requires the reviewer to hold the entire existing infrastructure topology in their head to assess impact.
- **Static analysis (Checkov, tfsec, Terrascan):** Open-source security scanning tools identify known misconfiguration patterns (public S3 buckets, unencrypted storage) but cannot assess context-dependent risk or provide narrative explanations.
- **Infracost:** An open-source cost estimation tool that can be integrated into CI/CD pipelines to show cost impact of Terraform changes — solves the cost dimension only and provides no security or quality analysis.
- **Terraform Cloud / Spacelift / Atlantis:** These platforms manage the execution and state management of Terraform runs but do not provide intelligent PR review feedback.
- **OPA (Open Policy Agent) / Sentinel:** Policy-as-code frameworks that allow teams to write custom rules — powerful but require significant engineering investment to maintain and cannot catch novel or context-dependent issues.

None of these approaches provides the combined, contextual, AI-driven review that catches cost impacts, exposed secrets, cross-PR conflicts, and semantic issues simultaneously in a single PR comment.

---

## 4. Product Mechanics

Terracotta AI integrates with a GitHub, GitLab, or Bitbucket repository as a CI/CD step or GitHub App. When a pull request touching Terraform, OpenTofu, or CDK-TF files is opened or updated, Terracotta:

1. **Parses the IaC diff** to understand what resources are being created, modified, or destroyed.
2. **Analyzes against existing state** — likely by consuming the Terraform plan output (which shows the actual resource changes, not just the code diff) to understand the full blast radius.
3. **Runs multi-dimensional analysis** covering: security (exposed secrets, permissive IAM policies, open security groups), cost impact (estimated monthly cost change), compliance drift (changes that push the infrastructure out of a previously compliant state), and cross-PR conflicts (two PRs that modify the same resource in incompatible ways).
4. **Generates a natural language review comment** posted directly to the pull request, summarizing findings with severity ratings and actionable recommendations.

The product reportedly intercepts the review loop before CI/CD pipelines are triggered — meaning it short-circuits the expensive cycle of running Terraform plan, watching CI, fixing errors, and re-running. A customer quote on the website specifically calls out this value: "The most time-consuming part of managing infra teams is the iterative loop of running Terraform, watching CI, and cleaning up failed deploys. Terracotta short-circuits that loop."

The GitHub repo is associated with an organization called "enfraxyz," and the company previously launched a product called "OpsBerry AI" for identity sprawl — suggesting the team has prior product experience in the infrastructure security space.

---

## 5. Key Wedge and Differentiation

Terracotta's wedge is the combination of IaC-specific depth and PR-native delivery. Generic code review AI tools (GitHub Copilot, CodeRabbit, Sourcegraph Cody) can review Terraform syntax but lack IaC-specific reasoning about resource semantics, cost models, and cloud security posture. Purpose-built IaC security tools (Checkov, tfsec) run static analysis but cannot provide contextual, LLM-generated explanations and recommendations.

The PR-native delivery model is strategically important. By living in the pull request — the place where engineers already spend time reviewing code — Terracotta does not require workflow changes. There is no new portal to log into, no separate dashboard to check. The review appears where engineers already expect review feedback.

The explicit callout of "cross PR conflicts" — where two simultaneous infrastructure changes modify the same resource in incompatible ways — is a differentiated capability that point solutions do not address. This is a real problem in teams with multiple infrastructure engineers working in parallel.

---

## 6. Customer Profile

The ideal Terracotta customer is an engineering team that:

- Uses Terraform, OpenTofu, or CDK-TF to manage cloud infrastructure (AWS, GCP, or Azure).
- Has more than one person making infrastructure changes (the cross-PR conflict problem exists only in multi-engineer teams).
- Has experienced at least one painful IaC incident — a cost overrun, a security misconfiguration, or a failed deployment — that created organizational demand for better review processes.
- Has compliance requirements (SOC 2, ISO 27001, HIPAA) that demand documented infrastructure change control.

In practice, this maps to: Series A through Series C software companies with 10–200 engineers, platform engineering teams at larger enterprises, and DevOps-heavy consultancies managing infrastructure for multiple clients.

The three-person team at Terracotta suggests the current customer base is likely in the dozens rather than hundreds, with deals sourced through direct outreach and the YC network.

---

## 7. Business Model and Pricing

No pricing is publicly disclosed. In the developer tools space, infrastructure review tools typically use:

- **Per-seat SaaS:** Monthly or annual fee per engineer (or per IaC author) on the platform.
- **Per-repository pricing:** Monthly fee per connected repository, which scales naturally with organizational size.
- **Usage-based pricing:** Per PR reviewed or per analysis run, which aligns cost with actual usage and reduces friction for initial adoption.

A freemium or open-source tier is common in developer tools to drive bottom-up adoption — a single engineer can install Terracotta, find value, and then advocate for an enterprise purchase.

The GitHub repo (enfraxyz) and previous OpsBerry AI launch suggest the team has iterated on go-to-market and may have some lessons from the identity sprawl product's commercial trajectory.

---

## 8. Competitive Landscape

**Checkov / Bridgecrew (Prisma Cloud):** The most widely adopted open-source IaC security scanner, now owned by Palo Alto Networks. Excels at static rule-based security analysis but does not offer AI-generated contextual review or cost analysis.

**tfsec / Trivy:** Open-source alternatives to Checkov with similar rule-based security scanning capabilities.

**Infracost:** Purpose-built for cost estimation in Terraform PRs. Open-source with a commercial cloud offering. Solves the cost dimension only.

**Spacelift / Atlantis:** Terraform execution and state management platforms — complementary infrastructure that Terracotta could integrate with.

**Snyk Infrastructure as Code:** Snyk's extension of their application security scanning into IaC — a well-funded, well-known security platform with an existing enterprise sales motion and customer base.

**GitHub Copilot for Security / CodeRabbit:** General-purpose AI code review that can analyze Terraform but lacks IaC-specific semantic depth.

The competitive threat from Snyk is real — they have significant distribution into the developer security market and could expand their IaC product to cover the contextual AI review that Terracotta provides. The moat for Terracotta is speed of iteration and IaC-specific depth, which a broad platform player will be slower to match.

---

## 9. Expansion Path

**Kubernetes and Helm:** Kubernetes manifest review is the natural adjacency — the same pattern of infrastructure-as-YAML-code with high blast radius and complexity. Terracotta's website already mentions Kubernetes in its description.

**CDK and Pulumi:** Other IaC frameworks beyond Terraform/OpenTofu — as the IaC ecosystem fragments, supporting additional frameworks increases the addressable market.

**CI/CD pipeline integration:** Expanding from PR review to full pipeline governance — blocking deployments that fail security or cost thresholds, generating deployment risk reports, and creating audit trails for compliance.

**Drift detection:** Detecting when live cloud state has diverged from the IaC definition (due to manual console changes or automated system updates) — a chronic pain point for IaC teams that creates audit risk and deployment failures.

**Enterprise compliance reporting:** Generating compliance artifacts that map infrastructure changes to specific SOC 2, ISO 27001, or HIPAA controls — turning the PR review data into audit-ready documentation.

**Acqui-hire / M&A target:** Terracotta's specific combination of IaC expertise, security focus, and PR-native architecture makes it an attractive acquisition target for HashiCorp (now IBM), Snyk, Palo Alto Networks, or a cloud provider looking to add IaC governance to their developer platform.

---

## 10. What Is Missing from Public Data

- **Customer count and ARR:** No disclosed customers or revenue. The customer quotes on the website are not attributed to named companies, making it impossible to verify the customer base.
- **Previous product (OpsBerry AI):** The company launched "OpsBerry AI - Secure your identity sprawl" as a prior product. Understanding why the team pivoted from identity sprawl to IaC review — and what, if anything, carried over — is important context for evaluating founder-market fit and product judgment.
- **Technical architecture:** Whether Terracotta uses a proprietary model or is built on top of OpenAI, Anthropic, or other foundation models is not disclosed. The accuracy and reliability of the AI review at scale is unknown.
- **False positive rate:** The quality of an automated code review tool is heavily determined by its false positive rate — too many irrelevant alerts and engineers start ignoring the tool. No data on this is publicly available.
- **Garry Tan as GP:** Garry Tan's involvement as YC group partner is notable given his technical background (Palantir, YC, Posterous) — understanding how he is actively supporting the company beyond the standard YC program would be informative.

---

## 11. Founder Interview Questions

1. You previously launched OpsBerry AI for identity sprawl before pivoting to IaC PR review. What did you learn from OpsBerry — what worked, what failed, and why did you change direction?

2. How many paying customers do you have today, and what does your ARR look like? What is the average contract value and your sales cycle length?

3. Snyk already has an IaC security product with significant enterprise distribution. When you encounter Snyk in a competitive evaluation, what is your win rate and what are customers choosing you for specifically?

4. The accuracy of AI-generated code review is heavily dependent on false positive rates — too many irrelevant alerts destroy trust. What is your false positive rate in production, and how do you measure and manage it?

5. You describe catching "cross PR conflicts" as a capability — this is technically interesting and not offered by point solutions. How does this work technically, and how often does it catch a real issue in practice at your current customers?

6. Carlos has infrastructure and AWS Solutions Architect experience, Casey has design and sales experience. Who on the team has deep Terraform expertise from the practitioner side — writing and debugging complex Terraform configurations at scale?

7. Developer tools companies typically need bottom-up adoption to scale — individual engineers find value, then advocate for enterprise purchase. Do you have a free tier or open-source component, and what does your adoption funnel from free to paid look like?

8. Your website now says "Infrastructure change governance for Terraform, Kubernetes, and Terragrunt" — you have expanded beyond the original Terraform/OpenTofu framing. What drove the expansion to Kubernetes and Terragrunt, and are customers actually using those capabilities?

9. What is the unit economics of your business — what does it cost you per PR review (compute plus model inference) relative to what you charge, and how does that margin improve with scale?

10. IaC tooling decisions are often made by platform or DevOps teams, not individual developers. Who is your typical buyer in a sales process, and how long does it take from first contact to signed contract?
