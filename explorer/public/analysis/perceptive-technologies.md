# Perceptive Technologies -- VC Investment Memo

**Batch:** W20 | **Stage:** Series A (closed) | **Location:** Boston, MA | **Team:** 25
**Sector:** Dental MedTech -- Robotics + AI + Advanced Imaging
**Website:** perceptive.io

---

## 1. Industry Reality and Underlying Pain

Dentistry is a $452 billion global industry operating almost entirely on techniques and equipment that have not fundamentally changed in decades. The clinical workflow for restorative procedures -- the crown, the filling, the root canal -- typically involves two one-hour appointments, ionizing radiation (X-ray or CBCT), imprecise manual preparation, and a lab fabrication step. The patient experience is defined by anxiety, radiation exposure, scheduling friction, and high cost. The practice experience is defined by chair-time bottlenecks and margin compression.

The deeper structural problem is access. Roughly 77 million Americans live in dental health professional shortage areas. Dentist density is unlikely to scale fast enough through conventional training pipelines. The only viable path to expanded access at constant cost is throughput amplification -- doing more per chair-hour without sacrificing clinical quality.

---

## 2. Why This Problem Deserves a Company Now

Three enabling technologies converged at exactly the moment Perceptive was founded. First, miniaturized OCT (Optical Coherence Tomography) sensors became manufacturable at a scale that allows an intraoral handheld form factor. Second, AI image analysis of volumetric 3D data matured to where caries detection exceeds 90% accuracy versus roughly 45% with conventional 2D X-rays. Third, surgical robotics miniaturized sufficiently to fit inside a dental operatory and respond to real-time imaging feedback with sub-millimeter precision.

None of these three conditions held simultaneously five years earlier. No single vendor had assembled all three into an integrated system. The window for a platform approach -- rather than a point-solution device -- is open precisely because enabling technologies are mature enough to build on but not yet commoditized.

---

## 3. What Customers Did Before

Before Perceptive, the standard of care involved:

- **Diagnosis via 2D X-ray or CBCT:** ionizing radiation and limited subsurface detail; decay identified only after it has progressed substantially
- **Manual preparation:** dentists use drills guided by tactile feedback and trained intuition with no real-time imaging overlay
- **Two-visit workflows:** crown preps require an impression, external lab fabrication, a temporary crown, and a second appointment -- typically two hours of chair time spread across weeks
- **Specialist referral for complex cases:** root canals and complex restorations referred to endodontists, adding cost, scheduling delays, and patient attrition

The current system is both quality-constrained and throughput-constrained. The dentist is the bottleneck.

---

## 4. Product Mechanics

Perceptive is building an integrated three-layer system:

**Layer 1 -- Advanced Imaging (OCT Scanner):** A handheld intraoral scanner using Optical Coherence Tomography captures real-time 3D volumetric data. OCT sees below the gum line, through fluids, and beneath the tooth surface -- detail impossible with X-rays. No ionizing radiation means repeated scanning during a procedure is clinically safe. Hardware is still in prototype and industrial design finalization phase.

**Layer 2 -- AI Diagnostics and Treatment Planning:** Volumetric OCT data feeds an AI model that identifies caries earlier and with greater accuracy than X-ray-based diagnosis. The AI generates a treatment plan -- effectively a cutting map -- specifying what tissue to remove and where healthy structure must be preserved. This plan feeds the robotic layer.

**Layer 3 -- Surgical Robotics:** The robotic system executes the treatment plan with a target of approximately one minute of active cutting time. Designed to operate safely under patient movement conditions -- a non-trivial challenge given dental chairs are not surgical theaters. Target outcome: full crown preparation in a single visit, down from two visits averaging two hours each.

The integration is the moat. Imaging drives AI, AI drives the robot, and the robot feeds positioning data back to the imaging system -- a closed loop no combination of separate point products can replicate.

---

## 5. Key Wedge and Differentiation

The wedge is the imaging modality. Dentists have no tool today providing subsurface, radiation-free, real-time 3D imaging at chairside. Selling the OCT scanner as a standalone diagnostic upgrade creates the installed base and data flywheel that subsequently justifies the robotics system.

Key differentiators:
- **Proprietary OCT hardware:** no existing dental imaging vendor offers handheld chairside OCT; this is a new modality, not an incremental improvement
- **No ionizing radiation:** a regulatory and patient-experience advantage that compounds as radiation risk awareness grows
- **End-to-end integration:** competitors address one layer; Perceptive owns the full stack
- **Procedure time compression:** from a two-visit, two-hour workflow to a single-visit robotic procedure -- a step-change in throughput that speaks directly to practice economics

---

## 6. Customer Profile

Primary customers are dental group practices and DSOs (Dental Service Organizations), where capital equipment economics spread across multiple chairs. Secondary customers are high-volume solo practitioners in urban markets. Underserved community health centers are a longer-term segment aligned with the access mission but require grant or government-reimbursed commercialization paths.

The buyer is the practice owner or DSO procurement team. The clinical champion is the treating dentist. Economic value proposition: (a) fewer write-offs from two-visit no-shows, (b) higher throughput per chair-hour, (c) premium pricing for same-visit restorations, and (d) patient acquisition differentiation.

---

## 7. Business Model and Pricing

Capital equipment model with recurring revenue layers:

- **Hardware sale or lease:** the OCT scanner and robotic system as capital equipment; dental equipment tickets typically range from $20K to $200K+
- **Consumables:** procedural kits, tips, calibration materials -- razor/blade dynamic with high gross margins
- **Software subscription:** AI diagnostic and treatment planning modules; likely per-seat or per-procedure
- **Service and maintenance contracts:** standard in capital MedTech

Pricing specifics are not public. The $30M Series A and hardware development stage indicate the company is pre-commercial scale.

---

## 8. Competitive Landscape

**Dental Robotics:**
- **Neocis (Yomi):** FDA-cleared robotic guidance for implant surgery; does not address restorative procedures; raised ~$100M; proves dental robotics is fundable and approvable
- **Intuitive Surgical precedent:** demonstrates that first-mover integrated platforms achieve durable market position despite high unit economics

**Dental Imaging:**
- **3Shape, Dentsply Sirona, Align Technology (iTero):** leading intraoral scanner vendors; all use optical surface scanning, not OCT; none provide subsurface volumetric data
- **Acteon, Carestream:** CBCT/X-ray vendors that Perceptive OCT directly challenges at the modality level

**AI Dental Diagnostics:**
- **Pearl, Overjet, Denti.ai:** AI applied to existing X-ray images; improve reading of existing modalities but do not replace the modality itself; less defensible against a full-stack competitor

No competitor is currently integrating all three layers in dentistry. The primary risk is whether large dental equipment manufacturers (Patterson, Henry Schein, Dentsply) acquire or build a competing integrated platform.

---

## 9. Expansion Path

**Phase 1 (current):** Restorative procedures -- crowns, fillings, cavity prep. Highest volume category; natural beachhead.

**Phase 2:** Endodontics (root canals). Most time-consuming and anxiety-inducing procedure; robotic precision improves outcomes and patient experience. OCT visualizes canal anatomy invisible to X-rays. The prior Cyberdontics brand specifically targeted root canals, suggesting technical groundwork was laid.

**Phase 3:** Periodontal surgery, implant placement, orthodontic guidance -- each leverages the same imaging and robotic platform with incremental additional training.

**Phase 4:** International markets. The access problem is more acute globally; a throughput-multiplying platform has larger social ROI outside the US.

**Data flywheel:** OCT procedural data builds a proprietary training dataset that competitors without the hardware layer cannot replicate -- the moat compounds with every procedure performed.

---

## 10. What Is Missing from Public Data

- **Regulatory pathway and timeline:** FDA clearance for an integrated robotic dental surgical device is the critical unknown; specific 510(k) or De Novo pathway, predicate devices, and expected timeline are not disclosed
- **Clinical validation data:** the 90% caries detection accuracy figure references published OCT literature broadly, not Perceptive own device data; clinical trial results for the integrated system are not published
- **Reimbursement strategy:** CDT codes do not currently cover AI-guided or robotic restorative procedures; without a reimbursement path, the market is cash-pay premium only
- **Hardware manufacturing maturity:** the website labels all three hardware components as "PROTOTYPE / INDUSTRIAL DESIGN TO BE FINALIZED" -- the product is pre-commercial
- **Revenue and customer count:** no disclosed customers or revenue figures
- **Cyberdontics rebrand rationale:** raised $15M as Cyberdontics for robotic root canals in Oct 2022, then rebranded and shifted to crown prep; the strategic rationale for this pivot has not been explained publicly

---

## 11. Founder Interview Questions

1. The company raised $15M as Cyberdontics in 2022 focused on root canals, then rebranded to Perceptive with a focus on crown prep. What drove that strategic pivot -- clinical, regulatory, commercial, or all three -- and what technical work from the root canal effort carried forward to the current system?

2. Your website still labels all three hardware components as prototypes with industrial design to be finalized. What is the current development status and timeline for each layer, and what specific milestones gate your first commercial deployments?

3. What is the specific FDA regulatory pathway for the integrated system -- 510(k) or De Novo -- which predicate devices are you relying on, and what is your estimated timeline to clearance?

4. The one-minute target for robotic crown preparation is a striking claim. What are you achieving in testing today, how does the system perform against expert dentists in controlled conditions, and what safety constraints govern the robotic cutting path?

5. Dental practices have conservative adoption patterns and 10+ year equipment replacement cycles. How are you structuring the purchase decision -- lease, per-procedure subscription, risk-sharing arrangement -- to reduce friction for early adopters?

6. CDT codes do not currently cover AI-guided or robotic restorative procedures. What is your reimbursement strategy, and what does that imply for the size and timing of your addressable market?

7. Edward Zuckerberg invested in your $30M round. Beyond capital, what strategic value does that relationship provide, and are there other practicing dentists or DSO operators among your investors who are actively piloting the system?

8. What is the blended gross margin profile you expect at scale across hardware, consumables, and software -- and what does the per-procedure economics look like relative to a dentist current revenue per chair-hour?

9. What progress has been made on the robotic safety stack -- specifically patient movement detection, emergency stop protocols, and force sensing -- and has the system performed procedures on human patients outside a controlled research setting?

10. What does your IP portfolio look like -- patents filed and granted on OCT hardware, AI methods, and robotic control -- and how defensible is the core technology against a well-resourced dental equipment manufacturer who decides to build rather than buy?
