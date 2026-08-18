# Atum Works — VC Analyst Investment Memo

**YC Batch:** P25 | **Location:** San Francisco, CA | **Category:** Hard Tech, 3D Printing, Semiconductors
**Team:** 3 (Lucas Pabarcius - CEO; Matteo Kimura; Malcolm Tisdale) | **Founded:** 2024 | **Website:** atum.works
**Data Confidence:** Low — YC profile has no description; website crawl yielded minimal content ("building the world's first scalable 3D lithography foundry" and a video); no pricing or customer information available. Analysis relies heavily on inference from the tagline and industry context.

---

## Industry Reality and Underlying Pain

The semiconductor and advanced manufacturing industries face a fundamental paradox: the chips and components that power modern technology are themselves manufactured using equipment and processes that are extraordinarily difficult and expensive to build and operate. Semiconductor fabrication plants (fabs) cost $20-30 billion to build and take years to bring online. The concentration of global semiconductor manufacturing in a handful of locations (TSMC in Taiwan, Samsung in Korea) represents one of the most significant supply chain risks in the global economy, a fact that became viscerally apparent during the chip shortage of 2021-2023.

The problem Atum Works appears to be attacking is in nanoscale manufacturing — specifically, using 3D lithography techniques to create structures at the nanometer scale. Traditional photolithography, which is the process by which chips are made, uses light (increasingly extreme ultraviolet light from ASML's EUV machines) to project patterns onto silicon wafers. This process is extraordinarily expensive, requires massive cleanroom facilities, and has geometric constraints tied to the physics of light. Two-photon polymerization (2PP) lithography, also known as 3D laser lithography, is a technique that can create arbitrary 3D structures at nanometer resolution without many of the flat-surface constraints of traditional photolithography.

The tagline "Gigascale Nanomanufacturing" and the description "world's first scalable 3D lithography foundry" suggest Atum Works is attempting to build a foundry service — manufacturing-as-a-service — using advanced 3D lithography techniques that can produce nanostructured components at scale. The "gigascale" qualifier is key: existing 3D lithography systems (like those from Nanoscribe) are research tools capable of printing individual microstructures at low throughput. Scaling this to manufacturing volumes requires solving fundamental throughput and parallelization problems.

## Why This Problem Deserves a Company Now

Several technical and market forces create the conditions for Atum Works' approach in 2024-2025. The US CHIPS Act and similar legislation in Europe and Japan has created $50+ billion in subsidies and incentives for domestic semiconductor manufacturing, generating both funding opportunities and customer demand for novel manufacturing capabilities. The recognition that semiconductor supply chains need geographic diversification has made non-traditional manufacturing approaches more viable commercially.

On the technology side, laser systems, scanning optics, and photosensitive materials have all improved significantly over the past decade, enabling faster and higher-resolution 3D printing at the nano scale. The combination of modern GPU-accelerated computation (for real-time laser path planning), improved resin chemistry, and advances in parallelized multi-beam lithography systems has created a window where the throughput gap between 3D lithography and traditional photolithography is narrowing.

The semiconductor packaging revolution (chiplets, heterogeneous integration, 3D stacked memory) is creating demand for novel interconnect and integration structures that traditional flat lithography handles poorly. 3D lithography can create truly three-dimensional nanostructures — vertical interconnects, complex optical elements, microfluidic channels — that are difficult or impossible to make with planar processes.

## What Customers Did Before

The potential customer base for Atum Works includes semiconductor companies and research institutions that need nanostructured components. Before advanced 3D lithography foundry services, customers either: used existing nanofabrication services from university cleanroom facilities (which are expensive, slow, and have long queue times), used Nanoscribe systems in-house (capital cost of $300,000-800,000 per machine, plus operator expertise), outsourced to specialized MEMS and nanotechnology fabrication companies, or simply accepted that the structures they needed could not be made at all with available processes.

The research-to-production gap is particularly painful for companies developing optical MEMS, nanophotonics components, microfluidic sensors, and specialty semiconductor packaging elements. These companies often have processes proven at research scale but no viable path to manufacturing volumes.

## Product Mechanics

Based on the minimal public information available, Atum Works is building a foundry service — a manufacturing-as-a-service model where customers submit designs and receive manufactured nanostructured components in return. The "3D lithography" technology is likely based on some variant of two-photon polymerization, possibly augmented with novel parallelization techniques to achieve the "gigascale" throughput implied by the tagline.

The core technical challenge is that current 3D laser lithography is inherently serial — a focused laser beam traces out a 3D structure voxel by voxel. Making this approach manufacturable at scale requires either dramatically faster scanning (pushing against physics limits), massively parallel beam systems (complex optical engineering), or fundamentally different approaches like holographic lithography or digital light processing extended to the nano scale.

The founders' backgrounds are not detailed in the YC profile beyond their names and a period placeholder biography ("."). Without more information about their technical credentials, it is not possible to assess the specific technical approach or its feasibility. The involvement of Garry Tan as group partner at YC suggests the company passed a high-conviction filter, which implies the technical approach is credible.

## Key Wedge and Differentiation

If Atum Works can demonstrate viable throughput at nanometer resolution, the wedge is clear: there is currently no commercial foundry offering arbitrary 3D nanostructured components at manufacturing scale. The differentiation from Nanoscribe and other 3D lithography equipment companies is the foundry model itself — Atum Works would own the machines and sell manufacturing capacity, rather than selling the equipment to customers who must then build their own expertise. This shifts the customer relationship from a capital equipment sale to an ongoing manufacturing services relationship.

The "gigascale" ambition also implies significant technical differentiation from existing approaches — the claim to be the "first scalable" provider suggests Atum Works believes they have solved or are solving the fundamental throughput barrier.

## Customer Profile

The likely initial customers are research-driven companies in the semiconductor, photonics, and specialty sensors markets that need nanostructured components in quantities that are too large for academic cleanrooms but too small for traditional fabs. Defense contractors (DARPA programs frequently use novel nano-manufacturing techniques), photonics companies, and specialty MEMS manufacturers are the most probable early customer segments. The buyer is typically an engineer or scientist making a prototype procurement decision, with approval from a chief scientist or engineering director for production contracts.

## Business Model and Pricing

The foundry model implies per-part or per-wafer pricing based on design complexity and volume. Traditional MEMS and specialty fab foundries charge significant premiums — $5,000-50,000 per run for research quantities is not unusual. If Atum Works can offer faster turnaround and previously unavailable capabilities, premium pricing relative to traditional alternatives is justifiable. The business model has attractive economics if the capital equipment can be amortized across a large number of customer runs.

## Competitive Landscape

Direct competitors in 3D lithography foundry services are limited: Nanoscribe (German company, sells machines rather than services), Heidelberg Instruments (similar, equipment focused), and some university cleanroom service bureaus. Indirect competition comes from traditional MEMS foundries (MEMSCAP, IMT), specialty semiconductor foundries for optical MEMS, and emerging photonics foundries. The market is early enough that the primary competitive question is not head-to-head competition but market creation — convincing customers that 3D nanostructured components are viable for their application.

## Expansion Path

From a foundry service starting in research prototyping, the expansion path runs through increasing volumes and expanding the materials and process capability portfolio. The most valuable expansion is into high-volume specialty components — optical elements for augmented reality displays, nanophotonic sensors, specialty semiconductor packaging elements — where the unit economics of a proprietary manufacturing process become very attractive. A second expansion path is geographic: establishing a US-based nanomanufacturing capability is specifically incentivized by CHIPS Act programs and DoD priorities around domestic advanced manufacturing.

## What Is Missing from Public Data

The founders' backgrounds are entirely undisclosed — this is unusual even for very early-stage deep tech companies and is a significant data gap. The specific technical approach to achieving gigascale throughput is not described. No customer information or prototype demonstrations are publicly available. The website yielded only a video (which was not accessible for analysis) and a single descriptive sentence. The capital requirements for this type of company (nanofabrication equipment is extremely expensive) and the current funding status beyond the YC batch are unknown.

## Founder Interview Questions

1. What is the specific 3D lithography technique you are using — two-photon polymerization, holographic lithography, multi-beam DLP, or something else?
2. What throughput rates have you demonstrated in the lab, and what throughput do you need to reach for the foundry model to be economically viable?
3. What are the founder backgrounds — what specific technical experience do Lucas, Matteo, and Malcolm bring to this problem?
4. Who are your initial target customers, and have you received any letters of intent or signed contracts for manufacturing services?
5. What is the capital equipment cost of your current system, and how does the foundry economics work in terms of per-run pricing and machine utilization?
6. Are you pursuing DoD or DARPA programs as a funding and customer development pathway?
7. What specific nanostructures can your current system produce that cannot be made with traditional photolithography?
8. How does your approach to achieving gigascale throughput differ fundamentally from existing approaches like Nanoscribe's Quantum X system?
9. What are the materials constraints — which photoresins, polymers, or other materials can your system process?
10. What is the 3-year roadmap from your current prototype capability to a commercial foundry with meaningful revenue?
