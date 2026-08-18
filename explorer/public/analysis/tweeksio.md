# Investment Memo: Tweeks.io / NextByte (YC W25)

**Tagline:** Lovable for Chrome Plugins
**Batch:** W25 | **Founded:** 2025 | **Team:** 2 | **Location:** San Francisco
**Website:** tweeks.io | **YC Partner:** Garry Tan | **Legal entity:** NextByte

---

## 1. Industry Reality and Underlying Pain

The web was designed to be a shared, read-only medium for most of its users. Websites are built by their owners, for their owners' purposes, and the experience delivered to visitors is largely non-negotiable. But a significant portion of users find that the defaults of their most-used websites are actively hostile to their preferences: YouTube recommends Shorts they do not want; Amazon hides price history; Google surfaces AI-generated summaries before organic results; LinkedIn clutters the feed with noise; X monetizes attention in ways that degrade the browsing experience.

The gap between what users want from a website and what the website delivers has historically been bridgeable only by those with programming knowledge. Browser extensions have long been the mechanism: the uBlock Origin users who block ads, the Tampermonkey users who write custom scripts, the Stylus users who restyle pages. But this population has always been small. Writing a userscript requires knowing JavaScript and CSS, understanding browser extension APIs, and having the patience to debug DOM selectors that break every time the target site deploys an update.

The broader mass of non-technical users who dislike YouTube Shorts or hate the Amazon layout have had no recourse. They file feedback that is ignored, adjust their usage habits, or simply live with it.

---

## 2. Why This Problem Deserves a Company Now

The specific enabler that makes Tweeks possible in 2025 and not earlier is that large language models are now capable of reading a webpage's DOM structure and writing JavaScript that correctly and robustly modifies it, without human debugging. Earlier AI coding tools (Copilot, early GPT-4 code generation) could write JavaScript but could not reliably do so in the context of a specific live webpage with its specific DOM structure. The model now has sufficient code quality and context awareness to write a modification that actually works the first time in a significant percentage of cases.

This is a meaningful threshold. Before this point, Tampermonkey-style tools required the user to write and debug the code themselves. After this point, the user describes what they want in plain English and the modification is generated. This unlocks the user-script and browser-modification market to the entire population of internet users, not just the technical minority.

The Lovable analogy in the tagline is apt: just as Lovable made app creation accessible to non-developers by replacing code-writing with prompt-writing, Tweeks does the same for browser modifications. Both are natural language to working software in constrained domains.

---

## 3. What Customers Did Before

Before Tweeks, users who wanted to modify their web experience had four options:

- **Browser extensions from the Chrome Web Store:** Useful but limited to what extension developers decided to build. If the specific modification you wanted did not exist as an extension, you were out of luck.
- **Tampermonkey or Greasemonkey userscripts:** Powerful and flexible but required writing JavaScript. Used by a technical minority; the userscripts.org library has thousands of scripts but requires users to read and evaluate code before installing.
- **Stylus and UserCSS:** CSS-only modifications (hiding elements, restyling layouts); no behavioral changes possible without JavaScript.
- **Browser-native settings or ad blockers:** Addressed only the subset of annoyances that developers of uBlock Origin and similar tools had pre-solved.
- **Living with it or reducing usage:** The dominant response. Users who hate YouTube Shorts do not watch YouTube Shorts, but they have no mechanism to remove them from their interface.

The Tweeks value proposition is that a user who wants to hide Reddit's sidebar can describe that desire in plain English and have it done in under 60 seconds, with no code knowledge required.
---

## 4. Product Mechanics

Tweeks operates as a browser extension (Chrome, Edge, Brave, Firefox) with a three-step workflow:

1. Open any site and click the Tweeks icon in the browser toolbar.
2. Describe the change in plain English ('Hide the sidebar,' 'Make the font larger,' 'Block suggested videos').
3. The extension generates and applies the modification, which persists on every future visit to that site until the user turns it off.

Under the hood, Tweeks reads the page context (DOM structure, relevant elements) when the user requests a modification, and an AI model generates the JavaScript (and potentially CSS) needed to implement the change. The modification runs in a sandbox, isolated from the page's own code, and is stored per-user.

