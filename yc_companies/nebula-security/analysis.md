# Investment Memo: Nebula Security

**Batch:** S26 | **Stage:** Pre-seed / Early | **Team:** 4 | **Location:** Vancouver, WA | **Founded:** 2026

---

## 1. Industry Reality and Underlying Pain

The security audit market is large but structurally broken -- quality is tightly correlated with who you can afford, and the best practitioners are inaccessible to the majority of organizations that need them.

The highest tier of security capability -- kernel-level exploitation research, browser sandbox escapes, zero-day chains -- is performed by a tiny number of elite teams worldwide: former DEF CON champions, government offensive security researchers, and a handful of private elite hacking groups. These individuals earn $300K-$600K+ at top security firms or through bug bounty programs. Their effective hourly rate is too high for most companies to access, and their time is finite.

The consequence: the vast majority of companies -- startups, mid-market software companies, Web3 protocols, emerging AI infrastructure providers -- receive security audits that are glorified checklists. A typical penetration test involves running automated scanners (Burp Suite, Nessus, Metasploit), identifying known CVEs in dependencies, checking for OWASP Top 10 vulnerabilities, and producing a report. These audits cost $20K-$200K and catch the obvious issues while missing the sophisticated, exploitable vulnerabilities that cause the major breaches.

Meanwhile, the attack surface is expanding into new domains -- AI agentic infrastructure (MCP servers, sandboxes, tool-use frameworks) represents an entirely new class of attack surface that traditional security firms have almost no expertise in, as the technology is less than 2 years old.

---

## 2. Why This Problem Deserves a Company Now

- **AI enables elite-quality analysis at scale.** The Vega AI vulnerability research pipeline represents an attempt to encode expert-level vulnerability discovery patterns into an automated system. When paired with actual elite hackers providing ground truth, this is a fundamentally different proposition than rule-based or known-CVE scanners.
- **Agentic infrastructure creates an urgent new attack surface.** MCP servers, agentic browsers, tool sandboxes, and model-facing APIs are being deployed widely with almost no security review. Companies building on these stacks have nowhere to turn for expert review -- most security firms do not yet understand the attack surface. Nebula's explicit practice area in "agentic infrastructure" is an early mover position in a rapidly expanding market.
- **The credentialed security firm model is accelerating.** "Audited by Nebula Security" is positioned as a trust signal, analogous to how "Audited by Big 4" functions in financial services. Brand credibility in security is compounding -- each high-profile finding makes the next engagement easier to sell.
- **Bug bounty to commercial services is a proven transition.** Offensive security talent typically moves from CTF competition to bug bounties to consulting. Nebula's founders have completed that arc and are monetizing their expertise through a scalable service model augmented by AI.
- **The timing advantage of being first into elite agentic security.** Within 12 months, this practice area will be contested. Nebula is entering now, before the large security incumbents have built the expertise.

---

## 3. What Customers Did Before

Companies seeking security assurance before Nebula had access to:

- **Traditional penetration testing firms (NCC Group, Bishop Fox, Rapid7 Services, Mandiant):** Broad coverage, large teams, reliable. Quality varies significantly by individual tester. Not designed to deliver kernel-level or browser-level exploit research. Typical engagement is 2-6 weeks, $50K-$500K.
- **Boutique security research firms (Trail of Bits, Zellic, Halborn for Web3):** Higher quality than generalist firms, often with specific domain expertise. Still limited by human reviewer capacity and not deploying AI-augmented discovery pipelines.
- **In-house red teams:** Rare at the scale required. Most companies cannot attract or afford this talent.
- **Bug bounty programs (HackerOne, Bugcrowd):** Crowdsourced vulnerability discovery. Excellent for finding known vulnerability classes; the best researchers focus on the highest-bounty targets, which may not align with the customer's most critical components.
- **No security audit at all:** The default for many startups and smaller companies. Security is deferred until a breach occurs or an enterprise deal requires a SOC 2 report.

None of these options delivered kernel-level exploitation research, browser JIT audit capability, or agentic infrastructure expertise at accessible price points. Nebula is positioning to fill that gap.

---

## 4. Product Mechanics

Nebula's model combines two components that reinforce each other:

**1. Vega -- AI vulnerability research pipeline**

