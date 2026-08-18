# Investment Memo: Manufact

**Batch:** S25 | **Stage:** Seed ($6.3M raised) | **Team:** 2 founders, 6 total | **Location:** San Francisco
**Website:** https://manufact.com | **Category:** AI Developer Infrastructure / MCP Cloud Platform

---

## 1. Industry Reality and Underlying Pain

The Model Context Protocol (MCP) is rapidly becoming the dominant standard for connecting AI agents and LLMs to external tools, data sources, and services. Anthropic shipped it, OpenAI adopted it for ChatGPT, and the major coding assistants (Claude Code, Cursor, Gemini CLI) have embraced it as the standard agentic integration layer. The consequence is that any company that wants its product to be usable by AI agents needs to build and operate an MCP server -- but building production-grade MCP infrastructure is non-trivial.

The specific pain point is the gap between building an MCP server that works in a demo and deploying one that performs reliably in production across multiple AI client environments. MCP clients -- ChatGPT, Claude, Cursor -- behave differently. They have different approaches to tool parsing, authentication flows, capability negotiation, and transport semantics. An MCP server that works perfectly in one client may fail silently or produce unexpected behavior in another. Debugging this requires simultaneously connecting the server to multiple clients, which requires infrastructure that most developer teams do not have.

Beyond multi-client compatibility, production MCP infrastructure requires managed hosting (including TLS, secrets management, branch previews, and rollback), marketplace submission compliance (ChatGPT Apps Store and Claude Connectors each have distinct technical requirements), observability (session replay, analytics, error tracking), and authentication plumbing that integrates with the developer's existing service architecture. Each of these is a solved problem for traditional web applications, but the MCP-specific requirements (JSON-RPC transport, SSE streaming, tool schema compliance) make the standard solutions insufficient.

---

## 2. Why This Problem Deserves a Company Now

MCP is at the infrastructure inflection point where adoption outpaces tooling. The protocol was introduced in late 2024 and has been adopted with unusual speed: ChatGPT, Claude, Cursor, and Gemini all support it as of 2025. This creates an enormous number of developers who need to build MCP servers -- the ChatGPT Apps Store and Claude Connectors marketplace are growing distribution channels for any product that builds a compliant server.

The timing parallels what happened with mobile apps in 2008-2010. When the App Store launched, the infrastructure for building, testing, deploying, and operating mobile apps was rudimentary. A generation of companies built the tooling layer (Crashlytics, TestFlight, Fabric, Firebase) that made mobile development professionally manageable. MCP needs an equivalent tooling layer, and the window to establish the default platform is open now, before any single player has locked in the developer workflow.

Manufact is positioned at this inflection point with two additional advantages: an open-source SDK that has reached 10,000 GitHub stars and 8 million downloads, creating significant developer mindshare before the commercial cloud product launched, and a founding team with direct experience in this infrastructure category (Luigi Pederzani was a founding engineer at Morgen, an AI scheduling product serving Spotify, GitHub, Linear, and Canva teams).

---

## 3. What Customers Did Before

**Building MCP servers from scratch using the official SDKs.** Anthropic and OpenAI publish official MCP SDKs, but these are protocol libraries, not deployment platforms. A team using the official SDK still has to configure hosting, set up TLS, manage secrets, build branch preview environments, integrate authentication with their existing service, and figure out how to test against multiple clients simultaneously.

**Using generic hosting infrastructure (Vercel, Railway, Render).** Developers deployed MCP servers to general-purpose hosting platforms. These work but do not provide MCP-specific features: no branch previews with MCP-compatible transport, no cross-client testing, no publishing checklist for marketplace compliance, no session replay of MCP tool call sequences.

**In-house engineering investment.** Companies that needed to publish to ChatGPT Apps Store or Claude Connectors had to figure out submission requirements manually, build their own compliance checking tooling, and iterate through opaque review processes that could take weeks per submission cycle.

**Forking application code.** As illustrated by the item case study, the instinct to build a separate MCP server divorced from the existing application codebase was common. This created maintenance overhead and code drift.

None of these approaches were optimized for the MCP deployment lifecycle specifically. Manufact is building the category-defining platform for this lifecycle.

---

## 4. Product Mechanics

Manufact is organized as a full-lifecycle MCP platform with six integrated components.

**mcp-use SDK:** An open-source TypeScript and Python framework for building MCP servers, clients, and agents. The SDK handles protocol compliance, authentication patterns, and integration with common application frameworks (Next.js, FastAPI). It is the entry point for most developers who encounter Manufact. Currently at 10,500 GitHub stars and 8 million downloads.

**Manufact Cloud (MCP Hosting):** GitHub-native deployment infrastructure. Connect the GitHub repository once, and every push automatically builds and deploys to a unique preview URL. The preview environment uses the same transport and TLS semantics as production, so MCP clients see exactly what production users will see. Managed TLS, custom domains, environment variable management, and deploy history are included. No Dockerfile or YAML configuration required.

