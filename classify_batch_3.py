import json
import os

# Load corpus and taxonomy
with open('outputs/market_cartography/corpus/healthcare.json', encoding='utf-8') as f:
    corpus = json.load(f)

with open('outputs/market_cartography/healthcare/cartography.json', encoding='utf-8') as f:
    taxonomy = json.load(f)

# Extract batch 240-319
batch = corpus[240:320]

# Company-specific classifications
classifications = {
    'microhealth': {'l1': 'Care Delivery & Telehealth', 'l2': 'Specialty Telehealth & Virtual Clinics', 'l3': 'Chronic Disease & Specialty Condition Clinics', 'confidence': 0.85, 'adjacent': None, 'rationale': 'Digital platform for telehealth services managing chronic conditions like diabetes and COPD.'},

    'mighty-health': {'l1': 'Consumer Health & Wellness', 'l2': 'Fitness, Nutrition & Longevity', 'l3': 'Longevity, Stem Cells & Anti-Aging', 'confidence': 0.72, 'adjacent': 'Fitness, Nutrition & Longevity > Fitness & Performance Tracking', 'rationale': 'Senior wellness program blends consumer health coaching with clinical elements; primarily wellness-focused.'},

    'million-marker': {'l1': 'Consumer Health & Wellness', 'l2': 'At-Home Testing & Self-Monitoring', 'l3': 'General Wellness & Environmental Testing', 'confidence': 0.8, 'adjacent': None, 'rationale': 'At-home biomarker testing for environmental exposures and general health tracking.'},

    'miracle': {'l1': 'Life Sciences & Biotechnology', 'l2': 'Life Sciences Services & CRO', 'l3': 'Regulatory Affairs & Clinical Documentation', 'confidence': 0.75, 'adjacent': None, 'rationale': 'AI platform accelerating clinical trial data collection and regulatory submission processes.'},

    'modern-fertility': {'l1': 'Consumer Health & Wellness', 'l2': 'At-Home Testing & Self-Monitoring', 'l3': 'Hormonal, Fertility & Reproductive Testing', 'confidence': 0.85, 'adjacent': None, 'rationale': 'At-home fertility hormone testing for women tracking reproductive health.'},

    'modern-health': {'l1': 'Care Delivery & Telehealth', 'l2': 'Specialty Telehealth & Virtual Clinics', 'l3': 'Mental & Behavioral Health Care Delivery', 'confidence': 0.8, 'adjacent': None, 'rationale': 'Employer mental health benefits platform connecting to licensed therapists and psychiatrists.'},

    'modulari-t': {'l1': 'Life Sciences & Biotechnology', 'l2': 'Genomics, Gene Therapy & Cell Engineering', 'l3': 'Cell Therapy & Cellular Reprogramming', 'confidence': 0.82, 'adjacent': None, 'rationale': 'Developing CAR-T cell therapies for cancer immunotherapy targeting tumor-specific antigens.'},

    'molagri': {'l1': None, 'l2': None, 'l3': None, 'confidence': 0, 'adjacent': None, 'rationale': 'Agricultural biotech company - outside healthcare scope.'},

    'morf-health': {'l1': 'Health IT & Operations', 'l2': 'Healthcare Data Infrastructure & APIs', 'l3': 'Interoperability, Medical Records & Data Exchange', 'confidence': 0.78, 'adjacent': None, 'rationale': 'Workflow automation and interoperability platform enabling healthcare provider data exchange.'},

    'muffin-data': {'l1': None, 'l2': None, 'l3': None, 'confidence': 0, 'adjacent': None, 'rationale': 'Consumer packaged goods analytics - outside healthcare scope.'},

    'my-nextderma': {'l1': 'Care Delivery & Telehealth', 'l2': 'Specialty Telehealth & Virtual Clinics', 'l3': 'Chronic Disease & Specialty Condition Clinics', 'confidence': 0.8, 'adjacent': None, 'rationale': 'Telehealth dermatology platform for Latin America providing virtual skin condition consultations.'},

    'nectome': {'l1': 'Consumer Health & Wellness', 'l2': 'Fitness, Nutrition & Longevity', 'l3': 'Longevity, Stem Cells & Anti-Aging', 'confidence': 0.6, 'adjacent': None, 'rationale': 'Memory preservation through cryopreservation; longevity/neuroscience focus with marginal healthcare fit.'},

    'nephrogen': {'l1': 'Life Sciences & Biotechnology', 'l2': 'Therapeutics Pipeline', 'l3': 'Neurology, Rare Disease & Metabolic Disorders', 'confidence': 0.8, 'adjacent': None, 'rationale': 'Gene therapy platform for inherited kidney diseases targeting rare genetic metabolic disorders.'},

    'nest-genomics': {'l1': 'Health IT & Operations', 'l2': 'Clinical Systems: EHR, Practice Management & Documentation', 'l3': 'EHR & Practice Management Platforms', 'confidence': 0.72, 'adjacent': None, 'rationale': 'Software platform integrating genetic testing data into clinical workflows and EHR systems.'},

    'nirva': {'l1': 'Care Delivery & Telehealth', 'l2': 'Specialty Telehealth & Virtual Clinics', 'l3': 'Chronic Disease & Specialty Condition Clinics', 'confidence': 0.7, 'adjacent': None, 'rationale': 'Lifestyle medicine platform enabling clinicians to prescribe behavior change and health coaching.'},

    'nonu': {'l1': 'Pharmaceutical Services & Drug Access', 'l2': 'Digital Pharmacy & Prescription Fulfillment', 'l3': 'Consumer Digital Pharmacies', 'confidence': 0.78, 'adjacent': None, 'rationale': 'Direct-to-consumer digital pharmacy delivering hair loss medications (minoxidil/finasteride) in India.'},

    'noora-health': {'l1': 'Care Delivery & Telehealth', 'l2': 'Home Care, Senior & Post-Acute Services', 'l3': 'Home Health & In-Home Care Delivery', 'confidence': 0.75, 'adjacent': None, 'rationale': 'Patient education platform enabling hospital-to-home transitions through family training.'},

    'northwind': {'l1': 'Care Delivery & Telehealth', 'l2': 'Specialty Telehealth & Virtual Clinics', 'l3': 'Chronic Disease & Specialty Condition Clinics', 'confidence': 0.82, 'adjacent': None, 'rationale': 'Telehealth dermatology clinic providing management of chronic skin conditions via virtual visits.'},

    'notable-labs': {'l1': 'Diagnostics & Medical Devices', 'l2': 'In Vitro Diagnostics & Genetic Testing', 'l3': 'Liquid Biopsy & Cancer Diagnostics', 'confidence': 0.8, 'adjacent': None, 'rationale': 'Personalized drug discovery platform for blood cancers using patient genomic and clinical data.'},

    'nourish': {'l1': 'Care Delivery & Telehealth', 'l2': 'Specialty Telehealth & Virtual Clinics', 'l3': 'Chronic Disease & Specialty Condition Clinics', 'confidence': 0.8, 'adjacent': None, 'rationale': 'Telehealth dietitian services for chronic disease management covered by insurance reimbursement.'},

    'nuntius-therapeutics': {'l1': 'Life Sciences & Biotechnology', 'l2': 'Genomics, Gene Therapy & Cell Engineering', 'l3': 'Gene Therapy & Delivery Vectors', 'confidence': 0.78, 'adjacent': None, 'rationale': 'Gene therapy platform enabling cell-specific targeting for precise genetic medicine delivery.'},

    'nurx': {'l1': 'Pharmaceutical Services & Drug Access', 'l2': 'Digital Pharmacy & Prescription Fulfillment', 'l3': 'Consumer Digital Pharmacies', 'confidence': 0.85, 'adjacent': None, 'rationale': 'Direct-to-consumer telehealth and prescription delivery for contraception and preventive medications.'},

    'nutrigene': {'l1': 'Consumer Health & Wellness', 'l2': 'Nutraceuticals, Supplements & Consumer Biotech', 'l3': 'Personalized Supplements & Vitamins', 'confidence': 0.82, 'adjacent': None, 'rationale': 'Personalized supplement formulation based on individual health assessment and genetic profiles.'},

    'ochre-bio': {'l1': 'Life Sciences & Biotechnology', 'l2': 'RNA & Nucleic Acid Technologies', 'l3': 'mRNA Therapeutics & Manufacturing', 'confidence': 0.8, 'adjacent': None, 'rationale': 'mRNA therapeutics platform for liver diseases combining nucleic acid optimization and hepatic targeting.'},

    'ohm': {'l1': None, 'l2': None, 'l3': None, 'confidence': 0, 'adjacent': None, 'rationale': 'Electric vehicle technology - outside healthcare scope.'},

    'ohmic-biosciences': {'l1': 'Life Sciences & Biotechnology', 'l2': 'Drug Discovery Platforms & Tools', 'l3': 'Proteomics, Synthetic Biology & Platform Reagents', 'confidence': 0.7, 'adjacent': None, 'rationale': 'Synthetic biology platform for plant genetic engineering used in agricultural and pharmaceutical applications.'},

    'okani': {'l1': 'Care Delivery & Telehealth', 'l2': 'Primary, Urgent & Multispecialty Care', 'l3': 'Virtual & In-Person Primary Care', 'confidence': 0.78, 'adjacent': None, 'rationale': 'Preventive healthcare app for Latin America offering telehealth primary care consultations.'},

    'olio-labs': {'l1': 'Life Sciences & Biotechnology', 'l2': 'Therapeutics Pipeline', 'l3': 'Oncology & Immuno-Oncology', 'confidence': 0.75, 'adjacent': None, 'rationale': 'Developing combination drug therapies for cancer and complex diseases targeting resistant malignancies.'},

    'oma-care': {'l1': 'Care Delivery & Telehealth', 'l2': 'Home Care, Senior & Post-Acute Services', 'l3': 'Senior Care & Aging Services', 'confidence': 0.8, 'adjacent': None, 'rationale': 'Marketplace connecting seniors and elderly with family caregivers; enables paid family-based care.'},

    'oncobox': {'l1': 'Diagnostics & Medical Devices', 'l2': 'In Vitro Diagnostics & Genetic Testing', 'l3': 'Liquid Biopsy & Cancer Diagnostics', 'confidence': 0.8, 'adjacent': None, 'rationale': 'Cancer genomics platform identifying optimal drug treatments through tumor molecular profiling.'},

    'one-codex': {'l1': 'Diagnostics & Medical Devices', 'l2': 'In Vitro Diagnostics & Genetic Testing', 'l3': 'Infectious Disease, Microbiome & POC Diagnostics', 'confidence': 0.85, 'adjacent': None, 'rationale': 'Metagenomics and microbiome analysis platform for environmental and clinical sample analysis.'},

    'onederful': {'l1': 'Health Insurance & Benefits', 'l2': 'Health Insurance Products & Plan Design', 'l3': 'Employer & SMB Health Insurance', 'confidence': 0.6, 'adjacent': None, 'rationale': 'Dental insurance API platform; borders between insurance product and health IT billing infrastructure.'},

    'opalite-health': {'l1': 'Health IT & Operations', 'l2': 'Patient Engagement & Care Coordination', 'l3': 'Patient Messaging, Engagement & Navigation', 'confidence': 0.8, 'adjacent': None, 'rationale': 'Language translation software enabling healthcare providers to communicate with diverse patients.'},

    'opentrons': {'l1': 'Life Sciences & Biotechnology', 'l2': 'Drug Discovery Platforms & Tools', 'l3': 'Lab Automation & Biomanufacturing', 'confidence': 0.85, 'adjacent': None, 'rationale': 'Liquid handling robots used in drug discovery, biotech, and clinical labs for workflow automation.'},

    'ophelia': {'l1': 'Care Delivery & Telehealth', 'l2': 'Specialty Telehealth & Virtual Clinics', 'l3': 'Chronic Disease & Specialty Condition Clinics', 'confidence': 0.85, 'adjacent': None, 'rationale': 'Telehealth clinic providing medications and support for opioid addiction treatment.'},

    'orange-health-labs': {'l1': 'Diagnostics & Medical Devices', 'l2': 'In Vitro Diagnostics & Genetic Testing', 'l3': 'Infectious Disease, Microbiome & POC Diagnostics', 'confidence': 0.75, 'adjacent': None, 'rationale': 'Rapid diagnostic testing and home sample collection service for infectious diseases in India.'},

    'ordinary-seafood': {'l1': None, 'l2': None, 'l3': None, 'confidence': 0, 'adjacent': None, 'rationale': 'Alternative protein food company - outside healthcare scope.'},

    'origami-therapeutics-inc': {'l1': 'Life Sciences & Biotechnology', 'l2': 'Therapeutics Pipeline', 'l3': 'Neurology, Rare Disease & Metabolic Disorders', 'confidence': 0.8, 'adjacent': None, 'rationale': 'Developing oral small molecule drugs for neurodegeneration and age-related disease treatment.'},

    'origin': {'l1': None, 'l2': None, 'l3': None, 'confidence': 0, 'adjacent': None, 'rationale': 'Food/beverage product company - outside healthcare scope.'},

    'osmind': {'l1': 'Life Sciences & Biotechnology', 'l2': 'Drug Discovery Platforms & Tools', 'l3': 'Computational Drug Discovery & AI Platforms', 'confidence': 0.65, 'adjacent': None, 'rationale': 'AI platform for mental health research and clinical trial outcomes; drug discovery focus.'},

    'oto': {'l1': 'Care Delivery & Telehealth', 'l2': 'Specialty Telehealth & Virtual Clinics', 'l3': 'Chronic Disease & Specialty Condition Clinics', 'confidence': 0.8, 'adjacent': None, 'rationale': 'Digital therapeutic app providing evidence-based tinnitus management and treatment protocols.'},

    'pair-team': {'l1': 'Care Delivery & Telehealth', 'l2': 'Home Care, Senior & Post-Acute Services', 'l3': 'Home Health & In-Home Care Delivery', 'confidence': 0.7, 'adjacent': None, 'rationale': 'Platform connecting vetted community support workers for vulnerable and aging population home care.'},

    'papa': {'l1': 'Care Delivery & Telehealth', 'l2': 'Home Care, Senior & Post-Acute Services', 'l3': 'Senior Care & Aging Services', 'confidence': 0.85, 'adjacent': None, 'rationale': 'Marketplace connecting seniors with screened companion care providers for in-home support services.'},

    'parallel-bio': {'l1': 'Life Sciences & Biotechnology', 'l2': 'Therapeutics Pipeline', 'l3': 'Immunology, Autoimmune & Inflammation', 'confidence': 0.8, 'adjacent': None, 'rationale': 'Immunotherapy platform leveraging immune system engineering for cancer and autoimmune disease.'},

    'paratus-health': {'l1': 'Health IT & Operations', 'l2': 'Healthcare Data Infrastructure & APIs', 'l3': 'Healthcare Data Cleaning, Analytics & Provider Data', 'confidence': 0.8, 'adjacent': None, 'rationale': 'Go-to-market intelligence platform providing healthcare provider and market analytics data.'},

    'parcelbio': {'l1': 'Life Sciences & Biotechnology', 'l2': 'RNA & Nucleic Acid Technologies', 'l3': 'mRNA Therapeutics & Manufacturing', 'confidence': 0.8, 'adjacent': None, 'rationale': 'mRNA manufacturing platform optimizing nucleotide chemistry for improved therapeutic efficacy.'},

    'pardes-bio': {'l1': 'Life Sciences & Biotechnology', 'l2': 'Therapeutics Pipeline', 'l3': 'Infectious Disease, Antiviral & Antimicrobial', 'confidence': 0.82, 'adjacent': None, 'rationale': 'Antiviral drug discovery platform targeting viral infection pathogenesis.'},

    'patientbank': {'l1': 'Health IT & Operations', 'l2': 'Healthcare Data Infrastructure & APIs', 'l3': 'Interoperability, Medical Records & Data Exchange', 'confidence': 0.82, 'adjacent': None, 'rationale': 'Platform enabling secure patient and provider access to medical records across healthcare systems.'},

    'peakpath': {'l1': 'Consumer Health & Wellness', 'l2': 'Fitness, Nutrition & Longevity', 'l3': 'Fitness & Performance Tracking', 'confidence': 0.72, 'adjacent': None, 'rationale': 'Wearable-powered team wellness coaching app for workplace health promotion and employee tracking.'},

    'pelago': {'l1': 'Care Delivery & Telehealth', 'l2': 'Specialty Telehealth & Virtual Clinics', 'l3': 'Chronic Disease & Specialty Condition Clinics', 'confidence': 0.85, 'adjacent': None, 'rationale': 'Digital clinic providing telehealth treatment for substance use disorders and addiction recovery.'},

    'perception-biosystems': {'l1': 'Life Sciences & Biotechnology', 'l2': 'Genomics, Gene Therapy & Cell Engineering', 'l3': 'Gene Therapy & Delivery Vectors', 'confidence': 0.78, 'adjacent': None, 'rationale': 'Gene therapy manufacturing platform simplifying viral vector production and reducing costs.'},

    'perlara': {'l1': 'Life Sciences & Biotechnology', 'l2': 'Therapeutics Pipeline', 'l3': 'Neurology, Rare Disease & Metabolic Disorders', 'confidence': 0.7, 'adjacent': None, 'rationale': 'Community platform supporting rare disease research and drug discovery initiatives.'},

    'persephone-biosciences': {'l1': 'Life Sciences & Biotechnology', 'l2': 'Therapeutics Pipeline', 'l3': 'Oncology & Immuno-Oncology', 'confidence': 0.75, 'adjacent': None, 'rationale': 'Microbiome-engineered bacterial therapeutics for cancer immunotherapy treatment.'},

    'phoenix': {'l1': 'Care Delivery & Telehealth', 'l2': 'Specialty Telehealth & Virtual Clinics', 'l3': 'Chronic Disease & Specialty Condition Clinics', 'confidence': 0.8, 'adjacent': None, 'rationale': 'Digital health clinic providing telehealth services for mens health conditions in Canada.'},

    'physiohealth': {'l1': 'Health Insurance & Benefits', 'l2': 'Value-Based Care, Analytics & Cost Containment', 'l3': 'Value-Based Program Management', 'confidence': 0.72, 'adjacent': None, 'rationale': 'Employer health benefits platform with wellness incentives and health-based rewards programs.'},

    'pillar': {'l1': 'Health IT & Operations', 'l2': 'Patient Engagement & Care Coordination', 'l3': 'Patient Messaging, Engagement & Navigation', 'confidence': 0.78, 'adjacent': None, 'rationale': 'White-label patient engagement and care coordination platform for telehealth providers.'},

    'pine-park-health': {'l1': 'Care Delivery & Telehealth', 'l2': 'Home Care, Senior & Post-Acute Services', 'l3': 'Senior Care & Aging Services', 'confidence': 0.85, 'adjacent': None, 'rationale': 'Primary care delivered in senior living communities combining in-person and telehealth services.'},

    'pirouette-pharma': {'l1': 'Pharmaceutical Services & Drug Access', 'l2': 'Drug Delivery Technologies & Novel Formulations', 'l3': 'Injectable Devices & Smart Delivery Systems', 'confidence': 0.85, 'adjacent': None, 'rationale': 'Auto-injector device platform simplifying and improving drug administration for patients.'},

    'platejoy': {'l1': 'Consumer Health & Wellness', 'l2': 'Fitness, Nutrition & Longevity', 'l3': 'Nutrition, Weight & Chronic Lifestyle Management', 'confidence': 0.8, 'adjacent': None, 'rationale': 'Personalized nutrition coaching and meal planning app for disease management and wellness.'},

    'play-health': {'l1': 'Care Delivery & Telehealth', 'l2': 'Specialty Telehealth & Virtual Clinics', 'l3': 'Women\'s, Reproductive & Sexual Health', 'confidence': 0.82, 'adjacent': None, 'rationale': 'Telehealth platform providing licensed clinician consultations for perimenopause care.'},

    'pnoe': {'l1': 'Consumer Health & Wellness', 'l2': 'Fitness, Nutrition & Longevity', 'l3': 'Fitness & Performance Tracking', 'confidence': 0.75, 'adjacent': None, 'rationale': 'Metabolic fitness testing device and personalized coaching for athletic performance optimization.'},

    'posturehealth-inc': {'l1': 'Consumer Health & Wellness', 'l2': 'Fitness, Nutrition & Longevity', 'l3': 'Fitness & Performance Tracking', 'confidence': 0.55, 'adjacent': None, 'rationale': 'Posture correction app; marginal clinical healthcare benefit; primarily ergonomic/fitness focused.'},

    'predxion-bio': {'l1': 'Diagnostics & Medical Devices', 'l2': 'In Vitro Diagnostics & Genetic Testing', 'l3': 'Infectious Disease, Microbiome & POC Diagnostics', 'confidence': 0.8, 'adjacent': None, 'rationale': 'Rapid point-of-care diagnostic platform for COVID-19 and infectious disease detection.'},

    'prescience-inc': {'l1': 'Health Insurance & Benefits', 'l2': 'Health Insurance Products & Plan Design', 'l3': 'Employer & SMB Health Insurance', 'confidence': 0.68, 'adjacent': None, 'rationale': 'AI-powered health insurance product for employers; positioning emphasizes data intelligence.'},

    'promakhos-therapeutics': {'l1': 'Life Sciences & Biotechnology', 'l2': 'Therapeutics Pipeline', 'l3': 'Immunology, Autoimmune & Inflammation', 'confidence': 0.8, 'adjacent': None, 'rationale': 'Drug discovery platform for inflammatory diseases through immune system modulation.'},

    'prophecy-sciences': {'l1': None, 'l2': None, 'l3': None, 'confidence': 0, 'adjacent': None, 'rationale': 'Workplace performance prediction - outside healthcare scope.'},

    'psylaris': {'l1': 'Care Delivery & Telehealth', 'l2': 'Specialty Telehealth & Virtual Clinics', 'l3': 'Mental & Behavioral Health Care Delivery', 'confidence': 0.78, 'adjacent': None, 'rationale': 'Autonomous AI-powered psychotherapy platform providing personalized mental health treatment.'},

    'pulse': {'l1': 'Health IT & Operations', 'l2': 'Clinical Systems: EHR, Practice Management & Documentation', 'l3': 'EHR & Practice Management Platforms', 'confidence': 0.85, 'adjacent': None, 'rationale': 'Electronic medical records system for healthcare providers in India.'},

    'pulse-active-stations-network': {'l1': 'Consumer Health & Wellness', 'l2': 'Fitness, Nutrition & Longevity', 'l3': 'Fitness & Performance Tracking', 'confidence': 0.65, 'adjacent': None, 'rationale': 'Network of connected smart health/fitness machines; consumer wellness focus.'},

    'pyrls': {'l1': 'Health IT & Operations', 'l2': 'Patient Engagement & Care Coordination', 'l3': 'Clinical Decision Support & Reference Tools', 'confidence': 0.8, 'adjacent': None, 'rationale': 'Clinical reference and medical information app providing decision support for healthcare providers.'},

    'quan': {'l1': 'Consumer Health & Wellness', 'l2': 'Mental & Behavioral Wellness Apps', 'l3': 'Meditation, Mindfulness & Sleep Apps', 'confidence': 0.65, 'adjacent': None, 'rationale': 'Workplace wellness platform for team wellbeing; primarily B2B consumer wellness not clinical mental health.'},

    'qvin': {'l1': 'Diagnostics & Medical Devices', 'l2': 'In Vitro Diagnostics & Genetic Testing', 'l3': 'Genetic, Prenatal & Reproductive Testing', 'confidence': 0.82, 'adjacent': None, 'rationale': 'At-home reproductive health testing platform for women including hormonal and fertility biomarkers.'},

    'radix-labs': {'l1': 'Life Sciences & Biotechnology', 'l2': 'Drug Discovery Platforms & Tools', 'l3': 'Lab Automation & Biomanufacturing', 'confidence': 0.8, 'adjacent': None, 'rationale': 'Operating system software for biology labs providing data management and workflow automation.'},

    'rarebird': {'l1': 'Care Delivery & Telehealth', 'l2': 'Specialty Telehealth & Virtual Clinics', 'l3': 'Mental & Behavioral Health Care Delivery', 'confidence': 0.78, 'adjacent': None, 'rationale': 'Mental health platform integrating therapy, psychiatric care, and peer community support.'},

    'recover': {'l1': 'Care Delivery & Telehealth', 'l2': 'Specialty Telehealth & Virtual Clinics', 'l3': 'Chronic Disease & Specialty Condition Clinics', 'confidence': 0.82, 'adjacent': None, 'rationale': 'Government-funded telehealth program providing addiction treatment and recovery support services.'},

    'redcliffe-lifetech': {'l1': 'Diagnostics & Medical Devices', 'l2': 'In Vitro Diagnostics & Genetic Testing', 'l3': 'Infectious Disease, Microbiome & POC Diagnostics', 'confidence': 0.75, 'adjacent': None, 'rationale': 'Indias largest omni-channel diagnostic laboratory offering comprehensive clinical testing services.'},

    'reframe': {'l1': 'Consumer Health & Wellness', 'l2': 'Mental & Behavioral Wellness Apps', 'l3': 'Addiction & Behavioral Change Apps', 'confidence': 0.85, 'adjacent': None, 'rationale': 'Consumer app helping users reduce or quit alcohol use through behavioral change support.'},

    'rejuvenation-technologies-inc': {'l1': 'Life Sciences & Biotechnology', 'l2': 'Therapeutics Pipeline', 'l3': 'Neurology, Rare Disease & Metabolic Disorders', 'confidence': 0.75, 'adjacent': None, 'rationale': 'mRNA therapeutics platform for aging diseases aimed at extending healthspan.'},

    'relay-health': {'l1': 'Consumer Health & Wellness', 'l2': 'Mental & Behavioral Wellness Apps', 'l3': 'Addiction & Behavioral Change Apps', 'confidence': 0.78, 'adjacent': None, 'rationale': 'App providing behavior change support and community for addiction recovery (compulsive use).'},

    'relevium-medical': {'l1': 'Pharmaceutical Services & Drug Access', 'l2': 'Drug Delivery Technologies & Novel Formulations', 'l3': 'Injectable Devices & Smart Delivery Systems', 'confidence': 0.75, 'adjacent': None, 'rationale': 'Injectable gel-based platform technology for therapeutic drug delivery applications.'},
}

# Now iterate through batch and create assignments
assignments = []

for i, company in enumerate(batch, 240):
    slug = company['slug']

    if slug in classifications:
        c = classifications[slug]
        if c['l1'] is None:
            # Skip non-healthcare companies
            continue

        assignments.append({
            'slug': slug,
            'l1': c['l1'],
            'l2': c.get('l2'),
            'l3': c.get('l3'),
            'confidence': c['confidence'],
            'adjacent': c.get('adjacent'),
            'rationale': c['rationale']
        })
    else:
        print(f"WARNING: {slug} not in manual classifications")

print(f"Total assignments created: {len(assignments)}")
print(f"Companies skipped (non-healthcare): {len(batch) - len(assignments)}")

# Write to output file
output_path = 'outputs/market_cartography/healthcare/assignments_batch_3.json'
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(assignments, f, indent=2, ensure_ascii=False)

print(f"Assignments written to {output_path}")
