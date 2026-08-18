# Investment Memo: Darkgrade

**Batch:** YC F24 | **Stage:** Pre-seed / Open-source | **Location:** Denver, CO | **Team:** 1  
**Website:** https://darkgrade.com | **Memo Date:** August 2026

---

## 1. Executive Summary

Darkgrade is building an open-source TypeScript protocol library that enables large language models to directly interface with camera image sensors via the standardized Picture Transfer Protocol (PTP / ISO 15740:2013). The company is a solo-founder project from Kevin Schaich (YC F24), currently positioned as a developer tool: 55kB bundled, zero-configuration, browser and Node.js compatible, with one major dependency. The vision is that cameras become first-class input devices for AI systems, extending LLM perception to the physical world through consumer and professional imaging hardware. At present, this is a very early-stage open-source infrastructure project with no disclosed revenue, limited public market data, and a single founder. The investment opportunity hinges almost entirely on whether the protocol layer Darkgrade is building becomes a foundational primitive for the next generation of AI-native camera applications.

---

## 2. Problem

Modern LLMs and vision models are powerful but architecturally disconnected from the physical layer of image capture. To use a camera with an AI system today, developers must manage vendor-specific SDKs, proprietary USB and Bluetooth stacks, and complex driver interactions -- all before a single pixel reaches the model. This glue-layer work is repetitive, brittle, and entirely non-differentiating for any developer building an AI application that needs real-time or on-demand image capture.

The Picture Transfer Protocol (PTP) is an ISO-standardized protocol (ISO 15740:2013) that governs how cameras expose their capabilities and transfer images over USB. It is vendor-agnostic in principle, yet no lightweight, modern, AI-oriented library exists to abstract it cleanly for JavaScript/TypeScript developers. Darkgrade fills that gap.

---

## 3. Solution and Product

Darkgrade is a TypeScript library with the following characteristics:

- **Zero configuration**: Automatic camera detection and vendor-specific feature negotiation
- **55kB bundled**: Lightweight, tree-shakable -- suitable for browser and server environments
- **One major dependency**: the usb package for Node.js environments
- **Pure TypeScript**: Full type safety and modern developer experience
- **Runs anywhere**: Browser (via WebUSB) and Node.js
- **Simple API**: Connect and control cameras with minimal code

The library implements the PTP/ISO 15740:2013 specification and exposes camera capabilities to JavaScript runtimes, enabling LLMs or any AI pipeline to programmatically trigger captures, download images, and query camera state. The developer interface abstracts away vendor-specific quirks (a camera compatibility matrix is included in documentation). The LLM-to-camera framing positions this as infrastructure for agentic AI systems that need eyes in the physical world -- surveillance, quality control, photography automation, accessibility tools, robotics vision, and consumer AI applications.

---

## 4. Market Opportunity

The direct market for a camera-interfacing TypeScript library is narrow by itself. The correct frame is the market for AI applications that need real-time physical-world perception through consumer or professional imaging hardware -- which is enormous and growing rapidly.

Potential application categories that benefit from a Darkgrade-style primitive include: AI photography assistants (automated composition, real-time feedback), industrial quality control (machine vision pipelines on commodity cameras), accessibility tools (AI-powered scene description), home automation (AI cameras that understand context rather than just motion), robotics and drones (lightweight vision pipeline for embedded systems), and creator tools (AI-directed photography, auto-bracketing, generative editing triggers).

The WebUSB specification and growing LLM API ecosystems create a favorable macro environment. However, this is a developer tool -- the path from open-source adoption to monetization requires a clear commercial layer that is not yet visible.

---

## 5. Business Model

No business model has been disclosed or is evident from available materials. The company is open-source first (GitHub presence, community-building via Discord and YouTube). Potential monetization paths include:

- **Hosted / managed protocol service**: Cloud relay for camera connectivity in enterprise or IoT deployments
- **Premium SDK or commercial license**: Advanced features, SLA, support for professional and industrial use
- **Proprietary AI layer**: A Darkgrade-powered cloud service that adds AI inference on top of the camera stream
- **Partnership / OEM**: Camera manufacturers embedding Darkgrade as a first-class integration layer

None of these are confirmed. The business model question is the single biggest risk in this memo.

---

## 6. Competitive Landscape

The competitive landscape is sparse but includes:

- **gPhoto2 / libgphoto2**: The dominant open-source camera-control library, written in C, Linux-centric, and not designed for web or AI pipelines. Browser and Node.js support with TypeScript DX is a genuine Darkgrade differentiation.
- **Vendor SDKs** (Canon EDSDK, Nikon ML SDK, Sony Imaging Edge SDK): Proprietary, vendor-locked, require NDA/registration, not suitable for general developer use.
- **WebUSB raw implementations**: Possible for expert developers but require deep PTP knowledge; Darkgrade abstracts this away.
- **AI camera hardware startups**: Companies like Brilliant Labs build AI hardware devices; Darkgrade is infrastructure that could sit beneath these.

The open-source strategy is the right go-to-market for a protocol library -- it mirrors the path of stripe.js, pdf.js, and similar browser-native infrastructure projects. The question is whether the market is large enough to support a venture-backed company on top of it.

---

## 7. Team

