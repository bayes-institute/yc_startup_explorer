export interface CartographyL1 {
  name: string
  definition: string
}

export interface CartographyInsight {
  industry: string
  primaryAxis: string
  synthesis: string
  crowdedAreas: string[]
  whiteSpaces: string[]
  l1: CartographyL1[]
}

export const MARKET_CARTOGRAPHY: Record<string, CartographyInsight> = {
  "AI": {
    "industry": "AI",
    "primaryAxis": "Customer and market locus, whether a company sells AI infrastructure to builders, AI-enhanced tools for a broad business function, AI solutions for a specific industry workflow.",
    "synthesis": "The 2,603-company AI corpus confirms the 5-primary market structure is durable: competitive boundaries, buyer personas, and distribution dynamics remain sharply distinct across Enabling AI, Horizontal Work, Vertical Intelligence.",
    "crowdedAreas": [
      "Vertical Intelligence > Financial Services & Insurance > Banking, Lending, Payments & Investing",
      "Horizontal Work > Revenue > Sales & Prospecting",
      "Vertical Intelligence > Healthcare Delivery > Clinical Care, Diagnostics & Documentation"
    ],
    "whiteSpaces": [
      "Embodied AI > Medical & Care Robotics, surgical and rehabilitation robots are high-value targets but remain nascent in YC portfolio",
      "Embodied AI > Consumer Robotics, home robotics still early despite clear consumer demand signals",
      "Vertical Intelligence > Public Sector > Government & Public Administration, vast government IT market remains underpenetrated by AI startups"
    ],
    "l1": [
      {
        "name": "Enabling AI",
        "definition": "Products bought to create, train, connect, deploy, evaluate, secure, or operate AI systems."
      },
      {
        "name": "Horizontal Work",
        "definition": "Cross-industry software that improves a broadly shared business function or knowledge workflow using AI."
      },
      {
        "name": "Vertical Intelligence",
        "definition": "AI products whose primary value derives from deep integration with the workflows, data, regulations, and distribution channels of a specific industry."
      },
      {
        "name": "Personal AI",
        "definition": "AI products whose primary value is adopted and experienced by an individual consumer or prosumer in their personal life."
      },
      {
        "name": "Embodied AI",
        "definition": "AI whose core product value requires sensing, deciding, or acting in the physical world through a machine, robots, drones, autonomous vehicles."
      }
    ]
  },
  "Software": {
    "industry": "Software",
    "primaryAxis": "Position in the software-economy value chain: whether the product is infrastructure other software is built on, insight derived from data, back-office operations, customer-facing revenue systems.",
    "synthesis": "The 799-company YC software corpus is fundamentally organized by the distance each product sits from end-user business workflows: developer infrastructure that enables other software sits furthest upstream.",
    "crowdedAreas": [
      "Developer Platform & Infrastructure > Build, Test & Developer Experience, CI/CD, testing.",
      "Developer Platform & Infrastructure > Security, Identity & Access Infrastructure, authentication, secrets management.",
      "Business Operations & Productivity Software > No-Code, Low-Code & Internal Tools Platforms, Retool, Windmill, Noloco, Stacker, weweb."
    ],
    "whiteSpaces": [
      "Vertical & Industry-Specific Software > Scientific, Media & Specialized Domain Software.",
      "Data Analytics & Intelligence Software > Data Quality, Governance & Pipeline Operations.",
      "Business Operations & Productivity Software > Legal, Compliance & Document Automation."
    ],
    "l1": [
      {
        "name": "Developer Platform & Infrastructure",
        "definition": "Software that engineers and technical teams use to build, deploy, test, secure, and operate other software."
      },
      {
        "name": "Data Analytics & Intelligence Software",
        "definition": "Software whose primary output is insight, measurement, or decision support derived from data."
      },
      {
        "name": "Business Operations & Productivity Software",
        "definition": "Horizontal cross-industry SaaS that automates or improves internal business functions, finance, HR, legal, procurement, collaboration."
      },
      {
        "name": "Revenue & Customer Engagement Software",
        "definition": "Software that helps companies acquire, convert, engage, and retain customers. The buyer is a sales, marketing, customer success, or growth team."
      },
      {
        "name": "Vertical & Industry-Specific Software",
        "definition": "Software whose design, distribution, regulatory compliance, and data are native to a specific industry."
      }
    ]
  },
  "Financial Services": {
    "industry": "Financial Services",
    "primaryAxis": "Financial function, the type of monetary activity the company enables (payments, banking, lending, investing, insurance, infrastructure, business finance, personal finance, payroll, crypto).",
    "synthesis": "The YC Financial Services corpus maps to a market in mid-transition: the developed-world financial stack (Stripe, Coinbase, Brex, GoCardless) that was invented in the 2009-2017 era is now being re-run geography by geography across India.",
    "crowdedAreas": [
      "Banking/Neobanks > Niche Demographic Banking",
      "Banking/Neobanks > Business SMB Neobanks globally, Brex has 15+ international clones (Aspire, Alaan, FAZZ, Slash, Conta Simples, Bujeti, Volopay.",
      "Lending > Consumer BNPL in LatAm and SE Asia, Atrato, BharatX, Joe, Wibond, OctiFi, Flux."
    ],
    "whiteSpaces": [
      "Climate & Parametric Insurance at Scale, Only WorldCover and WeatherCheck hint at this; no dominant player has built algorithmic parametric insur.",
      "Estate Planning & Probate Finance, Bifrost (crypto wills) and Sunset (post-death account recovery) are early signals; the broader estate finance.",
      "Institutional Settlement & Post-Trade Infrastructure, Direct Match tried; no YC company has cracked clearing, settlement."
    ],
    "l1": [
      {
        "name": "Payments & Money Movement",
        "definition": "Companies that enable the transfer of money between parties, acceptance at the point of sale, movement between accounts, disbursement to individuals."
      },
      {
        "name": "Banking & Accounts",
        "definition": "Companies that offer deposit accounts, debit/prepaid cards, and cash management services, whether licensed as banks."
      },
      {
        "name": "Lending & Credit",
        "definition": "Companies that extend credit to consumers or businesses, whether booking loans on their own balance sheet."
      },
      {
        "name": "Investing & Wealth Management",
        "definition": "Companies that help individuals and institutions grow money through capital markets, alternative assets, or managed portfolio services."
      },
      {
        "name": "Insurance",
        "definition": "Companies that underwrite, distribute, or administer insurance policies, or that build technology that powers the insurance value chain."
      },
      {
        "name": "Financial Infrastructure & Developer Tools",
        "definition": "B2B technology that enables other companies to build, launch, or operate financial products, without being a financial product themselves."
      },
      {
        "name": "Business Finance & Treasury",
        "definition": "Software for finance and accounting teams inside companies, managing how corporate money is organized, controlled, and reported."
      },
      {
        "name": "Personal Finance & Tax",
        "definition": "Consumer-facing tools that help individuals understand, optimize, and report on their own financial picture, budgeting, debt management, tax filing."
      },
      {
        "name": "Payroll, Benefits & Equity",
        "definition": "Systems that handle the financial relationship between employers and employees, computing and disbursing wages, administering tax-advantaged benefits."
      },
      {
        "name": "Crypto & Digital Assets",
        "definition": "Companies whose core product is inherently native to blockchain infrastructure, crypto exchanges, self-custody wallets, DeFi protocols."
      }
    ]
  },
  "Healthcare": {
    "industry": "Healthcare",
    "primaryAxis": "Position in the healthcare value chain: where the product sits,creating therapies, detecting disease, delivering care, enabling clinical/administrative operations, financing coverage.",
    "synthesis": "YC's healthcare cohort reveals a market in structural transition: capital is rushing to both the earliest stage of the value chain (novel therapeutics.",
    "crowdedAreas": [
      "Life Sciences > Therapeutics Pipeline > Oncology & Immuno-Oncology",
      "Care Delivery > Specialty Telehealth > Mental & Behavioral Health Care Delivery",
      "Health IT > Revenue Cycle Management & Billing"
    ],
    "whiteSpaces": [
      "Dental care technology despite a $160B US market",
      "Rehabilitation, physical therapy, and occupational therapy technology",
      "Geriatric care coordination and complex elder population management (beyond basic senior companion services)"
    ],
    "l1": [
      {
        "name": "Life Sciences & Biotechnology",
        "definition": "Companies creating, discovering, or manufacturing novel drugs, biologics, gene therapies, and the enabling tools, platforms."
      },
      {
        "name": "Diagnostics & Medical Devices",
        "definition": "Companies that detect, measure, or treat disease through physical products: laboratory tests, genetic assays, wearable sensors, imaging systems."
      },
      {
        "name": "Care Delivery & Telehealth",
        "definition": "Companies that directly provide or enable the provision of healthcare services to patients,whether through in-person clinics, telehealth platforms."
      },
      {
        "name": "Health IT & Operations",
        "definition": "Software platforms, data systems, and workflow automation tools sold to healthcare organizations,hospitals, clinics, health systems, labs."
      },
      {
        "name": "Health Insurance & Benefits",
        "definition": "Companies that underwrite, distribute, administer, or optimize health insurance products and employer health benefits, including payer-side analytics."
      },
      {
        "name": "Consumer Health & Wellness",
        "definition": "Direct-to-consumer products and services,apps, hardware, and content,that individuals use to proactively manage their own health, fitness."
      },
      {
        "name": "Pharmaceutical Services & Drug Access",
        "definition": "Companies enabling the distribution, dispensing, formulation, or access to pharmaceutical products."
      }
    ]
  },
  "Commerce & Marketplaces": {
    "industry": "Commerce & Marketplaces",
    "primaryAxis": "Structural role in the commerce value chain, whether a company IS the marketplace platform connecting buyers and sellers (liquidity moat), ENABLES merchants to transact (tools/SaaS/infrastructure moat).",
    "synthesis": "The YC Commerce & Marketplaces portfolio reveals a market bifurcated between platform-building (marketplaces and infrastructure) and merchant-building (DTC brands and delivery services).",
    "crowdedAreas": [
      "B2B Wholesale & Trade Marketplaces > Emerging Market Digitization: Borong, Peeba, CrediBook, Gonddo, Miggos, Chari, Tajir, Remedial Health.",
      "Commerce Enablement > Storefront & Checkout for SMBs in Emerging Markets: Cococart, Bikry, Preki, Cuanto, Namaste Business, Take App, Yezza.",
      "Consumer Goods Marketplaces > Secondhand Fashion & Resale: Curtsy, Queenly, Jamble, Lollipuff, Style Lend, Dressd."
    ],
    "whiteSpaces": [
      "Enterprise & Mid-Market Procurement Automation: No meaningful YC presence in digitizing corporate procurement beyond the SMB B2B wholesale tier;.",
      "Regulated Professional Services Marketplaces: Legal services, accounting, and financial advisory matchmaking (beyond basic referral plays) repres.",
      "Circular Economy Infrastructure: Beyond individual resale marketplaces, no companies building the refurbishment, grading, recommerce."
    ],
    "l1": [
      {
        "name": "Multi-Sided Marketplace Platforms",
        "definition": "Two-sided or multi-sided platforms that match independent buyers and sellers, typically without owning the traded inventory or providing the service t."
      },
      {
        "name": "Commerce Enablement Infrastructure",
        "definition": "Software, SaaS platforms, APIs, and operational tools that help merchants, brands, and e-commerce operators build, run, and grow their businesses."
      },
      {
        "name": "Direct-to-Consumer Brands & Vertical Retail",
        "definition": "Companies that design, produce, or source their own products and sell them directly to end consumers, typically owning the brand."
      },
      {
        "name": "On-Demand Delivery Commerce",
        "definition": "Consumer-facing platforms that own the end-to-end commerce experience, brand, ordering interface, and last-mile fulfillment."
      }
    ]
  },
  "Manufacturing": {
    "industry": "Manufacturing",
    "primaryAxis": "Technology domain, the fundamental class of physical or digital system a company builds or enables, which determines capital requirements, regulatory regime, buyer persona, talent pool, and competitive moat.",
    "synthesis": "The YC manufacturing corpus reveals a sector organized around three mega-trends: the commercialization of space (aerospace and defense together account for roughly 25% of companies.",
    "crowdedAreas": [
      "Robotics Platform & Enabling Infrastructure, robot OS, simulation environments, and training-data pipelines have attracted a dense cluster of YC.",
      "Counter-UAS & Air Defense, the proliferation of cheap drone threats has generated at least six distinct YC companies building overlapping detecti.",
      "Satellite Systems & Constellations, LEO broadband, Earth observation, and satellite IoT connectivity have attracted more than 20 companies."
    ],
    "whiteSpaces": [
      "In-space manufacturing at industrial scale, only Dispatch and Reditus Space address reentry logistics for space-manufactured products; the actual.",
      "Pharmaceutical and bioprocess manufacturing automation, Multiply Labs is the only dedicated company; the $500B+ global pharma manufacturing marke.",
      "Chemical and specialty process manufacturing, continuous-flow chemical production, fine chemicals."
    ],
    "l1": [
      {
        "name": "Aerospace & Space Systems",
        "definition": "Companies that design, manufacture, or operate vehicles and systems intended for atmospheric flight, orbital operations, or deep-space missions."
      },
      {
        "name": "Defense & Security Hardware",
        "definition": "Companies building kinetic weapons, counter-weapon systems, military surveillance platforms."
      },
      {
        "name": "Robotics & Autonomous Systems",
        "definition": "Companies that build robots, autonomous machines, and the enabling software infrastructure (perception, simulation, OS."
      },
      {
        "name": "Advanced Manufacturing Technology",
        "definition": "Companies that invent new ways to fabricate physical objects or create novel materials."
      },
      {
        "name": "Manufacturing Intelligence & Software",
        "definition": "Software and AI tools that improve how physical products are designed, simulated, tested, and produced, including factory operations platforms."
      },
      {
        "name": "Supply Chain & Manufacturing Services",
        "definition": "Companies that help manufacturers find, qualify, and transact with suppliers or that operate contract manufacturing capacity on behalf of hardware tea."
      },
      {
        "name": "Consumer & Peripheral Hardware",
        "definition": "Consumer products, automotive services, and software tools tangentially related to manufacturing."
      }
    ]
  },
  "Media & Entertainment": {
    "industry": "Media & Entertainment",
    "primaryAxis": "Content vertical, the type of interactive or media experience being created, distributed, or consumed defines the sharpest competitive boundaries, technology stacks, licensing regimes.",
    "synthesis": "YC's Media & Entertainment portfolio is dominated by two massive verticals, Games (43 companies) and Video/Film (33 companies), reflecting the internet era's shift to interactive and on-demand content.",
    "crowdedAreas": [
      "Games > Esports, Competitive & Social Play, many overlapping social gaming and esports community platforms (Gamebytes, Jam.",
      "Video > Video Creation & Editing Tools, heavily contested with numerous AI-augmented video production and editing startups (AIVideo.",
      "Games > Gaming Infrastructure & Backend, multiple overlapping server/SDK/multiplayer backend providers (Heroic Labs, Rune, Minefold, ZeroSettle."
    ],
    "whiteSpaces": [
      "Podcast monetization infrastructure for individual creators, only a few platforms exist (Beek.",
      "Emerging market media tech, only a handful of companies target Africa (OMG Digital), Southeast Asia (Durioo, Tech in Asia).",
      "Music rights and royalty technology, no company in the corpus addresses mechanical licensing, royalty tracking, or music IP management."
    ],
    "l1": [
      {
        "name": "Games & Interactive Entertainment",
        "definition": "Companies that develop, distribute, or provide infrastructure for video games, esports, social/competitive play."
      },
      {
        "name": "Video & Film Technology",
        "definition": "Companies building tools, infrastructure, or platforms for creating, editing, delivering, storing, or streaming video content."
      },
      {
        "name": "Music Technology",
        "definition": "Companies building tools, platforms, or services for music creation, performance, discovery, streaming, industry analytics."
      },
      {
        "name": "Sports, Live Events & Wagering",
        "definition": "Companies building media, infrastructure, analytics, and wagering platforms for professional and amateur sports, live entertainment events."
      },
      {
        "name": "Creator Economy",
        "definition": "Platforms, tools, and marketplaces that help individual content creators build audiences, distribute content across social platforms."
      },
      {
        "name": "Audio Content & Podcasting",
        "definition": "Platforms and tools dedicated to non-music spoken-word audio: podcast listening and publishing apps."
      },
      {
        "name": "AR/VR & Immersive Experiences",
        "definition": "Companies building augmented reality, virtual reality, and mixed reality hardware, content platforms, enterprise tools."
      },
      {
        "name": "Digital Media & Publishing",
        "definition": "Digital-first media companies, publishing platforms, and content aggregation tools that produce, distribute."
      }
    ]
  },
  "Professional Services": {
    "industry": "Professional Services",
    "primaryAxis": "The functional business domain being served, HR/People, Sales/Revenue, Legal/Compliance, or Finance/Back-Office, which determines the buyer persona, regulatory environment, data moat, and competitive set.",
    "synthesis": "The Professional Services technology corpus is dominated by two large, intricate clusters, HR & People Operations and Sales & Revenue Operations.",
    "crowdedAreas": [
      "HR / Talent Acquisition & Workforce Sourcing, the single most crowded segment, with 30+ companies across ATS platforms, job marketplaces.",
      "HR / Payroll, HRIS & Global Employment, intense competition between Gusto, Rippling, Deel, and a dozen regional clones (Humi for Canada.",
      "Sales / Lead Intelligence & Outbound Engagement, highly saturated with Apollo.io as the category anchor and many smaller outbound automation tool."
    ],
    "whiteSpaces": [
      "HR for regulated verticals, construction (Hammr is an exception), healthcare, government contracting.",
      "Consumer legal services in emerging markets, AirHelp and Fixed address Western markets; no clear YC company serves complex consumer legal workflo.",
      "Mid-market legal operations, SimpleLegal and Atrium serve opposite ends; the 100,2."
    ],
    "l1": [
      {
        "name": "HR & People Operations",
        "definition": "Software and services that help organizations hire, pay, develop, and retain their workforce."
      },
      {
        "name": "Sales, Marketing & Revenue Operations",
        "definition": "Platforms and services that help businesses find customers, engage them, convert them, and grow revenue, spanning CRM, outbound sales."
      },
      {
        "name": "Legal Services & Compliance Technology",
        "definition": "Software and tech-enabled services that deliver legal outcomes, from company formation and commercial contracts to consumer dispute resolution."
      },
      {
        "name": "Business Finance & Back-Office Operations",
        "definition": "Software that manages a company's financial records, procurement, accounts payable, and the operational intelligence that CFOs and controllers rely on."
      }
    ]
  },
  "Consumer Services": {
    "industry": "Consumer Services",
    "primaryAxis": "Core human life domain or activity served, which determines competitive boundaries, retention dynamics, regulatory regime, and go-to-market channels more precisely than any delivery-mode or product-type axis.",
    "synthesis": "The YC Consumer Services portfolio is overwhelmingly a graveyard and launchpad for social, messaging, and media companies built during the 2005,2018 mobile-social wave, with the vast majority acquired by or shut down in the face of Facebook.",
    "crowdedAreas": [
      "Social Networks / Open Public Communities, multiple ephemeral public forums competed directly with Reddit and Facebook Groups; nearly all are def.",
      "Consumer Messaging Apps, over a dozen consumer chat apps funded across 2007-2017, almost all acquired or shut down as iMessage, WhatsApp.",
      "Photo Sharing & Archival, at least nine photo-centric startups funded pre-2014, all subsequently acquired or shut as Google Photos and iCloud abs."
    ],
    "whiteSpaces": [
      "Mental health and emotional wellness apps: only indirect coverage (Habit Labs, Relationship Hero) despite massive post-pandemic demand for consum.",
      "Older adult social connection and community: no company explicitly targets the 55+ demographic despite growing digital adoption and documented lo.",
      "Male-focused beauty and grooming products: Squire covers barber services but no DTC men's skincare or grooming product brand appears in the corpu."
    ],
    "l1": [
      {
        "name": "Social Networks & Community Platforms",
        "definition": "Digital platforms whose primary purpose is enabling groups of people,from small circles to global audiences,to connect, share content."
      },
      {
        "name": "Messaging & Real-Time Communication",
        "definition": "Platforms and infrastructure whose core function is the transmission of messages,text, voice, or video,between individuals, groups."
      },
      {
        "name": "Visual Content & Media Sharing",
        "definition": "Platforms centered on creating, storing, editing, and distributing photo, video, or audio content to an audience; the media artifact."
      },
      {
        "name": "Entertainment, Gaming & Creator Economy",
        "definition": "Platforms delivering live or on-demand interactive entertainment,particularly gaming and streaming,and tools enabling creators to build audiences."
      },
      {
        "name": "Dating, Relationships & Social Discovery",
        "definition": "Apps and services whose explicit purpose is helping people form new romantic or platonic relationships, maintain existing intimate relationships."
      },
      {
        "name": "Health, Fitness & Wellness",
        "definition": "Products and platforms supporting physical exercise, nutrition tracking, habit formation, and personal wellbeing."
      },
      {
        "name": "Beauty & Personal Grooming",
        "definition": "Consumer-facing businesses delivering beauty products (hair, skin, personal care) or on-demand professional grooming services (haircuts, massage."
      },
      {
        "name": "Professional Networks, Commerce & Lifestyle",
        "definition": "A residual but coherent cluster of consumer-oriented businesses addressing career development, personal productivity, consumer commerce."
      }
    ]
  },
  "Transportation & Logistics": {
    "industry": "Transportation & Logistics",
    "primaryAxis": "Buyer type and value-chain stage: who pays, what problem they are hiring the company to solve, and what regulatory or distribution channel they navigate, individual consumers seeking on-demand convenience.",
    "synthesis": "The Transportation & Logistics corpus divides along a clear buyer-type axis into seven competitive clusters.",
    "crowdedAreas": [
      "Consumer food and grocery delivery in emerging markets (Africa, LatAm, India, Pakistan): beU delivery, Chowdeck, Zepto, Krave Mart, Calii.",
      "Digital freight forwarding for Africa and LatAm: SEND, Topship, Kobo360 (Africa), Nowports, Flexport (LatAm), crowded despite large market.",
      "Autonomous trucking: Embark Trucks, Starsky Robotics, Faction, category flooded circa 2016,2022, most companies now inactive or acquired"
    ],
    "whiteSpaces": [
      "Cold-chain and temperature-controlled logistics: only Fresh Factory and partially 99minutos address cold chain at scale; a significant gap given.",
      "Reverse logistics and returns management: no YC company in this corpus is dedicated to consumer or B2B returns.",
      "Intermodal freight connectivity: platforms that intelligently bridge truck-rail-sea-air handoffs are absent from the corpus beyond Flexport's bro."
    ],
    "l1": [
      {
        "name": "Consumer On-Demand Delivery",
        "definition": "Platforms and operators that deliver food, groceries, packages, or on-demand services directly to individual consumers."
      },
      {
        "name": "E-commerce & Merchant Fulfillment",
        "definition": "Technology and infrastructure that helps online merchants, brands, and retailers warehouse, pick-and-pack, ship, and deliver orders to their customers."
      },
      {
        "name": "Commercial Freight & Supply Chain Intelligence",
        "definition": "B2B platforms and tools that facilitate the movement of commercial cargo over long distances, orchestrate global supply chains."
      },
      {
        "name": "Fleet & Carrier Operations Technology",
        "definition": "Software, data platforms, payments, and automation tools that help commercial fleet operators, independent truckers, warehouses."
      },
      {
        "name": "Next-Generation Transport Technologies",
        "definition": "Companies developing or deploying novel vehicle hardware and enabling infrastructure, autonomous systems, drone delivery."
      },
      {
        "name": "Urban Mobility & Passenger Transportation",
        "definition": "Platforms, networks, and technology for moving people within cities and regions, including ride-hailing, shared transit, micro-mobility."
      },
      {
        "name": "Specialized Transport Sectors",
        "definition": "Companies whose primary product is purpose-built for a specific high-complexity transport mode, commercial aviation, ocean maritime."
      }
    ]
  },
  "Education": {
    "industry": "Education",
    "primaryAxis": "Learner stage combined with buyer type, who pays for learning (the individual, a parent, an employer, or an institution) and at what life stage the learner is targeted.",
    "synthesis": "The YC education portfolio clusters around two high-urgency, high-volume problems, individual career reinvention through tech upskilling (especially in India and LatAm) and exam-oriented K-12 supplemental learning in emerging markets.",
    "crowdedAreas": [
      "Adult Career Upskilling > Coding Bootcamps & Tech Career Programs: 21 companies, heavily concentrated in India and LatAm.",
      "K-12 Consumer > Exam Prep & Academic Apps: 6 platforms targeting India, Indonesia, Malaysia.",
      "Corporate Learning > Enterprise Learning Platforms & LMS: 8 companies with overlapping feature sets (content library, LMS, analytics)."
    ],
    "whiteSpaces": [
      "Trade school and vocational education: only Fynn addresses financing; no strong YC-backed program provider exists for skilled trades (electrician.",
      "Special education and learning differences at scale: Nightingale (inactive) is the only attempt; significant unmet need for autism, dyslexia.",
      "Community college and continuing education: nearly absent from this corpus despite community colleges serving ~40% of US undergraduates"
    ],
    "l1": [
      {
        "name": "K-12 Institutional",
        "definition": "Software and services purchased by schools, school districts, or educational administrators to support classroom teaching, student outcomes."
      },
      {
        "name": "K-12 Consumer & Supplemental Learning",
        "definition": "Educational products purchased directly by parents or students, either to supplement formal schooling, prepare for high-stakes exams."
      },
      {
        "name": "Higher Education",
        "definition": "Products serving colleges and universities as institutions (operational and administrative SaaS) or the college-age student population specifically (c."
      },
      {
        "name": "Adult Career Upskilling",
        "definition": "Consumer-paid courses, bootcamps, and programs for adults seeking career changes, professional advancement, or new technical and language skills."
      },
      {
        "name": "Corporate Learning & Workforce Development",
        "definition": "B2B training products purchased by employers, HR departments, L&D teams, or government agencies."
      },
      {
        "name": "EdTech Infrastructure & Creator Platforms",
        "definition": "Platforms and tools that enable independent educators, content creators, or online school operators to build, deliver."
      },
      {
        "name": "Education Finance",
        "definition": "Financial products whose core function is enabling or managing the financial flow of education, including student loans, income share agreements."
      }
    ]
  },
  "Energy & Climate": {
    "industry": "Energy & Climate",
    "primaryAxis": "The intervention point in the energy-climate system, what segment of the fossil-to-emissions value chain each company addresses, from clean power production and storage through grid operations.",
    "synthesis": "The YC Energy & Climate portfolio clusters into three distinct risk-return bands: moonshot hardware bets (clean power generation and nuclear, 16 companies with decade-long development horizons).",
    "crowdedAreas": [
      "Renewable Energy Deployment & Operations > Solar Access & Distributed Energy Services",
      "Carbon Measurement, Markets & Compliance > Enterprise Carbon Accounting",
      "Alternative Protein & Sustainable Food > Plant-Based & Alt-Protein Products"
    ],
    "whiteSpaces": [
      "Geothermal energy, zero companies despite being a firm, always-on renewable source",
      "Green hydrogen production, Phoenix Hydrogen covers the marketplace but no production technology is represented",
      "Industrial decarbonization of hard-to-abate sectors (steel, cement, industrial heat)."
    ],
    "l1": [
      {
        "name": "Clean Energy Generation & Storage",
        "definition": "Companies inventing, manufacturing, or commercializing technology to produce or store zero- or low-carbon energy from primary sources."
      },
      {
        "name": "Renewable Energy Deployment & Operations",
        "definition": "Companies that get clean energy in front of end customers, through solar-as-a-service platforms, renewable asset management software."
      },
      {
        "name": "Grid Intelligence & Energy Systems",
        "definition": "Hardware and software that monitor, optimize, orchestrate, or trade electricity within the grid and in connected buildings."
      },
      {
        "name": "Electrification of Transport",
        "definition": "Companies replacing fossil-fuel propulsion with electric, hydrogen, or wind-based alternatives across road vehicles, aviation, and maritime."
      },
      {
        "name": "Carbon Measurement, Markets & Compliance",
        "definition": "Software platforms and marketplaces that help enterprises measure their greenhouse gas emissions, purchase or sell carbon offsets."
      },
      {
        "name": "Carbon Removal & Sequestration",
        "definition": "Companies that physically capture, store, or convert CO2 and other greenhouse gases, whether directly from the atmosphere."
      },
      {
        "name": "Sustainable Materials & Industrial Biotech",
        "definition": "Companies replacing fossil-derived chemicals, plastics, oils, and materials with bio-based, waste-derived, or circular alternatives."
      },
      {
        "name": "Alternative Protein & Sustainable Food",
        "definition": "Companies transforming how food is produced to dramatically reduce land use, water, and greenhouse gas emissions, through plant-based products."
      },
      {
        "name": "Water & Environmental Remediation",
        "definition": "Companies addressing water scarcity, access, quality, and environmental pollution through technology, spanning smart water utilities."
      }
    ]
  },
  "Real Estate & Construction": {
    "industry": "Real Estate & Construction",
    "primaryAxis": "Value chain stage within the built environment, separating companies that create physical assets (Construction Technology) from those that transfer ownership or tenancy (Transaction & Marketplace).",
    "synthesis": "The YC real estate and construction corpus divides sharply into two meta-domains: roughly one-third of companies attacking the fragmented, manual construction industry (project management, materials procurement, equipment.",
    "crowdedAreas": [
      "Construction Technology > Project Management & Workforce Operations, multiple SMB-focused platforms (Vobi, HippoBuild, Bulldozair, Vernox.",
      "Construction Technology > Materials, Equipment & Supply Chain, B2B procurement marketplaces (CoCrafter, Oico, Materee.",
      "Construction Technology > Physical Construction & Delivery, multiple robotic and modular housing approaches (BotBuilt, Green Canopy NODE, Pippin."
    ],
    "whiteSpaces": [
      "Commercial property operations and facilities management software (tenant experience, building maintenance, ESG/sustainability compliance).",
      "Construction quality control, inspection, and defect tracking integrated into the build workflow rather than bolted on post-completion",
      "Real estate legal, title, and closing automation, few YC companies address the paperwork-intensive closing process despite it being a major frict."
    ],
    "l1": [
      {
        "name": "Construction Technology",
        "definition": "Software, hardware, marketplaces, and services that serve the process of designing, building, and physically delivering real estate assets."
      },
      {
        "name": "Real Estate Transaction & Marketplace",
        "definition": "Platforms and services that facilitate the discovery, search, listing, and transacting of real estate, buying, selling, and renting."
      },
      {
        "name": "Property Operations & Management",
        "definition": "Tools and services for operating, maintaining, and managing real estate assets after acquisition or delivery."
      },
      {
        "name": "Real Estate Finance, Investment & Data",
        "definition": "Financial products, investment platforms, and data infrastructure that capitalize real estate transactions, manage investor portfolios."
      }
    ]
  },
  "Hospitality & Travel": {
    "industry": "Hospitality & Travel",
    "primaryAxis": "Hospitality domain, whether a company's core market is Travel & Accommodation or Restaurant & Food Service, with value-chain position (software/infrastructure, marketplace/discovery, direct operator.",
    "synthesis": "This corpus divides cleanly into two non-competing sub-markets, Travel & Accommodation and Restaurant & Food Service, making hospitality domain the decisive primary axis; companies across the two sides share no buyers, distribution channels.",
    "crowdedAreas": [
      "Restaurant Operations Software, the densest segment, spanning full-stack OS, ordering automation, analytics/data intelligence, HR.",
      "Travel Discovery & Booking, multiple overlapping consumer booking and discovery products, especially leisure and vacation rental search",
      "Food Delivery Operators & Ghost Kitchens in Emerging Markets, 5 of 7 companies target Africa, SE Asia, or India."
    ],
    "whiteSpaces": [
      "Hotel revenue management and dynamic pricing technology, no YC company addresses RevPAR optimization or demand-based pricing for hoteliers",
      "Travel insurance, financial protection, and embedded travel finance, no coverage despite strong distribution opportunity through booking platform.",
      "Sustainable travel and carbon-conscious trip planning, eco-tourism, carbon offsetting, and responsible travel booking are entirely absent"
    ],
    "l1": [
      {
        "name": "Travel & Accommodation",
        "definition": "Companies whose core product or service enables people to plan, discover, book, manage, or experience travel, including flights, accommodation."
      },
      {
        "name": "Restaurant & Food Service",
        "definition": "Companies whose core product or service enables the creation, operation, discovery, distribution, or supply of restaurant meals and food."
      }
    ]
  },
  "Government & Public Sector": {
    "industry": "Government & Public Sector",
    "primaryAxis": "Mission domain and buyer agency type, the government function being served determines the regulatory regime, procurement pathway, data moat.",
    "synthesis": "The Government & Public Sector market bifurcates sharply between defense and national security tech, driven by modern autonomous-warfare realities, and civilian GovTech, which remains fragmented across procurement, administration.",
    "crowdedAreas": [
      "Defense > Threat Detection & Counter-UAS: four companies (ApolloShield, Guardian RF, Milliray.",
      "Defense > Autonomous Weapons & Uncrewed Platforms: three companies (AICE, Albacore, Tenet Industries) building mass-producible uncrewed systems.",
      "Civilian Government Administration > Domain-Specific Local Government Software: three companies (Just Appraised, Tolemi."
    ],
    "whiteSpaces": [
      "Public health IT and disease surveillance for health departments and CDC-equivalent agencies",
      "K-12 and public education administration, no companies serving school districts or state education agencies",
      "Transportation and infrastructure asset management for departments of transportation"
    ],
    "l1": [
      {
        "name": "Defense & National Security",
        "definition": "Companies building physical platforms, sensors, and command software for military, naval, and national security agencies."
      },
      {
        "name": "Public Safety & Criminal Justice",
        "definition": "Technology serving law enforcement agencies, correctional systems, and criminal justice reform."
      },
      {
        "name": "Civilian Government Administration & Operations",
        "definition": "Software platforms that help government agencies run internal operations, comply with regulations, manage constituent relationships."
      },
      {
        "name": "Democratic Participation & Civic Engagement",
        "definition": "Technology supporting democratic processes, voter mobilization, campaign organizing, and citizen-government deliberation."
      },
      {
        "name": "Access, Rights & Civil Society",
        "definition": "Organizations, often nonprofit or mission-driven, that help individuals access government systems, exercise legal rights."
      }
    ]
  },
  "Agriculture": {
    "industry": "Agriculture",
    "primaryAxis": "Value chain position and innovation domain, whether the company reinvents the production paradigm (alternative proteins, controlled-environment farming), optimizes existing farm operations (precision ag.",
    "synthesis": "The YC agriculture portfolio clusters around two structural bets: a food-system transformation thesis (alternative proteins and controlled-environment farming.",
    "crowdedAreas": [
      "Alternative Proteins & Novel Food Ingredients, six companies across four distinct production modalities.",
      "Precision Agriculture & Farm Intelligence, four companies (two IoT, one FMS, one imagery) targeting the same commercial grower buyer with overlap.",
      "Farm Automation & Robotics, three companies addressing the farm labor shortage through different physical automation approaches"
    ],
    "whiteSpaces": [
      "Agricultural biologicals and soil microbiome products, Boost Biomes is the only company approaching crop health through biological/microbiome inp.",
      "Aquaculture farm management beyond quality inspection, OctaPulse addresses QA, but feed optimization, health monitoring.",
      "Emerging-market precision agriculture, Instacrops serves Latin America, but Africa and South/Southeast Asia smallholder farm intelligence is a ga."
    ],
    "l1": [
      {
        "name": "Alternative Proteins & Novel Food Ingredients",
        "definition": "Companies that replace conventional animal agriculture by producing protein or food ingredients at the cellular, molecular, or biological level."
      },
      {
        "name": "Controlled Environment Agriculture (CEA)",
        "definition": "Growing food crops indoors or in semi-controlled environments using vertical stacking, engineered lighting spectra, and autonomous systems."
      },
      {
        "name": "Precision Agriculture & Farm Intelligence",
        "definition": "Digital technologies, IoT sensors, satellite and aerial imagery, and farm management software."
      },
      {
        "name": "Farm Automation & Robotics",
        "definition": "Physical autonomous systems and computer-vision platforms that mechanize or automate on-farm labor tasks, including tractor guidance."
      },
      {
        "name": "Agricultural Finance, Markets & Distribution",
        "definition": "Platforms that connect farmers to capital, agricultural inputs, commodity buyers, or end consumers."
      }
    ]
  },
  "Nonprofit & Social Impact": {
    "industry": "Nonprofit & Social Impact",
    "primaryAxis": "Position in the social impact value chain: donor-side capital and guidance > nonprofit operations enablement > direct beneficiary service delivery > open knowledge and public goods > civic advocacy and systemic.",
    "synthesis": "This YC nonprofit cohort reveals a sector bifurcated between two fundamentally different theories of change: infrastructure-building (tools, platforms.",
    "crowdedAreas": [
      "Donor-Side Capital & Guidance > Impact Philosophy & Career Guidance",
      "Direct Beneficiary Services > Benefits Access & Social Services Navigation (mRelief and One Degree both help low-income users find services."
    ],
    "whiteSpaces": [
      "Nonprofit HR and talent management software",
      "Impact measurement and reporting tools for nonprofits (grant reporting, outcome tracking)",
      "Cross-border and international philanthropic giving infrastructure"
    ],
    "l1": [
      {
        "name": "Donor-Side Capital & Guidance",
        "definition": "Organizations and platforms that help individuals and institutions direct their charitable resources, money, time, or careers."
      },
      {
        "name": "Nonprofit Operations Infrastructure",
        "definition": "Products and organizations that increase the operating capacity of nonprofits and NGOs, providing software, data, translation."
      },
      {
        "name": "Direct Beneficiary Services & Programs",
        "definition": "Organizations that directly reach underserved individuals and communities, whether through digital platforms that navigate existing social services or."
      },
      {
        "name": "Open Knowledge, Research & Scientific Public Goods",
        "definition": "Nonprofit organizations whose primary output is freely available knowledge, data, or scientific resources that benefit researchers, policymakers."
      },
      {
        "name": "Civic Advocacy & Systemic Change",
        "definition": "Organizations that pursue large-scale social change through legal action, policy advocacy, civic participation infrastructure."
      }
    ]
  },
  "Telecommunications": {
    "industry": "Telecommunications",
    "primaryAxis": "Position in the telecom value chain: whether companies build and operate the connectivity layer or build software applications that run on top of existing network infrastructure.",
    "synthesis": "The YC telecom portfolio reveals a bifurcated bet: roughly half the companies are infrastructure-first connectivity plays targeting emerging markets where incumbent networks are expensive, absent, or technically deficient.",
    "crowdedAreas": [
      "Emerging Market Broadband, three companies (Somos, Tizeti, Wifi Dabba) attacking structurally similar problems in distinct geographies (Colombia.",
      "Business Messaging Platforms, two companies (Sendblue on iMessage, Smobi on RCS) both targeting B2B messaging workflows."
    ],
    "whiteSpaces": [
      "Developed-market residential or enterprise broadband innovation, no YC company competes against US/EU cable or fiber incumbents",
      "Carrier-grade infrastructure and network management, 5G network slicing, private LTE/5G for enterprises, SD-WAN, and open-RAN tooling are absent",
      "Telecom cybersecurity, SIM-swap prevention, SS7 vulnerability mitigation, roaming fraud, and identity verification at the carrier layer"
    ],
    "l1": [
      {
        "name": "Connectivity Services",
        "definition": "Companies that build, operate, or directly enable the physical or virtual infrastructure for internet and mobile connectivity."
      },
      {
        "name": "Business Communications Software",
        "definition": "Application-layer software that leverages existing telecom infrastructure to deliver business communication tools, virtual phone systems."
      },
      {
        "name": "Network Intelligence & Professional Networks",
        "definition": "Platforms that map or analyze communication and relationship networks to surface actionable intelligence."
      }
    ]
  }
} as const
