# Spline — Investment Memo

**Batch:** W21 | **Founded:** 2020 | **Team:** 25 | **Location:** Reston, VA
**Tagline:** Design and collaborate in multiple dimensions.
**Website:** https://spline.design
**Funding:** $10M raised (August 2024)
**YC Partner:** Aaron Epstein

---

## 1. Industry Reality and Underlying Pain

For nearly the entire history of digital design, 3D has been inaccessible to most designers. The tools required to create 3D content — Cinema 4D, Maya, Blender, 3ds Max — were designed for animation studios, visual effects production, and game development. They have steep learning curves measured in months to years, require specialized hardware, and are built around offline rendering workflows that are fundamentally incompatible with modern web-based collaboration. A product designer who can produce a polished UI in Figma in hours faces weeks of learning investment just to create a basic 3D element.

The result: the web and mobile design ecosystem has remained overwhelmingly 2D despite the growing user expectation for immersive, interactive experiences. Brand teams wanting to create 3D product visualizations hire specialized 3D artists or expensive motion graphics studios. Developers wanting to add interactive 3D to a website reach for Three.js or WebGL — powerful but requiring significant engineering investment and producing code that is not designer-editable. The gap between "what designers can make" and "what audiences expect" has been widening for years.

The problem is structural and not simply a training gap. The core architecture of professional 3D tools is wrong for web design workflows: they render offline, not in real time in a browser; they export static files, not code that runs on a website; they do not support real-time collaboration; and they are built for photorealistic output, not interactive experiences. Even designers who invest the time to learn Blender cannot produce a 3D website hero section that responds to mouse movement, loads in under a second, and deploys as a web component without developer intervention.

---

## 2. Why This Problem Deserves a Company Now

**WebGL and WebGPU maturation:** Browser-native 3D rendering has reached a performance threshold where interactive 3D experiences are viable for mainstream web deployment. Chrome, Safari, and Firefox all support WebGL reliably, and WebGPU is beginning to unlock GPU compute in the browser. This creates the rendering substrate that a browser-native design tool requires.

**AI-assisted 3D generation:** The generation of AI tools for 3D content creation (text-to-3D, image-to-3D, AI-assisted materials and textures) lowers the skill barrier for creating 3D assets significantly. A designer who previously needed to model every asset by hand can now use AI generation to create base assets and refine them in Spline. The integration with Variables, Webhooks, APIs, and AI signals active incorporation of generative AI into the creation workflow.

**Web-based design tooling has won:** Figma demonstrated that browser-native design tools outcompete desktop-native tools on collaboration, accessibility, and iteration speed. The Figma model — real-time multiplayer collaboration, shareable links, no install required — is now the expectation for any design tool. Spline applies this model to 3D.

**Digital brand experience demand:** Companies across industries are investing in web-based interactive 3D experiences for product marketing, brand differentiation, and e-commerce. Apple has set the standard with its product pages; Stripe, Linear, and other developer-facing brands have invested heavily in 3D motion and interactive elements. The expectation has trickled down to mid-market brands, creating demand for accessible tools.

---

## 3. What Customers Did Before

**Hiring specialized 3D artists or studios:** The traditional solution for brands wanting 3D content. Quality is high but cost is significant ($5K–$50K+ per project), iteration is slow, and the output is typically a video or static asset — not an interactive, deployable web component.

**Blender plus Three.js pipeline:** The technical solution. A designer learns Blender (or hires someone who knows it), creates 3D assets, exports them, and works with a developer to implement them in Three.js or WebGL. This is capable but extremely time-consuming, requires multiple technical handoffs, and produces code that is opaque to designers — meaning future edits require the developer again.

**Spline community and remixing:** Spline has a community of users remixing existing 3D designs. This is a meaningful signal — the platform is generating its own usage ecosystem, meaning many users start by remixing rather than creating from scratch, lowering the initial skill barrier.

**Adobe Dimension and After Effects:** Adobe has made attempts at accessible 3D design tools. Dimension is focused on product mockups and still photography composites, not interactive web experiences. After Effects handles motion but exports video, not web-deployable interactive 3D.

**Rive:** The closest direct competitor in the interactive web animation space. Rive focuses on vector-based animation for apps and web — fast, lightweight, designer-friendly — but is 2D-first and does not handle true 3D geometry or immersive scenes.

---

## 4. Product Mechanics

Spline operates as a browser-native, collaborative 3D design platform:

**Creation layer:** Familiar design tool controls — selection, transform, materials, layers — adapted for 3D. Users can create and manipulate 3D objects using tools that feel like extensions of Figma or Sketch rather than Cinema 4D. The learning curve is calibrated for designers, not 3D artists.