**Kevin Schaich** (Founder, CEO) -- The sole disclosed founder. LinkedIn and Twitter presence confirmed; bio is minimal. Technical credibility is implied by the quality of the open-source library and documentation, reflecting solid TypeScript and protocol engineering skill. The YC F24 acceptance is the strongest external signal of founder quality.

Single-founder risk is material here. There is no disclosed co-founder, no team, and no advisors listed. For an infrastructure play that needs both technical depth and go-to-market execution, the solo structure is a meaningful concern.

---

## 8. Traction and Milestones

- YC F24 acceptance -- the most significant external validation signal
- Open-source GitHub repository (github.com/darkgrade) -- star count not disclosed
- YouTube channel and Discord community -- developer-facing GTM in progress
- Zero disclosed revenue, paying customers, or enterprise pilots
- Documentation covering installation, quickstart, camera API, PTP overview, and feature compatibility matrix -- suggests a production-quality v1 library

For a developer-tool company, GitHub stars, npm weekly downloads, and Discord member count are the primary early traction metrics. None are currently disclosed.

---

## 9. Risks and Key Concerns

**Solo founder**: No co-founder, no disclosed team. Building both a technical open-source library and a commercial business is very difficult for one person.

**Unclear monetization path**: Open-source protocol libraries rarely become standalone venture-scale businesses without a clear commercial layer. The path from library adoption to revenue is not articulated.

**Narrow initial surface area**: PTP covers DSLR and mirrorless cameras well, but the broader camera ecosystem (smartphones, webcams, IP cameras, embedded vision) uses entirely different protocols (UVC, RTSP, MIPI CSI). Coverage gaps may limit TAM.

**LLM integration is still a positioning claim**: The product is a camera-control library. The LLM interface angle is aspirational -- there is no disclosed AI inference layer, model integration, or agent framework support in the current product.

**Competition from browser standards**: WebUSB is a browser-native API; Google and Mozilla control its evolution. A platform-level change could commoditize what Darkgrade is building.

---

## 10. Investment Thesis

Darkgrade is a high-risk, early optionality bet. The founding hypothesis -- that LLMs need a clean, standardized protocol to interface with physical cameras -- is technically sound and the timing is plausible. If AI agents increasingly need to perceive and act in the physical world, the camera-to-model interface layer is a real infrastructure gap, and a lightweight, TypeScript-native, browser-compatible library is the right form factor for modern developers.

The critical unknowns are: (1) whether the founder can execute commercially as well as technically; (2) whether the market for this specific primitive is large enough to support venture returns; and (3) whether the open-source-first strategy can convert developer adoption into a durable revenue model.

At this stage, Darkgrade reads more like a promising open-source project with a venture hypothesis attached than a company with a clear commercial path. It warrants a small check as a seed bet on both the founder and the infrastructure thesis, with a strong expectation of significant product and business-model evolution before a Series A.

**Preliminary recommendation: Small seed bet -- monitor developer traction metrics closely over the next 6-12 months.**

---

## 11. Scorecard

| Dimension | Rating (1-5) | Notes |
|---|---|---|
| Problem severity | 3 | Real friction, but not existential pain for most developers |
| Founder-market fit | 3 | Technical credibility assumed; domain depth unclear |
| Product differentiation | 4 | PTP abstraction in TypeScript is genuinely underserved |
| Market size | 2 | Protocol library TAM is small without a commercial layer |
| Business model | 1 | Not yet defined |
| Traction | 2 | Open-source launch, no revenue |
| Team completeness | 1 | Solo founder, no team disclosed |
| Competitive position | 3 | First-mover in TypeScript/browser PTP; defensibility unclear |
| **Overall** | **2.4** | Speculative seed option |

---

## 10 Founder Questions

1. The tagline is a protocol for LLMs to directly interface with image sensors -- can you demo a working end-to-end flow where an LLM agent uses Darkgrade to capture an image and act on it? What does that pipeline look like today?

2. What are your GitHub star count, npm weekly download numbers, and Discord member count? What does week-over-week growth look like?

3. PTP covers DSLRs and mirrorless cameras well. What is your plan for smartphones (USB PTP support is limited), webcams (UVC), and IP cameras (RTSP)? Is the TAM large enough with just DSLR/mirrorless support?

4. You are a solo founder. What is preventing you from bringing on a co-founder, and what does your ideal team look like in 12 months?

5. What is the first monetization event you are working toward -- a hosted service, a commercial license, an enterprise SDK tier? What does the path from open-source library to 1M ARR look like concretely?

6. Which specific AI application category (photography automation, industrial vision, accessibility, robotics) do you think will generate the first paying enterprise customer for Darkgrade, and why?

7. How does Darkgrade handle vendor-specific PTP extensions (Canon EOS extensions, Nikon proprietary opcodes)? What percentage of consumer cameras on the market are fully supported today?

8. Google and Mozilla control the WebUSB specification. How exposed is the Darkgrade business model to a breaking change in that standard, and what is your mitigation?

9. You are in YC F24. What have been the top 1-2 pieces of advice from your YC partners that have changed your direction, and what did you pivot toward as a result?

10. If you had to pick one exit path -- acqui-hire by a camera manufacturer, acquisition by an AI platform company, or building an independent venture-scale business -- which do you think is most likely, and how does that affect your decisions today?
