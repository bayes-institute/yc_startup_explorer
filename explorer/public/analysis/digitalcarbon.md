# Investment Memo -- DigitalCarbon

**Prepared:** August 2026
**Batch:** YC Summer 2024
**Stage:** Seed
**Sector:** AI Computer Vision, 3D Technology, B2B SaaS
**Location:** San Francisco, CA
**Group Partner:** Garry Tan
**Founders:** Guru Rao (CEO), Michael Nguyen (CTO)

---

## 1. Executive Summary

DigitalCarbon transforms ordinary images and videos captured on any smartphone into interactive, photorealistic 3D environments using Gaussian Splatting -- an emerging neural rendering technique that produces significantly higher fidelity and faster rendering than prior methods such as NeRF. The company is targeting a cross-sector opportunity across real estate virtual tours, e-commerce product visualisation, tourism, drone mapping, and digital twins. Founders Guru Rao and Michael Nguyen were the first and second hires at AssemblyAI (YC S17), where they built and scaled AI models from day one to 100+ employees -- a pedigree that signals both technical depth and the ability to navigate the build-sell-scale cycle. The company offers an API product (Gaussian Splatting API) and a consumer-facing application in early access. Key differentiators are claimed rendering speed (100+ FPS on everyday devices), no specialised hardware requirements, and the ability to edit rendered 3D environments. The market for 3D spatial computing is accelerating rapidly with Apple Vision Pro, Meta Quest, and spatial commerce investment driving demand. The primary risks are commoditisation of Gaussian Splatting as an open-source technique, competition from well-funded players, and the challenge of finding the highest-value vertical to focus on.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2024 |
| Batch | YC S24 |
| Team Size | Not disclosed |
| Products | Gaussian Splatting API + consumer app |
| URL | digitalcarbon.ai |
| Status | Early Access |

DigitalCarbon is positioning as "the Gaussian Splatting API" -- a developer-first infrastructure layer for 3D scene generation from 2D inputs. The consumer-facing product demonstrates use cases including AirBnB-style property tours, backyard/garden immersive walks, product showcases (shoe rack, Porsche, food items), and trail tours -- all generated from smartphone photos. The company is in early access mode, collecting interest across six verticals: product showcases, real estate tours, e-commerce, destination tourism, drone inspections, and digital twins.

---

## 3. Problem and Market Opportunity

**Problem:** Creating immersive, photorealistic 3D content has historically required:
- Specialised hardware (360-degree cameras, LiDAR scanners, Matterport hardware at $3,500+)
- Expensive professional services (3D artists, photogrammetry specialists)
- Slow processing pipelines (hours to days for a single scene)
- High rendering requirements (cannot run at interactive speeds on consumer devices)

The result: 3D content has been confined to large enterprises and gaming, leaving the 200M+ small businesses and individual creators who could benefit from 3D visualisation effectively locked out.

**Market verticals and sizes:**
- **Real estate virtual tours:** Matterport had $136M revenue in 2023; estimated $2B+ addressable market for virtual property walkthroughs globally
- **E-commerce 3D:** Shopify, Amazon, and others are investing heavily in 3D/AR product visualisation; studies show 40%+ conversion lift with 3D product views
- **Tourism:** $9T global tourism industry; destination previews and immersive marketing are high-value applications
- **Drone mapping and inspection:** $5B+ market for aerial survey and infrastructure inspection
- **Digital twins:** $26B market by 2027 per multiple analysts
- **Spatial computing / AR/VR content:** Apple Vision Pro launch signals hardware inflection point

**Combined TAM:** Conservatively $10-15B across served verticals; the e-commerce and real estate verticals alone represent a $3-5B SaaS opportunity.

---

## 4. Product and Technology

**Gaussian Splatting -- technical foundation:**
Gaussian Splatting (specifically 3D Gaussian Splatting / 3DGS, introduced in 2023) represents a significant advance over prior neural rendering methods:
- **vs. NeRF (Neural Radiance Fields):** NeRF requires minutes per frame to render; 3DGS renders at real-time speeds (100+ FPS achievable) because the scene is represented as explicit Gaussian primitives that the GPU rasterises directly
- **vs. Photogrammetry:** Traditional point-cloud methods produce meshes requiring manual cleanup; Gaussian Splatting produces continuous, photorealistic representations directly from photos
- **vs. Matterport:** Matterport requires proprietary hardware ($3,500+ camera); DigitalCarbon requires only a smartphone

