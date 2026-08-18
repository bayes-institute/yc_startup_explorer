#!/usr/bin/env python3
"""
Classify Education companies (batch 80-119) into market taxonomy.
"""
import json

# Read corpus
with open("outputs/market_cartography/corpus/education.json") as f:
    corpus = json.load(f)

# Extract batch 80-119 (40 companies, 0-indexed)
batch = corpus[80:120]

# Manual classification based on company descriptions and taxonomy
classifications = [
    # Index 80: able
    {
        "slug": "able",
        "l1": "Adult Career Upskilling",
        "l2": "Professional Domain Courses",
        "l3": None,
        "confidence": 0.75,
        "adjacent": "Corporate Learning & Workforce Development > Enterprise Learning Platforms & LMS",
        "rationale": "Career app for pre/early professionals with upskilling and job placement; individual-paid model targeting career advancement."
    },
    # Index 81: acciojob
    {
        "slug": "acciojob",
        "l1": "Adult Career Upskilling",
        "l2": "Coding Bootcamps & Tech Career Programs",
        "l3": None,
        "confidence": 0.95,
        "adjacent": None,
        "rationale": "Comprehensive full-stack and data analytics bootcamp in India with 1000+ placements; classic outcome-focused coding bootcamp."
    },
    # Index 82: algouniversity
    {
        "slug": "algouniversity",
        "l1": "Adult Career Upskilling",
        "l2": "Coding Bootcamps & Tech Career Programs",
        "l3": None,
        "confidence": 0.90,
        "adjacent": None,
        "rationale": "Live cohort-based virtual tech university with income share agreements; trains college students for tech jobs."
    },
    # Index 83: antwalk
    {
        "slug": "antwalk",
        "l1": "Corporate Learning & Workforce Development",
        "l2": "Enterprise Learning Platforms & LMS",
        "l3": None,
        "confidence": 0.80,
        "adjacent": None,
        "rationale": "B2B employee upskilling platform with customized training tracks; employer is buyer."
    },
    # Index 84: appx
    {
        "slug": "appx",
        "l1": "EdTech Infrastructure & Creator Platforms",
        "l2": "Course Creation & Creator Monetization",
        "l3": None,
        "confidence": 0.75,
        "adjacent": None,
        "rationale": "Platform enabling social media creators to monetize via courses and content; picks-and-shovels for creators."
    },
    # Index 85: arist
    {
        "slug": "arist",
        "l1": "Corporate Learning & Workforce Development",
        "l2": "Enterprise Learning Platforms & LMS",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Message-based corporate training via SMS/Slack/Teams for Fortune 500 and governments; B2B employer-paid."
    },
    # Index 86: assembled
    {
        "slug": "assembled",
        "l1": "Higher Education",
        "l2": "Student Career Discovery & Readiness",
        "l3": None,
        "confidence": 0.65,
        "adjacent": "Adult Career Upskilling > Professional Domain Courses",
        "rationale": "Professional network for college engineers (TenXList); bridges student career readiness and early professional development."
    },
    # Index 87: avion-school
    {
        "slug": "avion-school",
        "l1": "Adult Career Upskilling",
        "l2": "Coding Bootcamps & Tech Career Programs",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Bootcamp training Filipinos for remote software engineering careers; outcome-focused career program."
    },
    # Index 88: avocademy
    {
        "slug": "avocademy",
        "l1": "Adult Career Upskilling",
        "l2": "Professional Domain Courses",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "UX/UI design bootcamp for career changers with focus on diversity; individual-paid professional upskilling."
    },
    # Index 89: awari
    {
        "slug": "awari",
        "l1": "Adult Career Upskilling",
        "l2": "Professional Domain Courses",
        "l3": None,
        "confidence": 0.80,
        "adjacent": None,
        "rationale": "Cohort-based professional upskilling in Brazil replacing traditional masters; career advancement for tech professionals."
    },
    # Index 90: barsense
    {
        "slug": "barsense",
        "l1": "K-12 Consumer & Supplemental Learning",
        "l2": "Kids Enrichment & Creative Learning",
        "l3": None,
        "confidence": 0.50,
        "adjacent": None,
        "rationale": "Parental control app for kids' phones; limited educational focus; positioned as safety/control tool."
    },
    # Index 91: blair
    {
        "slug": "blair",
        "l1": "Education Finance",
        "l2": "Student & Learner Financing",
        "l3": None,
        "confidence": 0.95,
        "adjacent": None,
        "rationale": "Income share agreement financing for bootcamp and alternative education students; financial instrument is core product."
    },
    # Index 92: bloom-3
    {
        "slug": "bloom-3",
        "l1": "Adult Career Upskilling",
        "l2": "Professional Domain Courses",
        "l3": None,
        "confidence": 0.60,
        "adjacent": "K-12 Consumer & Supplemental Learning > Exam Prep & Academic Apps",
        "rationale": "Investing education app for wealth building; financial literacy learning; appeals to both students and adults."
    },
    # Index 93: bloom-institute-of-technology
    {
        "slug": "bloom-institute-of-technology",
        "l1": "Adult Career Upskilling",
        "l2": "Coding Bootcamps & Tech Career Programs",
        "l3": None,
        "confidence": 0.95,
        "adjacent": None,
        "rationale": "Free online coding school with income share model; classic outcome-focused career bootcamp."
    },
    # Index 94: boldvoice
    {
        "slug": "boldvoice",
        "l1": "Adult Career Upskilling",
        "l2": "Language Learning",
        "l3": None,
        "confidence": 0.75,
        "adjacent": None,
        "rationale": "Speech/accent coaching for non-native English speakers; professional communication skill development."
    },
    # Index 95: buildspace
    {
        "slug": "buildspace",
        "l1": "Adult Career Upskilling",
        "l2": "Coding Bootcamps & Tech Career Programs",
        "l3": None,
        "confidence": 0.70,
        "adjacent": None,
        "rationale": "Community for building and shipping projects nights/weekends; attracts career-oriented developers and creators."
    },
    # Index 96: cambly
    {
        "slug": "cambly",
        "l1": "Adult Career Upskilling",
        "l2": "Language Learning",
        "l3": None,
        "confidence": 0.80,
        "adjacent": "K-12 Consumer & Supplemental Learning > Online Tutoring & Live Classes",
        "rationale": "Live 1-on-1 English conversation tutoring; serves adults seeking professional English proficiency."
    },
    # Index 97: careerist
    {
        "slug": "careerist",
        "l1": "Adult Career Upskilling",
        "l2": "Coding Bootcamps & Tech Career Programs",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Ed-fintech training job seekers for tech careers with financing and job automation; outcome-focused bootcamp."
    },
    # Index 98: careertu
    {
        "slug": "careertu",
        "l1": "Adult Career Upskilling",
        "l2": "Professional Domain Courses",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Online school teaching digital marketing, data analytics, product design for career advancement in China."
    },
    # Index 99: classdojo
    {
        "slug": "classdojo",
        "l1": "K-12 Institutional",
        "l2": "Classroom & Curriculum Tools",
        "l3": None,
        "confidence": 0.95,
        "adjacent": None,
        "rationale": "Communication app for K-8 teachers, families, students (51M users); purchased by schools; institutional buyer."
    },
    # Index 100: clever
    {
        "slug": "clever",
        "l1": "K-12 Institutional",
        "l2": "Classroom & Curriculum Tools",
        "l3": None,
        "confidence": 0.95,
        "adjacent": None,
        "rationale": "Single sign-on infrastructure for K-12 digital learning; half of US schools use Clever; institutional buyer."
    },
    # Index 101: codecademy
    {
        "slug": "codecademy",
        "l1": "Adult Career Upskilling",
        "l2": "Coding Bootcamps & Tech Career Programs",
        "l3": None,
        "confidence": 0.80,
        "adjacent": "K-12 Consumer & Supplemental Learning > Exam Prep & Academic Apps",
        "rationale": "Interactive coding platform for learning technical skills; serves career-changers and professionals (45M+ users)."
    },
    # Index 102: codecombat
    {
        "slug": "codecombat",
        "l1": "K-12 Institutional",
        "l2": "Classroom & Curriculum Tools",
        "l3": None,
        "confidence": 0.75,
        "adjacent": "K-12 Consumer & Supplemental Learning > Kids Enrichment & Creative Learning",
        "rationale": "Programming game for K-12; sold to thousands of schools as classroom curriculum tool."
    },
    # Index 103: codecrafters
    {
        "slug": "codecrafters",
        "l1": "Adult Career Upskilling",
        "l2": "Coding Bootcamps & Tech Career Programs",
        "l3": None,
        "confidence": 0.75,
        "adjacent": None,
        "rationale": "Programming courses for experienced engineers to build projects like Git/Redis; individual-paid upskilling."
    },
    # Index 104: codenow
    {
        "slug": "codenow",
        "l1": "K-12 Consumer & Supplemental Learning",
        "l2": "Kids Enrichment & Creative Learning",
        "l3": None,
        "confidence": 0.80,
        "adjacent": "K-12 Institutional > Classroom & Curriculum Tools",
        "rationale": "Nonprofit coding bootcamp for high school students; transforming students into coders/designers/PMs; enrichment."
    },
    # Index 105: coderhouse
    {
        "slug": "coderhouse",
        "l1": "Adult Career Upskilling",
        "l2": "Professional Domain Courses",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Live cohort courses in programming, design, data, marketing; affordable bootcamp alternative for professionals."
    },
    # Index 106: coderwall
    {
        "slug": "coderwall",
        "l1": "Adult Career Upskilling",
        "l2": "Coding Bootcamps & Tech Career Programs",
        "l3": None,
        "confidence": 0.70,
        "adjacent": None,
        "rationale": "Collaborative learning platform for developers; peer-to-peer skill development for career growth."
    },
    # Index 107: college-pulse
    {
        "slug": "college-pulse",
        "l1": "Higher Education",
        "l2": "University Operations & Student Engagement",
        "l3": None,
        "confidence": 0.70,
        "adjacent": None,
        "rationale": "Research analytics company tracking college student opinions; helps universities understand student demographic."
    },
    # Index 108: coursedog
    {
        "slug": "coursedog",
        "l1": "Higher Education",
        "l2": "University Operations & Student Engagement",
        "l3": None,
        "confidence": 0.95,
        "adjacent": None,
        "rationale": "Academic operations software for colleges/universities; institutional SaaS buyer is higher-ed institution."
    },
    # Index 109: crowdery
    {
        "slug": "crowdery",
        "l1": "K-12 Consumer & Supplemental Learning",
        "l2": "Kids Enrichment & Creative Learning",
        "l3": None,
        "confidence": 0.50,
        "adjacent": None,
        "rationale": "Design voting and product discovery marketplace; not primarily education but has creative/learning elements."
    },
    # Index 110: cspa
    {
        "slug": "cspa",
        "l1": "Higher Education",
        "l2": "Student Career Discovery & Readiness",
        "l3": None,
        "confidence": 0.75,
        "adjacent": "Adult Career Upskilling > Professional Domain Courses",
        "rationale": "Standardized technical skills assessment for software engineers; college and employer partnerships."
    },
    # Index 111: demand-curve
    {
        "slug": "demand-curve",
        "l1": "Adult Career Upskilling",
        "l2": "Professional Domain Courses",
        "l3": None,
        "confidence": 0.70,
        "adjacent": None,
        "rationale": "Growth operating system and courses for startup founders; professional skill development for entrepreneurs."
    },
    # Index 112: devcolor
    {
        "slug": "devcolor",
        "l1": "Adult Career Upskilling",
        "l2": "Professional Domain Courses",
        "l3": None,
        "confidence": 0.75,
        "adjacent": None,
        "rationale": "Mentorship and career support for Black software engineers; professional development from college to industry."
    },
    # Index 113: doomersion
    {
        "slug": "doomersion",
        "l1": "Adult Career Upskilling",
        "l2": "Language Learning",
        "l3": None,
        "confidence": 0.70,
        "adjacent": "K-12 Consumer & Supplemental Learning > Kids Enrichment & Creative Learning",
        "rationale": "Language learning via TikTok-style content; targets Gen-Z but appeals to adult learners as well."
    },
    # Index 114: dost-education
    {
        "slug": "dost-education",
        "l1": "K-12 Consumer & Supplemental Learning",
        "l2": "Kids Enrichment & Creative Learning",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Parent education platform for early childhood development in India; focuses on pre-K school readiness."
    },
    # Index 115: dropback
    {
        "slug": "dropback",
        "l1": "Higher Education",
        "l2": "University Operations & Student Engagement",
        "l3": None,
        "confidence": 0.80,
        "adjacent": None,
        "rationale": "Front office software for college athletic departments; managing rosters and compensation; institutional buyer."
    },
    # Index 116: edlyft
    {
        "slug": "edlyft",
        "l1": "Higher Education",
        "l2": "Student Career Discovery & Readiness",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Enterprise training platform for college CS students; bridges higher ed and first-job readiness."
    },
    # Index 117: eduflow
    {
        "slug": "eduflow",
        "l1": "EdTech Infrastructure & Creator Platforms",
        "l2": "Learning Delivery & Collaboration Infrastructure",
        "l3": None,
        "confidence": 0.80,
        "adjacent": None,
        "rationale": "Tool for running active online learning experiences; used across K-12 to corporate; picks-and-shovels infrastructure."
    },
    # Index 118: edurev
    {
        "slug": "edurev",
        "l1": "K-12 Consumer & Supplemental Learning",
        "l2": "Exam Prep & Academic Apps",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Netflix-style learning app for 400M+ Indian students with exam prep; parent/student-paid curriculum-aligned content."
    },
    # Index 119: edyst
    {
        "slug": "edyst",
        "l1": "Adult Career Upskilling",
        "l2": "Coding Bootcamps & Tech Career Programs",
        "l3": None,
        "confidence": 0.75,
        "adjacent": "K-12 Consumer & Supplemental Learning > Online Tutoring & Live Classes",
        "rationale": "Peer-to-peer online learning platform in India with 80% completion rates; focuses on employability and tech skills."
    }
]

# Write results to file
output_path = "outputs/market_cartography/education/assignments_batch_1.json"
with open(output_path, "w") as f:
    json.dump(classifications, f, indent=2)

print(f"Wrote {len(classifications)} classifications to {output_path}")
for c in classifications:
    print(f"  {c['slug']}: {c['l1']} > {c['l2']} (confidence: {c['confidence']})")