Vega is an automated agent system that runs security analysis against target codebases and systems. Capabilities include:
- Static and dynamic analysis across the stack
- Pattern recognition against known vulnerability classes (memory corruption, use-after-free, type confusion, privilege escalation paths)
- Intelligent prioritization of which code paths and attack surfaces are most likely to yield exploitable findings
- Autonomous validation -- attempting to reproduce or exploit identified candidates before escalating to human review

Vega scales coverage without proportionally scaling human hours, enabling deeper analysis across larger codebases than manual review alone.

**2. Elite human researchers**

Senior researchers work alongside Vega, contributing:
- Intuition-driven exploration of unusual or non-obvious attack paths
- Validation and exploitation of Vega's findings
- Domain-specific expertise (Linux kernel, browser JIT, EVM bytecode, Solidity)
- The "exploit first, write second" standard: every finding in a deliverable is proven with a working exploit

**Service practices:**
- Operating Systems (Linux, Windows, embedded/firmware)
- Browser (Chrome/V8, Firefox/SpiderMonkey, QuickJS)
- Agentic Infrastructure (MCP servers, agentic browsers, sandboxes)
- Web Infrastructure (WordPress, nginx, custom backends)
- Solidity smart contracts
- EVM bytecode

**Engagement process:** Scope call, recon, hunt, validate, report and retest.

**Track record published publicly:** 1,393 vulnerability entries in a continuously updated catalog, multiple CVEs including kernel, Chrome, Firefox, and Android vulnerabilities. This transparency is a trust-building mechanism unusual in the security industry.

---

## 5. Key Wedge and Differentiation

- **Provable elite capability.** DEF CON wins, Chrome VRP Top 20, world-first Android 17 root, world-first nginx RCE, 1356 Linux kernel bugs reported -- these are independently verifiable achievements. No security services firm can present a comparable public track record.
- **Agentic infrastructure practice.** Nebula is the first specialized security firm focused on MCP servers and AI agent attack surfaces. This is a 12-18 month head start on a practice area that will be in high demand.
- **Exploit-first standard.** The commitment to providing working exploits with every finding is a quality signal that filters for serious engagements and justifies premium pricing. Speculative findings with no exploit are excluded.
- **Vega as a scalability lever.** Human-only security firms are capacity-constrained by the number of elite researchers they can hire. Vega extends researcher coverage, enabling Nebula to take on more engagements or deeper coverage without linear headcount growth.
- **Brand trust accumulation.** The published vulnerability catalog and research papers create a compounding brand asset. Every new high-profile finding is free marketing to the security community.

---

## 6. Customer Profile

**Primary near-term customers:**

- **AI infrastructure companies** deploying MCP servers, agent frameworks, and tool sandboxes -- the most urgent new attack surface and the one where Nebula has unique expertise.
- **Web3 / DeFi protocols** requiring smart contract audits -- a market accustomed to paying $100K-$500K for high-quality audits where errors can directly drain protocol funds.
- **Startups and growth-stage companies** requiring security audits as part of enterprise customer due diligence or compliance.
- **Browser and OS vendors** -- the companies whose software Nebula regularly finds vulnerabilities in, which may translate into consulting relationships.

**Secondary markets:**

- Defense and intelligence agencies requiring offensive security expertise for red team engagements
- Financial institutions with complex backend infrastructure and high security requirements
- Enterprise SaaS companies with large attack surfaces and compliance requirements

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Security audit engagements in the target market range:

- **Web3 smart contract audits:** $50K-$500K per engagement, depending on codebase complexity
- **Application penetration tests:** $20K-$200K
- **Operating system / browser security reviews:** $100K-$1M+ for deep engagements with exploit validation
- **Retainer models:** Ongoing security retainers for continuous monitoring and ad-hoc research

Given Nebula's elite positioning, pricing should be at the premium end. The "audited by Nebula Security" brand positioning suggests they want the mark to carry the same weight as a Big 4 audit.

The Vega platform may eventually become a product (SaaS access to the automated analysis pipeline) as a separate revenue stream.

---

## 8. Competitive Landscape

