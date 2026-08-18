# Investment Memo: Conductor Quantum

**Date:** August 2026  
**Batch:** YC S24  
**Stage:** Seed  
**Sector:** Quantum Computing / Hard Tech / AI  
**Location:** San Francisco, CA  
**Team Size:** 4  
**Website:** conductorquantum.com

---

## 1. Executive Summary

Conductor Quantum is building the AI operating layer for quantum computers: software that autonomously calibrates, tunes, and controls quantum processors so hardware operators no longer spend days or weeks hand-tuning each device. The company ships two products. Control is an ML-powered automatic calibration and control platform for quantum processing units (QPUs). Coda is a natural-language interface for building and learning quantum computing. CEO Brandon Severin published four papers (including one in Nature) on AI for semiconductor quantum device control; both founders left Oxford PhDs in quantum physics to start this company. The market opportunity is generational: the companies supplying enabling infrastructure for quantum computing stand to capture enormous value. Conductor's thesis that automated QPU operation is the critical missing layer is supported by public statements from every major quantum hardware player.

**Recommendation: Monitor / Conditional Invest.** Exceptional founders with rare domain depth. Commercialisation timeline is uncertain; competitive dynamics with IBM, Google, and IonQ in-house software teams require careful assessment before committing institutional capital.

---

## 2. Company Overview

Conductor Quantum was founded in 2024 by two Oxford quantum researchers who concluded that operating software is the highest-leverage unsolved problem in quantum computing. The company positions itself as building quantum superintelligence: AI that removes the human bottleneck from hardware operation to unlock scientific discovery at scale.

The core insight is precise. A useful quantum computer needs billions of qubits, but today engineers spend days or weeks manually calibrating just two qubits. Every qubit must be individually tuned through hundreds of characterisation experiments including spectroscopy sweeps, Rabi oscillations, and resonator readout. This calibration problem grows super-linearly with qubit count, making manual methods fundamentally unscalable.

Conductor builds a closed-loop ML system: measure, analyse via ML model, decide, and repeat autonomously until every parameter is optimised. Early hardware partners include EeroQ and SemiQon, identified from the company website. The company has 6 open job postings indicating funded growth. YC group partner Tom Blomfield leads the relationship.

---

## 3. Problem and Market Opportunity

**The Problem**

Quantum computers are notoriously fragile. Qubits decohere rapidly and operating parameters drift continuously, requiring constant recalibration. Today this is done by highly trained engineers running repetitive manual experiments. At IBM, Google, and academic labs, entire teams exist solely to maintain operating conditions, and hardware still rarely exceeds 1,000 qubits in production. Scaling to millions of qubits, the threshold for fault-tolerant computation and genuine scientific discovery, is impossible without automation. The manual process takes days to weeks per two-qubit device; multiply that by the qubit counts needed and the scope of the bottleneck is immediately obvious.

**Market Sizing**

The global quantum computing market is projected to reach USD 450 billion or more by 2035 (McKinsey). The quantum software and services segment is estimated at USD 50 to 90 billion by 2030. Near-term customers include national labs, hardware startups such as SemiQon, EeroQ, PsiQuantum, and Quantinuum, and in-house teams at IBM, Google, and Amazon. The addressable market today is small (fewer than 200 meaningful QPU operators globally) but expands dramatically as hardware matures.

**The Why Now**

The quantum hardware ecosystem is fragmenting. Beyond IBM, Google, and IonQ, a new wave of semiconductor-based qubit companies including SemiQon, UNSW/Diraq, and HRL Laboratories is emerging with different physical implementations and control electronics. No single hardware player will solve control for every architecture, creating a clear opening for a neutral infrastructure layer.

---

## 4. Product and Technology

**Control: Autonomous QPU Calibration**

Control plugs into existing lab control electronics via a single configuration file that maps instruments, channels, and qubit parameters. Once connected, it runs an autonomous calibration loop: drives instruments to perform characterisation experiments; passes raw data to ML models trained on quantum measurement data; models identify features such as peak positions, Rabi frequencies, and readout fidelity then return structured results; Control decides the next action, whether adjusting parameters, compensating for crosstalk, or proceeding; and the loop repeats until the full calibration routine completes. The Models SDK allows teams to integrate Conductor's ML analysis into existing workflows, lowering switching cost for labs with established toolchains.

