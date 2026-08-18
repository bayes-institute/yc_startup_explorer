# autarc — VC Analyst Investment Memo

**YC Batch:** S24 | **Location:** Berlin, Germany | **Category:** AI, B2B, Energy, CleanTech
**Team:** 30 (Etienne-Noel Krause - CEO; Thies Hansen - COO; Marius Seufzer - CTO) | **Founded:** 2023 | **Website:** autarc.energy
**Data Confidence:** High — YC profile is detailed; crawled website (global landing page) provides rich product detail including specific feature descriptions, customer testimonials (2000+ contractors), and measurable outcomes (10-12 hours saved per project).

---

## Industry Reality and Underlying Pain

The European energy transition is the largest infrastructure transformation project in modern economic history. The EU's target of climate neutrality by 2050, combined with Germany's Energiewende program and the accelerated push following Russia's invasion of Ukraine, requires the installation of millions of heat pumps, rooftop solar panels, home batteries, and electric vehicle charging stations across the continent. Germany alone targets 6 million heat pump installations by 2030 — from a 2024 installed base of approximately 1.5 million. This requires installing millions of units through a network of small and medium-sized HVAC installation companies.

The implementation gap is not in technology or demand — heat pumps and solar work, and consumer interest is high. The gap is in installation capacity and operational efficiency of the installer companies themselves. The typical heat pump or solar installation company in Germany is a skilled-trades business with 5-50 employees, managed by the owner or a small leadership team, running on a combination of paper-based processes, disconnected software tools, and phone/WhatsApp communication. These companies are fundamentally not equipped to scale — their administrative overhead grows linearly with project volume, creating a binding constraint on how many installations they can deliver.

Autarc's own description captures the operational reality: energy installers waste dozens of hours per project on pen-and-paper processes; their CRM, ERP, email, and planning tools are completely detached from each other. The company claims to save 24+ hours on every home energy project — for a company doing 100 projects per year, that is 2,400 hours saved annually, or roughly 1.2 full-time employee equivalents. At a cost of EUR 50,000-70,000 per skilled-trades employee in Germany, the ROI calculation is compelling.

The German trades sector (Handwerk) has a specific cultural and regulatory context that makes digitalization both more necessary and more difficult than in software-native industries. Installers must produce compliant documentation for subsidy applications (BEW subsidies for heat pumps, KfW loans for energy efficiency measures), submit technical specifications for grid connection, and manage warranty documentation. Each of these creates paperwork that currently consumes administrative time.

## Why This Problem Deserves a Company Now

The energy transition timing creates an extraordinary demand spike that small installer businesses cannot meet without operational improvements. The EU heat pump market is growing at 30-40% annually, and installation companies that can scale their operations will capture significant market share from those that cannot. The competitive dynamics among installer companies reward operational efficiency in a way that was not present when the installation market was stable.

The second enabling condition is the maturity of field service management software generally. The category has been validated by companies like ServiceTitan (HVAC software in the US, valued at $9B+) and Jobber (trades software), which demonstrated that small-trades businesses will adopt and pay for software that solves operational pain. The specific combination of energy-sector expertise, German regulatory context, and AI-native product design distinguishes autarc from US-based trades software companies.

The third factor is the specific energy domain: heat pump and solar design requires technical calculations — heat load calculations for heat pumps, irradiance modeling for solar, battery sizing — that are currently done manually or with disconnected calculation tools. Autarc's integration of LiDAR scanning and AI-based system design into a single platform creates a capability that is specifically valuable for energy installer workflows and that generic trades software does not provide.

## What Customers Did Before

