# Traces — VC Investment Memo

**Batch:** S19 | **Stage:** Growth | **Location:** San Francisco, CA | **Founded:** 2019
**Tagline:** Transform your video monitoring with AI

---

## 1. Industry Reality and Underlying Pain

Physical security and video surveillance generate an enormous volume of data that organizations cannot practically use. The average enterprise or campus security operation runs hundreds to thousands of cameras continuously. Most of this footage is never reviewed until after an incident—at which point analysts spend days manually scrubbing through footage to reconstruct what happened. When it is reviewed in real time, security operations center staff are overwhelmed by the volume of alerts, the vast majority of which are false positives triggered by lighting changes, animals, vehicles, or other non-threatening motion.

The deeper problem is that traditional video monitoring systems are passive recording devices, not active intelligence systems. They capture everything but analyze nothing. When something does happen—a theft, a safety incident, a person of interest entering a facility—the investigation process is labor-intensive, slow, and dependent on analysts who know the camera layout well enough to know where to look. At scale, this creates two simultaneous failure modes: too many false alarms that desensitize operators, and too few true detections that surface in time to prevent or rapidly respond to incidents.

Facial recognition has been deployed in some high-security contexts as a solution but has generated significant regulatory, civil liberties, and reputational backlash. Organizations need the analytical power of intelligent video without the liability of biometric identification—a gap that computer vision without facial recognition can fill.

---

## 2. Why This Problem Deserves a Company Now

Traces was founded in 2019, when deep learning for video understanding was maturing but had not been widely productized in the physical security market. The founding timing was prescient: the combination of generative AI capabilities (text-to-video-search), improved computer vision models, and cheaper edge inference hardware has significantly expanded what is possible since then.

Several forces sustain the market opportunity in 2026:

- **Generative AI integration:** Text-based forensic search ("find everyone wearing a red jacket who entered through the north entrance between 2pm and 4pm") is now feasible with natural language interfaces, dramatically lowering the skill requirement for investigators.
- **Regulatory tailwinds against facial recognition:** GDPR, CCPA, and various US municipal bans on facial recognition in public spaces create demand for privacy-preserving alternatives that can still do intelligent people-tracking.
- **Physical security market scale:** The global video surveillance market exceeds $50B annually and is growing; the analytics software layer attached to existing camera infrastructure is a high-margin software opportunity within a large installed base.
- **Enterprise operational use cases beyond security:** Retail analytics, occupancy management, and loss prevention extend the TAM beyond pure security into operations intelligence.

---

## 3. What Customers Did Before

Organizations managing video surveillance at scale have historically relied on:

- **Manual review:** Human operators watching camera feeds in real time (expensive, error-prone, and attention-fatiguing after 20–30 minutes) or reviewing recordings after incidents (slow and labor-intensive for forensics).
- **Basic motion-detection alarms:** Low-intelligence triggers that generate hundreds of false positives per day, causing alert fatigue and leading operators to ignore alarms entirely.
- **Facial recognition systems:** Deployed at airports, high-security facilities, and some retail; carries biometric data liability, regulatory exposure, and high error rates on certain demographic groups.
- **Legacy video analytics from camera vendors:** Axis, Milestone, Genetec, and Avigilon offer basic analytics (line-crossing, zone intrusion) that require per-camera configuration and produce rule-based alerts, not semantic search.
- **Forensic manual search:** An investigator watching 40 hours of footage at 4x speed across 50 cameras to find a single person—a task that takes days and is effectively impossible to complete in time-sensitive situations.

---

## 4. Product Mechanics

Traces operates as an AI video analytics layer that sits on top of existing camera infrastructure. The product has four core capabilities:

**Forensic Search:** Given a text description or reference image, Traces searches across all cameras and historical footage simultaneously to find matching individuals based on appearance attributes (clothing, build, gait, accessories) without using facial recognition. The company claims finding targets and closing cases in minutes rather than days.

