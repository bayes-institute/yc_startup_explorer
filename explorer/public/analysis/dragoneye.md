# Investment Memo: Dragoneye

**Batch:** YC W24
**Stage:** Pre-seed / Seed
**Location:** New York City, NY
**Team Size:** 2
**Website:** https://dragoneye.ai/
**YC Partner:** Diana Hu

---

## 1. Executive Summary

Dragoneye enables developers to build custom video and image detection models in under five minutes
— without writing model training code, annotating training data, or performing any machine learning
work. The platform has evolved from a basic object detection API to a full-stack vision AI platform:
conversational model building, attribute detection beyond bounding boxes, native object tracking
across video timelines, an MCP server for AI-agent integration, and pay-as-you-go API pricing.
Founded in 2023 and completing YC W24, Dragoneye is building in a market where computer vision has
historically required specialized ML expertise. The ability to compress a weeks-long workflow into
minutes for any developer is a genuine workflow transformation. With a two-person team and an active
technical blog indicating ongoing product development through mid-2026, Dragoneye represents an
early-stage computer vision infrastructure bet with real product velocity.

---

## 2. Company Overview

Dragoneye was founded in 2023 and completed YC Winter 2024. Based in New York City with a two-
person team, the company builds developer tooling for computer vision — enabling any developer to
create production-ready object detection models for images and video without ML expertise. The
product is accessible via a playground at playground.dragoneye.ai and a production API with pay-as-
you-go pricing. Recent product releases include an MCP server (July 2026), native object tracking
(July 2026), attribute detection (April 2026), and an AI-powered conversational model builder
(April 2026).

---

## 3. Problem Statement

Computer vision has historically been a specialist skill. Building a custom object detection model
for a production application requires:

- **Training data annotation:** Labeling hundreds or thousands of images with bounding boxes —
  time-consuming, expensive, and expertise-requiring.
- **Model training expertise:** Selecting architectures, tuning hyperparameters, managing training
  infrastructure.
- **Deployment complexity:** Containerizing, serving, and monitoring vision models in production.
- **Iteration overhead:** Changing detection requirements (new object classes, new attributes)
  restarts the full annotation and training cycle.

This friction has kept computer vision features out of most applications — not because the use
case does not exist, but because the development cost is prohibitive for teams without dedicated
ML engineers.

---

## 4. Solution and Product

Dragoneye product stack as of mid-2026:

- **Conversational model builder:** Describe what you want to detect in natural language; the
  platform builds a detection model without requiring annotation work.
- **Zero-shot object detection:** Detect objects without training data, outperforming Google and
  Amazon in detection granularity per the company launch.
- **Attribute detection:** Extract structured attributes (color, condition, count, etc.) from
  detected objects — capabilities that go beyond bounding boxes.
- **Native video object tracking:** Track objects across entire video timelines with category and
  attribute classifications, timestamps, and bounding boxes — enabling instance counting and
  spatial-temporal reasoning.
- **MCP server:** Let coding agents (Claude, Cursor, etc.) build Dragoneye models and wire vision
  detection directly into applications — from stubbed UI to working vision feature in ~10 minutes.
- **Production API:** Pay-as-you-go and volume pricing with a pricing calculator and SDK support
  across major languages.

The MCP integration is strategically timely. As AI coding agents become the primary development
interface, an MCP server means Dragoneye features get embedded into application code by the agent
itself — a powerful new organic distribution vector.

---

## 5. Market Opportunity

Computer vision as a service is a large and growing market:

- The global computer vision market is projected to exceed $19B by 2027, growing at 7-8% CAGR.
- The developer tools and MLOps segment is growing faster as companies seek to reduce ML
  infrastructure burden.
- Target customers include any development team needing vision capabilities: retail (inventory,
  loss prevention), manufacturing (defect detection), media (content moderation), security
  (object tracking), logistics (package detection), sports analytics, and consumer apps.

The most compelling market signal is the breadth of potential applications. Any application that
can benefit from understanding what is in an image or video is a potential Dragoneye customer.

---

## 6. Business Model

Dragoneye uses a pay-as-you-go model for individual developers and small teams, with volume pricing
for higher-throughput enterprise use cases. Pricing is based on video processing volume. This is a
metered API model with:

- **Natural expansion:** Customers who build vision features grow usage as their applications
  scale, driving net revenue retention without active sales motions.
- **Low-friction entry:** Pay-as-you-go removes procurement friction for developer adoption.
- **Enterprise upside:** Volume pricing creates a path to meaningful ACVs for high-throughput
  production workloads in retail, manufacturing, or media.

---

## 7. Traction and Metrics

- YC W24 with active status as of August 2026, over two years post-batch.
- Sustained product velocity: four meaningful product releases documented from February 2025
  through July 2026.
- Live playground at playground.dragoneye.ai, indicating real user access.
- Three YC launch posts, indicating ongoing community engagement.
- Active technical blog authored by the founder, demonstrating investment in developer awareness.
- No disclosed paying customer count, ARR, or growth metrics.

The product evolution from basic detection to attribute detection, video tracking, and MCP
integration over 18 months indicates a team shipping consistently — rare for a two-person shop.

---

## 8. Competitive Landscape