Energy installers before autarc managed their business through a combination of WhatsApp for client communication, Excel for project tracking, separate quote-generation software (often industry-specific tools like ELSTER for tax, SolarWorld calculation tools, or generic quote software), email for document management, and paper-based site documentation. The heat pump or solar design calculations were done in specialist calculation tools (like Somfy or Vaillant's own heat load tools) that do not connect to the CRM or ERP.

The subsidy application process for BEW (Bundesförderung für effiziente Gebäude) heat pump subsidies requires specific technical documentation and compliance with application deadlines — a multi-step administrative process that installer businesses must complete for every eligible project. Errors in documentation result in subsidy rejections that harm the customer relationship and potentially the installer's reputation.

## Product Mechanics

Autarc provides a comprehensive platform described as the "agentic OS for energy installers." The crawled global landing page describes the following specific capabilities in detail:

Scotty (AI assistant): an AI colleague integrated into the platform and accessible via WhatsApp or iMessage. Scotty answers project questions, analyzes documents, finds information in seconds, and supports the team directly within autarc or via messaging apps. This WhatsApp/iMessage integration is particularly clever — HVAC and solar installers are heavy WhatsApp users, and meeting them where they already communicate reduces the adoption barrier.

AI phone system: handles customer inquiries and fault reports 24/7 automatically. Every inquiry is recorded, assigned to the correct project, and forwarded if urgent. This is a direct response to the common problem of missed customer calls during active installations.

LiDAR and computer vision for site assessment: the platform uses LiDAR scanning (likely through a smartphone LiDAR sensor, available on iPhone Pro models since 2020) for spatial analysis of the property, combined with computer vision for automated assessment. This enables faster, more accurate site surveys without requiring specialized survey equipment.

AI-based system recommendations and design validation: the platform validates heating and solar PV designs with AI, detecting errors early and providing optimization suggestions. This directly addresses the technical calculation problem that currently requires specialist tools.

Field app: technicians document construction progress directly on-site with photos, notes, and inspection reports that are digitally recorded and automatically archived.

The company reports that customers save 10-12 hours per project during the planning phase specifically, with "faster project delivery" as the primary measured outcome. The 2000+ contractors customer claim is prominently featured on the website.

## Key Wedge and Differentiation

Autarc's key wedge is the energy-specific technical depth combined with the field-service workflow automation. Generic trades management software (Jobber, ServiceTitan) provides CRM, scheduling, and invoicing but does not have LiDAR-based site assessment, AI-driven heat pump system design, or subsidy application automation. Autarc's domain specificity — built for companies installing heat pumps and solar, not general trades — creates a product that solves energy-installer-specific problems that generic software cannot address.

The WhatsApp integration is a particularly clever operational detail. Germany has near-100% WhatsApp penetration in business communication among trades companies. By making the AI assistant accessible through WhatsApp, autarc removes a significant adoption barrier — installers can interact with their project management system through a tool they already use constantly, without needing to adopt a new habit.

The combination of LiDAR scanning and AI-based design validation also creates defensibility: the data collected from thousands of site surveys trains and improves the AI models, creating a data flywheel that becomes more valuable as the customer base grows.

## Customer Profile

The primary customer is the owner or managing director of an HVAC installation company or solar installation company in Germany (with expansion planned to broader Europe). Company sizes range from solo installers to companies with 30-50 field technicians. The buyer is typically the company owner who experiences administrative pain directly and makes purchasing decisions. The user is the combination of office staff (who manage the CRM, quoting, and documentation) and field technicians (who use the mobile app for site documentation).

The sales motion is likely a combination of direct digital marketing (content marketing targeting installer community forums and trade associations), industry event presence at trade shows like IHM or SHK (the major German HVAC trade show), and referrals among installer companies. The 2000+ contractor count suggests the direct digital motion is working.

## Business Model and Pricing

Pricing is not disclosed on the global landing page. The most likely model (inference) is a monthly SaaS subscription per company, potentially tiered by company size (number of users or projects per month). Given the demonstrated value (10-12 hours saved per project, increased close rates), a price point of EUR 200-800 per month per company would likely represent strong ROI for companies doing 5+ projects per month. Enterprise tiers for larger installer networks could command higher pricing.

## Competitive Landscape

Autarc's direct competitors in Germany are limited. Solarsys, Pexapark, and Entega provide some digital tools for energy installers, but none with the comprehensive AI-native platform positioning. US-based trades software companies like ServiceTitan and Jobber serve adjacent markets but lack the energy domain expertise and German regulatory context. The largest competitive threat is from the ERP vendors that already serve German trades companies (Lexware, Weclapp, and others) adding energy-specific features, or from the large energy equipment manufacturers (Vaillant, Bosch, Stiebel Eltron) building their own installer management tools.

## Expansion Path

From Germany, the natural geographic expansion runs through Austria, Switzerland, and the Netherlands (similar regulatory and cultural contexts, strong heat pump adoption mandates), then to France, the UK, and eventually Southern Europe. Each market requires regulatory localization for subsidy applications and compliance documentation. The product expansion path runs from HVAC and solar to broader energy transition categories: EV charging installation, home battery storage, and heat pump water heaters. The data platform built from thousands of installations also creates potential for analytics products sold to energy distributors, utilities, and policymakers who want visibility into the pace and quality of energy transition installations.

## What Is Missing from Public Data

Pricing details are not available. Revenue figures and growth trajectory are not disclosed. The geographic split of the 2000+ contractor customer base is not described — are these primarily German customers or already geographically distributed? The specific technical approach to LiDAR-based site assessment is not fully described. The competitive dynamics with equipment manufacturer-backed installer support programs are not discussed.

## Founder Interview Questions

1. What is the current monthly or annual recurring revenue, and what is the month-over-month growth rate?
2. What is the geographic split of the 2000+ contractor customers — how many are in Germany versus other EU markets?
3. What does the churn picture look like — what percentage of contractors who sign up are still active after 6 and 12 months?
4. How does the LiDAR-based site assessment specifically work — is this using smartphone LiDAR, and what accuracy does it achieve for heat load calculations?
5. The WhatsApp integration for the AI assistant (Scotty) is distinctive — how did you implement this technically, and what percentage of customer interactions happen through WhatsApp versus the main app?
6. What is the subsidy application automation capability — can autarc fully automate BEW applications, and what is the error rate versus manual application?
7. How do you handle the significant variation in German utility and grid operator requirements for heat pump and solar grid connection applications?
8. Etienne's background is in the HVAC industry itself — what specific domain knowledge did that provide that shaped the product roadmap?
9. What is the relationship with major heat pump and solar manufacturers — are any offering autarc as a preferred platform for their installer networks?
10. What is the next geographic market after Germany, and what is the regulatory localization work required to launch there?