**DigitalCarbon's claimed advantages:**
- 100+ FPS on everyday devices (vs. most 3DGS implementations requiring high-end GPUs)
- No specialised hardware -- any camera works
- Editable 3D environments (most 3DGS outputs are not easily editable post-generation)
- API-first for developer integration

**Technical moat assessment:** Gaussian Splatting is an open-source technique (the original paper and reference implementation are publicly available). The moat lies in:
1. Inference optimisation (Michael Nguyen's "make GPUs go brrrr" bio suggests deep GPU optimisation expertise)
2. Training pipeline for fast reconstruction from sparse photos
3. Editing capabilities on top of the 3DGS representation
4. Mobile/web rendering optimisation for the 100+ FPS claim on everyday hardware

---

## 5. Business Model and Revenue

**API product:** Developer-facing API for Gaussian Splatting reconstruction and rendering. Likely priced per scene processed, per API call, or on a subscription tier with volume limits. API businesses in AI infrastructure typically carry 70-80% gross margins.

**Consumer/SMB app:** Direct access via the app for non-developers; pricing likely per tour generated or subscription.

**Likely customer segments and willingness to pay:**
- Real estate agents: $50-200/property for a virtual tour (Matterport charges ~$350/scan on hardware alone)
- E-commerce brands: $100-500/product or monthly SaaS for API access
- Tourism operators: $500-2,000/destination for immersive previews
- Enterprise drone/inspection: $1,000-10,000/project

**Revenue signals:** Company is in early access; no public revenue figures. The verticals listed suggest early customer discovery across all six, which may indicate lack of focused sales motion.

---

## 6. Traction and Customers

**Observable signals:**
- Product is live and functional -- demo gallery shows real, high-quality 3D scenes (AirBnB tour, products, outdoor environments)
- Early access waitlist is collecting leads across six verticals -- indicates market interest
- YC S24 selection with Garry Tan as GP -- validated by top-tier accelerator
- 0 job postings open -- may indicate team is small and heads-down on product/technology

**Gap:** No named customers, no disclosed ARR, no user count. The demo quality is strong, which suggests the core technology works, but commercial traction is unknown.

---

## 7. Competitive Landscape

| Competitor | Approach | Weakness vs. DigitalCarbon |
|---|---|---|
| Matterport (MTTR) | LiDAR hardware + cloud processing | Requires $3,500+ hardware; slow rendering; no AI editing |
| Luma AI | NeRF + Gaussian Splatting | Well-funded ($43M), consumer-facing; strong direct competitor |
| Polycam | Photogrammetry + NeRF/3DGS | Strong mobile app; editing layer less developed |
| Niantic (8th Wall) | AR/spatial web platform | AR overlays, not full 3D reconstruction |
| RealityCapture / Agisoft | Photogrammetry | Requires expensive hardware; legacy UX |

**Key competitive threat -- Luma AI:** Luma AI is the most direct competitor. Well-funded, good quality 3DGS output, consumer and API facing. DigitalCarbon needs to differentiate on rendering speed on everyday hardware, editing capabilities, or vertical-specific workflows.

**Key competitive threat -- open-source ecosystem:** The 3DGS technique is open-source. Well-resourced companies can build competing implementations. Differentiation must be at the application/workflow/UX layer, not the core algorithm layer.

---

## 8. Team Assessment

**Guru Rao -- Co-Founder and CEO**
- First hire and AI Lead at AssemblyAI (YC S17) -- joined as employee #1, scaled the company from 1 to 100+ employees
- AssemblyAI is one of the most successful YC AI companies, known for high-quality AI APIs with strong developer GTM. Guru's experience building and selling AI API products is directly applicable
- Background in AI since 2015 -- genuine AI depth

**Michael Nguyen -- Co-Founder**
- Second hire at AssemblyAI -- parallel background to Guru; deep in AI model building from AssemblyAI's earliest days
- Bio: "Make GPUs go brrrr" -- signals hardware/inference optimisation focus, which is exactly the technical challenge in making Gaussian Splatting run at 100+ FPS on consumer devices

**Team Assessment:** Exceptional technical pedigree. Both founders built and scaled an AI API company from day one -- they know how to build API infrastructure, how to sell to developers, and how to scale AI models to production. The AssemblyAI background is a genuine information advantage for the API-first go-to-market. The gap: neither founder bio mentions 3D graphics or computer graphics background -- the Gaussian Splatting domain is new to them, which is worth probing in diligence.

---

## 9. Investment Thesis

**Bull case:** Spatial computing is at an inflection point. Apple Vision Pro (spatial OS), Meta Quest (consumer AR/VR), and the explosion of e-commerce 3D investment all point to massive demand for photorealistic 3D content creation tools that work without specialised hardware. DigitalCarbon is building the API infrastructure layer for this moment -- analogous to AssemblyAI's position in speech AI APIs, built by the same people. If they can achieve and defend technical leadership in fast, editable Gaussian Splatting reconstruction, they become the Twilio of spatial content -- the API every real estate platform, e-commerce company, and spatial app integrates rather than building themselves.

**The key unlock:** The "editable" claim is the most differentiating. Most 3DGS pipelines produce frozen scene representations. If DigitalCarbon has solved editable Gaussian Splatting at interactive frame rates, that is a genuine defensible product that Matterport, Luma, and open-source implementations cannot easily replicate.

---

## 10. Key Risks

| Risk | Severity | Mitigation |
|---|---|---|
| Gaussian Splatting commoditisation (open-source) | High | Editing layer + rendering optimisation as defensible IP |
| Luma AI direct competition (well-funded, similar product) | High | DigitalCarbon needs clear differentiation on specific vertical or technical capability |
| Vertical sprawl -- six industries without focus | Medium | Must pick one or two verticals to win first |
| No disclosed traction or customers | Medium | Demo quality is strong; commercial validation needed |
| 3D content creation market education still required | Medium | Apple Vision Pro and spatial commerce are accelerating this |
| GPU inference costs at scale | Medium | Efficient inference is a competitive advantage if solved |

---

## 11. Recommendation and Rating

**Rating: CONDITIONAL INTEREST -- TECHNICAL DILIGENCE REQUIRED**

DigitalCarbon has an exceptional founding team with directly applicable experience (AssemblyAI API business), a genuine technical foundation (Gaussian Splatting is real and impressive), and a well-timed market opportunity. The risks are the commoditisation of the underlying technique and the lack of disclosed commercial traction. The critical questions: Can the company demonstrate defensible technical advantages in editing and mobile rendering? And which vertical shows the strongest early commercial pull? If the technical moat is real and one clear vertical emerges, this is a compelling seed investment.

**Suggested entry point:** Seed ($500K-$2M check in a $5-10M round) contingent on technical demo validation of the editing claims and early customer discovery data from the six verticals.

---

## 10 Founder Questions

1. **Can you give us a live technical demonstration of the editing capability on a Gaussian Splat scene -- specifically adding, removing, or modifying elements in a generated 3D environment?** The editing claim is the most differentiating; we need to see it working, not just described.

2. **What is the processing time from photo upload to interactive 3D scene for a typical use case (say, a 1,000 sq ft apartment)?** Speed of the pipeline is a core UX claim; the specific number matters for customer evaluation.

3. **How does your rendering approach achieve 100+ FPS on everyday devices -- what is the specific optimisation you have built on top of standard 3DGS?** This is the technical moat question; we want to understand what is proprietary vs. open-source.

4. **Which of the six verticals has shown the strongest early commercial interest, and have you signed any paying customers yet?** Vertical focus is the most important strategic decision at this stage.

5. **Luma AI is your most direct competitor with significant funding and similar technology. What is your honest assessment of your product versus theirs today, and where do you win?** We expect founders to have a clear-eyed view of competitive positioning.

6. **Your backgrounds are in speech AI APIs (AssemblyAI) -- how did you gain expertise in 3D rendering and Gaussian Splatting, and are there any advisors or team members with computer graphics backgrounds?** Domain expertise gaps need to be identified and mitigated.

7. **What is the unit economics of your API product -- cost per scene processed vs. price per scene charged, and what do gross margins look like today?** Inference cost is a key concern in AI API businesses.

8. **Matterport charges per scan for hardware-dependent tours. What is your pricing model for an equivalent real estate tour, and what is the workflow from a realtor's perspective?** Real estate is likely the most immediately monetisable vertical; the specific buying experience matters.

9. **The Apple Vision Pro and Meta Quest are potential platform risks -- if Apple ships a native "scan your space" feature with similar quality, how does that affect your business?** Platform risk is a structural concern in any spatial computing business.

10. **What does your API developer adoption look like -- how many developers have signed up for early API access, and what are they building?** Developer adoption is the leading indicator for an API-first business; the YC S24 network and AssemblyAI alumni community are natural early adopter pools.
