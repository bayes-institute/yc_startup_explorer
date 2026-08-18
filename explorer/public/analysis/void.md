# Investment Memo: Void (Glass Devtools)

**YC Batch:** Summer 2024 (S24)
**Stage:** Early-stage / Seed
**Category:** Open-Source AI Code Editor / Developer Tools
**Location:** San Francisco, CA
**Team Size:** 2
**Founders:** Andrew Pareles, Mathew Pareles

---

## 1. Industry Reality and Underlying Pain

The way developers write software has been disrupted more in the past three years than in the previous two decades. GitHub Copilot proved in 2022 that AI-assisted code completion could become a standard part of professional software development. Cursor demonstrated in 2023-2024 that a purpose-built AI code editor -- rather than a plugin on top of VS Code -- could command significant willingness to pay from developers and produce meaningfully better outcomes than Copilot-in-VSCode. The result is a rapidly bifurcating developer tools market: IDE-native AI editors with deep context awareness on one side, and plugin-based AI assistants bolted onto legacy editors on the other.

The underlying pain that Void is addressing is distinct from the general "AI coding" problem. It is specifically the data privacy and model flexibility problem that exists for all developers using AI editors. Cursor, GitHub Copilot, and similar tools require that your code be sent to a third-party server. For individual developers working on personal projects, this is a tolerable trade-off. For enterprise developers, security engineers, contractors working under NDA, developers at regulated companies (finance, healthcare, defense), or anyone working on proprietary algorithms, this is an unacceptable condition. Your code -- which is often the core IP of a business -- leaves your infrastructure.

## 2. Why This Problem Deserves a Company Now

The privacy constraint in AI coding tools is not merely a theoretical concern. Large enterprises have actively blocked GitHub Copilot, banned Cursor, or required elaborate network proxy setups to prevent code from leaving corporate networks. Companies in regulated industries have been unable to adopt AI coding tools at all despite developer demand. The open-source community has long mistrusted SaaS-gated tooling that requires sending data to a central server.

Simultaneously, the local LLM ecosystem has exploded. Models like Llama, Mistral, Qwen, and CodeLlama can now run locally on consumer hardware with performance approaching the quality of GPT-4 for coding tasks. Services like Ollama have made local LLM serving trivial. API providers allow teams to connect to frontier models without routing through a third party's infrastructure if properly configured.

This creates the technical enablement for a privacy-preserving AI code editor that connects directly to any LLM -- local or remote -- without any code leaving the developer's machine through a third-party intermediary.

## 3. What Customers Did Before

Developers who needed privacy had three options before Void: (1) forgo AI coding assistance entirely, accepting a productivity disadvantage relative to peers at companies with less restrictive data policies; (2) set up a self-hosted proxy in front of a frontier model API, which is operationally complex and technically demanding; (3) use tools like Continue.dev (an open-source AI coding plugin for VS Code) which offered model flexibility but with a materially inferior user experience compared to Cursor. The VS Code plus Continue.dev setup is the closest direct predecessor to Void's positioning, but Continue is a plugin, not a purpose-built editor.

Open-source developers and security researchers also had VS Code itself, but VS Code without an AI layer has increasingly become a productivity disadvantage in code-intensive roles.

## 4. Product Mechanics

Void is built as a fork of VS Code (the same approach Cursor uses), inheriting VS Code's extension ecosystem, keyboard shortcuts, familiar UI, and compatibility with existing developer workflows. On top of this foundation, Void adds AI coding capabilities -- inline code completion, natural language to code generation, chat-based code editing, and agent-mode features -- with a critical architectural difference: the LLM connection is direct from the developer's machine (or their chosen infrastructure) to any LLM of their choosing.

