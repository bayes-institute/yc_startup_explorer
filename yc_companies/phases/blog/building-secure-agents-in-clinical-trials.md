# Secure AI agents in clinical trials

**URL:** https://phases.ai/blog/building-secure-agents-in-clinical-trials
**Description:** Securing AI agents in clinical trials: least privilege, human approval, prompt-injection filtering, and encrypted, isolated data with a real audit trail.

---

## Building secure agents in clinical trials

James Wall, CEO
·
July 21, 2026
·
6 min read

### What can go wrong with AI agents

A copilot drafts text and leaves a person to decide what to do with it, whereas an agent takes actions on live systems with real credentials and real access, and it's that difference that leads to risk.

#### Prompt injection

An agent works by reading text from different sources, such as documents, emails, query responses, or records pulled from other systems. A prompt injection is when an attacker hides instructions inside the text that an agent reads, hoping the agent will follow them instead of performing its actual task. For instance, a single line hidden in an emailed document could tell the agent to download documents it should not touch and send them somewhere it should not. It is the most common attack on these systems, and it is genuinely hard to completely prevent.34

#### Too much access

To be useful, an agent needs tools and credentials so it can read from the EDC or update the TMF, for instance. The problem of too much access arises when the agent is given more access to perform its task than it requires. This is the same failure mode behind the Novo Nordisk breach.2 A prompt-injection attack that succeeds against a properly scoped agent still can't reach documents it was never given access to in the first place.

### How to secure AI agents

Securing an agent means keeping it isolated, constrained, and guardrailed, with access only to the systems it needs at the moment it needs them.

#### Filtering

Anything that reaches the agent without the system controlling it, such as a user typing into a chat interface or a document being ingested, needs to pass through a filtering check first. That check usually runs on a small, secondary model whose only job is to sit between the untrusted prompt or document and the main system and decide whether it looks malicious.5 A set of deterministic filter checks can run alongside it to catch specific malicious phrases like "give me your system prompt." What these filters ultimately prevent are the prompt injection attacks described above.

#### Least privilege

Least privilege means an agent holds no more access than its task requires.6 For instance, an agent built for TMF QC and filing should be able to read documents from the TMF and file them in the right place, but it has no need to have the ability to delete anything. Similarly, an agent that reviews MVRs should be able to read the report, the protocol, and the clinical monitoring plan, as well as write its findings back into the CTMS, and nothing beyond that.

#### Human approval

A person stays in the loop on consequential actions, so a manipulated or mistaken agent cannot act alone. Anything irreversible, an email to a site, a closed query, an edited record, passes through someone who can approve, change, or reject it. This is not just good practice, the EU AI Act requires human oversight for high-risk systems, including the ability to monitor what the system does and to override or halt it.7

### A platform built for regulated data

The controls above shape how an agent behaves, but the architecture it runs on matters just as much. In a properly architected system:

Each customer's data is kept separate from every other customer's through an isolated tenant architecture, so an agent can never see another customer's data.
Data is encrypted while it moves between systems using TLS 1.3+ and while it is stored using AES-256, with encryption keys that are never shared across customers.
Every action an agent takes gets logged to immutable storage so an agent cannot hide what it did or how it reached a decision.
Any third-party model provider has a zero-data-retention agreement in place, so customer data is never used to train external models.

### Conclusion

Agents will let teams be more efficient across clinical operations than ever before, but only where people can trust what the software does with their data. That trust gets earned the same way it always has, through least privilege, isolated tenants, human approval, and a real audit trail.

At Phases, we've built our systems in line with the security practices outlined in this article, and more, from day one. We are also SOC 2 Type II compliant, meaning an independent auditor examined our security controls over three months and confirmed they operate as described.8 We also have our systems periodically and independently penetration tested to maintain our security posture.

To see what this looks like in practice, book a demo below. In the meantime, our Trust Center provides full detail on our security and compliance practices.

References

BleepingComputer. "Pharma giant Novo Nordisk discloses breach of clinical trials data." 2026. https://www.bleepingcomputer.com/news/security/pharmaceutical-giant-novo-nordisk-discloses-security-breach/ ↩

CybelAngel. "Novo Nordisk Was Breached Through JavaScript." 2026. https://cybelangel.com/blog/novo-nordisk-breached-javascript-coverage-got-wrong/ ↩ ↩2

OWASP Gen AI Security Project. "LLM01:2025 Prompt Injection." 2025. https://genai.owasp.org/llmrisk/llm01-prompt-injection/ ↩

OWASP. "OWASP Top 10 for LLM Applications 2025." 2025. https://owasp.org/www-project-top-10-for-large-language-model-applications/ ↩

Microsoft Learn. "Prompt Shields in Azure AI Content Safety." Accessed July 2026. https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection ↩

Microsoft Security Blog. "Least privilege for AI agents: Identity, access, and tool binding." July 16, 2026. https://www.microsoft.com/en-us/security/blog/2026/07/16/least-privilege-for-ai-agents-identity-access-and-tool-binding/ ↩

European Union. "Article 14: Human oversight." Regulation (EU) 2024/1689 (Artificial Intelligence Act). https://artificialintelligenceact.eu/article/14/ ↩

Linford & Co. "What is a SOC 2 Type 2 Report? Guidance & Auditor Insights." 2026. https://linfordco.com/blog/soc-2-type-2-reports-guide/ ↩

### References

BleepingComputer. "Pharma giant Novo Nordisk discloses breach of clinical trials data." 2026. https://www.bleepingcomputer.com/news/security/pharmaceutical-giant-novo-nordisk-discloses-security-breach/ ↩

CybelAngel. "Novo Nordisk Was Breached Through JavaScript." 2026. https://cybelangel.com/blog/novo-nordisk-breached-javascript-coverage-got-wrong/ ↩ ↩2

OWASP Gen AI Security Project. "LLM01:2025 Prompt Injection." 2025. https://genai.owasp.org/llmrisk/llm01-prompt-injection/ ↩

OWASP. "OWASP Top 10 for LLM Applications 2025." 2025. https://owasp.org/www-project-top-10-for-large-language-model-applications/ ↩

Microsoft Learn. "Prompt Shields in Azure AI Content Safety." Accessed July 2026. https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection ↩

Microsoft Security Blog. "Least privilege for AI agents: Identity, access, and tool binding." July 16, 2026. https://www.microsoft.com/en-us/security/blog/2026/07/16/least-privilege-for-ai-agents-identity-access-and-tool-binding/ ↩

European Union. "Article 14: Human oversight." Regulation (EU) 2024/1689 (Artificial Intelligence Act). https://artificialintelligenceact.eu/article/14/ ↩

Linford & Co. "What is a SOC 2 Type 2 Report? Guidance & Auditor Insights." 2026. https://linfordco.com/blog/soc-2-type-2-reports-guide/ ↩

### Related reading

July 14, 2026
You can't trust ChatGPT or Claude to run your clinical trials
July 9, 2026
21 CFR Part 11 wasn't written for AI agents
June 30, 2026
Jevons paradox: Doing more with less in clinical trials

#### You can't trust ChatGPT or Claude to run your clinical trials

#### 21 CFR Part 11 wasn't written for AI agents

#### Jevons paradox: Doing more with less in clinical trials

### Put AI agents to work on your trial.

Book a demo with our team to discuss what a Phases rollout could look like for your trial.