Generated tweeks can be kept private or published to the community marketplace. The community library has reached 4,000+ tweeks across major sites (YouTube, Google, Reddit, Amazon, X, ChatGPT, LinkedIn, Instagram, Pinterest), browsable by site or by category.

Beyond simple DOM modifications, Tweeks exposes a TW_* API for more advanced modifications: TW_inference (run AI inference within a tweek), TW_email, TW_contextMenu (add context menu items), TW_toast (show notifications), and TW_alert. This developer API enables power users and developers to build more sophisticated modifications that go beyond visual changes.

An MCP server integration (@tweeks/mcp) is documented, enabling AI clients to interact with the Tweeks engine directly.

The Chrome Web Store rating is 4.9 out of 5 stars across 53 ratings, with a community size of 25,000+ users browsing the library.

---

## 5. Key Wedge and Differentiation

Tweeks' primary wedge is the community library as a demand aggregation flywheel. The 4,000+ published tweeks represent solved problems for common user frustrations. When a new user arrives looking to remove YouTube Shorts or hide Google AI Overviews, they can install a community tweek in one click rather than creating their own. This lowers the entry barrier dramatically and converts the product from a generation tool into a marketplace where most users are consumers, not creators.

The flywheel: more users drive more creation, more creations drive more discovery, more discovery drives more users. The community library is the moat: a new competitor that launches a similar generation tool cannot instantly replicate 4,000 tested, installed, and reviewed tweeks.

The secondary wedge is the developer API (TW_* functions). By exposing AI inference, email, context menu, toast, and alert capabilities within tweeks, Tweeks enables a class of modifications that go well beyond DOM manipulation. A tweek that runs AI inference on page content and highlights suspicious comments (as several community tweeks do) is not replicable by a CSS stylesheet injector. This creates a platform dynamic: the TW_* API is an SDK, and the community library is the app store.
---

## 6. Customer Profile

The primary user today is a technically curious but non-developer internet user who is frustrated by specific things about websites they use daily. The early community suggests concentration around heavy users of YouTube, Reddit, Amazon, X, and Google: platforms with large audiences and widely shared UX complaints.

Power users (those who create and publish tweeks) are likely developers and technically capable users who previously used Tampermonkey but find Tweeks faster for common modifications. This creator base is small but drives the community library that attracts casual users.

---

## 7. Business Model and Pricing

No pricing is publicly disclosed. The product appears to be currently free. The TAM for a freemium monetization model on a browser extension is challenging to scale: browser extension users have historically demonstrated low willingness to pay, and conversion rates from free to paid are low in the extension ecosystem (1-5% is typical).

Potential monetization models include:

- **Freemium with generation limits:** Free users can install community tweeks; paid users get unlimited AI-generated custom tweeks. Plausible if generation is the clear value.
- **Creator monetization:** Power users who publish popular tweeks earn revenue from installs, with Tweeks taking a platform cut. This incentivizes content creation and could build a creator economy around browser customization.
- **Enterprise or team plans:** Organizations that want to standardize browser configurations (removing distractions, adding productivity features) across a team could pay for a managed deployment layer.
- **AI inference API upsell:** The TW_inference capability requires compute; metered pricing for AI-powered tweeks is a plausible revenue layer.

The honest challenge is that the individual consumer browser extension market has historically been difficult to monetize at scale. The more interesting path may be enterprise or team-level deployment, where an IT admin can push standardized tweeks to all company browsers.

---

## 8. Competitive Landscape

Immediate competitors:

- **Tampermonkey and Greasemonkey:** The incumbent userscript managers. They serve the technical minority who can write scripts. Tweeks is explicitly building on this foundation and positioning itself as the successor.
- **Stylebot and Stylus:** CSS-only customization; no AI generation, no behavior modification.
- **Violentmonkey:** Open-source userscript manager; same audience as Tampermonkey.
- **Browser-native extensions (uBlock Origin, SponsorBlock, Return YouTube Dislike):** Problem-specific extensions built by developers for the community. These solve the problems that have attracted enough developer attention to warrant a dedicated extension; Tweeks addresses the long tail of modifications that no developer has built an extension for.
- **Potential AI coding agents (Cursor, Claude):** A sufficiently capable developer using Cursor or Claude Code could generate a Tampermonkey script for a custom modification. Tweeks competes with this workflow by making it 10x faster and requiring no code installation or debugging.

