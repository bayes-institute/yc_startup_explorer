# Investment Memo: Silogy

**Batch:** W24 | **Stage:** Seed | **Location:** New York City, NY | **Team:** 3
**YC Partner:** Brad Flora | **Website:** silogy.io

---

## 1. Executive Summary

Silogy is building Viv, an AI-powered debug agent for chip designers. The product takes a failing hardware test case and autonomously analyzes RTL code, testbenches, simulation logs, and multi-gigabyte waveform files to produce a root-cause bug report in minutes, work that today takes senior verification engineers hours or days. The company targets the Electronic Design Automation (EDA) and semiconductor verification market, an industry where tooling has barely evolved in two decades. With a lean founding team and a sharply focused initial product, Silogy represents a high-conviction seed-stage bet on AI transforming a deeply painful, high-value engineering workflow.

---

## 2. Problem

Hardware verification, confirming that a chip design behaves as intended before silicon is manufactured, consumes an estimated 60-70% of total chip development effort. When a simulation test fails, an engineer must manually wade through gigabytes of waveform data, cross-reference RTL code against hardware specs, and reason across multiple abstraction layers to isolate the bug. This is slow (hours to days per defect), requires scarce domain expertise, and scales poorly as design complexity grows.

Existing EDA tools (Synopsys VCS, Cadence Xcelium) excel at running simulations but offer almost no intelligent assistance with the debug phase. The engineer is left staring at waveforms and logs with no automated guidance. This is a productivity crisis as chip complexity outpaces headcount growth.

---

## 3. Solution and Product

Viv is a self-contained AI debug agent installed via a single curl command. The engineer provides failing test artifacts and Viv autonomously investigates:

- Reads and reasons over RTL source code (SystemVerilog, Verilog) with slang-server integration for code intelligence
- Parses simulation logs across multiple tool formats
- Queries multi-gigabyte waveform files (FST, VCD, FSDB) via a purpose-built waveform server (Rascal) without loading the entire file into memory
- Cross-references a vision-LLM-ingested spec knowledge store that persists across sessions
- Produces a structured bug report with root cause, fix steps, and optional diff patch

Key workflow capabilities:

- **viv submit:** single-test debug, typically completes in minutes
- **viv swarm:** spawns 3-5 parallel investigator agents across competing hypotheses, then synthesizes a unified report
- **viv triage:** processes an entire regression suite, clusters failures by root cause, ranks by impact in headless mode
- **/fix and /fix-patch:** applies or stages suggested code edits directly into source files
- **CI/CD headless mode:** emits Markdown to stdout when stdin is not a TTY, enabling zero-config pipeline integration

The product runs entirely on-premise: no design data leaves customer infrastructure. Viv is LLM-agnostic (OpenAI, Claude, Llama, any vLLM endpoint). MCP server support enables external data sources (Confluence, Notion, Jira) to be incorporated into debug context.

---

## 4. Market Opportunity

The global EDA software market is approximately $12-15B annually and dominated by Synopsys, Cadence, and Siemens EDA. Verification tools represent the largest segment. However, incumbent tools are largely simulation runners and waveform viewers — they sell compute time and licenses, not intelligence.

The addressable opportunity sits at the intersection of EDA and the emerging AI-for-engineering-tools category. Every company designing custom silicon — hyperscalers (Apple, Google, Amazon, Meta), semiconductor companies (NVIDIA, Qualcomm, AMD), and AI chip startups — employs large verification teams. A conservative estimate: 100,000+ professional verification engineers globally at $150-250K fully-loaded cost suggests a multi-billion-dollar labor market where modest automation creates enormous willingness-to-pay. Pricing at $50-100K per year per enterprise team represents a fraction of one headcount saved.

---

## 5. Business Model and Monetization

Viv requires a per-machine license (node-locked) or floating license for team deployments — a subscription model with direct enterprise sales. Deals will likely be six-figure annual contracts given chip company procurement processes.

The LLM costs are externalized: customers bring their own API key or internal model server, dramatically reducing cost-of-goods-sold. This is an elegant structural advantage over SaaS AI tools where inference costs are borne by the vendor.

Expansion vectors: per-seat vs. team licenses, premium support, floating license pools for CI/CD farms.

---

## 6. Traction and Validation

Specific revenue is not publicly disclosed. However, product sophistication implies active customer deployments: the documentation covers fixed and floating license types (implying enterprise customers with many seats), Synopsys VCS filelist support (Fortune 500 semiconductor customers), FSDB waveform support via Synopsys Verdi (only relevant in Tier 1 chip shops), and a Docker/Podman deployment guide for air-gapped environments. The existence of dedicated onboarding paths (one-on-one help from a Silogy point of contact) implies paid enterprise relationships rather than self-serve trials.

---

## 7. Team

**Kay Li (CEO/Co-Founder)** — Math major who became passionate about chips during 8 years at Hudson River Trading, a firm whose engineering culture operates at semiconductor-level performance. HRT is among the most sophisticated consumers of FPGA and custom silicon globally. Kay brings financial discipline, quantitative rigor, and domain credibility.