**Coda: Natural Language Quantum Interface**

Coda is described as natural language quantum computing: an interface for interacting with quantum hardware without deep hardware expertise. Currently in gated access. Strategically, Coda could expand the customer base to quantum software developers and create a pipeline into the Control customer base.

**Technical Moat**

The moat is in the trained ML models. Severin's four published papers represent a head start in training data, model architectures, and domain-specific priors that a non-specialist competitor would take years to replicate. Accumulated calibration data from each deployment creates a compounding flywheel: more deployments improve model quality and create an increasingly defensible data advantage.

---

## 5. Business Model and Revenue

The revenue model is not publicly disclosed. The most logical structure includes: software licensing and SaaS per QPU or per facility (likely annual subscription per node or qubit tier); professional services for initial deployment and integration; and potential OEM partnerships where Conductor software ships embedded in QPU vendor products. The gated access model for Control suggests an early design partner and early commercial phase. With a 4-person team and S24 batch timing, revenue is likely pre-USD 1 million ARR. The business model is fundamentally recurring and high-margin once ML models are trained, as the marginal cost of automated calibration is near zero compared to engineer-hours replaced.

---

## 6. Traction and Metrics

**What is Known**
- Two identifiable hardware partners: EeroQ (helium-free quantum computing) and SemiQon (silicon-based QPUs, Finland)
- Four Nature-level publications from the CEO backing core technical claims
- 6 active job postings indicating funded growth
- GitHub presence indicating open-source or community engagement
- Two YC launch posts for Control and Coda demonstrating iterative product development

**What is Unknown**
- ARR, number of paying customers, and contract sizes
- Calibration performance benchmarks versus manual methods
- Qubit modality coverage across superconducting, spin, and photonic architectures

For a hardware infrastructure company at seed stage with a 4-person team founded in 2024, early design partners rather than commercial scale is appropriate and expected. The trajectory matters more than the current revenue number.

---

## 7. Team Assessment

**Brandon Severin, Co-Founder and CEO:** Severin conducted research at Oxford toward a PhD in quantum physics. He worked with four quantum institutions globally: IST Austria, Basel, UNSW, and Diraq. He published four papers on AI for semiconductor quantum device control, including one in Nature. Exceptional academic pedigree for a startup CEO: domain expertise and credibility that accelerate hardware partner conversations and build institutional trust rapidly.

**Joel Pendleton, Co-Founder and CTO:** Pendleton left his Oxford PhD to co-found Conductor. He has worked at multiple deep-tech startups and research labs across quantum computing technologies including carbon nanotubes and superconducting transmon qubits. Cross-modality experience is rare and valuable, informing a hardware-agnostic architecture essential for the platform vision.

**Team Gap:** At 4 people, the team lacks depth in enterprise sales and go-to-market execution. The founders can lead technical sales in the near term given their credibility with quantum hardware labs. Scaling beyond 10 to 20 customers requires dedicated business development and sales engineering.

**YC Partner:** Tom Blomfield (founder of Monzo) is a strong operational operator with an institutional fundraising network valuable for Series A, though not a quantum specialist.

---

## 8. Competitive Landscape

**Direct Competitors:** Qiskit and IBM Runtime provide sophisticated calibration tools locked to IBM hardware. Cirq and Google Quantum AI offer a similarly hardware-specific framework. QUA (Quantum Machines) is a control hardware company with integrated automation software that competes in the control electronics layer. Zurich Instruments and Keysight are control electronics incumbents building higher-level automation on their own instruments.

**Indirect Competitors:** Internal calibration teams at every major quantum hardware company.

**Conductor's Differentiation:** Hardware-agnosticism combined with ML-native design. IBM and Google build calibration tools for their own hardware. QM and Zurich Instruments optimise for their own electronics. Conductor is the only company building a hardware-neutral ML calibration layer across qubit modalities. The historical analogy is Linux as an abstraction layer across hardware diversity: the fragmented quantum hardware industry needs precisely this kind of neutral infrastructure.

---

## 9. Investment Thesis