**False Alarm Filtering:** Generative AI-powered alarm triage that analyzes the visual context of an alert before it surfaces to an operator—distinguishing between a genuine security event and a false positive caused by lighting, vegetation, animals, or vehicles. Processing 1M+ alarms per week is a meaningful scale signal indicating production deployments at real enterprise customers.

**Video Understanding / Generative Search:** Natural language video search ("find all instances of a person carrying a large package through the loading dock after 8pm") using generative AI to interpret both the query and the video content semantically, not just matching pixel patterns.

**Unique People Counting and Data Anonymization:** Anonymous occupancy analytics—counting unique individuals in spaces over time without storing biometric data—applicable to retail traffic analysis, facility management, and COVID-era contact tracing (as validated by Forbes coverage).

Integration is flexible: parallel deployment (adds Traces on top of existing infrastructure using RTSP streams or saved video), complete deployment (replaces legacy NVR infrastructure with a unified Traces-managed system), and API integration (embeds Traces capabilities into third-party platforms). This flexibility reduces displacement risk and accelerates enterprise sales.

---

## 5. Key Wedge and Differentiation

The primary wedge is the regulatory-safe position: Traces explicitly does not use facial recognition, which eliminates the most significant barrier to adoption in regulated industries (government, healthcare, retail in GDPR jurisdictions) and in organizations with civil liberties-conscious legal teams.

Additional differentiation:

- **Scale of alarm processing:** 1M+ alarms per week is a live signal of production infrastructure at meaningful scale—this is not a demo product.
- **Forensic search without biometrics:** The ability to find a specific individual across thousands of hours of multi-camera footage using appearance-based (not face-based) matching is technically non-trivial and genuinely useful for loss prevention, safety investigations, and law enforcement support.
- **Deployment flexibility:** Parallel, complete, and API deployment options mean Traces can land in any organization without displacing existing infrastructure investments—a significant reduction in sales friction.
- **Multi-year head start:** Founded in 2019, Traces has had 7 years to accumulate real-world footage data, refine models on production edge cases, and develop operational expertise that newer entrants cannot replicate quickly.

---

## 6. Customer Profile

**Primary verticals:** Physical security operators at enterprise campuses, commercial real estate, transportation hubs, retail chains, and public safety agencies.

**Most acute buyers:** Loss prevention teams at retail chains (where theft investigation is a continuous workflow and forensic search speed directly translates to recovery rates), security operations at data centers and corporate campuses (where access control and incident investigation are recurring needs), and building management companies with multi-site surveillance operations.

**Secondary verticals:** Retail operations analytics (unique visitor counting, traffic pattern analysis for store layout optimization), healthcare facility security, and smart city applications where privacy-preserving people analytics are explicitly required by policy.

**Expansion signal:** COVID-19 contact tracing validation (Forbes, 2020) demonstrated the technology's applicability to public health use cases—a signal that the people-tracking-without-biometrics capability is broadly applicable beyond traditional security.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed; based on the product structure, the likely model is:

**API usage:** Per-analysis-call pricing for customers integrating via the open API—aligning cost with the volume of footage processed or alarms analyzed. This model suits technology integrators and platform developers embedding Traces capabilities in their own products.

**Platform subscription:** Annual or monthly SaaS fees for the full UI-based system, likely tiered by number of cameras or camera streams, number of sites, and feature set. On-premises deployment likely carries a one-time license or higher-tier subscription pricing.

**Professional services:** Complex deployments (complete deployment replacing NVR infrastructure) likely involve scoping, configuration, and training components that generate services revenue alongside subscription fees.

The 10-person team at a company founded in 2019 suggests the business has found a sustainable operating model. The lack of public crunchbase funding information implies either bootstrapped operations or undisclosed early-stage funding.

---

## 8. Competitive Landscape

