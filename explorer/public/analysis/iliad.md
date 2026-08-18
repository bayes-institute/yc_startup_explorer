# Investment Memo: Iliad

**Batch:** W23 | **Stage:** Pre-Seed / Seed | **Location:** Pittsburgh, PA
**Date:** August 2026 | **Analyst:** VC Research Team

---

## 1. Executive Summary

Iliad is building a browser-based procedural material engine and editor for 3D environment
artists and ArchViz teams, with a key design principle: materials are stored in a format that
AI agents can read and edit directly. The company is a solo-founder operation (Matthew Turnshek)
in the YC W23 batch, based in Pittsburgh. The vision is compelling — procedural PBR (Physically
Based Rendering) materials are a critical bottleneck in 3D content creation, and making that
workflow AI-editable is a genuinely novel technical direction. However, as a solo founder with a
team of one, no job postings, and no disclosed traction, this is a very early, high-risk bet.
The addressable market in 3D content creation is real (gaming, ArchViz, film VFX), but it is
specialized, competitive, and served by deeply entrenched incumbents (Substance by Adobe, Quixel
by Epic). The investment case rests almost entirely on technical uniqueness and the AI-native
design philosophy.

---

## 2. Company Overview

| Attribute | Detail |
|---|---|
| Founded | 2022 |
| YC Batch | W23 |
| Status | Active |
| Team Size | 1 |
| Headquarters | Pittsburgh, PA |
| Website | iliad.ai |
| Key Investors | YC |
| YC Partner | Brad Flora |

Iliad is building a procedural material engine and editor that runs in the browser and is
designed to be readable and editable by AI agents. Target users are environment artists (game
development studios) and ArchViz (architectural visualization) teams who create, iterate, and
adapt PBR materials at scale.

---

## 3. Problem and Market Opportunity

**The Problem**

Creating high-quality PBR materials for 3D environments is expensive and time-consuming. A
single material requires multiple texture maps (albedo, normal, roughness, metallic, ambient
occlusion) that must be coherent, tileable, and physically accurate. Procedural material tools
(like Substance Designer) allow artists to create materials from mathematical nodes rather than
painting textures manually — enabling adjustment without redoing work. However, these tools are
complex, desktop-bound, not natively collaborative, and entirely opaque to AI systems.

**The AI-Native Angle**

The defining thesis: procedural materials stored in a format AI agents understand can be
adjusted, varied, or generated programmatically. An agent that understands the material graph
can change roughness, adjust scale, blend materials, or generate variants — dramatically
accelerating the artist workflow. This is architecturally distinct from raster texture generation
(Stable Diffusion outputs) which is opaque to agents.

**The Market**

The 3D content creation tools market is estimated at ~$3-4B globally. Game studios produce tens
of thousands of assets per title. ArchViz is high-value: architectural firms and real estate
developers pay premium prices for photorealistic renders. Adobe's $4.3B acquisition of Substance
(2019) and Epic's acquisition of Quixel (2019) validated material creation as enterprise software.
Browser-based 3D tools (Spline, Vectary) have demonstrated professional 3D workflows can move
to the browser.

---

## 4. Product and Technology

**Procedural Material Engine**

A procedural material system represents materials as a directed graph of mathematical operations
(noise functions, blend modes, transformations) rather than fixed textures. This enables:
non-destructive editing, infinite variation, resolution independence, and agent readability.

**Browser-Based Architecture**

Running a procedural material engine in the browser is technically challenging — these workloads
are GPU-intensive and have historically required desktop applications. Achieving this likely
involves WebGPU (the successor to WebGL for compute-intensive graphics workloads). If Iliad has
cracked this, it is a genuine technical moat: zero-install, cross-platform, collaborative.

**Agent-Editability**

The claim that materials are "easily readable and editable by agents" suggests a deliberate API
or structured representation design. If material graphs are serialized in a format LLMs can
meaningfully modify (semantic graph manipulation, not pixel editing), this is a differentiated
technical achievement.

**Reference-to-Material Workflow**

Artists upload a photo reference (a real stone wall, wood floor) and the system generates a
procedural material graph approximating it. Highest-value use case for ArchViz teams, powered by
AI image analysis feeding procedural parameter generation.

---

## 5. Business Model

For a tool targeting professional 3D artists and ArchViz studios, likely monetization:
- **Subscription SaaS:** Per-seat monthly/annual pricing (similar to Substance by Adobe)
- **Studio contracts:** Volume licensing for game development studios
- **Usage-based:** Pay-per-render or pay-per-export for high-volume workflows
- **Asset marketplace:** A curated library of premium procedural materials (Megascans model)

Chaos Group (V-Ray) and Lumion generate significant revenue from professional visualization
firms at premium price points — strong monetization precedent for this market.

---

## 6. Traction and Metrics

*Note: No traction data is publicly available.*

**Observable Signals**

- YC W23 acceptance — competitive quality filter
- Active company status as of 2026 — still operating 3+ years post-YC
- YC partner Brad Flora (experienced YC partner with design/tools background)

