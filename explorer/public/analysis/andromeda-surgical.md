# Andromeda Surgical -- VC Analyst Investment Memo

**YC Batch:** S23 | **Location:** San Francisco, CA | **Category:** Medical Robotics, Hard Tech, AI, Medical Devices
**Team:** 12 | **Founded:** 2023 | **Website:** http://www.andromedasurgical.com
**Data Confidence:** High -- website fully crawled with timeline, technology description, clinical milestone, and partnership details

---

## Industry Reality and Underlying Pain

Surgical robotics is one of the most capital-intensive and high-impact segments of medical technology. Intuitive Surgical (Da Vinci) has dominated robotic surgery for two decades, generating over $6 billion in annual revenue and covering roughly 25% of eligible surgical procedures globally. The core insight that Intuitive proved is that robotics enables surgeons to perform minimally invasive procedures with greater precision and less fatigue. But there is a fundamental limitation in the current generation of surgical robots: they assist with the physical mechanics of surgery (steadier hand, smaller incisions, better optics) while leaving the cognitive burden of surgery entirely on the surgeon.

This cognitive burden is substantial and growing. A surgeon performing a complex endoscopic procedure must simultaneously maintain spatial orientation in a confined, fluid-obscured environment, recall the anatomy from pre-operative imaging, make real-time decisions about tissue identification, manage energy delivery to avoid thermal injury, and respond to unexpected findings. The mental load is particularly severe for less experienced surgeons (increasing the risk of complications) and for rare or complex anatomical variants. The consequence is significant variation in surgical outcomes: experienced surgeons at high-volume centers achieve substantially better results than average surgeons at community hospitals, creating a health equity problem tied to access to surgical expertise.

The endourology segment that Andromeda targets specifically -- Holmium Laser Enucleation of the Prostate (HoLEP) -- exemplifies this problem. HoLEP is considered the gold-standard treatment for benign prostatic hyperplasia (BPH), a condition affecting roughly 50% of men over 50. Despite its clinical superiority over alternatives, HoLEP adoption is limited because the procedure has a steep learning curve, typically requiring 50+ cases for a surgeon to become proficient. A GPS-like navigation system that provides real-time anatomical guidance would dramatically shorten this learning curve and expand access to the procedure.

## Why This Problem Deserves a Company Now

The enabling conditions are several. First, surgical AI and computer vision have matured to the point where real-time anatomical segmentation and spatial guidance during live surgery is technically feasible -- driven by the same advances in video understanding models that power autonomous driving. Second, the Da Vinci patent cliff has created new entrants (CMR Surgical, Medtronic Hugo, Johnson & Johnson Ottava) who are competing on cost but not on cognitive assistance, leaving a white space for an AI layer. Third, the regulatory pathway for AI-assisted (rather than AI-autonomous) surgical tools is becoming clearer -- the FDA has cleared multiple AI-assisted surgical tools, establishing precedent.

The founders bring exceptional credentials for executing in this space. Nick Damiano is the first YC medtech founder and the only 2x YC medtech founder: he founded Zenflow (treated 300+ patients, Class 3 FDA approval, $100M+ raised) and Avail MedSystems (launched in 1,000 hospitals, $120M raised, acquired by Mendaera). Kartik Tiwari co-founded Starsky Robotics and built the first driverless truck on a public road. The combination of deep medtech operating experience and autonomous systems expertise is unusually well-matched to this problem.

## What Customers Did Before

Surgeons learning HoLEP previously relied on proctorship programs (experienced surgeons traveling to their institution to supervise cases), cadaver labs for procedural training, and video review of their own cases. The proctorship model is expensive, logistically complex, and scales poorly: there are limited numbers of expert HoLEP surgeons available to proctor, and geographic access is uneven. Community hospitals outside major academic centers typically had no pathway to adopt HoLEP because they could not attract proctors.

For hospitals and health systems, the consequence was a portfolio of suboptimal procedures used instead of HoLEP: TURP (transurethral resection of the prostate) is more widely available but produces inferior long-term outcomes, and reoperation rates are higher. The total cost of suboptimal BPH treatment -- including complications, reoperations, and continued patient burden -- is substantial but not directly visible to any single decision-maker.

## Product Mechanics

Andromeda Surgical is building what they describe as the "intelligence layer for surgery," starting with endourology. The core technology is a surgical navigation system with several components. First, a spatial navigation component providing GPS-like guidance through human anatomy: real-time anatomical segmentation that identifies critical structures (prostatic capsule, external sphincter, blood vessels) during a live HoLEP procedure, displayed on an iPad interface. Second, an AI model trained on thousands of surgical cases that acts as a "sous surgeon," providing cognitive support for procedural decision-making in real time. Third, a platform architecture designed to be open and continuously updated with new capabilities and procedures over time.

The interface is deliberately tablet-based and surgeon-friendly rather than requiring a burdensome robotic training program. The company achieved a historic milestone in 2024: the world first robotic-assisted HoLEP procedure (RoLEP) at Universidad Catolica in Santiago, Chile, with Dr. Cristian Trucco using the tablet interface. The ASTRA clinical trial is now underway, led by Prof. Peter Gilling who pioneered HoLEP in 1997. Strategic partnerships have been announced with Richard Wolf (endoscopic imaging and surgical instrumentation) and Quanta System (holmium laser technology), providing access to established surgical hardware and global market channels.

