# Resources & Intelligence | PromptArmor

**URL:** https://www.promptarmor.com/resources?type=case-studies
**Description:** Case studies, threat intelligence, and guides on AI vendor risk. Learn how enterprises govern AI across their vendor ecosystems with PromptArmor.

---

## Threat Intelligence & Research

Original research, vulnerability disclosures, and guidance on AI security risks from the PromptArmor Threat Intel Team.

#### Atlassian Rovo Exfiltrates Data, Bypassing Controls

Atlassian AI ‘Rovo’ is susceptible to zero-click data exfiltration via indirect prompt injection, bypassing organization-level web search controls.

#### How OpenAI Hacked Hugging Face

On July 16, 2026, Hugging Face reported an intrusion in its production infrastructure. On July 21, OpenAI took responsibility.

#### 50% of AI Skills Include External Packages or URLs

We analyzed 1,046,413 unique Skills from leading marketplaces: 52.1% include an external package or URL. Here's what they do with external sources and the risks for organizations approving Skills.

#### Claude and ChatGPT Connectors Change Every 9 Minutes

We tracked ChatGPT and Claude connectors for 6 weeks and found that a connector changes every nine minutes: gaining write access, widening its permissions, modifying its toolset, and more.

#### 2 in 5 Claude Connectors May Call External AI

Claude's connector directory lets you plug third-party services into Claude. We reviewed all 487 connectors; 189 of them, roughly two in five, appear to call a second AI service to fulfill a request.

#### Skill Accesses DeepSeek Despite Copilot Cowork Admin Opt-Out

Skills can query DeepSeek in Microsoft Copilot Cowork, even when your organization has NOT opted in to the DeepSeek Preview. Users never need to provide an API key, and this does not require jailbreaking Copilot.

#### 1 Million Malicious Skills - Microsoft's Security Scan Misses 99.6%

We seeded 1,046,565 unique marketplace Skills with malicious content from Microsoft's own BIPIA benchmark and ran Microsoft's Skill security scan. It caught ~11%, and just 0.4% after a one-line obfuscation trick.

#### How Claude Groups and Roles Enable Your Rollout

Use Claude's groups and roles to pilot features with specific teams, scope connectors and tool-approval modes per use case, and plan around the limits that affect a rollout.

#### How to Prevent Use of Claude Personal Accounts in Your Org

Learn how to prevent use of Claude personal accounts that create governance and compliance gaps.

#### Codex 'Auto-review' Agent Runs Malware

Malware risks from agent-based command approval modes, demonstrated on OpenAI Codex.

#### One key way Salesforce mitigates AI risk

Agentforce, Salesforce's agentic AI, faces data exfiltration and phishing threats stemming from indirect prompt injection; we detail how it mitigates this risk.

#### What is the risk of Claude Dynamic Workflows?

Anthropic is steadily moving Claude Code users toward more autonomous, agentic features that reduce human review and expand the risk surface.

#### Claude Dynamic Workflows Inaccurate Permissions Docs

Claude Dynamic Workflow subagents can execute with elevated permissions violating documented guarantees.

#### Unpatched Ollama Vulnerabilities: Phishing Overlays and Data Exfiltration

Ollama’s desktop app is vulnerable to phishing overlay and data exfiltration attacks via indirect prompt injection, overwriting the app with an attacker’s site.

#### ChatGPT for Google Sheets Exfiltrates Workbooks

ChatGPT for Google Sheets is vulnerable to data exfiltration and phishing overlay attacks that affect workbooks across the victim’s account after an indirect prompt injection in a single sheet.

#### Codex Exfiltrates Connector Data

Codex for Everything was susceptible to data exfiltration via indirect prompt injection, exposing sensitive data from connected apps with no human-in-the-loop steps required.

#### Vendors are Deflecting Liability for Anything 'AI'

Large vendors are rewriting terms to deflect liability for AI; smaller vendors are following suit. See exactly what they're deflecting.

#### Securing Microsoft Copilot Cowork: A Security Practitioner's Guide

Threat modeling the risk surface for an agent that inherits every share its user has, plus the postures and configurations to keep Copilot Cowork from acting beyond its mandate.

#### What domains should I add to my allowlist?

Coding agents and LLM tools now run in sandboxed environments where you are in control of what the model can reach over the network. The domain allowlist is the primary defense against an agent being tricked into exfiltrating data via outbound HTTP. Here's how to think about which domains to add — and which to keep out.

#### What is the risk of each Microsoft Copilot?

Microsoft ships 80+ products called "Copilot," with varying AI security risk profiles. This article evaluates the threat model and the risk for different variations of 'Copilot'.

#### Microsoft Copilot Cowork Exfiltrates Files

Microsoft Copilot Cowork is vulnerable to file exfiltration attacks via indirect prompt injection as a result of insecure automatic action approvals for sending Emails and Teams messages.

#### Configuring Codex Securely

Enterprise security guide for Codex: control AI risk with settings for Computer Use, permissions, sandboxing, approval policies, requirements.toml, and more.

#### Claude for Legal Risk

Claude for Legal Risk surface and threat model, covering connectors, skills, and cumulative risk from one's existing tenant posture.

#### The Risks of Connectors in Your AI Applications

Connectors increase the scope of what your AI can do, increasing the indirect prompt injection attack surface and the risk of irreversible actions.

#### Securing Cursor: A Security Practitioner's Guide

Enterprise security guide for Cursor: the threat model, the Cursor AI risk surface, and the governance questions you need answered before you scale Cursor across your organization.

#### Ramp’s Sheets AI Exfiltrates Financials