**Concerns**

- 0 job postings — no hiring, implying no revenue to fund growth
- Team of 1 — solo founder, no disclosed co-founder or early team
- No press coverage, no product launches listed, no public GitHub activity
- No customer references or case studies in available materials
- Pittsburgh location — not a hub for gaming or ArchViz; recruiting challenge

---

## 7. Team Assessment

| Name | Role | Background |
|---|---|---|
| Matthew Turnshek | Founder / CEO | "Founder and CEO of Iliad" (minimal disclosed background) |

This is the weakest dimension of the current investment case. Turnshek's background is not
disclosed in available materials. For a technical infrastructure product targeting professional
3D artists, deep knowledge of PBR rendering pipelines, procedural material systems, WebGPU, and
the needs of game development and ArchViz teams is required. The question of whether he comes
from game development, film VFX, computer graphics research, or architecture substantially
changes the product-market credibility assessment. Solo-founder status compounds the concern:
building a graphics-heavy SaaS product requires engineering, design, and go-to-market skills
that are difficult to execute simultaneously without a co-founder or early team.

---

## 8. Competitive Landscape

| Competitor | Positioning | Threat Level |
|---|---|---|
| Adobe Substance 3D Designer | Industry-standard procedural material tool, desktop | High |
| Adobe Substance 3D Assets | Material library and subscription ecosystem | High |
| Quixel Megascans (Epic Games) | Photogrammetry material library, free with Unreal | High |
| Spline | Browser-based 3D design (not materials-focused) | Low |
| AI-generated textures (Stable Diffusion) | Raster texture generation, not procedural | Medium |

Adobe Substance is the dominant incumbent — a startup that sold to Allegorithmic then Adobe for
$4.3B, deeply embedded in game development workflows worldwide. Competing requires a clear
differentiation story: browser-native (no install), AI-agent-editable, and faster iteration.
Epic Megascans/Quixel makes high-quality scan-based materials free to Unreal Engine users —
competing for the game studio market at the asset level.

---

## 9. Investment Thesis

**Bull Case (Narrow)**

The bull case rests on a specific technical bet: that procedural materials being AI-agent-readable
creates a new workflow that existing tools cannot support. As AI agents become embedded in 3D
production pipelines, a material system agents can natively manipulate becomes a forcing function
for pipeline adoption. The browser-native architecture is a real wedge: no installation,
real-time collaboration, web-accessible for client presentations (crucial for ArchViz). If
WebGPU rendering performance is genuinely competitive with desktop tools, this alone could drive
adoption.

**Bear Case (Dominant)**

A solo founder, no disclosed traction, no team, no open roles, and minimal background information
create significant uncertainty. In a market dominated by Adobe and Epic with massive resources,
a solo operator needs exceptional technical breakthrough and early enterprise validation to
survive. The lack of any customer evidence 3+ years post-YC is concerning.

---

## 10. Risks and Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| Adobe Substance dominance in studio pipelines | Very High | Browser-native, AI-agent-editable as real differentiators |
| Solo founder execution and hiring capacity | Very High | Requires co-founder or key early hire to de-risk |
| No visible traction after 3+ years | High | Need customer evidence before further investment |
| WebGPU performance vs. native GPU apps | Medium | WebGPU maturing rapidly; gap is closing |
| Narrow market (game/ArchViz artists) | Medium | Specialized but high-value; ACV can be large |
| Pittsburgh location and recruiting | Medium | Remote-first can mitigate; graphics talent is dispersed |

---

## 11. Key Questions for Founders

1. **Traction:** Any paying customers? How many, in which verticals, at what ACV? What does
   production use look like for a real ArchViz or game studio team?
2. **Technical foundation:** What is the rendering stack — WebGPU or WebGL? Performance
   benchmark vs. Substance Designer on equivalent hardware?
3. **Agent-editability specifics:** How is "agent-editable" implemented? Is there a structured
   graph format with an LLM-readable schema? Can you demonstrate an AI agent modifying a
   material in a meaningful workflow?
4. **Founder background:** What is your personal background in 3D graphics, game development,
   or ArchViz? What led you to this specific problem?
5. **Co-founder / team plans:** Do you plan to bring on a co-founder or technical co-lead?
   What are the next 2-3 hires, and how are you funding them?
6. **Adobe differentiation:** When a game studio or ArchViz firm evaluates Iliad vs. Substance
   3D, what is the conversation? Where do you win and where do you lose?
7. **Pipeline integration:** Does Iliad output to standard formats (Unreal Engine, Unity,
   Blender, Chaos V-Ray)? How deep is the export story?
8. **Reference-to-material workflow:** How does the feature work technically? Is it AI-driven,
   and how does quality compare to photogrammetry-based alternatives like Megascans?
9. **Business model:** What is the intended pricing and packaging? Have you tested price points
   with potential customers?
10. **3-year vision:** If Iliad succeeds, what does it look like in 2029 — standalone tool,
    platform with material marketplace, AI agent for 3D asset creation, or engine infrastructure?