**Material system:** Multi-layer materials with a library of prebuilt options. Supports standard PBR (physically-based rendering) materials as well as custom material creation. This handles one of the hardest parts of 3D design for non-specialists — achieving visually realistic or intentionally stylized surfaces without manual shader programming.

**Event and animation system:** Spline's interaction model allows designers to define behaviors using an event system — mouse enter/exit, scroll position, click, device orientation — without writing code. A 3D element that responds to cursor movement is created visually in Spline and deployed to the web as a component that maintains that behavior.

**Variables, Webhooks, APIs, and AI:** The platform allows designers to bring real-time data into their 3D scenes. A product visualization can update based on live inventory data via API, or a 3D dashboard element can reflect real-time metrics via webhook.

**Real-time collaboration:** Like Figma, Spline supports multiplayer editing with simultaneous access by multiple team members. Comments, shared links for review, and brainstorming modes enable distributed design workflows.

**Multi-platform export:** Spline exports to web (as embeddable components), apps (iOS/Android), and game engines. The platform is designed to produce production-ready output — the designer's creation deploys without a separate engineering translation step.

---

## 5. Key Wedge and Differentiation

**Designer-first 3D:** Every major product decision in Spline appears to be made with the Figma-trained designer as the reference user, not the Cinema 4D-trained 3D artist. The UX vocabulary (familiar design tools, layer system, material library) dramatically lowers the onboarding barrier for the target persona. This is not a simplified version of a professional 3D tool — it is a professional tool designed from scratch for a different kind of professional.

**Web-native export:** The most critical feature that competitive tools lack. Spline exports interactive 3D scenes as embeddable web components — meaning a designer can create an interactive 3D hero section and hand it to a developer as a code snippet that works in any web framework. No Three.js expertise required. This closes the design-to-production gap that has historically been the primary barrier to web 3D adoption.

**Community and remixability:** A community of Spline users sharing and remixing 3D designs creates a content library that lowers the starting barrier for new users. This is a network effect: more community templates make the tool more useful for new users, which brings in more creators, which generates more templates.

**AI plus 3D synthesis:** The integration of AI generation into a 3D design workflow positions Spline at the intersection of two high-growth vectors. A designer who can describe a 3D scene in natural language and have AI generate the base geometry, which they then refine and add interactivity to in Spline, represents a fundamentally different capability level than any prior generation of design tools.

---

## 6. Customer Profile

**Primary users:**
- **Product designers at tech companies:** Creating 3D UI elements, animated onboarding sequences, interactive product showcases for web and mobile
- **Brand and marketing designers:** Building immersive hero sections, 3D product visualizations, and animated brand elements for company websites
- **Frontend developers with design sensibility:** Using Spline to prototype and build interactive 3D experiences that they then embed in production code
- **Indie makers and design creators:** Building side projects, portfolios, and creative experiments using the free tier; many convert to paid when projects go to production

**Company profile for paid users:** Startup to mid-market companies in tech, e-commerce, and design-forward consumer brands. Larger agencies serving these clients. The sweet spot is likely companies that have a marketing or product design team but lack the budget for a dedicated 3D artist.

**Community segment:** Design students, independent designers, and creators who use Spline for learning, portfolio pieces, and community participation. This segment is primarily free but drives brand awareness and future professional adoption.

---

## 7. Business Model and Pricing

Spline appears to operate on a freemium model (described as "free 3D design software"), with paid tiers for production deployment and team features. Specific pricing is not disclosed in available materials.

**Reasonable inferences:**
- **Free tier:** Full design and editing capability, limited export options, watermarks on exports, or limited collaboration seats. Drives adoption and community participation.
- **Professional tier:** Paid individual subscription (~$12–$24/month range for design tools) that unlocks production-ready exports, removes watermarks, enables custom domains for shared links, and provides access to advanced features.
- **Team tier:** Per-seat pricing for design teams, with admin controls, shared team libraries, and enhanced collaboration features.
- **Enterprise tier:** Custom contracts for large design organizations with SSO, audit logs, dedicated support, and custom SLAs.

The $10M raise (Aug 2024) is modest for a design tool with serious platform ambitions, suggesting the company is either capital-efficient or still in the process of proving paid conversion at scale.

---

## 8. Competitive Landscape

**Figma:** The category reference point for browser-native, collaborative design tools. Figma is 2D-native. It has added some 3D-adjacent features but is not competing for the interactive 3D creation market. Figma is also a potential acquirer — adding native 3D capability to the Figma platform would be a natural product extension.

**Rive:** The closest design-tool competitor. Rive is a browser-native animation tool for interactive vector-based experiences. Strong in the app animation use case (iOS/Android Lottie-replacement), weaker in 3D and web immersive experiences. Rive has strong VC backing and competitive pricing.