**Cross-Client Testing:** A unified eval suite that runs the same test scenarios across ChatGPT, Claude, Cursor, and other MCP clients in parallel. Produces reproducible test runs with versioned test packs. Can block merges or marketplace publishes when a required client profile regresses.

**Publishing Checks and Submission Pack:** Automated auditing against ChatGPT Apps Store and Claude Connectors submission requirements. Generates submission assets (logos, copy, screenshots). Case study evidence (PredictLeads) shows this prevented weeks of blind resubmission cycles.

**Cloud Inspector:** Browser-based MCP traffic inspection tool. Fire tool calls, inspect JSON-RPC payloads, swap models, debug without local setup. In production, provides traces, error rates, session replay, and regression alerts.

**Analytics and Session Tracking:** Tool call volume, latency, traffic patterns, and end-to-end session replay so builders can understand how users (and agents) actually use their MCP server.

**Vibecode MCP Apps:** Scaffolding from natural language description -- describe the MCP app and watch it scaffold, including widgets for rendering UI inside MCP clients.

Pricing is usage-based credits with four tiers: Free, Hobby, Startup, and Enterprise.

---

## 5. Key Wedge and Differentiation

The wedge is the open-source SDK. At 10,500 GitHub stars and 8 million downloads, mcp-use is one of the most widely adopted MCP frameworks in the developer community. This gives Manufact a developer awareness and community advantage that no competitor can replicate through marketing spend. Developers who learned MCP through mcp-use are natural Manufact Cloud customers.

Differentiation deepens through three compounding elements:

**Full lifecycle coverage.** Competing tools address slices of the MCP deployment problem: some handle hosting, some handle testing, some provide analytics. Manufact covers the entire lifecycle from first commit through marketplace submission through production monitoring. This one-platform approach reduces integration friction and creates stickiness.

**MCP-specific infrastructure semantics.** Branch previews that use MCP-compatible transport and TLS, cross-client testing that understands MCP client behavioral differences, a Cloud Inspector purpose-built for JSON-RPC traffic -- these features cannot be approximated by plugging general-purpose DevOps tools together. The specificity of the tooling is the differentiation.

**Marketplace expertise.** The ChatGPT Apps Store and Claude Connectors review processes are opaque. Manufact has developed systematic knowledge of what passes review and why, embodied in the publishing checks feature. This knowledge advantage is valuable now and will grow as the review processes mature.

---

## 6. Customer Profile

**Primary (individual developers and small teams):** Developers building MCP apps to distribute through ChatGPT or Claude, who need production hosting and marketplace submission support. Free and Hobby tiers serve this segment.

**Secondary (companies with existing AI products):** SaaS companies and data companies that want to expose their existing products and data to AI agent users through MCP, without rewriting their application architecture. Case studies include iAhorro (mortgage broker, Spain), Meilleurtaux (credit broker, France), item (product agent), Simera (talent database), PredictLeads (B2B data), and AgentMail (email AI).

**Tertiary (high-volume AI products):** Companies running significant tool call volume through MCP, requiring managed infrastructure at scale. AgentMail processing 100,000 tool calls per week is in this category.

The international customer base (French and Spanish companies in the case studies) indicates that the demand for MCP distribution infrastructure is global, consistent with the international adoption of ChatGPT and Claude as consumer and enterprise products.

---

## 7. Business Model and Pricing

Pricing is usage-based credits with four tiers. Specific credit costs and tier pricing are not publicly listed, but the structure (Free, Hobby, Startup, Enterprise) is consistent with a PLG-led motion where individual developers adopt through the free tier and upgrade as usage grows or enterprise features become necessary.

The revenue model has favorable characteristics: usage-based pricing scales naturally with customer growth (more tool calls = more revenue from the same customer), the enterprise tier likely includes custom pricing for large deployments, and the marketplace submission and compliance features could support a professional services or managed submission component.

The $6.3M seed round (March 2026) provides runway for team expansion and infrastructure investment while the developer adoption flywheel continues to turn.

---

## 8. Competitive Landscape

**Vercel:** The dominant platform for Next.js and general web deployment. Vercel has an enormous developer audience and the technical capability to add MCP-specific hosting features. This is the most credible platform-extension threat. However, Vercel's economics favor high-traffic web applications, and MCP server hosting has different characteristics (lower traffic, higher per-call compute). Manufact's MCP-specific features (cross-client testing, publishing checks, Cloud Inspector) are difficult to match without deep investment in the MCP ecosystem specifically.

**Railway, Render, Fly.io:** General-purpose hosting platforms. Similar to the Vercel threat but with smaller developer audiences. Could add MCP support but lack the MCP-specific tooling investment.

**LangSmith (LangChain):** Observability and tracing for LLM applications. Competes on the analytics and session tracking dimension but does not address hosting or marketplace submission.

