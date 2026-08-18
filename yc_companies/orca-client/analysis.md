# Investment Memo: Orca Client

**Batch:** YC S24
**Category:** Gaming / Consumer / AI Tools
**Stage:** Early (YC S24, founded 2024)
**Team Size:** 2
**Founded:** 2024
**Website:** https://orcaclient.com/

---

## 1. Industry Reality and Underlying Pain

Minecraft has 312 million registered players, making it the best-selling video game of all time. The game defining characteristic is player-driven creativity: mods, plugins, and custom game modes have sustained an active community for over 15 years. But the creation side of this economy has always had a steep barrier -- creating a Minecraft mod requires writing Java code, understanding the game internal API, navigating incompatible mod loader versions (Fabric, Forge, Bedrock), and managing a build toolchain. The vast majority of the 312 million players can consume mods but cannot create them.

Running a Minecraft server compounds the problem. Setup involves selecting a hosting provider, managing RAM allocation, installing compatible mods, handling configuration files, resolving version conflicts that crash the server, and restarting after each update. For a teenager trying to play with friends, this is a full-time job.

The result: a massive creative economy is bottlenecked by technical skill. Roblox proved that removing this barrier is a multi-billion dollar market -- it became one of the most valuable gaming companies in the world by making game creation accessible to non-programmers, building a creator economy on top, and hosting everything on its infrastructure. Minecraft player base dwarfs Roblox creator population, but the creation experience remains fundamentally inaccessible.

---

## 2. Why This Problem Deserves a Company Now

The enabling technology arrived in 2022-2024. AI code generation -- specifically, large language models capable of writing functional, compilable Java code from natural language descriptions -- matured to the point where describing a Minecraft mod in plain English and receiving working code became reliably achievable. Orca writes actual Java code, builds it, and deploys it to a live server.

The Roblox model proved the market exists and the unit economics work. Roblox reached $3.5B in revenue in 2024 primarily through in-experience purchases on user-created content. The model -- platform provides creation tools and infrastructure, creators build experiences, players pay for content, platform takes a cut -- is validated. What Roblox did by inventing a new game ecosystem, Orca is attempting by layering the same model on top of an existing 312-million-player community.

Free server hosting as an acquisition wedge is newly viable. Cloud infrastructure costs have fallen to the point where offering a free 8GB Minecraft server to every user is an economically rational growth strategy. The server creates immediate engagement and retention value.

---

## 3. What Customers Did Before

Download mods from CurseForge or Modrinth: Browse a repository of existing mods, figure out which loader version you need, download, install, resolve mod conflicts, update your server mod list separately, and hope nothing crashes. This works for technically sophisticated players but is opaque and error-prone for most.

Hire a developer on Fiverr or Discord: For truly custom mods, players pay freelance developers to write them. Quality is inconsistent, turnaround is slow, and the result is a static artifact that cannot be easily modified.

Pay for managed Minecraft hosting (Apex Hosting, Shockbyte, BisectHosting): These services handle server infrastructure but still require users to configure mods manually. Plans typically start at $3-10/month for 4GB RAM servers. No AI assistance, no mod creation capability.

Use free hosting (Aternos, Minehut): Free services with significant limitations -- shared resources, limited RAM (typically 1-4GB), mandatory server sleep when inactive, no custom mod creation.

None of these options addressed the mod creation gap. The market lacked a service combining creation (AI-powered mod generation from natural language), discovery (39,000+ mod catalog), and hosting (managed server infrastructure) in a single zero-setup experience.

---

## 4. Product Mechanics

Orca is a browser-based platform with two integrated pillars: an AI mod creation tool and a managed Minecraft server hosting service.

AI mod creation: Users describe what they want in plain English. Orca AI writes the corresponding Java mod code, compiles it, and makes it available for download or instant deployment to the user server. The AI also handles installation of existing mods from the 39,000+ catalog, version compatibility upgrades, crash log analysis, automatic bug fixes, and server configuration -- all via a chat interface.

Managed server hosting: Every account receives a free 8GB RAM Minecraft server supporting up to 40 players. The server pauses when no players are online and boots in approximately 30 seconds when activity resumes, with the world state preserved. Users can upgrade to always-on servers with additional RAM: 2GB for $4.99/month, 4GB for $8.99/month, 8GB for $17.99/month, 16GB for $34.99/month.

Credits-based AI consumption: AI requests consume credits based on usage. The free tier provides 200 credits to start and 100 credits per day on return visits. Paid tiers provide larger monthly credit pools: Pro ($19.99/month, introductory $9.99 first month) provides 7,500 credits, and Max ($99.99/month) provides 37,500 credits.

Mod discovery: Orca hosts a browsable catalog of 39,000+ Minecraft mods, modpacks, plugins, data packs, and shaders with one-click installation.

---

## 5. Key Wedge and Differentiation

Orca wedge is the only zero-setup path from idea to playable Minecraft experience. The combination of AI creation, instant hosting, and catalog installation eliminates every friction point in the current mod experience simultaneously.

Orca is building on top of Minecraft existing 312 million players rather than trying to build a new audience from scratch. Every Minecraft player is a potential Orca user; the addressable community already exists and is deeply engaged.

The free 8GB server is a structural acquisition advantage. Most competitors offer 1-4GB free tiers with severe limitations. Orca free 8GB tier is more generous than most paid plans at competing services, and the server creates daily active usage loops that drive retention and natural upgrade conversion.

The AI mod creation capability has a flywheel: as more mods are created on the platform, Orca accumulates training data and quality signal. Community sharing of created mods builds a native content library.

