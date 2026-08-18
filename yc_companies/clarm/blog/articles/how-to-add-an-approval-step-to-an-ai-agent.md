# How to Add an Approval Step to an AI Agent

**URL:** https://www.clarm.com/blog/articles/how-to-add-an-approval-step-to-an-ai-agent
**Description:** A named-owner checkpoint is what makes an AI agent safe for work that touches customers, money, or records. Here is how to add one: decide which outputs need sign-off, route them to the right approver, enforce the gate so it cannot be skipped, and log every decision.

---

### Decide which outputs need sign-off

Not every output needs a human. Draw the line at the side effect. Anything that reaches the outside world or a system of record needs approval: outbound emails, CRM writes, filed records, published content, money movement. Internal-only drafts that no one acts on without reading can take a lighter checkpoint. Map your agent’s outputs against that line before you configure anything.

### Route each output to the right approver

Send the draft to the person who should own the decision, with the full context attached: the draft itself, the sources it used, and what action will follow approval. A good owner checkpoint shows the approver enough to decide in seconds, and lets them edit before approving rather than only accept or reject. Route by output type, so suitability documents go to compliance and client emails go to the relationship owner.

### Enforce the gate so it cannot be skipped

This is the step people get wrong. If the approval gate is a per-workflow setting, someone will disable it under deadline pressure and the control is gone. Enforce it at the platform layer: let compliance designate which output types require sign-off, and make that binding so no individual workflow or operator can switch it off. A gate that can be turned off is not a gate.

### Log every decision

Record who approved what, when, and what the agent did next, in an append-only, exportable log. This is what lets a compliance team replay a decision and prove the control was in force. Build the logging into the same layer that enforces the gate, so coverage is complete rather than dependent on each workflow remembering to log.

### The payoff

Done this way, the approval step adds trust without adding much time. The approver reviews a pre-drafted, pre-cited output and approves in seconds, while the agent removes the hour of drafting and research behind it. A Swiss private bank uses exactly this for client briefing work: the agent drafts the note, suitability check, and follow-up from a voice memo, and the officer approves each. The work gets faster; the human stays in control.

### Where Clarm fits

On Clarm, the approval gate is an invariant in the substrate, enforced rather than optional, with every approval logged for replay. See why the gate is an invariant, the audit trail, or book a pilot discussion.