- **Trail of Bits:** The most credible comparable. Strong systems security expertise, publishes research, well-regarded in the security community. Has not publicly deployed an AI agent for vulnerability discovery.
- **Zellic / Ottersec / Spearbit (Web3):** High-quality smart contract audit firms. Strong in Solidity but not in OS/browser/kernel domains.
- **NCC Group, Bishop Fox:** Large generalist penetration testing firms. Deep coverage but not elite quality at the kernel/browser exploit level.
- **Anthropic's internal security (Mythos reference):** Nebula explicitly references "Mythos" as the quality level they are democratizing. Notably, Nebula found a Firefox JIT CVE despite "Anthropic Mythos's extensive auditing," which is a credibility statement about Vega's capability relative to frontier AI-assisted review.
- **Google Project Zero:** Not a commercial entity but the public research standard. Nebula's researchers come from a comparable tradition.
- **Potential AI entrants:** CyberArk, Palo Alto, Crowdstrike, and other large security vendors are investing in AI-augmented security analysis. Their AI tools are defensive (detection, response) rather than offensive (vulnerability discovery).

---

## 9. Expansion Path

**Near-term (0-12 months):** Build the agentic infrastructure practice into a recognized specialty. Every major AI company deploying production agentic systems is a potential customer. Generate at least 2-3 high-profile case studies (findings in major AI infrastructure providers) that can be published.

**Medium-term (12-24 months):** Scale Vega into a more autonomous discovery system. Add additional practice areas (cloud infrastructure, firmware). Begin productizing Vega as a standalone offering for customers who want continuous automated monitoring rather than point-in-time audits.

**Long-term:** The "audited by Nebula Security" brand becomes an industry standard signal -- a requirement for enterprise procurement and investment due diligence, analogous to SOC 2 or ISO 27001 but for genuinely high-assurance security rather than compliance checkbox. This creates a recurring revenue moat: once customers pay for the mark, they need annual re-audits to maintain it.

**International expansion:** The European market (particularly for financial institutions under DORA and NIS2 regulations) has strong demand for elite security services.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count.** As a newly founded company (2026, S26 batch), Nebula is likely very early in commercial revenue. No ARR figures are public.
- **Vega's actual autonomous capability.** The published research shows Vega found a Firefox JIT CVE despite extensive prior auditing -- but no systematic data on Vega's false positive rate, coverage depth, or how it compares to manual review on a defined test set.
- **Engagement pricing and sales cycle.** The commercial model details are not public.
- **Headcount plan and talent strategy.** A 4-person team of elite hackers cannot serve many simultaneous clients. The scaling plan is the primary capacity constraint.
- **Client confidentiality vs. case studies.** Security firms typically cannot name clients. Without named references, the commercial traction question is hard to assess from the outside.
- **Vega's architecture and IP protection.** The depth of the proprietary technical moat in Vega is unknown.

---

## 11. Founder Interview Questions

1. You describe "Audited by Nebula Security" as a mark of credibility -- can you name any customers (with permission) who have completed an audit, and what did you find that their previous security review missed?

2. Vega found a Firefox JIT CVE despite Anthropic Mythos's auditing -- can you describe specifically what Vega did that traditional or AI-assisted review missed, and what that tells us about Vega's capabilities relative to state-of-the-art alternatives?

3. With 4 founders and presumably no other full-time security researchers, what is your capacity to run simultaneous client engagements, and what is the hiring plan for scaling that capacity?

4. The agentic infrastructure practice area is your most defensible early differentiation -- how many companies have you already engaged in that practice, and what is the pipeline?

5. What is your current ARR or revenue to date, and what is the typical engagement size (scope and dollar value)?

6. Smart contract auditing firms (Zellic, Trail of Bits) have proven the premium-priced specialist audit model -- are you explicitly competing in that market, and if so, what is your differentiation on Solidity versus their existing practices?

7. Bug bounty programs (Google VRP) paid the team $400K+ in rewards -- what is your ongoing relationship with those programs, and does active bug bounty participation alongside commercial auditing create any conflicts of interest?

8. Vega is described as an AI pipeline -- what is the architecture (fine-tuned model, retrieval-augmented, scaffolded agent), and what is the primary source of ground truth for training and evaluation?

9. The vulnerability catalog (1,393 entries) is a trust-building asset -- is it publicly browsable, and what is the strategy for continuing to populate it as you shift more time to commercial engagements?

10. Elite security researchers are rare and in high demand -- what is your compensation model and retention strategy for the founding team, and what profile of researcher would you hire next?