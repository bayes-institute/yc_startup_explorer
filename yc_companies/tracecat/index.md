# Tracecat | Open source SOAR for AI-native security teams

**URL:** https://tracecat.com
**Description:** Tracecat is the open source SOAR for AI-native security teams. Scale security work with agents, workflows, and cases you own.

---

## Open source security automation platform for teams and AI agents

### Tracecat helps AI-native security teams build agents and automate work.

Book a demo
Explore agent use-cases

### Scale your security workforce with agents you own.

Turn analysts into builders and builders into architects, so a team of 3 can do the work of 30.

Replace static workflows with custom agents →

### Everything you need to make security agents work.

Automate work across your security stack with agents you control and customize.

Learn about Tracecat agents →

### Turn prompts into deterministic workflows.

Enterprise connectors

500+ integrations across SIEM, EDR, MDM, IdP, and more.

Tracecat MCP

Connect your coding assistant to Tracecat. Turn prompts into workflows.

Limitless control flow

Run loops, if-conditions, parallel subflows, and scripts (Python, Bash, Ansible).

Human-in-the-loop agents

Run agents in workflows with explicit tool approvals.

Learn about Tracecat automations →

### Fully customizable case management with agents.

Reduce time-to-resolve with agents that collect evidence, summarize findings, and prepare the next action.

Explore Tracecat case management →

#### Shai-Hulud npm worm — @ctrl/tinycolor exposure across 3 endpoints

Code signing enforced
No
Impact scope
3 endpoints, 7 repos
Data exfiltration
Suspected — npm tokens
Containment complete
No

Internal advisory flagged @ctrl/tinycolor@4.1.2 as compromised by the Shai-Hulud worm. A GitHub API search found references in 7 repos. CrowdStrike Falcon flagged the npm install and post-install script execution on 3 developer workstations.

Detection details

GitHub advisory ingested at 14:08 UTC, Falcon detection at 14:42 UTC
34-minute detection delay
Initial exposure via transitive dependency in package-lock.json

Indicators of compromise

Malicious package: @ctrl/tinycolor@4.1.2
Post-install SHA: a1f2c3…d4e5
C2 callback: webhook.site/<redacted>
Affected endpoints: WS-042, WS-118, WS-203

Recommended actions: pin affected repos to clean versions, rotate npm + GitHub PAT tokens, isolate affected endpoints in Falcon, and audit GitHub Actions runners for token reuse.

### Drive Tracecat with your favorite coding assistant.

Define playbooks in natural language. Give everyone the power to automate security work through Tracecat MCP.

Read the Tracecat MCP docs →

### Explore examples of security agents and workflows.

Explore examples of real security work automated with agents and workflows. Each one starts with the tools your team already uses, adapts to your stack, and maps across every control in NIST CSF 2.0.

### Tracecat is mission ready.

Learn about the Enterprise Edition →

---
## Images

![Claude](images/01_claude.svg)
![Wealthsimple](images/02_ws.svg)
![Wealthsimple](images/03_ws.svg)
![Wealthsimple](images/04_ws.svg)
![Neo](images/05_neo.png)
![Neo](images/06_neo.png)
![Neo](images/07_neo.png)
![Wiz](images/08_wiz.svg)