This means a developer can connect Void to: a locally running Ollama instance with Llama 3 or CodeLlama; their own Anthropic or OpenAI API key (where data stays under their own API agreement rather than going through Cursor's servers); a corporate-hosted private LLM; or any OpenAI-compatible endpoint. Void does not run its own model inference -- it is purely the interface layer that connects to wherever the developer's models live.

The open-source nature (28,000+ GitHub stars as of mid-2026) creates a community flywheel for feature development, bug fixes, and distribution that proprietary competitors cannot match. The pivot to "Glass Devtools" and GlassJS suggests the company is building additional developer tooling on top of the editor foundation.

## 5. Key Wedge and Differentiation

The primary wedge is the combination of (1) open-source model selection freedom and (2) a native, purpose-built editor experience (vs. plugin approach). This addresses a segment of the market that Cursor actively excludes -- anyone who cannot or will not send their code to Cursor's servers.

The open-source model is a structural advantage in developer tools. Open source creates: free viral distribution through GitHub stars and developer community word-of-mouth; community contributions that accelerate feature development; enterprise trust (auditability of what the tool actually does); and the ability to offer a self-hosted enterprise version with appropriate pricing.

The risk of the open-source approach is the classic monetization challenge: the majority of users will never pay. The question is what percentage of the 28,000 GitHub star cohort can be converted to paying enterprise customers.

The pivot toward GlassJS suggests the team may have found a more defensible monetization surface -- a developer framework rather than an editor -- which would sit above the open-source project and command recurring revenue from developers building on the framework.

## 6. Customer Profile

There are two distinct customer profiles. The first is the individual privacy-conscious developer: security researchers, contractors, open-source maintainers, hobbyists who object philosophically to sending code to third parties. This group is large (Void's 28k GitHub stars suggests tens of thousands of this profile) but has very low willingness to pay and may not represent a viable commercial segment on its own.

The second is the enterprise developer or development team that must comply with data governance policies preventing code from leaving corporate infrastructure. This is a smaller absolute number of buyers but represents orders of magnitude higher willingness to pay -- enterprise software contracts can range from $10,000-$1,000,000+ per year for the right platform with the right security posture. Defense contractors, financial institutions, healthcare companies, and large technology firms with strict IP policies are the target here.

The pivot to GlassJS may be targeting a third profile: developers building AI-native applications who want a framework layer, not just an editor.

## 7. Business Model and Pricing

The open-source editor itself is free. This is the standard developer tool land-and-expand model: distribute freely, build community, then monetize through enterprise features, support, and managed hosting. The likely monetization paths are: (1) Void Enterprise -- a paid, supported, managed version for organizations that need SSO, audit logs, central LLM configuration management, and security compliance documentation; (2) GlassJS commercial licenses or managed services if GlassJS becomes the primary product; (3) cloud services that run on top of the editor if the team eventually offers managed LLM routing that keeps code private through their infrastructure rather than through local models.

Given the 28k GitHub stars and YC backing, the company likely has enough community validation to pursue enterprise sales. The challenge is that enterprise sales from an open-source editor require a significant sales motion investment that a 2-person team cannot sustain without capital.

## 8. Competitive Landscape

The direct competitive set has clear leaders. Cursor ($400M raised, 2024 valuation approximately $9B, growing aggressively) is the dominant AI code editor by developer mindshare and revenue. GitHub Copilot (Microsoft/OpenAI, embedded in the world's largest code repository platform) has the distribution advantage. Windsurf (formerly Codeium) is a third significant player.

None of these tools offer the privacy-first, any-LLM architecture that Void proposes. Continue.dev is the closest open-source equivalent but operates as a plugin rather than a native editor. Tabby and Ollama-based setups provide the privacy but not the integrated editor experience.

The meta-competitive threat: if Cursor adds a "bring your own LLM" option or a "private mode" that routes through a corporate-controlled proxy, Void's primary differentiation narrows. Whether Cursor will do this depends on whether enterprise privacy requirements become a significant enough drag on their growth -- and the evidence suggests it already is in regulated industries.

## 9. Expansion Path

The most logical expansion path is from open-source editor to enterprise security-compliant platform. Building an enterprise tier with the governance features that corporate IT requires (SSO/SAML, audit logging, central model configuration, on-prem deployment options, compliance documentation) turns the privacy-first positioning into an enterprise sales story. This is the path taken by every successful open-source developer tools company (HashiCorp, Elastic, GitLab).

The GlassJS pivot is interesting: if the team is building a developer framework (perhaps for building AI-native web applications, given the vibe coding adjacency), this could become a significantly larger surface area than an editor alone. A framework with a large developer community is a more defensible platform than an editor.

International enterprise markets -- particularly the EU, where GDPR data residency requirements create structural demand for on-premise or VPC-deployed AI tools -- represent a natural geographic expansion for a privacy-first positioning.

## 10. What Is Missing from Public Data

The pivot from "Void editor" to "Glass Devtools / GlassJS" is not well explained in public data. It is unclear whether Void (the editor) remains the primary product, whether GlassJS has superseded it, or whether the two products serve different markets within the same company. The GitHub star count (28k) is a strong leading indicator of developer interest but does not translate directly to revenue or enterprise pipeline. The founding team's backgrounds (quantum computing, materials science research at Cornell) are impressive on intellect and scientific rigor but have no obvious direct applicability to developer tools or enterprise sales. The monetization story for an open-source editor is notoriously difficult, and no evidence of paying customers or ARR is public. The YC group partner is Jared Friedman, who has deep experience with developer tools, which is a signal of conviction in the category.

## 11. Founder Interview Questions

1. The company appears to have pivoted from "Void, the open-source Cursor alternative" to "Glass Devtools, creators of GlassJS and the Void Editor." What is GlassJS, who is the target user, and is it generating more commercial traction than the Void editor?

2. You have 28,000 GitHub stars on Void -- how many of those have translated to active users, and of active users, how many have expressed any willingness to pay for an enterprise tier or premium features?

3. The privacy positioning is your primary differentiation. Cursor could theoretically add a "bring your own LLM" mode. Are you seeing any signals from Cursor or GitHub Copilot moving in this direction, and what is your strategy if they do?

4. Both founders come from science backgrounds (quantum computing, materials science) rather than developer tools or enterprise software. What has been the steepest learning curve in this go-to-market motion, and who is advising you on enterprise sales strategy?

5. Open-source tools have a well-documented monetization challenge. What is the specific enterprise feature set that a regulated-industry company (a bank, a healthcare company, a defense contractor) would pay $50,000-$200,000 per year for, and have you had any conversations with procurement or legal teams at that type of organization?

6. How does Void handle model context -- specifically, when a developer is working across a large codebase, how does the editor manage which files are included in the LLM context window without sending everything to a server?

7. What is the relationship between the GitHub star community and your paying customer base -- are any of your 28k stars at companies that have the profile of an enterprise buyer, and are you actively pursuing them?

8. Jared Friedman at YC knows developer tools well. What specific aspect of your thesis did he push back on hardest, and how did you respond?

9. If Void/Glass raises a $3M seed round, what are the two or three milestones that determine whether you raise a Series A -- and what does each milestone require from a team and capital perspective?

10. Given a 2-person team competing against Cursor (with hundreds of employees and $400M raised), what is the asymmetric advantage that allows you to win faster than they can react -- and is that advantage in the editor product, in GlassJS, or in something else entirely?
