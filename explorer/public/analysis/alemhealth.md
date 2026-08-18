# AlemHealth -- VC Analyst Investment Memo

**YC Batch:** W17 | **Location:** Singapore | **Category:** Health Tech, AI, Emerging Markets
**Team:** 25 | **Founded:** ~2016 | **Website:** alemhealth.com
**Data Confidence:** Low-Medium -- website is high-level; product details limited in crawled content

---

## Industry Reality and Underlying Pain

Diagnostic imaging is one of the most critical and most broken links in healthcare delivery across emerging markets. The problem is not simply a shortage of imaging equipment -- though that exists -- but a more fundamental disconnect between imaging infrastructure and radiologist expertise. A hospital in sub-Saharan Africa, Southeast Asia, or South Asia may have acquired a CT scanner or MRI machine through a development grant or government procurement, but lack the trained radiologist required to interpret the images. The global shortage of radiologists is severe in high-income countries and catastrophic in emerging markets: the WHO estimates that low- and middle-income countries have approximately one radiologist per 100,000 to 1,000,000 population, compared to roughly 10 per 100,000 in high-income countries.

The practical consequence is that diagnostic images are taken but go unread for days or weeks, or are read by general practitioners with limited radiology training who produce reports of questionable quality. For time-sensitive conditions -- stroke, pulmonary embolism, trauma -- this delay is the difference between full recovery and permanent disability or death. For chronic conditions like tuberculosis (a massive burden in AlemHealth target markets), delayed diagnosis means extended infectious periods and worse outcomes. The radiologist shortage cannot be solved simply by training more radiologists -- programs take 4-5 years and most trained radiologists emigrate to high-income countries in search of better compensation.

A secondary pain layer is the infrastructure and connectivity challenge specific to emerging markets. Many facilities in these markets have intermittent internet connectivity, unreliable electricity, and limited IT support. This means that cloud-based solutions designed for Western hospitals with stable broadband and 24/7 IT teams cannot be deployed as-is. The hardware-software integration challenge is significant: DICOM (the standard imaging file format) requires specific handling, PACS (Picture Archiving and Communication Systems) are expensive and complex, and the workarounds facilities use today -- USB drives physically carried between facilities, WhatsApp groups for informal peer consultation -- are unsafe, slow, and not scalable.

## Why This Problem Deserves a Company Now

AlemHealth was founded in the W17 cohort, and the timing reflects the convergence of several enabling forces. AI-based radiology interpretation reached clinical viability for common conditions (chest X-ray screening for TB, pneumonia, and cardiomegaly; bone age assessment; diabetic retinopathy screening) around 2015-2017, precisely when AlemHealth was being founded. These AI models do not replace radiologists for complex cases but they can triage, flag urgent findings, and provide preliminary reports for the most common diagnostic questions -- exactly the task that overwhelms under-resourced facilities.

Simultaneously, mobile data infrastructure expanded dramatically across emerging markets between 2015 and 2020, making cloud-based PACS feasible for many facilities that previously had no reliable internet. Smartphone penetration among healthcare workers in these markets created a realistic user interface layer for applications that previously required expensive workstations. AlemHealth description of designing hardware and software from the ground up for emerging markets -- accounting for intermittent connectivity and limited electricity -- reflects a genuine technical differentiation from Western teleradiology vendors who serve developed markets.

## What Customers Did Before

Hospitals and diagnostic centers in emerging markets were operating with three main workarounds before solutions like AlemHealth. First, informal peer consultation: radiological images would be photographed on a phone camera and shared via WhatsApp to a colleague or former professor who could offer a reading -- a practice that is unreliable, unstructured, and does not produce a formal report for the medical record. Second, delayed formal readings: images would be stored locally until a visiting radiologist could review them in person, sometimes weeks later. Third, substandard clinical readings: a general physician or clinical officer would attempt to interpret images without formal radiology training, producing reports that frequently missed findings.

For facilities that did have access to a PACS system, these were typically expensive on-premise installations (Agfa, Philips, GE) designed for high-resource hospital environments, requiring dedicated servers, IT staff, and stable connectivity -- conditions rarely met in the target markets.

## Product Mechanics

AlemHealth describes its offering as a suite of plug-and-play radiology solutions -- a vertically integrated platform that includes both the hardware connectivity layer (to connect existing imaging equipment to the cloud) and the software layer (cloud PACS, AI-powered preliminary reporting, and teleradiology routing to expert radiologists). The platform is described as an AI Radiologist in a Box, suggesting an all-in-one solution that can be deployed at a facility with minimal local IT infrastructure.