## Key Wedge and Differentiation

The key wedge is the cognitive augmentation layer rather than the physical manipulation layer. Every other surgical robot in development competes with Da Vinci on the physical dimension (smaller footprint, lower cost, better instruments). Andromeda focuses on making surgery cognitively easier through AI-powered navigation and decision support -- a dimension that is orthogonal to the physical robot arms race and that addresses a larger unmet need. By targeting surgeons with an iPad interface rather than a new robotic platform, Andromeda dramatically reduces the capital barrier to adoption and the training burden.

The partnership with Prof. Peter Gilling -- who pioneered HoLEP in 1997 -- lends exceptional clinical credibility for the ASTRA trial and creates a relationship with the most influential voice in the procedure category. The partnerships with Richard Wolf and Quanta System provide access to established sales channels and hardware ecosystems in endourology, which are essential for reaching the urologist community globally.

## Customer Profile

The primary buyer is a hospital department (urology) or surgical center purchasing an AI-assisted navigation system. The user is the urologist performing HoLEP. The economic buyer evaluation includes capital cost, reimbursement pathway, training requirements, clinical outcome data, and FDA clearance status. Hospital capital equipment purchasing cycles are typically 12-24 months for new surgical technologies.

The initial target is academic medical centers and high-volume urology centers in markets where HoLEP is already practiced but surgeons want better navigation support, and in markets where HoLEP adoption is limited by surgeon training barriers. The international initial rollout (Chile, working with Prof. Gilling in New Zealand) suggests the team is prioritizing markets with lower regulatory complexity before US FDA submission.

## Business Model and Pricing

The surgical navigation market is typically structured as capital equipment (hardware/software platform) plus per-procedure fees or consumables. Andromeda likely sells or leases the navigation platform to hospitals and earns per-case fees when the system is used. Specific pricing is not disclosed. The typical ACV for surgical navigation systems is in the range of $100,000-500,000 for the platform plus $500-2,000 per case (inferred from comparable surgical technology business models). The company has 12 team members and was founded in 2023 with YC S23 backing -- at early commercial stage.

## Competitive Landscape

The surgical robotics market is dominated by Intuitive Surgical (Da Vinci) with approximately 7,000 installed systems globally. New entrants in robotic surgery include Medtronic Hugo, CMR Surgical Versius, Johnson & Johnson Ottava, and Asensus Surgical -- all of which focus on the physical robotic platform rather than AI-powered cognitive assistance. In the specific HoLEP navigation space, Lumenis and others make holmium laser systems but do not offer AI-guided navigation. The closest analogues to AI-assisted surgical navigation exist in orthopedic surgery (Stryker Mako, Zimmer Biomet Rosa) but not yet in endourology.

## Expansion Path

HoLEP is explicitly described as the first indication, with the platform designed for expansion to other endourological and endoscopic procedures. The vision of the platform as the "brain at the center of the operating room" suggests the long-term ambition is a procedure-agnostic surgical intelligence layer that can be applied across surgical specialties. Each new procedure is a new indication that requires clinical validation but leverages the same underlying platform.

## What Is Missing from Public Data

FDA clearance status and timeline are not disclosed. The specific technical architecture of the anatomical segmentation model (training data, model architecture, real-time performance) is not described. The results of the ASTRA clinical trial beyond the first procedure are not yet published. Pricing for the platform is not disclosed. The capital raised beyond YC is not publicly known. The team composition beyond Nick Damiano and Kartik Tiwari is not detailed.

## Founder Interview Questions

1. What is the FDA regulatory pathway for the Andromeda navigation system -- 510(k) or De Novo? What is the timeline to US clearance, and what predicate device are you citing?

2. The ASTRA clinical trial is underway -- what are the primary endpoints, how many sites are you targeting, and what is the timeline to publication?

3. Prof. Gilling pioneered HoLEP in 1997. What is the nature of your relationship -- is he a formal advisor, a consultant, or a clinical principal investigator? And what is the significance of his involvement for the ASTRA trial?

4. You describe the platform as designed for multiple procedures -- what are the 2-3 procedures after HoLEP that you plan to address, and what is the clinical validation required for each?

5. The international launch (Chile, presumably New Zealand with Gilling) precedes a US launch -- is this a regulatory strategy (CE mark first), a clinical trial strategy, or both?

6. How does the iPad interface connect to and interact with the endoscope and holmium laser during a procedure? What does the hardware integration look like in the operating room?

7. Nick Damiano raised $100M+ for Zenflow and $120M for Avail MedSystems. What did you learn from those experiences about fundraising, regulatory strategy, and commercialization that you are applying differently at Andromeda?

8. Kartik Tiwari led the team at Starsky Robotics to the first driverless truck on a public road. How does the technical complexity of surgical navigation compare to autonomous vehicles, and what autonomous vehicle techniques transfer to surgical AI?

9. What is the reimbursement story for HoLEP with AI-assisted navigation -- does the AI navigation system qualify for any incremental CPT code or reimbursement beyond the procedure itself?

10. Da Vinci was accused of creating surgeon dependence on the robot, which restricted surgeon mobility across hospitals. How does Andromeda plan to avoid similar concerns about surgeon dependence on your navigation system?
