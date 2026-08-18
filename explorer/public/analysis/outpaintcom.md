# Investment Memo: Outpaint.com

**YC Batch:** W21
**Stage:** Growth (4-person team, 5+ years operating)
**Location:** New York City, NY
**Tagline:** AI that expands any video to fit any screen
**Website:** https://outpaint.com/

---

## 1. Industry Reality and Underlying Pain

Video has become the universal language of digital marketing, entertainment, and communication -- but screens have not converged. A piece of content filmed in cinematic 16:9 for television must also work as 9:16 vertical for Instagram Reels and TikTok, square for Instagram feed, ultra-wide for YouTube banners, and potentially IMAX 1.43 or 180-degree fisheye for immersive formats. Each format requires a different crop, different composition, and sometimes entirely different footage.

This multi-format requirement creates a severe production bottleneck for any organization that produces video at scale. The traditional solution is to shoot multiple versions during production -- expensive and logistically complex. The post-production solution is to hire editors to manually reframe and extend each clip, which can mean hours of work per format. For brands running performance-based ad campaigns, where a single winning UGC (user-generated content) clip may need to be reframed into 8 to 10 formats for CTV, social, and OTT placements, this becomes a genuine cost and velocity problem.

The emerging world of UGC-driven performance advertising has made this especially acute. Performance marketers may test 50 to 200 creative variants per month. When a UGC video wins in testing, they want to scale it across every channel immediately -- but the original creator filmed in 9:16, and CTV requires 16:9. The reshoot is not an option. The cost of professional reframing for every winning creative is prohibitive at scale.

---

## 2. Why This Problem Deserves a Company Now

**Generative AI for video has matured to production quality.** The technical capability to synthesize photorealistic video that seamlessly extends an original frame became commercially viable around 2020 to 2022. The models available in 2024 to 2026 can generate expanded video that preserves every original pixel and fills the surrounding frame with contextually appropriate, motion-consistent content.

**The CTV advertising market is growing rapidly.** Connected television ad spend is growing at 20 to 30 percent annually as streaming platforms open inventory to performance marketers. Performance ad buyers who built their creative processes around mobile-first 9:16 UGC video must now convert that inventory to 16:9 for CTV without rebuilding entire creative production workflows.

**Content libraries are enormous and growing.** Studios, brands, and media companies have years of legacy content filmed in one aspect ratio that has never been repurposed for modern formats. Batch reframing of large libraries represents a significant one-time revenue opportunity.

**The managed service model captures buyers who want outcomes, not tools.** By offering a send-and-receive service (send a video, get a reframed cut back) rather than just software, Outpaint captures customers who do not want to learn another editing tool and are willing to pay for the outcome.

---

## 3. What Customers Did Before

**Shoot multiple versions:** For professional productions, film the same scene multiple times with different framing. Expensive, logistically complex, requires advance planning.

**Manual reframing in editing software:** Use Adobe Premiere, DaVinci Resolve, or Final Cut Pro to pan, zoom, and crop within the original frame. Loses visual information at the edges; cannot add content that was not in the original shot.

**AI-assisted auto-reframe tools:** Adobe Premiere Auto Reframe and CapCut auto-crop identify and follow the subject but still crop the original frame rather than expanding it -- they cannot generate new content in the extended area.

**Outsource to offshore editing teams:** Use services via Fiverr or dedicated post-production vendors for manual frame extension. Slower, quality-variable, not scalable.

**Simply not repurpose content:** Accept that a 16:9 video will have black bars or cropped composition on vertical placements. Many brands do this, accepting suboptimal performance.

Outpaint's differentiation is the outpainting technique applied to video -- not cropping, but genuinely expanding the canvas while preserving every original pixel. This is technically harder than image outpainting due to the temporal consistency requirement across frames.

---

## 4. Product Mechanics

Outpaint operates a fully managed service model.

**Intake:** Customer sends a video file (any format, length, or resolution) or pastes a link, along with specification of the target aspect ratio, crop, or perspective.