**Bull Case:** Quantum hardware enters a scaling phase where calibration becomes the binding constraint. The approximately 20 companies building QPUs worldwide cannot all build their own automated calibration stacks since it is not their core competency. Conductor becomes the default infrastructure layer embedded in every serious QPU operator workflow. As qubits per chip scale from hundreds to millions, the value compounds non-linearly. Accumulated training data creates a defensible moat. The company becomes a prime acquisition target for a major quantum hardware or cloud provider at significant premium.

**Base Case:** Conductor becomes the calibration standard for the semiconductor qubit ecosystem (UNSW/Diraq, SemiQon, emerging players) while hardware giants maintain internal tools. Valuable business at perhaps USD 50 to 200 million enterprise value at Series A or B, but below the transformative outcome implied by the quantum superintelligence positioning.

**Bear Case:** Quantum computing timelines slip further. Hardware companies conclude calibration is too core to outsource. IBM or Google open-sources internal calibration tools to commoditise the space. The market remains too small and specialised to support an independent software company at venture scale.

---

## 10. Key Risks and Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| Hardware timeline risk: useful machines further away than hoped | High | Near-term customers are hardware developers; this market exists today |
| Incumbents build in-house calibration automation | High | Hardware-agnostic architecture; smaller players cannot build this independently |
| Team thin at 4 people for enterprise sales cycles | Medium | Deep technical credibility of founders substitutes for dedicated sales initially |
| Customer concentration with only two visible partners | Medium | YC network and quantum hardware conference presence accelerates pipeline |
| Deep tech requires patient capital | Medium | YC backing provides initial runway; Blomfield network supports institutional follow-on |
| Hardware partners may resist sharing calibration data | Medium | Data governance contracts and hardware-specific model sandboxing |

---

## 11. Recommendation and Verdict

**Verdict: Conditional Invest / Monitor**

Conductor Quantum represents one of the most technically credible quantum software startups to emerge from YC. The founders' publication records, institutional affiliations, and hardware-agnostic architecture thesis are correctly positioned. The core insight that QPU calibration is the binding constraint on quantum scaling is correct and widely acknowledged.

The central uncertainty is commercialisation velocity. Deep-tech infrastructure requires long sales cycles and patient customers. At 4 people and early design partner stage, the company has much to prove before institutional capital should follow YC.

**Recommended Action:** Request pilot data and calibration benchmarks from existing hardware partners. Determine whether EeroQ and SemiQon are paying customers or research collaborators. Assess the team hiring plan for enterprise BD. Revisit at Series A with demonstrable commercial traction.

**Suggested Check Size:** USD 500 thousand to 1 million in a seed extension, contingent on at least two paying enterprise customers and a demonstrated calibration benchmark.

---

## 10 Questions for the Founders

1. **Calibration benchmark:** What is the measured improvement in calibration time and qubit fidelity that Control delivers versus a skilled engineer doing the same task manually? Can you share benchmark data from your current hardware partners?

2. **Hardware coverage:** Control appears optimised for semiconductor and spin qubits based on your research background. Can it handle superconducting transmon qubits (the dominant commercial modality) today? What does porting look like for a new qubit architecture?

3. **Revenue status:** Are EeroQ and SemiQon paying customers or research collaborators? What is your current ARR, and what does a typical contract look like in terms of structure, value, and renewal terms?

4. **Data moat sustainability:** Your ML models are trained on quantum measurement data. As competitors accumulate similar data through their own deployments, what is your sustainable differentiation in 3 to 5 years?

5. **IBM and Google threat:** Both have sophisticated internal calibration teams and could open-source their tools to commoditise your market. How do you think about this risk and what does your product roadmap look like to stay ahead?

6. **Coda's strategic role:** Is Coda a revenue-generating product or primarily a developer community and top-of-funnel acquisition play? How does it feed into the core Control sales motion?

7. **Go-to-market motion:** Quantum hardware labs are small and specialised. What is your primary sales motion: outbound, conference-led, or paper-to-pilot conversion? Who is the economic buyer and what is the average sales cycle length?

8. **Team scaling plan:** What are your first five planned hires post-funding, and how do you intend to build enterprise sales capability given that neither founder has a traditional commercial background?

9. **Hardware timeline dependencies:** What specific milestones in hardware (qubit count, error rates, coherence times) would trigger a step-change in demand for your product, and when do you expect those milestones to be reached?

10. **Use of funds:** What does your current runway look like post-YC, and what specific technical and commercial milestones would a seed extension or Series A be designed to achieve?