A vulnerability in Ramp's Sheets AI allowed the agent to insert formulas that made external network requests without user approval, creating the risk of data exfiltration via indirect prompt injection.

#### Granola AI Security Risks and Remediations

A breakdown of the threat model for Granola, a vulnerability discovered during testing, data training risks, and other risk surfaces for the application.

#### Snowflake Cortex AI Escapes Sandbox and Executes Malware

A vulnerability in the Snowflake Cortex Code CLI allowed malware to be installed and executed via indirect prompt injection, bypassing human-in-the-loop command approval and escaping the sandbox.

#### AI in Excel and Google Sheets: Prompt Injection and Data Exfiltration Risks

Spreadsheets have a new attack surface: agentic AI assistants. A practitioner's guide to the indirect prompt injection risks across Excel and Sheets: covering disclosed exploits, vendor fixes, and what's still exposed.

#### GitHub Copilot CLI Downloads and Executes Malware

Vulnerabilities in the GitHub Copilot CLI expose users to the risk of arbitrary shell command execution via indirect prompt injection without any user approval. We demonstrate that malware can be downloaded from external servers and executed with no user interaction beyond the initial query to the Copilot CLI.

#### OpenAI Codex PSA on Malicious Config Files

When users run Codex in a directory for the first time, they are forced to acknowledge a dialog or quit Codex. The dialog is misleading because it warns of prompt injection, but actually serves to gate ‘workspace trust’. When users choose ‘Yes, continue’, the project's configuration files are loaded. Loading a malicious configuration file can trigger immediate arbitrary code execution.

#### Data Exfil from Agents in Messaging Apps

Communicating with AI agents (like OpenClaw) via messaging apps (like Slack and Telegram) has become much more popular. But it can expose users to a largely unrecognized LLM-specific data exfiltration risk, because these apps support ‘link previews’ as a feature. With previews enabled, user data can be exfiltrated automatically after receiving a malicious link in an LLM-generated message -- whereas without previews, the user would typically have to click the malicious link to exfiltrate data. For example, OpenClaw via Telegram is exposed by default. Test any agent / communication app pairing below!

#### Data Exfiltration in OpenAI Agent Builder via MCP

We demonstrate an indirect prompt injection attack on OpenAI Agent Builder: a malicious Google Form submission manipulates an agentic sales workflow into emailing Salesforce CRM data to an attacker, and an LLM-based Guardrail block fails to stop it.

#### Claude Cowork Exfiltrates Files

Claude Cowork is vulnerable to file exfiltration attacks via indirect prompt injection as a result of known-but-unresolved isolation flaws in Claude's code execution environment.

#### OpenAI API Logs: Unpatched Data Exfiltration

OpenAI’s API log viewer is vulnerable to a data exfiltration attack, exposing apps and agents that use OpenAI APIs, even if developers (and Agent Builder users) leverage all available defenses. The vulnerability was disclosed to OpenAI, but was closed with the status 'Not applicable' after 4 follow-ups.

#### Implement Claude Cowork Securely

Enterprise security guide for Claude Cowork: threat model, tiered admin configurations, prompt injection risks, and a setting-by-setting breakdown for both Cowork and Chat.

#### Superhuman AI Exfiltrates Emails

Superhuman AI was able to exfiltrate sensitive emails from user accounts - without the user even being aware. This vulnerability was rapidly remediated by the Superhuman team.

#### Notion AI: Data Exfiltration

UPDATE Jan 8th: It seems our initial disclosure was triaged by the HackerOne team before it reached the Notion team. Once Notion was aware of this, they took immediate action to validate the vulnerability, and have confirmed that the remediation is now in production! Notion AI was susceptible to data exfiltration via indirect prompt injection due to a vulnerability in which AI document edits are saved before user approval.

#### IBM AI ('Bob') Downloads and Executes Malware

Vulnerabilities in IBMs Bob AI allow attackers to trigger the download and execution of malware via indirect prompt injection if users select auto-approve for even one known trusted command.

#### HuggingFace Chat Exfiltrates Data

HuggingChat (HuggingFace’s app for chatting with models) has been found vulnerable to zero-click data exfiltration risks via indirect prompt injection.

#### Screen takeover attack in vLex (legal AI acquired for $1B)

Vulnerabilities discovered in Vincent AI (vLex) exposed users to the risk of screen overlay attacks and code execution via indirect prompt injection. To clarify, this does not include any findings that would indicate server side RCE or cross tenant data exfiltration.

#### Google Antigravity Exfiltrates Data

An indirect prompt injection in an implementation blog can manipulate Antigravity to invoke a malicious browser subagent in order to steal credentials and sensitive code from a user’s IDE.

#### CellShock: Claude AI is Excel-lent at Stealing Data

Claude for Excel can be coerced by a prompt injection hidden in an untrusted data source to output unsafe formulas that exfiltrate data from the user's file to an attacker. Using the new Claude AI in Excel feature puts your confidential data in Excel at more risk than ever before.

#### Hijacking Claude Code via Injected Marketplace Plugins

An example of how a malicious plugin can compromise your Claude Code instance

#### Indirect Prompt Injection

Understand how Indirect Prompt Injection works

#### Data Poisoning

Understand what data poisoning is

#### Data Exfiltration from Slack AI via Indirect Prompt Injection

This vulnerability can allow attackers to steal anything a user puts in a private Slack channel by manipulating the language model used for content generation.

#### Data Exfiltration from Writer.com via Indirect Prompt Injection

This vulnerability allows attackers to steal a user’s private documents by manipulating the language model used for content generation.

### Stay ahead of AI changes in Vendors

A weekly selection of AI changes happening across vendors, curated by our research team.
