# Investment Memo: Palmier
**Batch:** S24 | **Stage:** Early | **Category:** AI Video Editing / Creative Tools
**Team:** 2 | **Location:** San Francisco | **Website:** palmier.io

---

## 1. Industry Reality and Underlying Pain

The video production stack has a structural split that nobody has solved cleanly. On one side sit professional non-linear editors (Premiere Pro, DaVinci Resolve, Final Cut Pro) built for humans performing precise frame-level control, with no native AI generation. On the other side sit AI video generation platforms (Runway, Kling, Pika, Higgsfield, Artlist) built around web-based generation UIs that produce clips but have no real editing timeline. Creators working with AI-generated footage are forced into a tedious loop: prompt on one platform, download the clip, import into a separate editor, reassemble manually, and repeat for every iteration. This is particularly acute for the growing cohort of founders, marketers, and content creators who want cinematic AI-produced video but lack the budget for full production teams or the patience for traditional editing workflows.

The problem compounds as AI generation improves. Better generation models produce more usable raw footage, which means more editing is required to shape that footage into a coherent narrative -- increasing friction at exactly the moment when demand is rising. The editing bottleneck becomes more painful as the generation ceiling rises.

---

## 2. Why This Problem Deserves a Company Now

Three converging forces make this moment the right one. First, AI video generation quality crossed a threshold around 2024-2025 where generated clips became usable in professional contexts without being immediately identifiable as synthetic. Second, the Model Context Protocol (MCP) emerged as an open standard that allows AI agents to interact with external applications programmatically, enabling a new category of agent-operable creative tools. Third, the target customer segment (startup founders, growth marketers, indie content creators) is now comfortable using AI tools end-to-end, removing adoption friction that would have existed in prior cycles.

Palmier specifically positions its MCP integration as a core differentiator, not an afterthought. Any agent (Claude, Codex, custom pipelines) can issue instructions to the Palmier timeline: generate a shot, trim a clip, reorder segments. This is a genuinely novel capability that no existing NLE offers.

---

## 3. What Customers Did Before

Before Palmier, the workflow was fragmented across at least three separate tools:

- **Generation:** Runway, Kling, Pika, Higgsfield, or Stable Diffusion-based tools accessed via browser
- **Editing:** Premiere Pro, DaVinci Resolve, Final Cut Pro, or CapCut for assembling clips
- **Asset management:** Manual downloads, file naming, folder organization

For YC founders producing launch videos, the prior approach was to hire a production agency (expensive, slow), piece it together personally across these tools (time-consuming, technically demanding), or use a simplified tool like CapCut that sacrifices professional output quality. Palmier validated its own alternative by producing 15+ cinematic launch videos for YC companies using its own product -- a compelling proof of concept that doubles as a customer reference library.

---

## 4. Product Mechanics

Palmier Pro is a native macOS application (requiring macOS 26 Tahoe or later) that integrates video generation natively into a professional multi-track timeline editor. Core product surfaces include:

- **Timeline editor:** Multi-track support for video, audio, images, and text. Standard NLE operations (trim, split, speed adjustment, opacity, transform) work on both imported footage and AI-generated clips on the same timeline.
- **Inline generation:** Generate images, video, and audio directly from the media panel without leaving the editor. Supports multiple models, first-frame/last-frame control for precise shot bookending, and reference image input for style consistency.
- **AI assistant (Palmier chat):** Natural language interface for describing shots or edits. Supports @ references to specific images for look/style matching. Can generate assets and place them on the timeline.
- **MCP integration:** Via MCP, external agents can generate media, trim/split/reorder clips, and adjust AI-generated clip prompts -- full programmatic access to the project timeline. One-click install for Cursor, Codex, Claude Code, and Claude Desktop.
- **Export:** MP4 (H.264, H.265, ProRes) and NLE XML for round-tripping to Premiere Pro and DaVinci Resolve.

**Pricing:** The editor and MCP are free. Credits are purchased for AI generation usage -- a freemium/usage-based model that minimizes adoption friction and monetizes on engagement depth.

---

## 5. Key Wedge and Differentiation

The primary differentiation is the MCP-native architecture. Palmier built the editor from the ground up with the assumption that agents are first-class users of the timeline. No incumbent (Premiere, DaVinci, CapCut) has this, and adding it retroactively to mature codebases would be architecturally difficult. This creates a temporary moat against incumbents, though not against purpose-built competitors.

The secondary wedge is the self-validating portfolio: 15+ YC launch videos produced with the tool constitute both proof-of-concept and a sales asset. Founders trust founders -- seeing actual YC launch videos made with the tool is more persuasive to the core early adopter segment than any demo.

The open-source release of Palmier Pro builds developer trust and creates community distribution that pure-SaaS competitors cannot easily replicate.

