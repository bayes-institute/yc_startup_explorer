# Astek Diagnostics — VC Analyst Investment Memo

**YC Batch:** S21 | **Location:** Baltimore, MD | **Category:** Medical Devices, Diagnostics, Microfluidics
**Team:** 5 | **Founded:** 2020 | **Website:** http://astekdx.com
**Data Confidence:** Medium — website provides specific product claims and technical description; Technical.ly article from January 2022 provides founder background; limited recent clinical or commercial data publicly available.

---

## Industry Reality and Underlying Pain

Antibiotic resistance (AMR) is one of the most consequential public health problems of the 21st century. The WHO has identified antimicrobial resistance as one of the top 10 global health threats, with drug-resistant bacterial infections already killing over 1.2 million people annually and projected to cause 10 million deaths per year by 2050. The crisis is driven in significant part by inappropriate antibiotic prescribing — giving patients antibiotics when they are not needed (viral infections), giving the wrong antibiotic when bacteria are resistant to it, and giving broad-spectrum antibiotics when narrow-spectrum would suffice. Each inappropriate prescription creates selective pressure that accelerates resistance.

The fundamental clinical problem is a mismatch between the urgency of treating bacterial infections and the speed of current diagnostic tools. Standard culture-based antibiotic sensitivity testing (AST) — which determines which antibiotics a specific bacterial isolate is susceptible to — takes 24-72 hours from the time a clinical sample is collected. For a patient with urinary tract infection (UTI) or early-stage sepsis, this timeline is clinically and practically unacceptable. Physicians are forced to prescribe empirically — choosing an antibiotic based on population statistics and clinical judgment — while waiting for confirmatory results. If the empiric antibiotic is wrong (the bacteria is resistant), the patient may deteriorate significantly or develop sepsis during the 24-72 hour window.

The sepsis dimension is especially severe. Sepsis — a life-threatening organ dysfunction caused by dysregulated immune response to infection — kills 270,000 Americans per year and costs the US healthcare system $62 billion annually. The speed of appropriate antibiotic administration is directly correlated with sepsis survival: each hour of delay in appropriate antibiotic therapy for septic shock is associated with a 7% increase in mortality. The standard of care still relies on culture-based AST that takes 24-72 hours — this gap between diagnostic speed and clinical need is exactly what Astek is targeting.