| Competitor | Positioning |
|---|---|
| Google Cloud Vision AI | General-purpose vision API; not customizable without ML work |
| Amazon Rekognition | AWS-native vision API; custom models still require annotation |
| Azure Computer Vision / Custom Vision | Enterprise-grade; requires annotation and training |
| Roboflow | Dataset management and model training with annotation tools; more ML-heavy |
| Scale AI | Data annotation at scale; upstream of model training, not a self-serve API |
| Clarifai | Computer vision platform; enterprise focus and complex setup |

Dragoneye differentiation: zero annotation required, conversational model building, sub-5-minute
time-to-production, and MCP integration for AI-agent-native development. Legacy providers require
significant ML expertise and annotation investment. This is not a marginal improvement — it is an
order-of-magnitude reduction in effort required to deploy a working vision feature.

---

## 9. Team Assessment

**Alex Liao — Founder**

Liao brings a combination of quantitative rigor (UPenn Physics and CS), Wall Street engineering
discipline (Jane Street), and consumer product engineering experience (Facebook). This is an
unusual and valuable combination for a computer vision infrastructure company: the quant background
suggests comfort with mathematical model design, the Jane Street experience implies engineering
precision under production constraints, and Facebook experience provides scale infrastructure
intuition.

YC partner Diana Hu is a strong match — she has deep expertise in AI and developer tools and has
advised multiple computer vision and AI infrastructure companies through YC.

Primary concern: a two-person team limits BD capacity, enterprise sales, and customer success
simultaneously with product development. Hiring needs are urgent as production workloads scale.

---

## 10. Investment Thesis

**Bull case:**

1. **Democratization of computer vision is a real and large market:** The combination of LLMs
   and vision APIs is making computer vision accessible to every developer, not just those with
   ML teams. Dragoneye is building exactly the infrastructure layer this transition requires.
2. **MCP integration as distribution flywheel:** As AI coding agents become the dominant
   development interface, Dragoneye MCP server means vision capabilities get embedded into
   applications by agents themselves — a new organic distribution channel that did not exist
   two years ago.
3. **Product velocity signals technical credibility:** Four meaningful releases in 18 months from
   a two-person team — tracking, attribute detection, conversational builder, MCP server — is
   strong evidence of a fast-moving, technically capable operation.
4. **Video is the frontier:** Video detection and tracking is significantly harder than image
   detection. Native video object tracking positions Dragoneye ahead of competitors still
   focused primarily on static images.

**Bear case:** Hyperscalers (Google, Amazon, Microsoft) are investing heavily in no-code and
low-code vision tooling. If they close the ease-of-use gap, Dragoneye differentiation narrows.
A two-person team may not build the enterprise sales motion required to reach institutional
customers before a better-funded competitor does.

**Verdict:** Compelling early-stage computer vision infrastructure bet. Strong product-founder fit,
genuine technical differentiation, and well-timed positioning relative to the AI-agent development
wave. Suitable for seed investment at an appropriate valuation given early commercial stage.

---

## 11. Risk Factors

| Risk | Severity | Likelihood | Notes |
|---|---|---|---|
| Hyperscaler no-code vision tooling | High | Medium | Google and Amazon are closing the ease-of-use gap |
| Two-person team capacity | High | High | BD, sales, and CS cannot be handled by two engineers |
| Commodity pricing pressure | Medium | Medium | Vision API pricing has trended down industry-wide |
| Model accuracy at production scale | Medium | Unknown | Zero-shot detection degrades on niche use cases |
| Customer concentration | Medium | Unknown | Early customers may represent outsized revenue share |
| MCP ecosystem dependency | Low-Medium | Low | Relies on continued growth of AI coding agent adoption |

---

## 10 Questions for the Founder

1. What is your current revenue, and what does the customer mix look like across developer
   accounts, small teams, and enterprise or high-volume customers?

2. How does your zero-shot and conversational model detection accuracy compare to labeled-data
   models trained in Roboflow or Google Custom Vision on standardized benchmarks? Where does
   your approach underperform relative to fully supervised alternatives?

3. The MCP server is a new distribution channel. Have you seen measurable developer adoption
   through agent-driven integration, and how does the activation rate of MCP-sourced signups
   compare to organic signups through the playground?

4. What are the three most common use cases among your paying customers? Are there vertical
   concentrations (retail, manufacturing, media) that suggest a beachhead market worth doubling
   down on?

5. Video processing at scale is compute-intensive. What is your infrastructure cost per minute
   of video processed, and at what volume does your gross margin become attractive to investors?

6. How do you handle edge cases — objects Dragoneye has never seen, adversarial inputs, or use
   cases where zero-shot detection consistently fails? What is your customer support process
   when model accuracy is insufficient for a production use case?

7. What does the product roadmap look like for the next 12 months? Are you deepening video
   capabilities, expanding to new modalities, or building enterprise features (SSO, SLA,
   dedicated infrastructure)?

8. Google and Amazon both offer pay-as-you-go vision APIs with improving no-code customization.
   What is your specific technical differentiation that would survive a direct feature-for-feature
   comparison with Custom Vision or Vertex AI Vision?

9. What is your current burn rate and runway, and what milestones would a seed round enable
   you to hit over the next 18 months?

10. What functions are you most capacity-constrained on today — engineering, sales, or customer
    success — and who would you hire first with new capital to unblock the biggest bottleneck?