The most credible competitive threat is that browser vendors (Google, Microsoft) build AI-assisted customization directly into the browser. Chrome with Gemini integration could theoretically offer describe-a-change-to-this-page natively. This would not replicate the community library but would address the generation use case.
---

## 9. Expansion Path

The natural expansion sequence for Tweeks runs from individual consumer use to power user and developer tools (the TW_* API enables an ecosystem of sophisticated modifications that go beyond DOM manipulation), to team and enterprise deployment (organizations standardizing browser experiences), to a platform that earns revenue from the creator economy it has built (popular tweek authors monetize installs), to adjacent environments beyond browsers (native apps, mobile browsers, or Electron-based tools where similar DOM-level modifications are possible).

The MCP server integration signals ambition beyond the browser: if AI agents can invoke Tweeks-like modifications through an MCP interface, the technology becomes a browser automation and customization layer for agentic workflows, not just a consumer personalization tool.

The creator economy angle is the most interesting long-term path. The 4,000+ community tweeks are an asset that took community effort to build. If Tweeks can build a revenue model that rewards top creators (analogous to how iOS App Store or Roblox creator programs work), it could incentivize professional-grade modifications that expand the library's scope and quality.

---

## 10. What Is Missing from Public Data

- **Monetization model and any early revenue:** The product appears free; whether any paid offering exists or is in development is not disclosed.
- **User growth rate:** 25,000+ community library browsers is cited; whether this number is growing and at what rate is unknown.
- **Active install count:** The Chrome Web Store page shows 53 ratings; actual install count is not disclosed in available data.
- **Generation usage:** How many custom tweeks are created per day versus community tweek installs; this ratio is key for understanding whether the generation use case is real or whether most usage is passive consumption of community-built tweeks.
- **Creator concentration:** Whether the 4,000+ tweeks are built by a large creator base or a small group of power users is not known; creator concentration affects the library's resilience.
- **Retention:** Whether users return to Tweeks after initial install and whether community tweeks are actually used on an ongoing basis.
- **Funding beyond YC:** No disclosed additional raise; runway on YC standard terms is approximately 18 months from batch completion.

---

## 11. Founder Interview Questions

1. The 25,000+ figure appears to be community library browsers rather than active extension installs, so what is your actual Chrome Web Store install count, what is your weekly active user count, and what percentage of users are creating custom tweeks versus only installing community tweeks?

2. The tagline is 'Lovable for Chrome Plugins,' which is a generation-first positioning, but the 4,000+ community tweeks suggest the product is functioning more as a marketplace where most users consume rather than create, so which use case is actually driving retention and return usage?

3. There is no disclosed monetization, so what is your current thinking on the business model, and have you experimented with any paid offering yet, and what was the response?

4. The TW_inference API (running AI inference within a tweek) and the MCP server integration suggest platform ambitions well beyond simple DOM modification, so what is the long-term platform vision, and is the consumer browser personalization product the end state or a wedge into something broader?

5. The creator base building the community library is the asset that makes the marketplace valuable, so what does the creator distribution look like (how many people have published tweeks, and what is the distribution of installs across tweeks), and what are you doing to retain and grow the creator community?

6. Jason came from Pinterest ML recommendations and Matt came from IBM Research LLM post-training, which are both deeply technical ML backgrounds, so how much of your technical capability is going into AI generation quality versus product and growth, and where are you on generation success rate today?

7. The competitive risk from Google building Gemini-native page customization into Chrome is real; what is your explicit strategy for staying ahead of browser vendors, and is the community library the answer (i.e., the moat is the network, not the generation technology)?

8. Browser extension distribution is heavily dependent on Chrome Web Store placement and word of mouth; what has been your most effective growth channel so far, and what does your user acquisition funnel look like?

9. With a team of 2 and likely approximately 18 months of runway post-YC, what is the specific milestone you need to hit to raise a seed round, and what does the fundraising timeline look like?

10. The launch description on YC mentions NextByte as an AI recruiter tuned to identify the best vibe coders, which is a completely different product from Tweeks, so can you explain the pivot from AI recruiting to browser customization, and what did you learn from the recruiting product that informed the decision to build Tweeks?