#!/usr/bin/env python3
import json
import os

# Read taxonomy
with open("outputs/market_cartography/education/cartography.json") as f:
    taxonomy = json.load(f)

# Read corpus
with open("outputs/market_cartography/corpus/education.json") as f:
    corpus = json.load(f)

# Extract batch 80-119 (40 companies)
batch = corpus[80:120]

# Build taxonomy lookup
tax_dict = {}
for segment in taxonomy["taxonomy"]:
    l1 = segment["l1"]
    tax_dict[l1] = {"definition": segment["definition"], "children": {}}
    if "children" in segment:
        for child in segment["children"]:
            l2 = child["l2"]
            tax_dict[l1]["children"][l2] = {
                "definition": child["definition"],
                "companies": child.get("companies", [])
            }

# Classification logic
classifications = []

for company in batch:
    slug = company["slug"]
    tagline = company.get("tagline") or ""
    description = company.get("description") or ""

    # Read YAML if needed (for contextual info)
    yaml_path = f"yc_company_yamls/{slug}.yaml"
    yaml_context = ""
    if os.path.exists(yaml_path):
        with open(yaml_path) as f:
            yaml_context = f.read()

    full_text = f"{tagline} {description} {yaml_context}".lower()

    # Classification rules based on keywords and company profile
    classification = {
        "slug": slug,
        "l1": None,
        "l2": None,
        "l3": None,
        "confidence": 0.0,
        "adjacent": None,
        "rationale": ""
    }

    # ABLE - career app for early professionals → Adult Career Upskilling
    if slug == "able":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Professional Domain Courses"
        classification["confidence"] = 0.75
        classification["adjacent"] = "Corporate Learning & Workforce Development > Enterprise Learning Platforms & LMS"
        classification["rationale"] = "Career app serving pre/early professionals with upskilling and interview prep; individual-paid model aligned with adult career path rather than corporate L&D."

    # ACCIOJOB - coding bootcamp for India
    elif slug == "acciojob":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Coding Bootcamps & Tech Career Programs"
        classification["confidence"] = 0.95
        classification["adjacent"] = None
        classification["rationale"] = "Full-stack web development and data analytics bootcamp in India with job placement model; classic ISA-financed coding bootcamp."

    # ALGOUNIVERSITY - virtual tech university for India with ISA
    elif slug == "algouniversity":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Coding Bootcamps & Tech Career Programs"
        classification["confidence"] = 0.90
        classification["adjacent"] = None
        classification["rationale"] = "Live cohort-based tech education with income share agreements; trains college students for tech jobs with salary-contingent payment."

    # ANTWALK - employee up-skilling platform
    elif slug == "antwalk":
        classification["l1"] = "Corporate Learning & Workforce Development"
        classification["l2"] = "Enterprise Learning Platforms & LMS"
        classification["confidence"] = 0.80
        classification["adjacent"] = None
        classification["rationale"] = "B2B platform for customized employee training across sales, customer success, and tech functions; employer is the buyer."

    # APPX - creators launch apps with courses
    elif slug == "appx":
        classification["l1"] = "EdTech Infrastructure & Creator Platforms"
        classification["l2"] = "Course Creation & Creator Monetization"
        classification["confidence"] = 0.75
        classification["adjacent"] = None
        classification["rationale"] = "Platform enabling social media creators to monetize audiences via courses; picks-and-shovels for creator economy."

    # ARIST - message-based learning for employees
    elif slug == "arist":
        classification["l1"] = "Corporate Learning & Workforce Development"
        classification["l2"] = "Enterprise Learning Platforms & LMS"
        classification["confidence"] = 0.80
        classification["adjacent"] = None
        classification["rationale"] = "B2B corporate training via messaging platforms (SMS, Slack, WhatsApp) for Fortune 500 and government; employer-paid model."

    # ASSEMBLED - pivoted to TenXList (college engineer network)
    elif slug == "assembled":
        classification["l1"] = "Higher Education"
        classification["l2"] = "Student Career Discovery & Readiness"
        classification["confidence"] = 0.65
        classification["adjacent"] = "Adult Career Upskilling > Professional Domain Courses"
        classification["rationale"] = "Professional network for college engineers; bridges student career readiness and early professional community."

    # AVION SCHOOL - remote software engineers for Filipinos
    elif slug == "avion-school":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Coding Bootcamps & Tech Career Programs"
        classification["confidence"] = 0.85
        classification["adjacent"] = None
        classification["rationale"] = "Coding bootcamp training Filipinos to become remote software engineers; outcome-focused career program."

    # AVOCADEMY - UX/UI design bootcamp
    elif slug == "avocademy":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Professional Domain Courses"
        classification["confidence"] = 0.85
        classification["adjacent"] = None
        classification["rationale"] = "Career-transition bootcamp in UX/UI design with job placement; focuses on diversity in design field."

    # AWARI - Brazil cohort-based courses replacing masters
    elif slug == "awari":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Professional Domain Courses"
        classification["confidence"] = 0.80
        classification["adjacent"] = None
        classification["rationale"] = "Cohort-based courses for tech career advancement in Brazil; professional upskilling alternative to formal degrees."

    # BARSENSE - parental controls for kids' phones
    elif slug == "barsense":
        classification["l1"] = "K-12 Consumer & Supplemental Learning"
        classification["l2"] = "Kids Enrichment & Creative Learning"
        classification["confidence"] = 0.55
        classification["adjacent"] = None
        classification["rationale"] = "Parental control app with some educational features; limited learning focus, primarily a parental control tool."

    # BLAIR - ISA financing for education
    elif slug == "blair":
        classification["l1"] = "Education Finance"
        classification["l2"] = "Student & Learner Financing"
        classification["confidence"] = 0.90
        classification["adjacent"] = None
        classification["rationale"] = "Income share agreement financing for bootcamp and alternative education students; financial instrument is primary product."

    # BLOOM-3 - investing app that teaches
    elif slug == "bloom-3":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Professional Domain Courses"
        classification["confidence"] = 0.60
        classification["adjacent"] = "K-12 Consumer & Supplemental Learning > Exam Prep & Academic Apps"
        classification["rationale"] = "Investing education app for general audience; financial literacy learning but not explicitly career-focused; could serve students/adults."

    # BLOOM INSTITUTE - free coding school, ISA-based
    elif slug == "bloom-institute-of-technology":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Coding Bootcamps & Tech Career Programs"
        classification["confidence"] = 0.95
        classification["adjacent"] = None
        classification["rationale"] = "Free online coding school with ISA payment model; classic outcome-focused bootcamp for career changers."

    # BOLDVOICE - accent coaching for non-native English speakers
    elif slug == "boldvoice":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Language Learning"
        classification["confidence"] = 0.75
        classification["adjacent"] = None
        classification["rationale"] = "Speech/accent training for professional communication; targets adult learners improving English proficiency."

    # BUILDSPACE - place to build projects nights and weekends
    elif slug == "buildspace":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Coding Bootcamps & Tech Career Programs"
        classification["confidence"] = 0.70
        classification["adjacent"] = None
        classification["rationale"] = "Community for building projects and shipping ideas; attracts career-oriented creators and developers."

    # CAMBLY - on-demand English tutoring
    elif slug == "cambly":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Language Learning"
        classification["confidence"] = 0.80
        classification["adjacent"] = "K-12 Consumer & Supplemental Learning > Online Tutoring & Live Classes"
        classification["rationale"] = "Live 1-on-1 English conversation tutoring; serves both adult professionals and students; adult focus inferred from pricing/positioning."

    # CAREERIST - ed-fintech for tech job seekers
    elif slug == "careerist":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Coding Bootcamps & Tech Career Programs"
        classification["confidence"] = 0.85
        classification["adjacent"] = None
        classification["rationale"] = "Training platform for tech job seekers with financing and job application automation; outcome-focused career bootcamp."

    # CAREERTU - online school for digital skills in China
    elif slug == "careertu":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Professional Domain Courses"
        classification["confidence"] = 0.85
        classification["adjacent"] = None
        classification["rationale"] = "Online school teaching digital marketing, data analytics, product design for career advancement; professional upskilling."

    # CLASSDOJO - K-8 teacher communication app
    elif slug == "classdojo":
        classification["l1"] = "K-12 Institutional"
        classification["l2"] = "Classroom & Curriculum Tools"
        classification["confidence"] = 0.95
        classification["adjacent"] = None
        classification["rationale"] = "Communication platform purchased by schools for teacher-family-student engagement; institutional buyer is school district."

    # CLEVER - SSO platform for K-12 schools
    elif slug == "clever":
        classification["l1"] = "K-12 Institutional"
        classification["l2"] = "Classroom & Curriculum Tools"
        classification["confidence"] = 0.95
        classification["adjacent"] = None
        classification["rationale"] = "Single sign-on infrastructure for K-12 digital learning programs; schools are institutional buyer."

    # CODECADEMY - online coding learning platform
    elif slug == "codecademy":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Coding Bootcamps & Tech Career Programs"
        classification["confidence"] = 0.80
        classification["adjacent"] = "K-12 Consumer & Supplemental Learning > Exam Prep & Academic Apps"
        classification["rationale"] = "Interactive coding courses for individuals; serves both students and career-changers; adult/career positioning stronger."

    # CODECOMBAT - game teaching computer science to middle/high school
    elif slug == "codecombat":
        classification["l1"] = "K-12 Institutional"
        classification["l2"] = "Classroom & Curriculum Tools"
        classification["confidence"] = 0.75
        classification["adjacent"] = "K-12 Consumer & Supplemental Learning > Kids Enrichment & Creative Learning"
        classification["rationale"] = "Coding game for K-12 students; sold to schools as classroom tool; can also be parent-purchased for enrichment."

    # CODECRAFTERS - programming courses for experienced engineers
    elif slug == "codecrafters":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Coding Bootcamps & Tech Career Programs"
        classification["confidence"] = 0.75
        classification["adjacent"] = None
        classification["rationale"] = "Advanced programming courses for experienced developers; individual-paid skill advancement."

    # CODENOW - nonprofit transforming high school students into coders
    elif slug == "codenow":
        classification["l1"] = "K-12 Consumer & Supplemental Learning"
        classification["l2"] = "Kids Enrichment & Creative Learning"
        classification["confidence"] = 0.80
        classification["adjacent"] = "K-12 Institutional > Classroom & Curriculum Tools"
        classification["rationale"] = "Nonprofit coding bootcamp for high school students; enrichment and career pathway; can be supplemental or institutional."

    # CODERHOUSE - live online courses in programming, design, data marketing
    elif slug == "coderhouse":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Professional Domain Courses"
        classification["confidence"] = 0.85
        classification["adjacent"] = None
        classification["rationale"] = "Cohort-based live courses for career advancement; serves professionals seeking skills in design, data, marketing."

    # CODERWALL - collaborative learning platform for developers
    elif slug == "coderwall":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Coding Bootcamps & Tech Career Programs"
        classification["confidence"] = 0.70
        classification["adjacent"] = None
        classification["rationale"] = "Learning community for developer skill improvement; peer-to-peer learning for career growth."

    # COLLEGE PULSE - research analytics on college students
    elif slug == "college-pulse":
        classification["l1"] = "Higher Education"
        classification["l2"] = "University Operations & Student Engagement"
        classification["confidence"] = 0.70
        classification["adjacent"] = None
        classification["rationale"] = "Analytics platform providing student research data to universities and companies; helps understand college demographic."

    # COURSEDOG - academic operations software for higher ed
    elif slug == "coursedog":
        classification["l1"] = "Higher Education"
        classification["l2"] = "University Operations & Student Engagement"
        classification["confidence"] = 0.95
        classification["adjacent"] = None
        classification["rationale"] = "SaaS for college/university academic operations management; purchased by higher-ed institutions."

    # CROWDERY - design voting and e-commerce (not education-focused)
    elif slug == "crowdery":
        classification["l1"] = None
        classification["l2"] = None
        classification["confidence"] = 0.0
        classification["adjacent"] = None
        classification["rationale"] = "Product design voting and marketplace platform; not an education company despite YC classification."

    # CSPA - Computer Science Proficiency Assessment
    elif slug == "cspa":
        classification["l1"] = "Higher Education"
        classification["l2"] = "Student Career Discovery & Readiness"
        classification["confidence"] = 0.75
        classification["adjacent"] = "Adult Career Upskilling > Professional Domain Courses"
        classification["rationale"] = "Standardized technical skills assessment for engineers; serves colleges and employers; career readiness credentialing."

    # DEMAND CURVE - startup growth operating system
    elif slug == "demand-curve":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Professional Domain Courses"
        classification["confidence"] = 0.70
        classification["adjacent"] = None
        classification["rationale"] = "Growth education and mentorship for startup founders; professional skill development for entrepreneurs."

    # DEVCOLOR - support for Black software engineers
    elif slug == "devcolor":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Professional Domain Courses"
        classification["confidence"] = 0.75
        classification["adjacent"] = None
        classification["rationale"] = "Mentorship and career support for Black engineers from college through industry; professional development and community."

    # DOOMERSION - language learning via doomscrolling
    elif slug == "doomersion":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Language Learning"
        classification["confidence"] = 0.70
        classification["adjacent"] = "K-12 Consumer & Supplemental Learning > Online Tutoring & Live Classes"
        classification["rationale"] = "Language learning app via TikTok-style content; targets Gen-Z learners including teens and adults."

    # DOST EDUCATION - early childhood development in India
    elif slug == "dost-education":
        classification["l1"] = "K-12 Consumer & Supplemental Learning"
        classification["l2"] = "Kids Enrichment & Creative Learning"
        classification["confidence"] = 0.85
        classification["adjacent"] = None
        classification["rationale"] = "Parent-education platform for early childhood development; focuses on pre-K readiness and learning in low-resource settings."

    # DROPBACK - college sports front office software
    elif slug == "dropback":
        classification["l1"] = "Higher Education"
        classification["l2"] = "University Operations & Student Engagement"
        classification["confidence"] = 0.80
        classification["adjacent"] = None
        classification["rationale"] = "SaaS for college athletic departments managing compensation and rosters; higher-ed institutional buyer."

    # EDLYFT - trains college CS students for enterprises
    elif slug == "edlyft":
        classification["l1"] = "Higher Education"
        classification["l2"] = "Student Career Discovery & Readiness"
        classification["confidence"] = 0.85
        classification["adjacent"] = None
        classification["rationale"] = "Platform for enterprises to train college students on job skills pre-hire; bridges higher ed and employment."

    # EDUFLOW - collaborative online learning platform
    elif slug == "eduflow":
        classification["l1"] = "EdTech Infrastructure & Creator Platforms"
        classification["l2"] = "Learning Delivery & Collaboration Infrastructure"
        classification["confidence"] = 0.80
        classification["adjacent"] = None
        classification["rationale"] = "Tool for running interactive online learning experiences across K-12 to corporate; picks-and-shovels infrastructure."

    # EDUREV - Netflix-style learning app for Indian students
    elif slug == "edurev":
        classification["l1"] = "K-12 Consumer & Supplemental Learning"
        classification["l2"] = "Exam Prep & Academic Apps"
        classification["confidence"] = 0.85
        classification["adjacent"] = None
        classification["rationale"] = "Learning app with exam prep content for 400M Indian students; curriculum-aligned practice and social learning."

    # EDYST - peer-to-peer online learning platform in India
    elif slug == "edyst":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Coding Bootcamps & Tech Career Programs"
        classification["confidence"] = 0.75
        classification["adjacent"] = "K-12 Consumer & Supplemental Learning > Online Tutoring & Live Classes"
        classification["rationale"] = "Online learning platform with high completion rates; focuses on employability and tech skills; targets students/early professionals."

    # EMERGE CAREER - workforce development for re-entry programs
    elif slug == "emerge-career":
        classification["l1"] = "Corporate Learning & Workforce Development"
        classification["l2"] = "Workforce Development & Re-entry Programs"
        classification["confidence"] = 0.90
        classification["adjacent"] = None
        classification["rationale"] = "B2B2C workforce development for government agencies training justice-involved and low-income workers; employer/government buyer."

    # EMOTE - AI platform for real-time student behavioral support
    elif slug == "emote":
        classification["l1"] = "K-12 Institutional"
        classification["l2"] = "Student Analytics & Behavioral Support"
        classification["confidence"] = 0.90
        classification["adjacent"] = None
        classification["rationale"] = "AI platform for schools to surface early warning indicators and provide SEL support; school district is institutional buyer."

    # EXTERN - remote externships for college students
    elif slug == "extern":
        classification["l1"] = "Higher Education"
        classification["l2"] = "Student Career Discovery & Readiness"
        classification["confidence"] = 0.90
        classification["adjacent"] = None
        classification["rationale"] = "Remote work experiences for college students; bridges campus and career; colleges and employers are customers."

    # FILADD - college entrance exam prep for Latin America
    elif slug == "filadd":
        classification["l1"] = "K-12 Consumer & Supplemental Learning"
        classification["l2"] = "Exam Prep & Academic Apps"
        classification["confidence"] = 0.90
        classification["adjacent"] = None
        classification["rationale"] = "College entrance exam prep (PAES, ENEM) for Latin American students; parent/student-paid supplemental learning."

    # FORAGE - job simulations for college students
    elif slug == "forage":
        classification["l1"] = "Higher Education"
        classification["l2"] = "Student Career Discovery & Readiness"
        classification["confidence"] = 0.90
        classification["adjacent"] = None
        classification["rationale"] = "Online job simulations partnered with companies for college student career exploration; bridges higher ed and employment."

    # FULLSTACK ACADEMY - bootcamp for web development
    elif slug == "fullstack-academy":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Coding Bootcamps & Tech Career Programs"
        classification["confidence"] = 0.95
        classification["adjacent"] = None
        classification["rationale"] = "Immersive JavaScript/React coding bootcamp; outcome-focused career training."

    # FUNCTIONUP - skill-tech platform with ISA bootcamps
    elif slug == "functionup-fanplay":
        classification["l1"] = "Adult Career Upskilling"
        classification["l2"] = "Coding Bootcamps & Tech Career Programs"
        classification["confidence"] = 0.90
        classification["adjacent"] = None
        classification["rationale"] = "Technical placement bootcamp with income sharing model in India; zero upfront cost, placement-focused."

    # FUTURELEAGUE - engineering for kids 6-12
    elif slug == "futureleague":
        classification["l1"] = "K-12 Consumer & Supplemental Learning"
        classification["l2"] = "Kids Enrichment & Creative Learning"
        classification["confidence"] = 0.85
        classification["adjacent"] = None
        classification["rationale"] = "Engineering and programming enrichment for elementary students; parent-purchased after-school learning."

    # FYNN - financing for trade school students
    elif slug == "fynn":
        classification["l1"] = "Education Finance"
        classification["l2"] = "Student & Learner Financing"
        classification["confidence"] = 0.95
        classification["adjacent"] = None
        classification["rationale"] = "Loan financing for trade school students; financial instrument is primary product, enabling vocational education."

    # GIVECAMPUS - fundraising platform for schools
    elif slug == "givecampus":
        classification["l1"] = "Education Finance"
        classification["l2"] = "School Revenue & Fundraising"
        classification["confidence"] = 0.95
        classification["adjacent"] = None
        classification["rationale"] = "Fundraising platform for K-12 and higher-ed institutions; financial/donation instrument is core product."

    # GLIMPSE K12 - education ROI analytics for schools
    elif slug == "glimpse-k12":
        classification["l1"] = "K-12 Institutional"
        classification["l2"] = "Student Analytics & Behavioral Support"
        classification["confidence"] = 0.75
        classification["adjacent"] = None
        classification["rationale"] = "Analytics platform for school districts to track education ROI; helps evaluate program effectiveness."

    # GO1 - learning platform for corporate training
    elif slug == "go1":
        classification["l1"] = "Corporate Learning & Workforce Development"
        classification["l2"] = "Enterprise Learning Platforms & LMS"
        classification["confidence"] = 0.90
        classification["adjacent"] = None
        classification["rationale"] = "Content aggregation platform for corporate training; B2B employee learning platform."

    # GOODCOURSE - TikTok-style corporate training
    elif slug == "goodcourse":
        classification["l1"] = "Corporate Learning & Workforce Development"
        classification["l2"] = "Enterprise Learning Platforms & LMS"
        classification["confidence"] = 0.85
        classification["adjacent"] = None
        classification["rationale"] = "Gamified corporate compliance training; B2B platform for employee learning."

    # GOODKIND - student communications platform for higher ed
    elif slug == "goodkind":
        classification["l1"] = "Higher Education"
        classification["l2"] = "University Operations & Student Engagement"
        classification["confidence"] = 0.85
        classification["adjacent"] = None
        classification["rationale"] = "Communications platform for colleges to reach students via SMS, video, chat; university institutional buyer."

    # HELLOSAURUS - interactive video platform for kids
    elif slug == "hellosaurus":
        classification["l1"] = "K-12 Consumer & Supplemental Learning"
        classification["l2"] = "Kids Enrichment & Creative Learning"
        classification["confidence"] = 0.80
        classification["adjacent"] = None
        classification["rationale"] = "Interactive video content for children; parent-purchased enrichment learning."

    # HICKORY - employee training tool for retention
    elif slug == "hickory":
        classification["l1"] = "Corporate Learning & Workforce Development"
        classification["l2"] = "Enterprise Learning Platforms & LMS"
        classification["confidence"] = 0.85
        classification["adjacent"] = None
        classification["rationale"] = "B2B training tool for sales and customer service teams; employer-purchased employee development."

    else:
        classification["l1"] = "Unknown"
        classification["confidence"] = 0.0
        classification["rationale"] = "Company not yet classified."

    classifications.append(classification)

# Output for manual review
print(f"Total classifications: {len(classifications)}")
for c in classifications:
    if c["l1"] is None:
        print(f"{c['slug']}: NOT CLASSIFIED")
    else:
        print(f"{c['slug']}: {c['l1']} > {c['l2'] or 'N/A'} (confidence: {c['confidence']})")