The workflow appears to be: imaging equipment (X-ray, CT, MRI, ultrasound) connects to the AlemHealth system; images are uploaded to the cloud PACS with optimization for low-bandwidth environments; AI tools provide preliminary analysis and flag urgent findings; if specialist review is needed, the case is routed to a network of remote radiologists who provide formal reports; the completed report is returned to the ordering physician. The system is designed to work with intermittent connectivity, storing and forwarding images when connection is available. The company serves hospitals and diagnostic centers across its target markets in Asia, Africa, and the Middle East.

## Key Wedge and Differentiation

The core wedge is vertical integration designed specifically for emerging market infrastructure constraints. Western PACS vendors (Agfa, Philips, GE) design for stable connectivity and high-resource IT environments. Western teleradiology companies (Radiology Partners, NightHawk, Teleradiology Solutions) serve developed markets at price points inaccessible for emerging market hospitals. AlemHealth sits at the intersection: it has built the connectivity, software, and radiologist network layers as an integrated stack optimized for the constraints its customers actually face.

The AI layer provides a second wedge: where human radiologist capacity is absent, AI can provide triage and preliminary analysis for common conditions, functioning as a decision support tool for clinical staff rather than requiring a fully trained radiologist for every case. This is particularly valuable for high-volume, relatively standardized diagnostic questions like TB screening on chest X-rays.

## Customer Profile

The buyer is the hospital administrator or medical director at a hospital or diagnostic center in an emerging market that has imaging equipment but lacks consistent radiologist access. These are typically mid-to-large private hospitals, diagnostic chains, or government health facilities in South and Southeast Asia (Bangladesh, Pakistan, India), Sub-Saharan Africa, and the Middle East. The value proposition must translate to both the clinical side (quality of reporting, turnaround time) and the administrative side (cost vs hiring a full-time radiologist, compliance with reporting requirements). Given the YC W17 batch and Singapore headquarters, Southeast Asia was likely the initial beachhead.

## Business Model and Pricing

The business model is likely a combination of SaaS subscription (for the cloud PACS and AI tools) and per-read fees (for expert radiologist reports routed through the network). This tiered model is common in teleradiology: facilities pay a base platform fee for the connectivity and AI layer, plus per-case fees for human radiologist reports. Pricing is not publicly disclosed. Given the emerging market focus, pricing must be substantially below Western teleradiology rates (which can run $50-$150 per read in the US) while remaining viable -- likely in the range of $5-$20 per read for international radiologist reports (inferred).

## Competitive Landscape

AlemHealth faces competition from two directions. From the technology side, Qure.ai (Mumbai-based, well-funded) has built AI radiology tools specifically for emerging markets with strong TB and chest X-ray products. Niramai (India) focuses on breast cancer screening. From the teleradiology side, several Indian-based teleradiology companies (Teleradiology Solutions, 5C Network) serve hospitals across Asia at lower price points than Western providers. The differentiation AlemHealth claims is the full-stack, infrastructure-aware integration -- rather than being purely a software play or purely a radiology services business.

## Expansion Path

Geographic expansion is the primary lever: each new country in the target region is an independent market with its own regulatory framework, hospital procurement processes, and radiologist licensing rules. As the AI capabilities improve (more modalities, more conditions), the AI layer becomes more capable of handling cases that currently require human radiologist escalation, improving margins. The radiologist network itself is an asset: a curated, credentialed network of radiologists available for remote reading has value as an independent service.

## What Is Missing from Public Data

The AlemHealth website provides limited product detail. Key unknowns include: specific countries and number of facilities currently served, annual read volume processed through the platform, revenue and growth trajectory nearly a decade after the W17 batch, current team composition and whether the 25 team members include in-house radiologists, AI algorithm performance data for the specific conditions the company claims to address, and competitive positioning relative to Qure.ai which appears better-funded and more publicly visible.

## Founder Interview Questions

1. How many hospitals and diagnostic centers is AlemHealth currently serving, and what is the monthly imaging study volume processed through your platform?
2. The AI Radiologist in a Box framing suggests both a software and a hardware component -- what does the hardware installation actually involve at a new facility, and what is the typical deployment timeline?
3. Qure.ai has raised significant capital and targets similar markets -- how do you differentiate from them, and have you encountered them in competitive situations?
4. What percentage of studies require escalation to a human radiologist after AI pre-analysis, and how does that vary by modality and condition?
5. How do you handle the medical liability question when AI is involved in diagnostic reporting in jurisdictions that may not have clear regulatory frameworks for AI-assisted radiology?
6. What is the fully-loaded cost to serve a facility that processes 500 studies per month, and what is your revenue per study at that volume?
7. Having been founded in W17, what does the revenue trajectory look like over the past 7 years, and what has been the primary constraint on faster growth?
8. How do you recruit and retain the radiologist network, and what are the quality assurance processes for remote reads?
9. Given that several of your target markets have government-run health systems, what is your approach to government procurement vs private hospital sales?
10. What does the low-bandwidth connectivity architecture look like technically, and what is the minimum internet speed required for your system to function?
