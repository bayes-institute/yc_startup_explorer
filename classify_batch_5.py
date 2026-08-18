import json

# Companies in batch (indices 400-433)
companies = [
    {"slug": "untether-labs", "tagline": "Scheduling software for digital health clinics"},
    {"slug": "urodev-medical", "tagline": "Medical devices for spinal cord injury"},
    {"slug": "v-flow-medical-inc", "tagline": "Medical devices for chronic pelvic pain"},
    {"slug": "valink-therapeutics", "tagline": "Cancer therapeutics (bispecific antibodies)"},
    {"slug": "veera-health", "tagline": "PCOS care delivery in India"},
    {"slug": "velorum-therapeutics", "tagline": "Breakthrough medicines unlocking heme biology"},
    {"slug": "vena-medical", "tagline": "Surgical visualization device (small camera)"},
    {"slug": "vena-vitals", "tagline": "Wearable blood pressure monitoring sticker"},
    {"slug": "verano-health", "tagline": "Telehealth diabetes care for Medicaid"},
    {"slug": "verifiable", "tagline": "API for healthcare compliance"},
    {"slug": "verse-therapy", "tagline": "Speech therapy platform for SLPs"},
    {"slug": "vitable-health", "tagline": "Primary care + ICHRA for startups"},
    {"slug": "vitalize", "tagline": "Health system labor/scheduling software"},
    {"slug": "vitau", "tagline": "Subscription pharmacy for chronic disease (LatAm)"},
    {"slug": "volt-health", "tagline": "Electrostimulation wearable for incontinence"},
    {"slug": "volumetric", "tagline": "3D tissue/organ engineering for testing"},
    {"slug": "voyage-biomedical", "tagline": "Cooling therapy for stroke brain damage"},
    {"slug": "watsi", "tagline": "Crowdfunding platform for medical coverage"},
    {"slug": "wink-health", "tagline": "Digital telehealth sleep apnea clinic"},
    {"slug": "wyndly", "tagline": "Telehealth platform for allergy treatment"},
    {"slug": "x-zell", "tagline": "Rare cell detection technology"},
    {"slug": "xgenomes", "tagline": "DNA sequencing technology"},
    {"slug": "yemaachi-biotechnology", "tagline": "Cancer diagnostics from African genomics"},
    {"slug": "yourchoice-therapeutics", "tagline": "Non-hormonal contraceptives"},
    {"slug": "zbiotics", "tagline": "Engineered probiotics"},
    {"slug": "zealth", "tagline": "Remote monitoring software for cancer"},
    {"slug": "zeit-medical", "tagline": "AI wearable for stroke detection"},
    {"slug": "zenamins", "tagline": "Personalized vitamin subscription"},
    {"slug": "zenflow", "tagline": "Medical device for BPH treatment"},
    {"slug": "zergo", "tagline": "At-home fertility test"},
    {"slug": "zpredicta", "tagline": "3D cell culture models for drug testing"},
]

print(f"Total companies: {len(companies)}")
for i, c in enumerate(companies):
    print(f"{i}: {c['slug']}")