**Processing:** Outpaint's AI models process the video, extending the canvas to the target dimensions while preserving the original footage pixel-for-pixel within the original bounds and generating temporally consistent, contextually appropriate content in the expanded region. The challenge -- and the technical moat if it works -- is maintaining consistency of the generated area across thousands of frames in a clip.

**Delivery:** Returns a seamless expanded video file in the customer's chosen format, ready to publish. No plugins, no timeline work, no editing on the customer's end.

**API access:** For high-volume customers such as brands and agencies, an API is available for automated pipeline integration -- enabling a brand to programmatically submit winning creative and receive all format variants without human intervention.

**Supported formats:** At minimum 16:9 (widescreen), 9:16 (vertical), square, IMAX 1.43, 180-degree fisheye, and 360-degree -- a broader format range than most competitors.

**Primary use cases:** Ad Reframe (converting winning UGC ads from 9:16 to 16:9 for CTV placement) and general video format expansion for social media, broadcast, and immersive media. The company launched previously as QuickVid with short-form video generation features before narrowing to the reframing focus, suggesting a deliberate period of product iteration.

---

## 5. Key Wedge and Differentiation

**Canvas expansion versus cropping:** The fundamental technical distinction is that Outpaint adds new visual content to the frame rather than repositioning the existing frame. Auto-reframe tools from Adobe and others crop and track -- they lose information. Outpaint synthesizes -- it preserves all original information and adds more. For compositions where the subject is centered and the brand cares about showing environmental context, this is not a marginal improvement.

**Managed service versus software:** By handling the processing rather than selling software, Outpaint removes the learning curve and quality assurance burden from the customer. For performance marketers who are not video editors, this is often the decisive advantage.

**Multi-format from one submission:** One video submission can produce output for any canvas, simplifying asset management compared to running separate tools per format.

**API for automation:** The API targets the high-volume segment -- large brands and agencies that run creative testing at scale and need format conversion to be a zero-friction pipeline step, not a human task.

---

## 6. Customer Profile

**Primary buyer (performance marketing):** DTC brands and performance marketing agencies running UGC-based paid social campaigns at scale, needing to convert winning creatives to CTV format without reshoot cost. Decision-maker: Head of Performance Marketing, Creative Director.

**Primary buyer (media and entertainment):** TV and film studios, OTT platforms, and sports organizations converting legacy or new productions to new aspect ratios for new distribution windows. Decision-maker: Post-production supervisor, VP of Content Operations.

**Secondary buyer:** Social media managers at brands repurposing video content across platforms without hiring editors.

**Enterprise and API buyer:** Brands and agencies processing 100 or more video conversions per month who want automated pipeline integration rather than manual submission.

---

## 7. Business Model and Pricing

No public pricing. Based on the service model and "book a call" CTA for all conversions, this appears to be a sales-assisted model. Likely pricing structures include per-video pricing based on length, resolution, and number of output formats; monthly subscription tiers based on volume; and enterprise and API custom contracts.

At 4 people and 5-plus years of operation (founded 2020, W21 batch), the company has had significant time to find product-market fit. The pivot from QuickVid to Outpaint.com and the reframing focus suggests the current product is the result of that iteration. Revenue visibility is limited from public data.

---

## 8. Competitive Landscape

**Direct AI video reframing competitors:**
- Adobe Premiere Auto Reframe: Smart subject-tracking crop. Does not expand the canvas; loses edge information. Accessible to Adobe subscribers already.
- CapCut and TikTok tools: Strong auto-crop features for UGC creators but not for brand-scale API-driven workflows.
- Runway ML, Pika, Kling AI: Generative video tools that can perform some outpainting tasks, but their primary product is video generation. Growing fast and well-capitalized.
- Google Veo and OpenAI Sora: Foundation models that could theoretically perform outpainting as a feature. Not productized for this specific workflow yet, but a significant latent threat.