| Competitor | Gap vs. Traces |
|---|---|
| Genetec/Milestone (legacy VMS) | Basic rule-based analytics only; no semantic search or deep learning alarm filtering |
| Avigilon (Motorola Solutions) | Facial recognition-based approach carries regulatory risk; closed ecosystem |
| Verkada | Primarily camera hardware + cloud VMS; analytics nascent and proprietary to their camera ecosystem |
| BriefCam (Canon subsidiary) | Video analytics with search capability; uses some biometric features; less generative AI integration |
| Ambient.ai | AI security specifically for enterprise workplace; narrower use case |
| Drishti / Voxel | Manufacturing/warehouse-specific; not general-purpose physical security |

Traces' non-facial-recognition positioning and multi-vertical API strategy differentiate it from both legacy VMS vendors and newer camera-bundled analytics players.

---

## 9. Expansion Path

Near-term: deepen the generative AI video search capability (text-to-video queries are a rapidly improving capability that Traces should be investing in aggressively given the pace of multimodal model development). Expand the API ecosystem to enable third-party integrators to embed Traces capabilities in vertical-specific platforms.

Medium-term: build a data intelligence product on top of the anonymized people-flow data—retail heat maps, occupancy trends, traffic pattern analytics—that creates a second revenue stream separate from security use cases. This operational analytics layer addresses a different buyer (VP Operations, VP Real Estate) and widens the TAM substantially.

Long-term: the volume of footage processed (1M+ alarms per week suggests millions of video-minutes per week) creates a proprietary video training dataset that could support fine-tuned models for specific domains (healthcare facility behavior recognition, industrial safety compliance, retail shrink patterns) that generic computer vision models cannot match.

International expansion: the privacy-preserving approach is particularly well-positioned in GDPR-strict European markets where facial recognition bans are explicit and organizations need sophisticated video analytics that comply with data protection regulations.

---

## 10. What Is Missing from Public Data

- No disclosed ARR, customer count, or funding history—a 7-year-old company with a 10-person team has either found a profitable niche or has struggled to scale, and it is not clear which.
- The competitive differentiation against Genetec's and Milestone's increasingly capable analytics modules is not articulated in sufficient technical depth.
- The accuracy metrics for forensic search (false negative rate—how often does the system miss the target person?) are critical for enterprise adoption but not publicly disclosed.
- No named enterprise customer case studies are publicly available, making it difficult to assess adoption in specific verticals.
- The status of the technology post-COVID (contact tracing was a prominent use case in 2020) is unclear—whether that vertical produced lasting customers or was a temporary deployment.
- The relationship to edge AI hardware (required for real-time processing at camera scale) and the compute cost implications for on-premises deployments are not discussed.

---

## 11. Founder Interview Questions

1. You have been operating for 7 years with a 10-person team—what does the business look like today in terms of ARR, customer count, and revenue growth rate, and what has been the primary constraint on scaling faster?
2. Your 1M+ alarms per week processing claim is a strong signal—how many distinct enterprise customers generate that volume, and what is the average number of cameras per customer deployment?
3. The forensic search use case is compelling—what is your actual hit rate (recall) in production deployments when investigators are searching for a known person, and what are the primary failure modes?
4. The "without facial recognition" positioning is both a differentiator and a limitation—have you lost deals because customers specifically wanted facial recognition, and how do you address use cases where appearance-based matching is insufficient?
5. Generative AI video search (natural language queries) is a rapidly advancing open-source capability—how are you maintaining a technical moat as foundation models get better at video understanding?
6. Your integration options (parallel, complete, API) each have different GTM motions—which one drives the majority of your current revenue, and what does the sales cycle look like for each?
7. Retail loss prevention and physical security are very different buyers with different procurement cycles—which vertical has been your strongest, and what drove that concentration?
8. You have been operating since 2019 with no visible funding rounds—are you profitable, and if so, at what revenue level? If not, what is your current runway and fundraising strategy?
9. The COVID contact tracing use case got Forbes coverage in 2020—did that translate into lasting paying customers, and are there government or public health applications in your current pipeline?
10. Edge inference is often required for real-time video processing at scale—how much of your processing runs on-device versus in the cloud, and how does that architecture affect your gross margins and deployment complexity?
