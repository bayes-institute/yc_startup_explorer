# Gamgee — Investment Memo

**Batch:** S26 | **Location:** San Francisco, CA | **Stage:** Pre-revenue / Clinical Trial | **Team Size:** 2
**Founders:** Paul Conyngham (Founder, ex-Core Intelligence co-founder, ML/electrical engineering background)
**Category:** AI, Biotech, Genomics, Oncology, Veterinary Medicine

---

## 1. Industry Reality and Underlying Pain

Cancer is the leading cause of death in dogs over the age of ten, affecting an estimated six million dogs per year in the United States alone. The pet care market has grown into a $150B+ global industry, and veterinary oncology is one of its fastest-growing segments as pet owners increasingly treat companion animals as family members and allocate significant spending to their health. Despite this demand, the standard of care for canine cancer has not fundamentally advanced in decades: surgery, radiation, and chemotherapy remain the primary treatment modalities, often delivering marginal survival extensions with significant side effects and offering no personalization to the specific biology of the individual dog's tumor.

The parallel with human oncology is instructive. Human oncology has undergone a revolution in the past ten years driven by targeted therapies, immunotherapy, and personalized medicine — treatment approaches that identify the specific molecular drivers of a patient's cancer and design an intervention against those exact targets. Survival rates for certain cancers have improved dramatically. Dogs, however, remain largely on a 1980s-era treatment protocol. The tools to do better — genomic sequencing, neoantigen prediction, mRNA vaccine design — now exist and are far cheaper than they were five years ago. No company has yet built a repeatable, end-to-end system to deliver personalized mRNA cancer vaccines for dogs at clinical scale.

Gamgee is attempting to be that company.

---

## 2. Why This Problem Deserves a Company Now

**mRNA vaccine technology is validated and de-risked.** Before 2021, mRNA vaccines for humans were theoretical. The COVID vaccine programs produced manufacturing infrastructure, regulatory frameworks, and scientific confidence that mRNA vaccines can be safely produced and delivered at scale. This de-risking reduces the technical uncertainty for applying mRNA vaccine design to veterinary oncology by orders of magnitude.

**Genomic sequencing costs have collapsed.** Whole genome sequencing costs approximately $500-$1,000 per sample in 2025, down from $100,000+ a decade ago. This means tumor and healthy tissue sequencing — the foundation of personalized neoantigen identification — is now economically feasible in a veterinary context where the patient cannot pay insurance copays for a $50,000 sequencing bill.

**AI for neoantigen prediction has matured.** Identifying which tumor mutations produce neoantigens requires computational analysis that was impractical without modern ML tools. The field of computational vaccinology has advanced significantly alongside the broader AI wave, making the design step of personalized cancer vaccines far more reliable.

**Regulatory pathway for veterinary biologics is faster than FDA.** The USDA Center for Veterinary Biologics (CVB) regulates veterinary vaccines. The conditional licensure pathway allows a product to reach the market while full efficacy data is still being collected, provided safety and reasonable expectation of efficacy are demonstrated. Elias Animal Health has already used this pathway for its canine osteosarcoma vaccine, establishing a regulatory precedent that Gamgee can follow.

**The founding origin story is genuine and compelling.** Paul Conyngham used AI and genomics to design what is believed to be the first fully computationally designed mRNA cancer vaccine delivered to a dog — his own dog, Rosie — in collaboration with scientists at UNSW. Multiple tumors shrank significantly. This is not a theoretical company; it grew from a demonstrated proof of concept that the approach works in at least one case.

---

## 3. What Customers Did Before

Owners of dogs diagnosed with cancer have had a limited and largely unsatisfying menu of options:

- **Surgery alone:** For solid tumors, surgical resection is the first-line treatment but often insufficient without systemic therapy. Recurrence and metastasis are common. Some tumors are not surgically resectable.
- **Chemotherapy:** Effective for some cancers (lymphoma responds reasonably well) but generally produces modest survival extensions (weeks to months), involves toxicity and side effects, and requires repeated vet visits. Cost ranges from $3,000-$10,000+.
- **Radiation therapy:** Expensive ($8,000-$20,000+), available only at veterinary specialty centers, and typically used for local control rather than systemic disease.
- **Immunotherapy (Laverdia-CA1, Palladia):** Small molecule targeted therapies exist for specific cancers but these are not personalized — they work by inhibiting specific pathways, not by training the immune system against a specific dog's tumor mutations.
- **Palliative care / euthanasia:** When curative options are exhausted or cost-prohibitive, owners frequently choose quality-of-life management or humane euthanasia. Many owners feel there should be a better option.
- **Clinical trials:** A small number of academic veterinary oncology programs (NC State, Colorado State, UC Davis) run clinical trials. Access is limited geographically and by enrollment criteria.

None of the existing options offer what Gamgee proposes: a treatment designed specifically for the mutations unique to that individual dog's cancer.

---

## 4. Product Mechanics

Gamgee has designed an end-to-end personalized mRNA cancer vaccine pipeline:

1. **Vet intake and case screening:** Dog owner applies (currently globally, with clinical trials active in Australia). Veterinarian performs initial assessment and tissue collection (tumor biopsy).

2. **Genomic sequencing:** Gamgee sequences both the tumor DNA and the dog's healthy germline DNA. The comparison identifies somatic mutations — genetic changes present in the cancer but not in the dog's normal cells.

3. **Neoantigen prediction (computational core):** AI and bioinformatic tools analyze the somatic mutations to identify neoantigens — peptide sequences arising from tumor-specific mutations that can be recognized by the immune system as "foreign." This is the key computational step.

4. **mRNA vaccine design:** The selected neoantigens are used to design an mRNA sequence that, when delivered to the dog, instructs the immune system to produce the neoantigen proteins and mount an immune response against cells displaying them — the cancer cells.

5. **Vaccine manufacturing:** Production of the personalized mRNA vaccine. This requires specialized manufacturing partners and is currently a limiting factor on scale.

6. **Treatment delivery and monitoring:** The vaccine is administered. Response is monitored over time. Outcomes data feeds back into the computational model to improve neoantigen selection for future cases.

The product name "ze-ets-001" (referenced on the website) suggests Gamgee is formalizing the vaccine as a named therapeutic product — consistent with moving toward regulatory approval.

---

## 5. Key Wedge and Differentiation

**First-mover in computationally designed personalized mRNA vaccines for dogs.** Elias Animal Health has a USDA conditionally licensed canine osteosarcoma vaccine, but it uses a different mechanism (autologous tumor cell lysates, not mRNA) and targets only one tumor type. Gamgee's mRNA-based approach is potentially applicable to any cancer type with identifiable neoantigens — a much broader scope.

**Proprietary data flywheel.** Each dog treated generates paired genomic data (tumor + healthy) and treatment response data. This is the rarest class of biomedical data — matched tumor/germline sequencing with longitudinal immune response monitoring. As the case count grows, Gamgee's neoantigen prediction model improves, which improves clinical outcomes, which drives more referrals.

**Veterinary oncology as a development sandbox for human medicine.** Dogs develop cancer naturally at rates analogous to humans. Their tumor biology is often strikingly similar to human cancers. Veterinary trials can run faster than human clinical trials (shorter animal lifespans, faster progression), with lower regulatory burden. The genomic and response data Gamgee generates in dogs may have significant value for informing human cancer vaccine development.

**Authentic founding story.** Rosie's story — founder's dog, experimental AI-designed mRNA vaccine, measurable tumor shrinkage, collaboration with UNSW — is not a manufactured narrative. It demonstrates genuine scientific risk-taking and personal conviction that is compelling both to investors and to dog owners facing a terminal diagnosis.

---

## 6. Customer Profile

**Primary payer:** Dog owners whose pets have been diagnosed with cancer and who are willing and able to pay for advanced treatment. Pet owners who view their dogs as family members — a demographic that has grown substantially as pet ownership has increased and humanization of pets has accelerated.