UTIs provide a particularly tractable entry point: they affect 150 million people annually worldwide, are the most common cause of sepsis (25% of sepsis cases per Astek's website), and disproportionately affect women (30 times more frequently than men), elderly populations, and immunocompromised patients. Current UTI diagnosis involves a urine culture that takes 24-48 hours — patients typically receive a broad-spectrum antibiotic empirically and may need to change antibiotics when culture results return, sometimes after symptoms have already improved (leading to non-adherence) or worsened.

## Why This Problem Deserves a Company Now

The S21 founding timing (2020-2021) reflects several enabling conditions. Microfluidics technology had matured sufficiently that oxygen consumption measurement on bacterial cultures — the core mechanism of Astek's JIDDU platform — could be miniaturized into a point-of-care format. Academic research on electrochemical detection of bacterial oxygen consumption had demonstrated the scientific feasibility of the approach without requiring full culture growth. The COVID-19 pandemic had simultaneously highlighted the importance of rapid diagnostics (with widespread adoption of lateral flow tests and PCR) and driven significant healthcare system attention toward diagnostic innovation.

The CDC's 2019 Antibiotic Resistance Threats report had also reinvigorated policy attention on AMR, creating a favorable regulatory and funding environment for diagnostic innovation in this space. NIH, BARDA, and DARPA have active funding programs for rapid AMR diagnostics, providing potential non-dilutive capital for Astek's development.

The founder's personal motivation — his grandfather suffering for days from a UTI before correct antibiotic treatment — provides the human-scale illustration of the clinical gap that underlies the market opportunity.

## What Customers Did Before

Clinical microbiologists and physicians managing UTIs and early sepsis currently rely on the following diagnostic workflow: collect a urine or blood sample, plate it on culture medium, incubate for 18-24 hours until visible bacterial growth occurs, identify the organism, then perform disk diffusion or broth microdilution AST for another 12-24 hours to determine antibiotic susceptibility. The result is typically available in 36-72 hours for UTIs (faster for high-growth organisms, slower for slower-growing or fastidious bacteria). In the interim, empiric antibiotics — typically fluoroquinolones or nitrofurantoin for UTIs, or carbapenems for suspected sepsis — are administered based on local resistance patterns.

Existing faster alternatives include BioFire Film Array (multiplex PCR, identifies organism and select resistance genes in ~1 hour but does not provide full susceptibility profile), Accelerate Pheno (FISH-based rapid AST in ~7 hours versus 24-72, but expensive and complex), and Bruker's MALDI-TOF (rapid organism identification in hours but not AST). None of these reduce AST time to 1 hour for a broad range of organisms and antibiotics.

## Product Mechanics

Astek's JIDDU platform (the website describes a separate earlier product called "Eugris" in the YC description, and now the current product is JIDDU — the naming evolution may reflect product iteration) works by detecting the oxygen consumption of bacteria. The core scientific principle: bacteria that are susceptible to an antibiotic stop growing (or die) when exposed to it, and a living bacterial population consumes oxygen at a measurable rate while a killed or inhibited population does not. By exposing bacteria to multiple antibiotics simultaneously and measuring oxygen consumption in each antibiotic condition, it is possible to determine susceptibility or resistance within 1 hour — far faster than waiting for visible culture growth.

The microfluidics implementation miniaturizes this measurement into a cartridge-based format that can be operated in a clinical laboratory or potentially at point of care. The system currently claims to test 4 sample types, with UTI detection and antibiotic sensitivity indication within 1 hour being the lead clinical application. Partnerships with the University of Maryland Medical Center and MedStar Health for clinical validation suggest the technology is in active clinical testing, with market entry targeted for 2025. The footnote that Mustafa "has raised over $5M for Astek to date" suggests meaningful funding to reach this stage.

## Key Wedge and Differentiation

The 1-hour timeline is the core wedge — it is 24-70x faster than the current standard of care (24-72 hour culture-based AST). This is not an incremental improvement but a category-changing reduction in diagnostic turnaround time. If validated clinically, the clinical impact is direct: physicians can prescribe the correct antibiotic within an hour of sample collection, before empiric therapy has had time to either fail or create resistance selection pressure. The technology is agnostic to specific resistance genes (unlike PCR-based methods that only detect known resistance mechanisms) and measures actual bacterial response to antibiotics rather than inferring it from genotype — a meaningful clinical advantage for novel or unexpected resistance patterns.

The UTI entry point is strategically smart: UTIs are the highest-volume bacterial infection category, samples are easy to collect (urine is non-invasive), the clinical urgency is well-documented, and the sepsis linkage creates a compelling story for hospital infection control committees.

## Customer Profile

The immediate buyer is a hospital or clinical laboratory director making procurement decisions about diagnostic equipment. These are highly technical buyers who require peer-reviewed clinical validation data, regulatory clearance (FDA 510(k) or De Novo), compatibility with their laboratory information systems, and competitive pricing versus existing instruments. The clinical champion is the infectious disease physician or clinical microbiologist who advocates for adoption based on patient care improvement. The end user is the laboratory technician who operates the device. In the US market, hospital procurement typically involves value analysis committees that evaluate clinical evidence, total cost of ownership, and vendor relationships.

## Business Model and Pricing

Medical device companies in the diagnostic space typically use an instrument-plus-reagent or instrument-plus-consumable model: the platform instrument may be sold or placed at below-cost, with margin recovered on the single-use cartridges or reagents used for each test. This creates recurring revenue tied to test volume. (Inference) For a rapid AST device, pricing would likely be $15-80 per test cartridge, positioned against the existing lab cost structure for culture-based AST plus the clinical cost of empiric treatment duration. The instrument placement in clinical partnerships with University of Maryland Medical Center and MedStar Health likely involves research agreements rather than commercial pricing at this stage.

## Competitive Landscape

The rapid AST market has seen significant activity. Accelerate Diagnostics (Accelerate Pheno system, NASDAQ: AXDX) offers FISH-based rapid AST in ~7 hours — much faster than culture but still 7x slower than Astek's claim. Bruker MALDI-TOF enables rapid organism identification but not full AST. BioFire (bioMérieux subsidiary) provides rapid multiplex PCR that identifies organisms and select resistance genes but not comprehensive AST. Academic and startup alternatives include Specific Diagnostics (acquired by bioMérieux), iSens diagnostics, and others attempting electrochemical or microfluidic AST methods. The critical differentiator Astek must establish is validated 1-hour turnaround with clinical-grade accuracy across the most clinically relevant organism-antibiotic combinations.

Regulatory path is significant: any diagnostic device claiming clinical utility for antibiotic susceptibility testing requires FDA clearance or approval, typically through 510(k) (if a predicate exists) or De Novo (if no predicate). The clinical validation required for FDA submission is substantial and expensive.

## Expansion Path

From UTI entry, the logical clinical expansion is to blood-culture-positive sepsis (high urgency, high cost of treatment delay), respiratory infections (pneumonia, particularly in ICU settings), and wound infections. Each expansion requires separate clinical validation and potentially additional FDA submissions. Geographic expansion to markets with higher AMR burden (India, Southeast Asia, Africa) and less stringent regulatory pathways could accelerate adoption while US FDA clearance is pursued. The "universal diagnostic system which tests 4 sample types" mentioned on the website suggests the platform is architected for multi-indication expansion from the start.

## What Is Missing from Public Data

FDA regulatory status is not confirmed — it is unclear whether the JIDDU platform has received FDA 510(k) clearance or if it is still in development/clinical validation phases. The specific organism coverage (which bacteria and which antibiotics are included in the 1-hour panel) is not detailed. Clinical validation data — sensitivity, specificity, and clinical concordance with standard culture-based AST — is not available publicly. The $5M+ in fundraising mentioned represents the cumulative total; current funding runway and next financing milestone are unknown. The market entry target of 2025 mentioned on the website has apparently passed; whether commercial sales have begun is not documented.

## Founder Interview Questions

1. Has the JIDDU platform received FDA 510(k) clearance or any regulatory authorization — what is the current regulatory status and timeline to full FDA clearance?
2. The website mentions market entry in 2025 — has Astek begun commercial sales, and if so, how many hospitals are currently using the system?
3. What is the 1-hour AST panel's organism and antibiotic coverage — which bacteria does it test, and what is the antibiotic panel included in a standard cartridge?
4. You have clinical validation partnerships with University of Maryland Medical Center and MedStar Health — what have those studies shown in terms of concordance with standard culture-based AST?
5. Accelerate Pheno (7-hour AST) and BioFire (multiplex PCR) are already in many hospitals — how does your clinical sales pitch differ for a hospital that already has one of these systems?
6. You mention the JIDDU platform is a "universal diagnostic system which tests 4 sample types" — what are the four sample types, and which are currently validated versus aspirational?
7. The $5M raised to date is a modest amount for a medical device company requiring FDA clearance, clinical trials, and manufacturing scale-up — what is the current fundraising status, and what is the milestone you are targeting with the next raise?
8. What does the reimbursement landscape look like — is there an existing CPT code for rapid AST tests that would cover JIDDU, or will you need to pursue a new code?
9. What is the consumable cost per test at current manufacturing scale, and what is your target pricing to hospitals per cartridge?
10. The founding motivation was Mustafa's grandfather's UTI — how does that personal experience shape your go-to-market strategy around UTI versus expanding to higher-acuity indications like bloodstream infections?