**Blender plus Three.js (open source):** The professional alternative. Capability ceiling is much higher than Spline. Accessibility floor is much lower. Blender is free, which caps Spline's pricing power in the technical user segment.

**Adobe Substance/Dimension/Aero:** Adobe's 3D product suite. None directly addresses interactive web 3D. Adobe has enormous distribution but has not created a coherent web-interactive 3D workflow.

**Spline's key competitive risk:** A Figma 3D native module, or a Rive 3D expansion, would compete directly in the target market. Both companies have the engineering resources and design-community distribution to mount a credible challenge.

---

## 9. Expansion Path

**AI-assisted 3D generation:** The most natural and highest-impact product expansion. Integrating text-to-3D generation into Spline's creative workflow would dramatically lower the creative barrier and expand the addressable user base from "designers who want to learn 3D" to "anyone who wants to create 3D content."

**App platform expansion (iOS/Android):** The $10M raise announcement specifically mentioned Android support extension. 3D elements in mobile apps (onboarding animations, product showcases, game-like UI elements) are growing as mobile hardware becomes capable of rendering them smoothly.

**AR/VR integration:** The company's industry tags include AR. As spatial computing platforms mature (Apple Vision Pro, Meta Quest), the demand for 3D content created by designers will grow. Spline's existing 3D creation workflow is a natural precursor to AR/VR asset creation.

**E-commerce and product visualization:** 3D product visualization is a large and growing e-commerce use case — shoppers who interact with 3D product models convert at significantly higher rates. Spline could develop a product visualization module or API that allows e-commerce brands to deploy interactive 3D product viewers without engineering investment.

**Platform and marketplace:** The community and remixing model suggests a potential marketplace — where Spline users sell 3D templates, assets, and interactive components to other users — creating a platform revenue model that compounds with community growth.

---

## 10. What Is Missing from Public Data

- **User and revenue metrics:** No public disclosure of DAU/MAU, paying customer count, or ARR.
- **Conversion rate (free to paid):** Freemium design tools typically convert 3–8% of active users to paid. Spline's conversion rate and the primary trigger for conversion are unknown.
- **Competitive positioning vs. Rive:** Public materials do not acknowledge Rive as a competitor despite significant overlap in the interactive design for web market.
- **Founder profile depth:** Alejandro Leon is described only as "Designer and Developer with a thing for design and computer graphics." Prior work demonstrating capability to build and scale a design tools business is not detailed.
- **Enterprise traction:** Whether any enterprise companies (design agencies, large tech brands) have adopted Spline at scale and what the ACV looks like.
- **Technical architecture:** How Spline handles performance requirements of real-time 3D in the browser at scale, and what the engineering moat looks like relative to a well-funded competitor.
- **AI strategy specifics:** "AI integration" is mentioned but not described in detail. What generative AI capabilities exist today vs. are on the roadmap?

---

## 11. Founder Interview Questions

1. What are your key metrics today — specifically MAU, paid subscriber count, ARR, and the conversion rate from free to paid? What has been the trend on each metric over the past 12 months?

2. Rive is the most direct competitor in the interactive-design-for-web space. When you compete against Rive for the same user or customer, what are the top two reasons you win, and the top two reasons you lose?

3. Figma could add native 3D capability or acquire a 3D tool — they have the distribution, community, and engineering resources to build what you have. How do you think about that competitive scenario, and what is your moat if Figma enters your market directly?

4. The $10M raise in August 2024 specifically mentioned Android support. What is the product and market thesis behind mobile design, and how does it contribute to revenue today vs. the web use case?

5. Your AI integration claims (Variables, Webhooks, APIs, AI) are mentioned but not detailed. What are the specific generative AI capabilities in the product today, and what is the 12-month roadmap for AI-assisted 3D creation?

6. The Spline community and remixing model generates content that lowers onboarding barriers for new users. Have you measured the causal relationship — specifically, do users who start by remixing a community template have materially higher retention or paid conversion rates than users who start from scratch?

7. You have a team of 25 and raised $10M. What is your current runway, and what are the two or three specific milestones you are using this capital to hit before the next raise?

8. E-commerce 3D product visualization is a large and growing use case with high buyer willingness-to-pay. Have you made any moves into that market, and if not, is it a strategic priority or a deliberate avoidance?

9. A significant share of 3D design tools value comes from the asset/template ecosystem (libraries of 3D models, materials, environment presets). What does your asset library look like today, and is there a marketplace model — where creators can sell assets within Spline — in your product roadmap?

10. You are building a design tool in Reston, VA, not San Francisco or New York where most design-tool companies cluster. How does location affect your ability to hire design-sensitive engineers and designers, and what is your team composition between design/product and engineering?