**Referral channel:** Veterinary oncologists at specialty animal hospitals and academic veterinary centers. These clinicians control referrals and influence treatment decisions. Building trust and relationships with this community is critical for clinical volume.

**Geographic access:** Currently accepting applications globally, with clinical trials active in Australia. The US and Australia are the two largest markets for premium pet care spending.

**Ability to pay:** A personalized mRNA cancer vaccine end-to-end likely costs $10,000-$30,000+ in eventual commercial pricing, given genomic sequencing, bespoke manufacturing, treatment delivery, and monitoring. This is consistent with what owners spend on conventional cancer treatment (surgery + chemo can exceed $15,000). Pet health insurance penetration is growing (still under 5% of US dogs are insured) — insurance coverage would significantly expand the accessible market.

---

## 7. Business Model and Pricing

No commercial pricing is publicly available. Gamgee is in clinical trial phase, likely subsidizing treatment costs or offering at cost to generate data.

Projected commercial model:

- **Per-treatment revenue:** The fully loaded cost of a personalized mRNA vaccine (sequencing ~$1,000, bioinformatics labor, mRNA manufacturing $5,000-$15,000, delivery and monitoring) plus margin suggests a target price of $15,000-$30,000 per patient for full treatment course.
- **Monitoring/follow-up:** Subscription-like ongoing monitoring (regular check-ins, response assessment) could generate recurring revenue per treated patient.
- **Data licensing:** Long-term, the paired tumor/germline/response dataset may have significant value to human oncology researchers, pharma companies, or academic centers.
- **Clinical trial revenue:** Grants, NIH/USDA funding, pharma partnerships for specific tumor types may provide non-dilutive funding during the development phase.

---

## 8. Competitive Landscape