**Managed service competitors:**
- Professional post-production shops: Manual editing, expensive, slow, but trusted for high-stakes projects.
- Offshore editing services: Cheap, slow, quality-variable.

**The primary competitive risk:** The generative video space is moving extremely fast. If a frontier model provider bundles high-quality aspect ratio conversion into a low-cost subscription, the standalone Outpaint.com service faces existential pricing pressure. The moat must come from quality, managed-service positioning, or API integration depth -- not the underlying model capability alone.

---

## 9. Expansion Path

**Near-term:** Deepen the API and enterprise sales motion for performance marketing agencies and large brands running CTV advertising. The CTV advertising market specifically -- converting UGC 9:16 to 16:9 -- is a high-value wedge with clear ROI: a brand that spends significantly on a winning UGC creator's content can invest modestly in reframing and unlock CTV distribution without an expensive reshoot.

**Medium-term:** Expand into adjacent video transformation workflows -- subtitle and overlay repositioning for new aspect ratios, color grading adaptation, tempo adaptation for platform-specific length requirements. Become a comprehensive video adaptation platform rather than a single-transformation tool.

**Long-term:** Either become the infrastructure API that creative platforms and ad tech companies call when their users need format conversion (embedded in Canva, Figma, or major social platforms), or move up-market into a full creative adaptation platform for enterprise brand studios competing with Celtra and Smartly on creative automation for paid media.

**Content library digitization:** Major studios and broadcasters have massive archives of legacy-format content needing conversion for new distribution contexts. One-time but large engagements.

---

## 10. What Is Missing from Public Data

- Revenue and customer count: No financial data is public. Five-plus years of operation with 4 people raises questions about growth trajectory.
- Quality benchmarks: The core claim of every original pixel preserved and seamless expansion has no public accuracy data, artifact rate, or third-party evaluation. Quality is the entire product.
- Processing time and cost per video: The economics of a managed AI video service depend heavily on compute cost versus revenue per video.
- Pivot history rationale: The company launched as QuickVid with multiple products before focusing on outpainting. The strategic reasoning and learnings are not documented publicly.
- API customer case studies: No public cases showing how the API is used at scale or what results brands achieve.
- Competitive differentiation versus Runway and Kling: As frontier models add outpainting capabilities, the technical moat needs clearer articulation.
- Founder team depth: 4-person team at a company 5-plus years old. Whether the team has deep AI research capability or is primarily go-to-market focused is unclear.

---

## 11. Founder Interview Questions

1. Your company has been running for 5-plus years and launched at least four distinct products across QuickVid and Outpaint -- what did each iteration teach you, and why is the current reframing product the one that will achieve scale?

2. How does your outpainting model handle the hardest cases -- fast motion, complex backgrounds, multiple moving subjects -- and what is your artifact or quality failure rate on real customer submissions?

3. Runway, Pika, Kling, and Google Veo are all building generative video capabilities that include outpainting as a feature. What happens to your business if a frontier model provider offers expand any video to any aspect ratio for a very low per-minute cost in 18 months?

4. What is the current revenue run rate and growth trajectory, and what do the unit economics look like -- cost per video processed versus revenue per video?

5. Describe your ideal enterprise API customer -- what does their workflow look like, how many videos per month, and what is the contract value?

6. You claim to preserve every original pixel -- walk me through technically how you ensure perfect fidelity of the source region, especially with lossy input codecs and re-encoding.

7. Who are your best three current customers and what measurable business outcome have they attributed to using Outpaint -- for example, reduction in production cost, CTV performance improvement, or time to market?

8. The managed service model has low switching costs -- what prevents a customer from using Runway or another tool next month if the output quality is similar?

9. What is your compute infrastructure and margin structure? As video processing is GPU-intensive, how do you maintain margins as volume scales?

10. Is the longer-term vision to remain a focused video reframing service, or to expand into a broader creative adaptation platform -- and how does that choice affect hiring, pricing, and fundraising strategy?