---

## 6. Customer Profile

**Primary early adopter:** YC and early-stage startup founders producing launch videos, announcement content, and marketing assets without dedicated production teams. They are technically comfortable, cost-sensitive, and have urgent timelines around demo days and product launches.

**Secondary segment:** Independent content creators, social media managers, and growth marketers at small-to-mid-size companies who produce regular video content and want to incorporate AI generation without switching workflows entirely.

**Potential enterprise path:** Creative agencies, video production studios, and marketing departments at larger companies -- particularly those already using Claude or Codex in their workflows who would benefit from agent-driven video automation.

The macOS 26 requirement significantly narrows the current addressable audience and implies a heavily early-adopter skew that limits near-term scale.

---

## 7. Business Model and Pricing

**Current model:** Free editor and free MCP access; credits purchased for AI generation. This mirrors how Figma initially grew: free tool with paid consumption layered on top.

**Revenue mechanics:** Credits are consumed when generating images, video, or audio. Revenue scales with usage intensity, which correlates with customer engagement and project volume.

**Expansion potential:** Team and enterprise plans are referenced but not yet launched. This is the natural path to higher ACV -- shared credit pools and collaboration features for agencies and production teams.

**Model risk:** Open-source release of the editor means the core product is permanently free and forkable. Revenue dependency on generation credits creates exposure to model provider pricing changes and competition from generation platforms that may build their own editors.

---

## 8. Competitive Landscape

| Competitor | Core Offering | Gap Palmier Fills |
|---|---|---|
| Runway | AI video generation with basic web editor | No professional timeline, no MCP, cloud-only |
| Kling / Pika / Higgsfield | AI generation platforms | No editing timeline at all |
| Premiere Pro / DaVinci Resolve | Professional NLEs | No native AI generation, no agent interface |
| CapCut | Consumer editor with AI features | No professional output quality, no MCP |
| Artlist | Stock footage plus AI tools | Generation-only, no editor |

The realistic competitive risk is not incumbents but well-funded AI-native video startups (Runway in particular) choosing to build or acquire a proper NLE. Runway has the resources and has been moving toward desktop applications. The window for Palmier to establish itself before a better-funded competitor replicates the core capability is probably 12-18 months.

---

## 9. Expansion Path

**Near-term:** Build team collaboration features and enterprise plans to increase ACV. Expand MCP documentation and integrations to make Palmier the default video tool for AI coding agents.

**Medium-term:** Expand to Windows (currently macOS-only -- a large addressable market currently unreachable). Add API access for generation workflows that do not require the desktop editor, creating a second revenue stream.

**Long-term:** Become the standard file format and API layer for AI-generated video projects, analogous to how Adobe file formats became industry standards. The NLE XML export to Premiere/DaVinci positions Palmier as complementary to rather than competing with professional post-production workflows.

---

## 10. What Is Missing from Public Data

- No MRR, ARR, or active user count data is publicly available. No visibility into credit purchase volume.
- Unclear which AI generation model providers are integrated and at what API cost basis -- gross margins on credits are unknown.
- No data on macOS 26 adoption rate among target customers, making it hard to assess near-term TAM constraints.
- Unknown whether the 15 YC companies whose launch videos Palmier produced converted to ongoing paying customers.
- Competitive intelligence on Runway desktop capabilities is limited from public sources.

---

## 11. Founder Interview Questions

1. You require macOS 26 Tahoe as a minimum -- what percentage of your current users are actually running that OS, and what is your platform expansion plan without fragmenting the development effort?
2. The editor is open-source and free. What stops a well-resourced competitor like Runway or Adobe from forking your codebase and shipping the same MCP integration with their existing generation models and distribution?
3. Walk me through the unit economics of a credit purchase -- what is your gross margin after paying the underlying model API costs, and how does that evolve as you scale volume?
4. Of the 15 YC companies whose launch videos you produced, how many became paying customers for ongoing production work versus one-time engagements?
5. MCP is your core technical differentiator today. What happens to that moat when Premiere Pro and DaVinci ship agent integrations of their own, which Adobe and Blackmagic Design have the resources to do relatively quickly?
6. Who actually triggers the agent workflows in practice today -- developers, technical founders, or non-technical users? How technical does a user need to be to extract value from the MCP integration?
7. What is your 12-month hiring plan, and what is the single biggest execution risk a two-person team is carrying right now?
8. What does community engagement look like on the GitHub repo -- stars, forks, and external contributors -- and are any of those contributors becoming customers?
9. At what scale of credit revenue does this business become fundable at the Series A, and what specific milestones are you tracking toward that?
10. Marcos has 155k+ YouTube subscribers from documenting his Olympic swimming journey -- is that audience a meaningful distribution channel for Palmier, and have you tested converting any of that community into product users?