**Paul Kim (CTO/Co-Founder)** — Software engineering background spanning Cloudflare (large-scale systems), Sense Talent Labs (applied ML), and United Auto Workers. The technical depth of Viv, including custom waveform servers, vision-LLM PDF ingestion, multi-agent swarm architecture, and MCP integration, reflects strong engineering leadership.

Assessment: A non-obvious founding team — not ex-Synopsys or ex-ARM. The HRT background gives Kay genuine credibility with chip engineers and the business discipline to sell into enterprise. Team leanness (3 total) requires efficient execution. The key question is enterprise sales capability as they scale.

---

## 8. Competitive Landscape

**Incumbent EDA vendors (Synopsys, Cadence, Siemens EDA):** Massive distribution but notoriously slow to innovate. Their AI features to date are largely co-pilot features within existing waveform viewers, not autonomous debug agents.

**General-purpose AI coding tools (GitHub Copilot, Cursor, Claude Code):** No domain-specific EDA knowledge, cannot read waveform files, cannot reason across hardware simulation artifacts. Complements, not substitutes.

**Emerging AI EDA startups:** A handful attack adjacent problems (RTL generation, PPA optimization, formal verification). The Viv focus on debug is distinct and defensible.

**Moat:** The knowledge store (persistent cross-session memory of spec locations, block-to-spec mappings) creates a compounding learning loop. Proprietary waveform analysis infrastructure (Rascal) is a technical barrier that takes years to replicate.

---

## 9. Key Risks

**Team size:** 3 people is very thin for enterprise sales cycles in the semiconductor industry.

**Sales motion:** Chip companies have deeply entrenched EDA vendor relationships and lengthy procurement processes. A new AI debug category has no existing budget line.

**On-premise deployment complexity:** Linux x64, glibc 2.28+, Synopsys library paths, and floating license servers create real deployment friction.

**LLM dependency:** Viv quality is bounded by the underlying model reasoning capability on hardware verification tasks.

**EDA incumbent response:** Synopsys and Cadence have the R&D budgets to build or acquire competing products and bundle them into existing agreements.

**Market timing:** Chip design cycles are 1-3 years. Enterprise adoption of new tools mid-project is rare; sales cycles are measured in quarters.

---

## 10. Investment Thesis

Silogy attacks a genuine, high-value pain point in a market systematically underserved by AI tooling. The verification debug workflow is quantifiably expensive, the labor market for skilled verification engineers is tight, and LLM capability has finally made autonomous multi-step reasoning over complex codebases tractable.

The product demonstrates serious technical depth: proprietary waveform analysis infrastructure, vision-LLM PDF spec ingestion, multi-agent swarm architecture, on-premise deployment, and CI/CD integration. This is not a thin wrapper around an LLM API. The on-premise, BYO-key model is architecturally well-suited to enterprise semiconductor customers.

The non-traditional founding background (HRT + Cloudflare) is a risk and a differentiator. The HRT experience gives Kay Li the ability to speak credibly to chip engineers and apply rigorous analytical discipline. Company survival in a tough YC batch to active status suggests real customer pull. At the seed stage, the bet is on whether the team can navigate enterprise chip company sales cycles and whether EDA incumbents prove as slow as they historically have been.

---

## 11. Recommendation

**Lean In — Conditional on Traction Data**

Silogy merits a serious look for seed investment. The product is technically compelling, the pain point is real, and the go-to-market strategy (on-premise, BYO LLM, enterprise license) is correctly calibrated for the semiconductor market. Before committing, diligence should establish ARR or paid pilot count, the stage of existing customer engagements, and the plan to hire enterprise sales. Three to five paying enterprise pilots at $50K+ each would make this a strong seed investment.

---

## 10 Founder Questions

1. **What is current ARR and how many distinct enterprise accounts are paying? What does the average contract look like in terms of seat count and annual value?**

2. **Who is the champion inside chip companies, verification engineers, engineering managers, or CTOs? How are deals being sourced today?**

3. **The on-premise deployment model creates support overhead. How are you managing deployment support with a 3-person team, and what does the P50 time-to-production look like for a new customer?**

4. **EDA incumbents are investing in AI features. Have any customers expressed that incumbent AI tools are good enough, or are they under pressure to consolidate tooling with existing vendors?**

5. **Viv quality depends on underlying LLM reasoning capability on hardware. Have you fine-tuned or done domain-specific training on verification data, and what is the strategy if open-weight models close the gap?**

6. **The knowledge store creates a learning moat per customer. Are customers open to any form of anonymized cross-customer learning, or is all learning strictly siloed per deployment?**

7. **What is the hardest technical problem not yet solved, whether waveform analysis scale, multi-block reasoning across large SoC designs, or something else?**

8. **FSDB support implies Synopsys Verdi installations. How do you handle environments using Cadence Simvision or Mentor Questa, and does the choice of simulation tool affect Viv capabilities?**

9. **You require Linux x64 with glibc 2.28+. Many chip companies run legacy RHEL environments. What is the blocklist of environments Viv cannot currently support?**

10. **What does the 18-month roadmap look like — more Viv features (AI-assisted testbench generation, formal verification), adjacent workflows (RTL linting, power analysis), or geographic expansion into TSMC-ecosystem Asia customers?**