**Elias Animal Health:** The most direct competitor. Has a USDA conditionally licensed personalized cancer vaccine for dogs (canine osteosarcoma, now expanded to other solid tumors). Uses autologous tumor cell lysates (immune stimulation using the dog's own tumor material) rather than mRNA neoantigen vaccines. Autologous lysates are less specific than neoantigen-based mRNA vaccines — they present a broader array of tumor antigens, including self-antigens, which reduces immune specificity. Gamgee's approach is scientifically more sophisticated but also technically harder. Elias has the regulatory head start; Gamgee has the technology advantage.

**Torigen Pharmaceuticals:** Patient-specific cancer vaccines for veterinary patients using tumor cell lysates. Similar mechanism to Elias, similar limitations.

**Kindred Bio (acquired by Elanco, 2022):** Focused on biologics for companion animal diseases, including cancer. The Elanco acquisition brings manufacturing scale and distribution but also large-company inertia.

**Academic veterinary programs:** NC State CVM, Colorado State Flint Animal Cancer Center, UC Davis VMTH. Run clinical trials and sometimes offer novel therapies. Competitors for clinical cases but also potential partners for trial enrollment and scientific collaboration.

**Human oncology adjacent:** Moderna and BioNTech are developing personalized mRNA cancer vaccines for humans (Moderna/Merck's mRNA-4157 is in Phase 3). If their technology reaches the veterinary market — which is not their priority — they would be formidable competitors. However, human pharma companies have very limited interest in the veterinary market given size and regulatory differences.

**Key competitive observation:** The personalized cancer vaccine space for dogs is genuinely early-stage. Elias is the only company with a conditional USDA license for this category. Gamgee has 12-24 months to build a clinical case record and differentiate technically before competition intensifies.

---

## 9. Expansion Path

**Phase 1 (current):** Clinical trials in Australia, global case applications. Build the end-to-end pipeline, generate clinical data, refine the neoantigen prediction model. Achieve enough cases to support a USDA conditional licensure application.

**Phase 2:** USDA conditional licensure for one or more indication types (likely starting with solid tumors). Establish commercial pricing and reimbursement pathways. Build veterinary oncologist referral network in the US and Australia.

**Phase 3:** Expand to additional cancer types as clinical evidence accumulates. Scale manufacturing — either by internalizing some capability or through partnerships with established mRNA CDMOs with veterinary experience.

**Phase 4:** Expand to other companion animals — cats are the natural second species (large market, similar cancer types, owners with similar emotional and financial investment).

**Phase 5 (high-conviction optionality):** Use the canine clinical data and validated computational pipeline to enter human oncology. The neoantigen prediction algorithm validated across hundreds or thousands of canine cases would be a significant asset for human cancer vaccine development. This could take the form of a Gamgee human oncology program, a partnership with a human oncology company, or a data licensing agreement with a pharma company developing personalized mRNA vaccines for humans.

---

## 10. What Is Missing from Public Data

- **Clinical trial data:** What are the efficacy results from the Rosie case and any subsequent cases? What tumor shrinkage rates, progression-free survival, and overall survival data have been collected?
- **Manufacturing partner:** Who manufactures the mRNA vaccine? What is the current batch cost and turnaround time from biopsy to delivered vaccine?
- **Biopsy to delivery timeline:** How long does the entire process take from tissue collection to vaccine administration? For a sick dog, weeks matter.
- **Neoantigen prediction accuracy:** What percentage of predicted neoantigens elicit a measurable immune response? This is the key technical validation point.
- **Regulatory status:** What is the current standing with USDA CVB? Has a conditional licensure application been initiated?
- **Funding:** Has Gamgee raised funding beyond YC? The research infrastructure described requires meaningful capital.
- **Case count:** How many dogs have been treated to date beyond Rosie?
- **Vet network:** Which veterinary oncologists or animal hospitals are actively referring cases to Gamgee in Australia?
- **Team composition:** Paul Conyngham appears to be the primary named founder. A two-person team building a biotech company covering ML, genomics, manufacturing coordination, regulatory, and clinical operations is extremely thin.

---

## 11. Founder Interview Questions

1. Beyond Rosie, how many dogs have received the Gamgee vaccine as part of the current clinical trial, and what are the objective response data — tumor size changes, progression-free survival — for those cases?

2. Walk me through the end-to-end timeline for a current case: from the day you receive a biopsy to the day the vaccine is administered, how many days does it take and what are the rate-limiting steps?

3. The neoantigen prediction step is the core computational IP. What algorithm are you using — is it based on published tools like NetMHCpan, a custom model, or a fine-tuned foundation model — and what is your validation evidence that predicted neoantigens actually produce an immune response in canine patients?

4. Elias Animal Health already has a conditionally licensed canine cancer vaccine and is in front of the vet oncology community. What is your go-to-market strategy for building case volume when Elias has regulatory approval and you do not?

5. mRNA vaccine manufacturing for humans is done at enormous scale by Moderna and Pfizer. Who manufactures your personalized mRNA sequences, what does it cost per batch, and how do you plan to manage manufacturing scale as case volume grows?

6. The USDA conditional licensure pathway requires a "reasonable expectation of efficacy" — what is your evidence package today, and when do you expect to file?

7. You are a 2-person team. Personalized cancer vaccine development requires ML engineering, genomics, wet lab coordination, regulatory expertise, veterinary relationships, and clinical operations. How are you covering all of these capabilities, and what does your team need to look like in 18 months?

8. The per-treatment cost of a personalized mRNA vaccine for a dog is likely $15,000-$30,000 commercially. Only a fraction of the dog-owning population will pay that. How large is the addressable market at that price point, and is pet insurance coverage a prerequisite for meaningful scale?

9. You described a vision of using canine clinical data to eventually inform human oncology. Is that a Gamgee product line or an exit thesis — and have you had any conversations with human oncology companies about the value of your dataset?

10. What is the specific failure mode you are most worried about — neoantigen prediction accuracy, manufacturing scale, regulatory timeline, clinical efficacy, or market size — and what evidence would convince you that the company should take a different approach?