---

## 6. Customer Profile

Primary: Minecraft players aged 13-25 who want custom game experiences but lack the technical skills to create or configure them. This is the core Minecraft demographic -- the game median player age is approximately 15, and the community skews toward creative players who have been blocked from creating by the technical barrier.

Secondary: Minecraft content creators (YouTubers, streamers, TikTokers) who need custom mods for their content. The company page notes real mods with millions of views from creators who build with Orca. Content creators are high-value users because they generate organic distribution.

Tertiary: Server owners and game creators who want to monetize experiences built on Minecraft player base. Per the YC description, Orca intends for creators to earn revenue from their games, mirroring the Roblox creator monetization model.

---

## 7. Business Model and Pricing

The business model has three revenue streams at different stages of maturity.

Subscription plans: Pro ($19.99/month, introductory $9.99 first month) and Max ($99.99/month), differentiated by monthly credit allocation and access to more powerful AI models. This is the primary near-term revenue.

Server hosting upsells: Additional RAM purchased by the gigabyte ($4.99-$34.99/month) for users who need always-on servers or more capacity than the free 8GB tier.

Creator economy (future): Per the original positioning, creator monetization -- where game creators earn revenue from their Minecraft experiences hosted on Orca -- would be a significant revenue stream. This mirrors Roblox core economics applied to the Minecraft ecosystem.

---

## 8. Competitive Landscape

Roblox: The most frequently cited comparable but not a direct competitor. Roblox is a separate gaming platform with its own content library. The comparison is in business model, not product. Roblox success validates the creator economy model Orca is pursuing.

CurseForge / Modrinth: Mod repositories without creation capability, server management, or hosting. Distribution networks for static mod files, not an integrated creation-to-play experience.

Aternos / Minehut: Free Minecraft hosting services. Offer 1-4GB free servers with significant limitations and no AI capability.

Apex Hosting / Shockbyte / BisectHosting: Paid Minecraft hosting providers with 4GB starting plans at $3-10/month. No AI creation capability.

No current competitor combines AI mod creation, managed hosting, and catalog discovery in a single product. The closest analogy is Replit for coding or Vercel for web deployment.

---

## 9. Expansion Path

Near-term: Grow the creator community. Introduce creator monetization -- this unlocks the Roblox-style flywheel where creator economic incentive drives content creation which drives player acquisition.

Medium-term: Expand the catalog to become the definitive Minecraft mod distribution infrastructure. Build multiplayer game modes and experiences -- the original YC description references building, discovering, and playing Minecraft games with friends, suggesting the long-term vision is a Roblox-like game platform layer.

Long-term: Expand to other moddable games (Terraria, Valheim, Satisfactory, the Bethesda catalog) using the same AI creation plus hosting formula. Minecraft is the beachhead; the platform architecture generalizes.

---

## 10. What Is Missing from Public Data

User and revenue metrics: No disclosed user count, daily active users, conversion rates from free to paid, or ARR.

Creator monetization details: The company description references revenue for creators from their games, but no framework, pricing, or launch timeline is disclosed. This is the most important monetization layer.

AI model architecture: What underlying models power the mod generation? The accuracy and cost structure of the AI layer is critical to unit economics at scale.

Mod success rate: What percentage of natural-language mod descriptions result in a working, playable mod?

YC cohort history: The S24 cohort launch note references Simplifine (AI workspace for researchers), which appears to be a prior project from one of the founders. Understanding the pivot clarifies the founding story.

Content moderation: A platform where anyone can create Minecraft mods from text prompts will face content moderation challenges that are not addressed in public materials.

---

## 11. Founder Interview Questions

1. The Roblox comparison is in your positioning. Roblox took 15 years and a $38B market cap to reach $3.5B revenue, largely by building a proprietary ecosystem from scratch. How do you think about the timeline and compounding dynamics of building a creator economy on top of an existing game rather than a proprietary one, and what is the relationship with Mojang/Microsoft?

2. You have 39,000 mods in your catalog and are generating AI-built mods from natural language. What percentage of your active users are using the AI creation feature versus just using Orca as a hosting and discovery platform, and which use case is driving retention and upgrade conversion?

3. Your free 8GB server is more generous than most paid plans at competitors. What is the unit economics of the free server tier -- what does it cost per user per month, and at what conversion rate from free to paid does the economics become positive?

4. The launch page references a prior project (Simplifine -- AI workspace for researchers) from one of the founders. Walk me through the decision to pivot to Orca -- what did you learn from Simplifine, and what signals convinced you the Minecraft opportunity was larger?

5. AI-generated Minecraft mods are novel. What is your current success rate -- when a user describes a mod in plain English, what fraction of the time does the AI produce a working, playable result without errors? How does quality compare to a human-written mod?

6. You mention that creators earn revenue from their games. What does this monetization framework look like, what is the platform take rate, and when do you plan to launch this feature?

7. Content moderation at scale is a known challenge for Roblox. How are you thinking about moderation, and what policies govern what users can generate?

8. What is your current user count, daily active server count, and MoM growth rate? What does the cohort retention curve look like -- do users who start a server keep coming back?

9. The gaming industry has a history of platforms built on top of existing games getting shut down by game publishers. What is your relationship with Microsoft/Mojang, and what is the legal risk if they decide to assert control over the modding ecosystem?

10. Beyond Minecraft, what is the 3-year product vision? Do you see Orca as a Minecraft-specific platform or as a general AI-powered game creation and hosting infrastructure that starts with Minecraft and expands?