**Cloudflare Workers:** Low-latency edge computing with MCP server support. Strong on performance characteristics for MCP; weaker on the full lifecycle tooling and marketplace compliance features.

**Official SDKs (Anthropic, OpenAI):** These are protocol libraries, not platforms. They are the foundation on which Manufact builds, not competitors.

**Other MCP frameworks (FastMCP, xmcp, TMCP):** Manufact's hosting page shows compatibility logos for these alternative frameworks, indicating they are treating them as complements rather than competitors -- the cloud platform can host any framework, not just mcp-use.

---

## 9. Expansion Path

**More marketplace surfaces:** The current focus is ChatGPT Apps Store and Claude Connectors. As other AI clients (Gemini, Perplexity, Cursor, Copilot) develop their own app distribution systems, Manufact's submission pack and publishing checks become more valuable. Each new marketplace is a reason to use the platform.

**Widgets and rich MCP UX:** The Vibecode MCP Apps feature and the widget examples in the product (Chart Builder, Diagram Builder) point toward a rich MCP application layer where servers render interactive UI inside the client. This is a meaningful differentiation from simple tool call servers and could open an app marketplace dynamic.

**Enterprise MCP deployments:** As large companies deploy MCP for internal AI agents (connecting enterprise data and workflows to Claude or ChatGPT), they need the same lifecycle management that external-facing MCP apps need: hosting, cross-client testing, observability. Enterprise internal MCP is likely a larger market than consumer-facing MCP apps.

**Agent-to-agent MCP:** The emerging multi-agent ecosystem (Claude Code teams, multi-agent orchestration) requires MCP infrastructure for agent-to-agent communication. Manufact's protocol expertise positions it to serve this layer.

**Data and intelligence from production MCP traffic:** At scale, Manufact has visibility into aggregate MCP usage patterns -- which tool call types succeed, which fail, latency distributions by client -- that could become a valuable intelligence product for MCP developers.

---

## 10. What Is Missing from Public Data

Specific pricing for Hobby, Startup, and Enterprise tiers is not listed. Current revenue and ARR from Manufact Cloud (as distinct from the open-source SDK) are not disclosed. Customer count for paying Manufact Cloud customers is unknown; the case studies represent six named customers, but total scale is unclear. The team composition beyond Pietro Zullo and Luigi Pederzani is not described in detail, despite the company being listed at 6 people. The timeline for the rebrand from mcp-use to Manufact and what commercial rationale drove that rebrand is not clearly explained. The competitive strategy against Vercel, which has the distribution and developer trust to enter this space if it chooses, is not explicitly addressed. Credit unit economics -- what one credit costs and what it covers -- are not disclosed, making it impossible to model gross margins from public information.

---

## 11. Founder Interview Questions

1. What is Manufact Cloud's current ARR, how many paying customers are active, and what does the revenue distribution look like across the Free, Hobby, Startup, and Enterprise tiers?

2. mcp-use has 10,500 GitHub stars and 8 million downloads -- what is the conversion rate from mcp-use SDK users to Manufact Cloud paying customers, and what is the primary reason SDK users who do not convert cite for not upgrading?

3. Vercel has the engineering capacity, the developer distribution, and the financial resources to add MCP-specific hosting features within a year -- if they do, what is Manufact's defensible advantage, and are you in any conversations with Vercel about partnership or acquisition?

4. The company rebranded from mcp-use to Manufact -- what drove that decision, how have SDK community users responded to the rebrand, and has it affected GitHub star growth or download velocity?

5. MCP is an Anthropic-originated protocol that OpenAI subsequently adopted -- what is your relationship with Anthropic and OpenAI respectively, and is there any risk that either company builds a competing hosting platform that leverages their marketplace relationships to displace Manufact?

6. The case studies span Spanish and French companies (iAhorro, Meilleurtaux) -- is this geographic spread intentional, and do you have a systematic go-to-market approach for European customers or is it opportunistic?

7. Luigi's background includes leading a 12-engineer team at Accenture Switzerland and founding Morgen as an ETH spin-off -- how does that enterprise software and startup founding experience inform how you are building Manufact's commercial operations, and where do you need to add commercial talent?

8. AgentMail processing 100,000 tool calls per week is your highest-volume case study -- what does the unit economics look like at that scale, and are you making money on that customer or is it currently below your infrastructure cost?

9. The MCP specification is controlled by Anthropic and evolving rapidly -- what happens to your platform when the spec makes a breaking change, how do you manage the client compatibility matrix as clients update at different speeds, and how much engineering capacity is consumed by protocol maintenance versus product development?

10. The "vibe code your MCP app" feature and widget system suggest a vision beyond developer tooling toward a broader app creation platform -- is that the primary long-term vision, a secondary bet, or a feature that exists because it was technically adjacent to the core platform?
