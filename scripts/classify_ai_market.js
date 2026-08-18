const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const outputDir = path.join(root, 'outputs', 'ai_market_cartography');
const profiles = JSON.parse(fs.readFileSync(path.join(outputDir, 'corpus_profiles.json'), 'utf8'));

const TAXONOMY = [
  {
    primary: 'Enabling AI',
    definition: 'Products bought to create, train, connect, deploy, evaluate, secure, or operate AI systems.',
    children: [
      { secondary: 'Compute & Silicon', definition: 'The compute substrate for AI workloads.', leaves: [
        ['AI Accelerators & Semiconductors', 'Chips, accelerators, interconnects, and silicon design for AI.'],
        ['Cloud, GPU & Distributed Compute', 'Cloud capacity, schedulers, and distributed systems for training or inference.'],
        ['Edge & Specialized Compute', 'On-device and workload-specific AI compute systems.'],
      ]},
      { secondary: 'Models & Training', definition: 'Core model capability and the machinery that improves it.', leaves: [
        ['Foundation & Domain Models', 'General or domain-native model providers whose model is the core product.'],
        ['Training, Fine-tuning & Optimization', 'Training, adaptation, compression, and model-performance tooling.'],
        ['AI Research & Reasoning Systems', 'Research systems advancing model reasoning, learning, or autonomy.'],
      ]},
      { secondary: 'Data & Context', definition: 'Data supply, preparation, retrieval, and persistent context for AI.', leaves: [
        ['Data Acquisition & Labeling', 'Human or automated sourcing, annotation, and feedback data.'],
        ['Synthetic & Multimodal Data', 'Generated or transformed data for model development and testing.'],
        ['Retrieval, Memory & Knowledge', 'Search, vector, RAG, memory, and knowledge-layer infrastructure.'],
        ['Data Pipelines & Transformation', 'ETL, integration, and data operations built for AI workloads.'],
      ]},
      { secondary: 'Build & Orchestrate', definition: 'Developer primitives for composing AI applications and agents.', leaves: [
        ['Agent Frameworks & Orchestration', 'Frameworks, runtimes, protocols, and orchestration for agents.'],
        ['AI App Builders & APIs', 'SDKs, APIs, and low/no-code environments for creating AI applications.'],
        ['Browser & Computer-Use Infrastructure', 'Execution environments and interfaces that let agents operate software.'],
      ]},
      { secondary: 'Deploy & Control', definition: 'Production systems that serve, observe, govern, and protect AI.', leaves: [
        ['Inference, Serving & MLOps', 'Model deployment, serving, scaling, and production ML operations.'],
        ['Evaluation, Observability & FinOps', 'Quality, tracing, monitoring, testing, and cost control for AI systems.'],
        ['AI Security, Safety & Governance', 'AI-specific security, red teaming, policy, safety, and compliance.'],
      ]},
    ],
  },
  {
    primary: 'Horizontal Work',
    definition: 'Cross-industry software that improves a broadly shared business function or knowledge workflow.',
    children: [
      { secondary: 'Software Engineering & IT', definition: 'Tools for building, testing, securing, and operating software and IT.', leaves: [
        ['Coding, Build & Documentation', 'Code generation, developer copilots, code understanding, and documentation.'],
        ['Testing, Quality & App Security', 'Software QA, review, testing, and application security workflows.'],
        ['DevOps, SRE & IT Operations', 'Incident response, IT support, cloud operations, and reliability workflows.'],
      ]},
      { secondary: 'Revenue', definition: 'Systems that acquire, convert, and retain customers across industries.', leaves: [
        ['Sales & Prospecting', 'Lead generation, sales intelligence, SDR, CRM, and deal execution.'],
        ['Marketing, Advertising & Growth', 'Campaigns, SEO/GEO, advertising, brand, and growth operations.'],
        ['Customer Support & Success', 'Service, contact-center, onboarding, feedback, and retention workflows.'],
      ]},
      { secondary: 'Knowledge & Creation', definition: 'Systems that help knowledge workers find, understand, communicate, and create.', leaves: [
        ['Search, Research & Analytics', 'Enterprise search, research, business intelligence, and decision support.'],
        ['Meetings, Documents & Collaboration', 'Meetings, writing, documentation, inbox, and team coordination.'],
        ['Content, Design & Media Production', 'Professional content, design, audio, image, and video production.'],
      ]},
      { secondary: 'Business Operations', definition: 'Cross-industry control, support, and back-office functions.', leaves: [
        ['Finance, Accounting & Procurement', 'Corporate finance, AP/AR, accounting, spend, and procurement workflows.'],
        ['Legal, Compliance & Risk', 'Legal work, contracts, regulatory compliance, audit, and enterprise risk.'],
        ['HR, Recruiting & Workforce', 'Hiring, people operations, performance, and workforce management.'],
        ['General Workflow & Back Office', 'Cross-functional workflow automation and administrative operations.'],
        ['Enterprise Agents & AI Coworkers', 'Broad digital coworkers that span several enterprise functions.'],
      ]},
    ],
  },
  {
    primary: 'Vertical Intelligence',
    definition: 'AI products whose workflow, data, regulation, and distribution are native to a specific industry.',
    children: [
      { secondary: 'Healthcare Delivery', definition: 'Clinical and administrative systems for providers, payers, and patients.', leaves: [
        ['Clinical Care, Diagnostics & Documentation', 'Clinical decision support, diagnostics, medical imaging, and clinician documentation.'],
        ['Administration, RCM & Patient Access', 'Scheduling, intake, billing, claims, revenue cycle, and patient engagement.'],
      ]},
      { secondary: 'Life Sciences', definition: 'AI for biological R&D, therapeutics, laboratories, and biomanufacturing.', leaves: [
        ['Drug Discovery & Biological R&D', 'Therapeutic discovery, protein/genomics analysis, and computational biology.'],
        ['Labs, Trials & Biomanufacturing', 'Lab operations, clinical trials, manufacturing, and life-science quality systems.'],
      ]},
      { secondary: 'Financial Services & Insurance', definition: 'Domain systems for financial institutions, insurance carriers, and capital markets.', leaves: [
        ['Banking, Lending, Payments & Investing', 'Core banking, credit, payments, wealth, and capital-markets workflows.'],
        ['Insurance Distribution & Operations', 'Underwriting, brokerage, policy, claims, and insurance operations.'],
        ['Fraud, Identity & Financial Compliance', 'AML, KYC, fraud, identity, and regulated financial controls.'],
      ]},
      { secondary: 'Industrial & Natural World', definition: 'Domain AI for production assets, energy, climate, agriculture, and engineered materials.', leaves: [
        ['Manufacturing, Quality & Maintenance', 'Factory planning, process control, inspection, and asset maintenance.'],
        ['Energy, Climate & Utilities', 'Energy systems, climate intelligence, utilities, and environmental operations.'],
        ['Agriculture & Food Systems', 'Farm, crop, livestock, and food-system intelligence.'],
        ['Materials & Scientific Engineering', 'Materials discovery, simulation, semiscience, and engineering R&D.'],
      ]},
      { secondary: 'Built World', definition: 'AI for real assets, construction, architecture, and property workflows.', leaves: [
        ['Construction & Field Operations', 'Estimating, project delivery, jobsite, and construction operations.'],
        ['Real Estate, Architecture & Property', 'Property transactions, management, design, and building intelligence.'],
      ]},
      { secondary: 'Movement & Commerce', definition: 'Industry systems moving goods, people, and transactions through the physical economy.', leaves: [
        ['Logistics, Supply Chain & Fleet', 'Freight, warehousing, fleet, routing, and supply-chain operations.'],
        ['Automotive & Mobility Services', 'Automotive sales/service and mobility workflows excluding autonomous machines.'],
        ['Retail & E-commerce Operations', 'Merchandising, pricing, catalogs, marketplaces, and retail operations.'],
        ['Restaurants, Hospitality & Travel', 'Domain workflows for restaurants, hotels, venues, and travel.'],
      ]},
      { secondary: 'Public Sector', definition: 'Mission systems for government, defense, public safety, and civic institutions.', leaves: [
        ['Government & Public Administration', 'Civic services, policy, permitting, benefits, and government operations.'],
        ['Defense, Aerospace & Public Safety', 'Defense mission software, space operations, emergency response, and policing.'],
      ]},
      { secondary: 'Education & Training', definition: 'Institutional systems for schools, educators, and workforce training.', leaves: [
        ['Institutional Learning & Teaching', 'School, teacher, curriculum, assessment, and institutional learning workflows.'],
        ['Workforce & Skills Training', 'Employer-led training, coaching, simulation, and skills assessment.'],
      ]},
      { secondary: 'Media & Entertainment', definition: 'Industry-native systems for professional media, studios, games, sports, and rights.', leaves: [
        ['Media, Creator & Entertainment Operations', 'Production, distribution, rights, and monetization for media and creators.'],
        ['Gaming & Sports Industry Tools', 'Studio, game-development, esports, and professional sports systems.'],
      ]},
    ],
  },
  {
    primary: 'Personal AI',
    definition: 'Products adopted and primarily valued by an individual consumer or prosumer.',
    children: [
      { secondary: 'Assist & Discover', definition: 'Everyday help finding information and completing personal tasks.', leaves: [
        ['Personal Assistants & Search', 'General assistants, consumer search, and personal knowledge tools.'],
      ]},
      { secondary: 'Create & Produce', definition: 'Individual creative expression and personal productivity.', leaves: [
        ['Personal Creation & Productivity', 'Consumer writing, image, music, video, design, and productivity tools.'],
      ]},
      { secondary: 'Learn & Advance', definition: 'Individual education, career navigation, and skill development.', leaves: [
        ['Learning, Tutoring & Career', 'Tutors, language learning, study, job search, and career guidance.'],
      ]},
      { secondary: 'Health & Wellbeing', definition: 'Consumer-led health, fitness, mental health, and self-care.', leaves: [
        ['Personal Health, Fitness & Wellness', 'Personal health guidance, fitness, nutrition, and mental wellbeing.'],
      ]},
      { secondary: 'Relate & Belong', definition: 'AI-mediated relationships, community, identity, and communication.', leaves: [
        ['Social, Companionship & Communication', 'Social discovery, companions, messaging, and community experiences.'],
      ]},
      { secondary: 'Play & Experience', definition: 'Consumer entertainment and interactive experiences.', leaves: [
        ['Games & Entertainment', 'Consumer games, storytelling, characters, and entertainment experiences.'],
      ]},
      { secondary: 'Manage Life', definition: 'Personal commercial and household decisions.', leaves: [
        ['Personal Finance, Shopping & Home', 'Personal money, shopping, travel, home, and lifestyle assistance.'],
      ]},
    ],
  },
  {
    primary: 'Embodied AI',
    definition: 'AI whose core product senses, decides, or acts in the physical world through a machine.',
    children: [
      { secondary: 'Robotics Platforms', definition: 'General robot intelligence, components, tooling, and enabling hardware.', leaves: [
        ['General Robotics & Enabling Hardware', 'Robot foundation models, sensors, actuators, and general platforms.'],
      ]},
      { secondary: 'Industrial Autonomy', definition: 'Robots that perform production, warehouse, inspection, or field work.', leaves: [
        ['Industrial, Warehouse & Field Robots', 'Physical automation for factories, logistics, agriculture, and field operations.'],
      ]},
      { secondary: 'Autonomous Mobility', definition: 'Machines that move people or goods autonomously.', leaves: [
        ['Vehicles, Drones & Navigation', 'Autonomous vehicles, drones, delivery systems, and navigation autonomy.'],
      ]},
      { secondary: 'Medical & Care Robotics', definition: 'Robotic systems that intervene in clinical or care settings.', leaves: [
        ['Medical, Surgical & Care Robots', 'Surgical, rehabilitation, medical, and care robotics.'],
      ]},
      { secondary: 'Defense & Space Autonomy', definition: 'Physical autonomous systems for defense, aerospace, and space missions.', leaves: [
        ['Defense, Aerospace & Space Systems', 'Autonomous defense hardware, spacecraft, and aerospace systems.'],
      ]},
      { secondary: 'Consumer Robotics', definition: 'Physical AI products used in homes or directly by consumers.', leaves: [
        ['Home & Consumer Robots', 'Domestic, personal, and consumer-facing robots.'],
      ]},
    ],
  },
];

const leafMeta = new Map();
for (const p of TAXONOMY) for (const s of p.children) for (const [tertiary, definition] of s.leaves) {
  leafMeta.set(tertiary, { primary: p.primary, secondary: s.secondary, tertiary, definition });
}

// Evidence-audited best homes for edge cases whose generic YC tags point at an
// adjacent market (for example, robotics data infrastructure vs. a robot SKU).
const CURATED_LEAF = {
  'blue': 'Personal Assistants & Search',
  'clidey': 'Search, Research & Analytics',
  'cognitio-labs': 'Manufacturing, Quality & Maintenance',
  'corvera': 'Retail & E-commerce Operations',
  'd-id': 'Content, Design & Media Production',
  'dailybot': 'Meetings, Documents & Collaboration',
  'decawork': 'DevOps, SRE & IT Operations',
  'decipher-ai': 'Testing, Quality & App Security',
  'deepsource': 'Testing, Quality & App Security',
  'deepnight': 'Defense, Aerospace & Public Safety',
  'distro': 'Retail & E-commerce Operations',
  'dream3d': 'Content, Design & Media Production',
  'embedder': 'Coding, Build & Documentation',
  'encord': 'Data Pipelines & Transformation',
  'endstack': 'Meetings, Documents & Collaboration',
  'exla': 'DevOps, SRE & IT Operations',
  'findly': 'Search, Research & Analytics',
  'freesolo': 'Foundation & Domain Models',
  'gpt': 'AI App Builders & APIs',
  'human-behavior': 'Search, Research & Analytics',
  'humanlayer': 'Coding, Build & Documentation',
  'hanji': 'Data Pipelines & Transformation',
  'hoplite': 'Cloud, GPU & Distributed Compute',
  'instance': 'Evaluation, Observability & FinOps',
  'interfere': 'Testing, Quality & App Security',
  'isono-health': 'Clinical Care, Diagnostics & Documentation',
  'jitx': 'Materials & Scientific Engineering',
  'langdock': 'Enterprise Agents & AI Coworkers',
  'lingodotdev': 'Coding, Build & Documentation',
  'lotas': 'Banking, Lending, Payments & Investing',
  'luca-iq': 'Finance, Accounting & Procurement',
  'lucidic-ai': 'Training, Fine-tuning & Optimization',
  'magnitude': 'Coding, Build & Documentation',
  'mangodesk': 'Training, Fine-tuning & Optimization',
  'mandel-ai': 'Logistics, Supply Chain & Fleet',
  'melder': 'Meetings, Documents & Collaboration',
  'mindsdb': 'Data Pipelines & Transformation',
  'mito': 'Search, Research & Analytics',
  'mobileboost': 'Testing, Quality & App Security',
  'momentic': 'Testing, Quality & App Security',
  'miniloop': 'Agent Frameworks & Orchestration',
  'nanocorp': 'Enterprise Agents & AI Coworkers',
  'networkocean': 'Cloud, GPU & Distributed Compute',
  'nimbic-ai': 'Coding, Build & Documentation',
  'nuanced': 'Coding, Build & Documentation',
  'ncompass-technologies': 'Training, Fine-tuning & Optimization',
  'onlook': 'Content, Design & Media Production',
  'openlayer': 'Evaluation, Observability & FinOps',
  'parsagon': 'Government & Public Administration',
  'plexe': 'AI App Builders & APIs',
  'promptless': 'Meetings, Documents & Collaboration',
  'proven-group': 'Retail & E-commerce Operations',
  'quantstruct': 'Coding, Build & Documentation',
  'reclaim-protocol': 'Legal, Compliance & Risk',
  'ressl-ai': 'Agent Frameworks & Orchestration',
  'rekursivai': 'AI Research & Reasoning Systems',
  'rima-ai': 'Finance, Accounting & Procurement',
  'rthm': 'Personal Health, Fitness & Wellness',
  'sagecare': 'Administration, RCM & Patient Access',
  'sanifu': 'General Workflow & Back Office',
  'seals-ai': 'Retail & E-commerce Operations',
  'secoda': 'Search, Research & Analytics',
  'senso': 'Marketing, Advertising & Growth',
  'snapmagic': 'Materials & Scientific Engineering',
  'sourcebot': 'Coding, Build & Documentation',
  'spate': 'Marketing, Advertising & Growth',
  'spur': 'Testing, Quality & App Security',
  'stillwind': 'Materials & Scientific Engineering',
  'storia-ai': 'Coding, Build & Documentation',
  'streamable': 'Media, Creator & Entertainment Operations',
  'synapse-semiconductor': 'AI Accelerators & Semiconductors',
  'tableflow': 'Search, Research & Analytics',
  'tempo-2': 'Content, Design & Media Production',
  'theneo': 'Coding, Build & Documentation',
  'torus': 'Materials & Scientific Engineering',
  'tracer': 'Training, Fine-tuning & Optimization',
  'trellis-ai': 'Administration, RCM & Patient Access',
  'tusk': 'Testing, Quality & App Security',
  'unbound': 'AI Security, Safety & Governance',
  'urbankisaan': 'Agriculture & Food Systems',
  'velos': 'General Workflow & Back Office',
  'vetnio': 'Administration, RCM & Patient Access',
  'vibe-kanban': 'Testing, Quality & App Security',
  'vibeflow': 'Marketing, Advertising & Growth',
  'vocality-health': 'Clinical Care, Diagnostics & Documentation',
  'void': 'Coding, Build & Documentation',
  'vly-ai-2': 'AI App Builders & APIs',
  'wattson-health': 'Administration, RCM & Patient Access',
  'wereno': 'Construction & Field Operations',
  'whitelab-genomics': 'Drug Discovery & Biological R&D',
  'wild-moose': 'DevOps, SRE & IT Operations',
  'zaz-os': 'General Workflow & Back Office',
  'zensors-inc': 'Manufacturing, Quality & Maintenance',
  'zeropath': 'Testing, Quality & App Security',
  'zudowork': 'Customer Support & Success',
};

function corpus(r) {
  return [r.industries.join(' | '), r.category, r.tagline, r.description, r.executiveSummary, r.customerProfile, r.productMechanics, r.keyWedge]
    .filter(Boolean).join(' \n ').toLowerCase();
}

function tags(r) { return new Set(r.industries.map((x) => x.toLowerCase())); }
function any(text, patterns) { return patterns.some((p) => p.test(text)); }
function tagHas(set, patterns) { return [...set].some((t) => patterns.some((p) => p.test(t))); }

const PHYSICAL = [/\brobots?\b/, /\brobotics\b/, /\bdrones?\b/, /\bunmanned\b/, /\bautonomous (?:vehicle|car|truck|ship|aircraft|drone|machine|robot)/, /\bmedical robotics?\b/, /\bsurgical robot/];
const INFRA_SPECIFIC = [/\bai infrastructure\b/, /\bllm (?:infrastructure|observability|evaluation|evals?|gateway|ops|security|monitoring|deployment|serving|inference)\b/, /\bmodel (?:serving|deployment|evaluation|monitoring|training|fine[- ]?tuning|inference|compression)\b/, /\btraining data\b/, /\bdata label(?:ing|ling)\b/, /\bvector database\b/, /\bretrieval augmented\b/, /\brag (?:stack|pipeline|infrastructure|framework)\b/, /\bagent (?:framework|orchestration|infrastructure|runtime|protocol|sdk)\b/, /\bfor (?:ai|ml|machine learning) (?:developers|engineers|teams)\b/, /\bgpu (?:cloud|infrastructure|compute|orchestration|cluster)\b/, /\binference (?:engine|platform|server|runtime|cloud)\b/];
const DEV_WORK = [/\bcoding (?:assistants?|agents?|copilots?)\b/, /\bcode(?:base)? (?:generation|review|search|documentation|migration|assistant|quality)\b/, /generated code/, /\bsoftware (?:engineer|engineering|development|testing|factories)\b/, /unit and integration tests/, /\bweb testing\b/, /\bdeveloper productivity\b/, /\bdevtools?\b/, /\bswe\b/, /\bdevops\b/, /\bsre\b/, /\bincident response\b/, /teams ship with ai/];
const CONSUMER = [/\bconsumer\b/, /\bpersonal assistant\b/, /\bfor individuals\b/, /\bcompanionship\b/, /\bdating\b/, /\bpersonal finance\b/, /\bhomework\b/, /\bstudents?\b/, /\bfitness\b/, /\bwellness\b/];
const B2B = [/\bb2b\b/, /\benterprise\b/, /\bsaas\b/, /\bfor (?:businesses|companies|teams|enterprises)\b/];
const VERTICAL = [/\bhealth(?:care| tech)?\b/, /\bmedicine\b/, /\bmedical\b/, /\bclinical\b/, /\bbiotech\b/, /\bpharma/, /\bfintech\b/, /\binsur/, /\bbanking\b/, /\blending\b/, /\bmanufactur/, /\bindustrial\b/, /\benergy\b/, /\bclimate\b/, /\bagricultur/, /\bconstruction\b/, /\barchitecture\b/, /\bcivil engineering\b/, /\bhome services\b/, /\breal estate\b/, /\blogistics\b/, /\bsupply chain\b/, /\bautomotive\b/, /\btransportation\b/, /\bmobility\b/, /\bretail\b/, /\bin-store\b/, /\be-?commerce\b/, /\brestaurant\b/, /\bhospitality\b/, /\btravel\b/, /\bgovtech\b/, /\bdefen[sc]e\b/, /\baerospace\b/, /\beducation\b/, /\bteacher\b/, /\belearning\b/, /\bmedia\b/, /\bcultural institutions?\b/, /\bgaming\b/, /\bsports tech\b/];
const CORP_FINANCE = [/\baccounts? payable\b/, /\baccounts? receivable\b/, /\baccountants?\b/, /\baccounting\b/, /\bbookkeep/, /\bfp&a\b/, /\bprocurement\b/, /\bspend management\b/, /\bcfo\b/, /\bfinance team/];

function choosePrimary(r) {
  const t = tags(r);
  const headline = [r.industries.join(' | '), r.category, r.tagline].filter(Boolean).join(' ').toLowerCase();
  const core = [headline, r.description, r.executiveSummary].filter(Boolean).join(' ').toLowerCase();
  let embodied = 0, infra = 0, consumer = 0, vertical = 0, horizontal = 0;

  const physicalTag = tagHas(t, [/^robotics$/, /^drones$/, /^autonomous vehicles$/, /^medical robotics$/, /^food service robots/]);
  const physicalHeadline = any(headline, PHYSICAL);
  if (physicalTag) embodied += 16;
  if (physicalHeadline) embodied += 12;
  if (tagHas(t, [/^hardware$/, /^hard tech$/]) && physicalHeadline) embodied += 3;

  const infraTag = tagHas(t, [/^developer tools$/, /^infrastructure$/, /^data engineering$/, /^data labeling$/, /^aiops$/, /^cloud computing$/, /^semiconductors$/]);
  if (infraTag) infra += 8;
  if (tagHas(t, [/^open source$/, /^api$/, /^machine learning$/, /^deep learning$/, /^reinforcement learning$/])) infra += 2;
  if (any(headline, INFRA_SPECIFIC) || any(core, [/search (?:api|engine).*llm/, /making ai run/, /ml (?:service|deployment|infrastructure)/, /open-source frontier models/, /hardware-agnostic ai inference/, /ai cost management/, /simulation.*evaluation.*ai agents/, /infrastructure tools.*customize/, /integration management layer for ai/, /api for llm tool use/, /voice (?:ai )?translation for developers/, /voice ai for developers/, /frontier labs build better models/, /compute substrate for ai agents/, /browser agents/, /long-horizon rl environments/, /platform.*build ai agent workflows/, /platform for ai governance/, /foundation model for physics/, /payment infrastructure for machines/, /brain cells.*ai compute/, /quantitative forecasting models/])) infra += 13;
  if (any(headline, DEV_WORK)) { horizontal += 18; infra -= 3; }

  const consumerTag = tagHas(t, [/^consumer$/, /^social$/, /^personal finance$/, /^gaming$/, /^health & wellness$/]);
  if (consumerTag) consumer += 12;
  if (any(headline, CONSUMER)) consumer += 5;
  if (tagHas(t, [/^b2b$/, /^enterprise$/, /^enterprise software$/])) consumer -= 4;

  const verticalTag = tagHas(t, [/health/, /medical/, /biotech/, /fintech/, /^finance$/, /insur/, /manufactur/, /industrial/, /energy/, /climate/, /agricultur/, /construction/, /real estate/, /logistics/, /supply chain/, /automotive/, /retail/, /e-?commerce/, /restaurant/, /hospitality/, /travel/, /govtech/, /defen[sc]e/, /aerospace/, /education/, /gaming/, /media/, /sports tech/]);
  if (verticalTag) vertical += 11;
  if (any(headline, VERTICAL)) vertical += 7;

  const horizontalTag = tagHas(t, [/^b2b$/, /^saas$/, /^enterprise$/, /^enterprise software$/, /^workflow automation$/, /^sales$/, /^marketing$/, /^customer support$/, /^customer service$/, /^hr tech$/, /^productivity$/, /^legaltech$/, /^security$/, /^cybersecurity$/, /^analytics$/]);
  if (horizontalTag) horizontal += 7;
  if (any(headline, B2B)) horizontal += 3;

  if (any(headline, CORP_FINANCE) || any(headline, [/\bcollections?\b/, /commercial insurance brokerage/, /insurance brokerage for frontier tech/])) { horizontal += 15; vertical -= 5; }
  if (tagHas(t, [/^legal$/, /^legaltech$/, /^hr tech$/, /^sales$/, /^marketing$/, /^customer support$/, /^customer service$/, /^productivity$/])) horizontal += 10;
  if (any(headline, [/\b(?:sales|marketing|customer support|customer service|recruiting|hiring|legal|contract|accounting|bookkeeping)\b/])) horizontal += 6;
  if (any(headline, [/insecure code/, /unit and integration tests/, /qa agents?/, /mobile testing/, /web and mobile/, /root cause analysis/, /spreadsheets?/, /business intelligence/, /data analysis/, /decision-making/, /scattered data/, /video editor/, /media manager/, /customer-facing docs/, /design and build great interfaces/, /designers?/, /marketers?/, /back-office work/, /collaborative workspace for humans and agents/])) horizontal += 16;

  if (infraTag && !verticalTag && !any(headline, DEV_WORK) && !any(headline, [/\b(?:sales|marketing|support|recruiting|legal|accounting|procurement|architect|civil engineering|product recommendations?|checkout)\b/])) infra += 6;

  // Domain specificity wins over generic technical tags when the headline itself names the industry workflow.
  if (any(headline, [/construction drawing/, /architecture|architects?/, /civil engineering/, /home services/, /automotive operations/, /energy infrastructure/, /mining companies/, /veterinarians?/, /medicine/, /healthcare/, /medical/, /microscopy/, /pharma/, /food product quality/, /teacher|grading/, /institutional investors?/, /quantitative trad/, /physics engine/, /weather model/, /in-store/, /product recommendations?/, /self-checkout/, /medication access/, /home care agency/, /cultural institutions?/, /cpg brands?/, /electrical engineering/, /electronics design/])) vertical += 12;
  if (any(headline, [/electronics design/])) vertical += 15;
  if (any(headline, [/commercial insurance brokerage/, /insurance brokerage for frontier tech/])) { embodied -= 20; horizontal -= 15; vertical += 25; }
  if (any(headline, [/data layer for physical ai/, /training data.*(?:robot|physical ai)/, /robotic training data/, /real-world.*(?:training )?data.*(?:robot|embodied ai)/, /evals? for robot/, /evaluating (?:robots|humanoids)/, /apis? for.*physical ai data/, /development platform for robotics/, /software tool for designing robots/, /enablement layer for physical ai/, /industrial data layer for robotics/, /foundation models.*cad/])) { embodied -= 20; infra += 24; }
  if (any(headline, [/planning and optimi[sz]ation for manufacturers/, /orchestration for physical r&d testing/, /remote operations center for hardware fleets/, /inspection software for renewable/])) { embodied -= 20; vertical += 22; }
  if (any(headline, [/infrastructure for physical world ai agents/])) infra += 24;
  if (any(headline, [/ai content manager.*company/, /platform for software factories/])) { consumer -= 15; horizontal += 22; }
  if (any(headline, [/high precision ai weather models/])) { consumer -= 20; vertical += 25; }
  if (any(headline, [/ai agents? for collections/])) { infra -= 20; horizontal += 25; }
  if (any(headline, [/quantitative trad|trade your instinct/])) { infra -= 10; vertical += 25; }
  if (any(headline, [/medical language translation/])) { consumer -= 15; vertical += 22; }
  if (any(headline, [/phone finally has someone to run it/, /ai butler/, /speaking coach/, /personal cloud/, /mobile wallet/, /visual ai shopping/])) consumer += 20;

  const scoreMap = { 'Enabling AI': infra, 'Horizontal Work': horizontal, 'Vertical Intelligence': vertical, 'Personal AI': consumer, 'Embodied AI': embodied };
  let primary;
  if (embodied >= 12 && embodied >= Math.max(infra, vertical, horizontal) - 2) primary = 'Embodied AI';
  else if (consumerTag && consumer > 0 && !tagHas(t, [/^b2b$/, /^enterprise$/, /^enterprise software$/])) primary = 'Personal AI';
  else if (consumer >= 9 && consumer >= Math.max(vertical, horizontal) - 1) primary = 'Personal AI';
  else if (any(headline, DEV_WORK) && horizontal >= infra - 2) primary = 'Horizontal Work';
  else if (infra >= 10 && infra >= Math.max(vertical, horizontal) - 1) primary = 'Enabling AI';
  else if (vertical >= horizontal + 1) primary = 'Vertical Intelligence';
  else if (horizontal > 0) primary = 'Horizontal Work';
  else if (consumer > 0) primary = 'Personal AI';
  else if (infra > 0) primary = 'Enabling AI';
  else primary = 'Horizontal Work';
  if (CURATED_LEAF[r.slug]) primary = leafMeta.get(CURATED_LEAF[r.slug]).primary;
  const ranked = Object.entries(scoreMap).sort((a, b) => b[1] - a[1]);
  return { primary, scores: scoreMap, primaryMargin: scoreMap[primary] - (ranked.find(([k]) => k !== primary)?.[1] || 0) };
}

const RULES = {
  'Enabling AI': [
    ['AI Accelerators & Semiconductors', [/semiconductor/, /silicon/, /chip design/, /accelerator/, /asic/, /fpga/, /interconnect/, /wafer/]],
    ['Cloud, GPU & Distributed Compute', [/gpu cloud/, /gpu infrastructure/, /cloud comput/, /distributed (?:training|compute)/, /compute cluster/, /workload schedul/, /kubernetes.*(?:ai|ml)/]],
    ['Edge & Specialized Compute', [/edge ai/, /on-device/, /embedded ai/, /specialized compute/, /biological comput/, /brain cells.*compute/, /neuromorphic/, /low-power.*ai/, /low-latency ai engine.*(?:mobile|wearable)/]],
    ['Foundation & Domain Models', [/foundation model/, /forecasting models?/, /frontier models?/, /large language model/, /language model provider/, /multimodal model/, /world model/, /speech model/, /translation models?/, /domain[- ]specific model/, /generative model/]],
    ['Training, Fine-tuning & Optimization', [/fine[- ]?tun/, /model train/, /reinforcement learning/, /rlhf/, /distill/, /quantiz/, /model optimiz/, /continuous learning/, /post-training/, /making ai run fast/, /model compilation/]],
    ['AI Research & Reasoning Systems', [/ai research/, /reasoning/, /research lab/, /general intelligence/, /agi\b/, /machine intelligence/, /alignment research/]],
    ['Data Acquisition & Labeling', [/data label/, /annotation/, /human feedback/, /crowdsourc/, /data collection/, /real-world data.*embodied/, /training data/, /expert data/, /robotic training data/]],
    ['Synthetic & Multimodal Data', [/synthetic data/, /data generation/, /simulation data/, /multimodal data/, /speech data/, /video data/, /data augmentation/]],
    ['Retrieval, Memory & Knowledge', [/vector (?:database|search|store)/, /retrieval/, /\brag\b/, /knowledge graph/, /knowledge base/, /agent memory/, /semantic search/, /context layer/, /web search/, /search & connectors? for agents?/, /search.*llms?/, /search (?:api|engine).*llms?/]],
    ['Data Pipelines & Transformation', [/data pipeline/, /data engineering/, /\betl\b/, /data integration/, /data transformation/, /unstructured data/, /data operations/, /data ingestion/]],
    ['Agent Frameworks & Orchestration', [/agent framework/, /agent orchestrat/, /multi-agent/, /agent runtime/, /agent protocol/, /mcp server/, /agent infrastructure/, /build.*agents/]],
    ['AI App Builders & APIs', [/ai app builder/, /build ai apps/, /no-code.*ai/, /low-code.*ai/, /ai api/, /sdk.*ai/, /developer platform/, /api for.*(?:ai|voice|vision)/, /payment infrastructure for ai agents/, /llm api/]],
    ['Browser & Computer-Use Infrastructure', [/browser (?:use|agent|automation)/, /computer use/, /web agent/, /desktop agent infrastructure/, /remote browser/, /headless browser/]],
    ['Inference, Serving & MLOps', [/model serving/, /inference/, /deployment/, /mlops/, /model hosting/, /gpu orchestrat/, /production ml/, /model runtime/, /ml services?/, /hardware-agnostic ai/]],
    ['Evaluation, Observability & FinOps', [/\bevals?\b/, /evaluation/, /observability/, /monitor/, /improve.*ai agents/, /tracing/, /benchmark/, /red team.*model/, /llmops/, /ai cost/, /finops/]],
    ['AI Security, Safety & Governance', [/ai security/, /model security/, /prompt injection/, /guardrails?/, /ai safety/, /ai governance/, /platform for ai governance/, /responsible ai/, /red team/, /model risk/, /llm security/]],
  ],
  'Horizontal Work': [
    ['Coding, Build & Documentation', [/coding/, /code generation/, /code review/, /codebase/, /software engineer/, /developer productivity/, /programming/, /\bswe\b/, /devtools?/, /documentation/, /api docs/, /frontend/, /web development/, /ship with ai/, /full-stack apps/]],
    ['Testing, Quality & App Security', [/software test/, /qa\b/, /quality assurance/, /test automation/, /bug/, /application security/, /code security/, /vulnerabilit/, /devsecops/, /penetration test/]],
    ['DevOps, SRE & IT Operations', [/devops/, /sre\b/, /incident/, /it operations/, /it support/, /helpdesk/, /cloud operations/, /observability/, /on-call/, /infrastructure management/]],
    ['Sales & Prospecting', [/sales/, /sdr\b/, /prospect/, /lead generation/, /sales intelligence/, /sales enablement/, /crm\b/, /revenue intelligence/, /deal desk/]],
    ['Marketing, Advertising & Growth', [/marketing/, /advertis/, /seo\b/, /\bgeo\b/, /growth/, /brand/, /campaign/, /influencer/, /demand generation/, /content marketing/]],
    ['Customer Support & Success', [/customer support/, /customer service/, /customer success/, /contact center/, /call center/, /support agent/, /customer feedback/, /reviews?/, /onboarding/]],
    ['Search, Research & Analytics', [/enterprise search/, /people search/, /business intelligence/, /analytics/, /data analys/, /research/, /insights/, /market intelligence/, /decision support/, /data visualization/]],
    ['Meetings, Documents & Collaboration', [/meeting/, /notes?/, /document/, /email/, /inbox/, /calendar/, /collaborat/, /knowledge work/, /project management/, /workspace/, /presentation/]],
    ['Content, Design & Media Production', [/content creat/, /media manager/, /video editor/, /video generat/, /dream video/, /baby photos/, /image generat/, /audio generat/, /voice generat/, /design/, /creative/, /copywriting/, /writing/, /media production/, /3d generat/, /interfaces/]],
    ['Finance, Accounting & Procurement', [/accounting/, /bookkeep/, /accounts? payable/, /accounts? receivable/, /fp&a/, /finance team/, /financial planning/, /procurement/, /spend management/, /invoice/, /tax/, /audit/, /\bcollections?\b/, /revenue recovery/]],
    ['Legal, Compliance & Risk', [/legal/, /contract/, /compliance/, /regulatory/, /risk management/, /paralegal/, /litigation/, /patent/, /privacy/, /trust & safety/]],
    ['HR, Recruiting & Workforce', [/recruit/, /hiring/, /human resources/, /hr tech/, /talent/, /interview/, /employee/, /workforce/, /payroll/, /people ops/]],
    ['General Workflow & Back Office', [/workflow automation/, /back office/, /operations/, /process automation/, /rpa\b/, /robotic process automation/, /administrative/, /data entry/, /office automation/, /no-code automation/]],
    ['Enterprise Agents & AI Coworkers', [/ai coworker/, /ai employee/, /digital worker/, /enterprise agent/, /general-purpose agent/, /ai workforce/, /autonomous agent/, /ai teammate/]],
  ],
  'Vertical Intelligence': [
    ['Clinical Care, Diagnostics & Documentation', [/clinical/, /medicine/, /nerve data/, /diagnos/, /medical imaging/, /radiolog/, /patholog/, /patient care/, /disease/, /heart/, /physician/, /doctor/, /nurs/, /therapy|therapist/, /medical information/, /healthcare information/, /medical scribe/, /clinical documentation/, /surgery/, /veterinar/, /vet scribe/, /home care/]],
    ['Administration, RCM & Patient Access', [/revenue cycle/, /medical billing/, /patient access/, /prior authorization/, /healthcare administration/, /healthcare operations/, /hospital operations/, /primary healthcare operations/, /workforce management.*health/, /hospital workforce/, /scheduling/, /appointment/, /intake/, /paperwork.*drugs?/, /claims?/, /patient engagement/, /health insurance/, /care coordination/, /voice and sms agents for healthcare/, /healthcare voice/, /health systems?/, /medical groups?/]],
    ['Drug Discovery & Biological R&D', [/drug discovery/, /therapeutic/, /protein/, /genom/, /biotech/, /biology/, /molecule/, /bioinformatics/, /clinical research/, /medical research/]],
    ['Labs, Trials & Biomanufacturing', [/laborator/, /microscopy/, /lab automation/, /clinical trial/, /pharma drug launches?/, /biomanufactur/, /drug manufactur/, /gmp\b/, /quality management.*(?:pharma|life science)/]],
    ['Banking, Lending, Payments & Investing', [/fintech/, /financial services/, /financial data science/, /banking/, /lending/, /loan/, /credit/, /payments?/, /wealth/, /invest/, /institutional investors?/, /capital markets?/, /quantitative/, /trading/, /mortgage/, /financial adviser/]],
    ['Insurance Distribution & Operations', [/insurance/, /insurtech/, /underwrit/, /policy/, /broker/, /claims?/, /actuar/]],
    ['Fraud, Identity & Financial Compliance', [/fraud/, /aml\b/, /kyc\b/, /identity verif/, /financial crime/, /regtech/, /transaction monitoring/, /bank compliance/]],
    ['Manufacturing, Quality & Maintenance', [/manufactur/, /factory/, /production line/, /industrial/, /quality control/, /predictive maintenance/, /machine shop/, /plant operations/, /physical world/]],
    ['Energy, Climate & Utilities', [/energy/, /climate/, /solar/, /battery/, /grid\b/, /utilities?/, /carbon/, /emissions?/, /renewable/, /oil and gas/, /mining/]],
    ['Agriculture & Food Systems', [/agricultur/, /farming/, /crop/, /livestock/, /farm/, /food tech/, /food supply/, /aquaculture/]],
    ['Materials & Scientific Engineering', [/materials? discover/, /chemistry/, /chemical/, /simulation/, /r&d testing/, /computational science/, /engineering design/, /scientific/, /semiconductor design/, /cad\b/, /physics/, /mechanical engineer/, /electrical engineering/]],
    ['Construction & Field Operations', [/construction/, /contractor/, /jobsite/, /estimating/, /building project/, /field service/, /home services/, /booking services/]],
    ['Real Estate, Architecture & Property', [/real estate/, /property/, /proptech/, /architecture/, /architects?/, /civil engineering/, /building management/, /leasing/, /homebuy/, /housing/]],
    ['Logistics, Supply Chain & Fleet', [/logistics/, /supply chain/, /freight/, /warehouse/, /fleet/, /shipping/, /delivery/, /routing/, /inventory/]],
    ['Automotive & Mobility Services', [/automotive/, /automotive operations/, /car dealer/, /vehicle service/, /mobility/, /transportation/, /car rental/]],
    ['Retail & E-commerce Operations', [/retail/, /in-store/, /e-?commerce/, /merchandis/, /catalog/, /pricing/, /marketplace/, /shopping platform/, /consumer brand/]],
    ['Restaurants, Hospitality & Travel', [/restaurant/, /hospitality/, /hotel/, /travel/, /food service/, /reservation/, /tourism/, /venue/]],
    ['Government & Public Administration', [/govtech/, /government/, /public sector/, /permitting/, /civic/, /public administration/, /policy/, /benefits administration/]],
    ['Defense, Aerospace & Public Safety', [/defen[sc]e/, /aerospace/, /satellite/, /space tech/, /public safety/, /police/, /law enforcement/, /emergency response/, /intelligence community/]],
    ['Institutional Learning & Teaching', [/education/, /edtech/, /teacher/, /school/, /curriculum/, /classroom/, /assessment/, /grading/, /university/, /campus/]],
    ['Workforce & Skills Training', [/workforce training/, /employee training/, /skills training/, /coaching/, /simulation training/, /learning and development/, /l&d\b/]],
    ['Media, Creator & Entertainment Operations', [/media/, /media asset management/, /cultural institutions?/, /libraries?/, /creator economy/, /entertainment/, /music industr/, /film/, /studio/, /publishing/, /rights management/, /podcast/]],
    ['Gaming & Sports Industry Tools', [/gaming/, /game develop/, /game studio/, /esports/, /sports tech/, /athlete/, /sports analytics/]],
  ],
  'Personal AI': [
    ['Personal Assistants & Search', [/personal assistant/, /ai assistant/, /consumer search/, /answer engine/, /personal knowledge/, /everyday/, /life assistant/, /consumer ai/, /research agents?/, /agentic browser/, /personal cloud/, /smart glasses/, /context.*understanding/]],
    ['Personal Creation & Productivity', [/create/, /ideas? into physical products/, /app builder/, /chrome plugins?/, /word editor/, /writing/, /image/, /video/, /music/, /design/, /photo/, /productivity/, /notes?/, /personal website/, /prosumer/]],
    ['Learning, Tutoring & Career', [/learn/, /education/, /tutor/, /student/, /study/, /homework/, /language learning/, /speaking coach/, /career/, /jobs?/, /job search/, /interview prep/]],
    ['Personal Health, Fitness & Wellness', [/health/, /fitness/, /wellness/, /mental health/, /therapy/, /nutrition/, /sleep/, /meditation/, /symptom/, /caregiver/]],
    ['Social, Companionship & Communication', [/social/, /companion/, /friend/, /dating/, /relationship/, /community/, /chat/, /communication/, /avatar/, /identity/]],
    ['Games & Entertainment', [/game/, /gaming/, /entertainment/, /story/, /character/, /interactive fiction/, /meme/, /fan/]],
    ['Personal Finance, Shopping & Home', [/personal finance/, /mobile wallet/, /apple pay/, /budget/, /consumer finance/, /shopping/, /sell online/, /travel/, /home/, /personal insurance/, /real estate/, /food/, /lifestyle/]],
  ],
  'Embodied AI': [
    ['General Robotics & Enabling Hardware', [/robot foundation/, /robotics platform/, /robot intelligence/, /robot operating/, /tactile/, /actuator/, /sensor/, /gripper/, /humanoid/, /general-purpose robot/, /general autonomy/, /ai-native robotics/, /robot developer/, /robot brains?/]],
    ['Industrial, Warehouse & Field Robots', [/industrial robot/, /warehouse robot/, /manufacturing robot/, /factory automation/, /agricultural robot/, /field robot/, /physical businesses/, /inspection.*data centers?/, /maintenance.*data centers?/, /inspection robot/, /construction robot/, /food service robot/, /picking robot/, /mushroom farms?/, /underwater robotic/, /autonomous manufacturing/, /physical labor/, /robot arms?/, /robots? for manufacturing/, /factories/]],
    ['Vehicles, Drones & Navigation', [/autonomous vehicle/, /self-driving/, /drone/, /uav\b/, /autonomous delivery/, /delivery robot/, /underwater robotic vehicles?/, /air transportation/, /navigation/, /autonomous truck/, /autonomous ship/, /industrial vehicles?/, /mobility robot/]],
    ['Medical, Surgical & Care Robots', [/medical robot/, /surgical/, /tooth cutting/, /dentists?.*robot/, /robotic surgery/, /care robot/, /rehabilitation robot/, /medical robotics/]],
    ['Defense, Aerospace & Space Systems', [/defen[sc]e/, /aerospace/, /space/, /satellite/, /counter-uas/, /weapon/, /military/, /unmanned/]],
    ['Home & Consumer Robots', [/home robot/, /consumer robot/, /domestic robot/, /household robot/, /chores/, /robot companion/, /personal ai robots?/, /personal robot/, /delightful robots/]],
  ],
};

const FALLBACKS = {
  'Enabling AI': 'AI App Builders & APIs',
  'Horizontal Work': 'General Workflow & Back Office',
  'Vertical Intelligence': 'Manufacturing, Quality & Maintenance',
  'Personal AI': 'Personal Assistants & Search',
  'Embodied AI': 'General Robotics & Enabling Hardware',
};

function scoreRules(r, primary) {
  const parts = [
    { text: r.industries.join(' | ').toLowerCase(), weight: 5 },
    { text: (r.category || '').toLowerCase(), weight: 5 },
    { text: (r.tagline || '').toLowerCase(), weight: 4 },
    { text: (r.description || '').toLowerCase(), weight: 3 },
    { text: (r.executiveSummary || '').toLowerCase(), weight: 2 },
  ];
  const scored = RULES[primary].map(([leaf, patterns], idx) => {
    let score = 0;
    const matched = [];
    for (const p of patterns) {
      let hit = false;
      for (const part of parts) if (p.test(part.text)) { score += part.weight; hit = true; }
      if (hit) matched.push(String(p).replace(/^\//, '').replace(/\/[a-z]*$/, ''));
    }
    return { leaf, score, matched, idx };
  });
  const t = tags(r);
  const headline = [r.industries.join(' | '), r.category, r.tagline].filter(Boolean).join(' ').toLowerCase();
  const add = (leaf, amount) => { const row = scored.find((x) => x.leaf === leaf); if (row) row.score += amount; };
  if (primary === 'Personal AI') {
    if (tagHas(t, [/health/, /wellness/, /fitness/, /mental health/]) || any(headline, [/heart disease/, /glucose/, /complex illness/, /medical/])) add('Personal Health, Fitness & Wellness', 24);
    if (tagHas(t, [/education/, /elearning/])) add('Learning, Tutoring & Career', 22);
    if (tagHas(t, [/gaming/, /entertainment/])) add('Games & Entertainment', 22);
    if (tagHas(t, [/^social$/, /social media/])) add('Social, Companionship & Communication', 22);
    if (tagHas(t, [/personal finance/, /consumer finance/]) || any(headline, [/shopping/, /wallet/, /mortgage/, /travel/])) add('Personal Finance, Shopping & Home', 22);
  } else if (primary === 'Vertical Intelligence') {
    if (tagHas(t, [/health/, /medical/])) add('Clinical Care, Diagnostics & Documentation', 10);
    if (any(headline, [/operations/, /administration/, /billing/, /access/, /workforce/, /scheduling/, /claims?/, /paperwork/])) add('Administration, RCM & Patient Access', 18);
    if (tagHas(t, [/biotech/, /synthetic biology/, /genomics/])) add('Drug Discovery & Biological R&D', 22);
    if (tagHas(t, [/fintech/, /^finance$/, /payments/, /investing/, /banking/])) add('Banking, Lending, Payments & Investing', 20);
    if (tagHas(t, [/insurance/])) add('Insurance Distribution & Operations', 24);
    if (tagHas(t, [/compliance/, /regtech/]) && tagHas(t, [/fintech/, /^finance$/, /payments/, /insurance/])) add('Fraud, Identity & Financial Compliance', 20);
    if (tagHas(t, [/manufactur/, /industrial/])) add('Manufacturing, Quality & Maintenance', 22);
    if (tagHas(t, [/energy/, /climate/, /renewable/, /mining/])) add('Energy, Climate & Utilities', 22);
    if (tagHas(t, [/agricultur/, /food tech/])) add('Agriculture & Food Systems', 22);
    if (tagHas(t, [/construction/])) add('Construction & Field Operations', 22);
    if (tagHas(t, [/real estate/, /proptech/]) || any(headline, [/architect/, /property/])) add('Real Estate, Architecture & Property', 22);
    if (tagHas(t, [/logistics/, /supply chain/, /fleet/])) add('Logistics, Supply Chain & Fleet', 22);
    if (tagHas(t, [/automotive/, /transportation/])) add('Automotive & Mobility Services', 22);
    if (tagHas(t, [/retail/, /e-?commerce/])) add('Retail & E-commerce Operations', 22);
    if (tagHas(t, [/restaurant/, /hospitality/, /travel/])) add('Restaurants, Hospitality & Travel', 22);
    if (tagHas(t, [/govtech/])) add('Government & Public Administration', 22);
    if (tagHas(t, [/defen[sc]e/, /aerospace/])) add('Defense, Aerospace & Public Safety', 22);
    if (tagHas(t, [/education/, /elearning/])) add('Institutional Learning & Teaching', 22);
    if (tagHas(t, [/media/, /creator economy/, /entertainment/])) add('Media, Creator & Entertainment Operations', 20);
    if (tagHas(t, [/gaming/, /sports tech/])) add('Gaming & Sports Industry Tools', 22);
  } else if (primary === 'Enabling AI') {
    if (tagHas(t, [/semiconductors/])) add('AI Accelerators & Semiconductors', 26);
    if (tagHas(t, [/cloud computing/])) add('Cloud, GPU & Distributed Compute', 22);
    if (tagHas(t, [/data labeling/])) add('Data Acquisition & Labeling', 24);
    if (tagHas(t, [/data engineering/])) add('Data Pipelines & Transformation', 18);
    if (tagHas(t, [/aiops/])) add('Evaluation, Observability & FinOps', 12);
    if (tagHas(t, [/reinforcement learning/])) add('Training, Fine-tuning & Optimization', 18);
  } else if (primary === 'Horizontal Work') {
    if (tagHas(t, [/^sales$/, /sales enablement/])) add('Sales & Prospecting', 24);
    if (tagHas(t, [/^marketing$/, /advertising/])) add('Marketing, Advertising & Growth', 24);
    if (tagHas(t, [/customer support/, /customer service/, /customer success/])) add('Customer Support & Success', 24);
    if (tagHas(t, [/analytics/, /data visualization/, /market research/])) add('Search, Research & Analytics', 18);
    if (tagHas(t, [/documents/, /collaboration/, /productivity/])) add('Meetings, Documents & Collaboration', 14);
    if (tagHas(t, [/design tools/, /^design$/, /video/])) add('Content, Design & Media Production', 16);
    if (tagHas(t, [/legal/, /compliance/, /trust & safety/])) add('Legal, Compliance & Risk', 22);
    if (tagHas(t, [/hr tech/, /recruiting/])) add('HR, Recruiting & Workforce', 22);
    if (tagHas(t, [/security/, /cybersecurity/])) add('Testing, Quality & App Security', 18);
    if (tagHas(t, [/devops/])) add('DevOps, SRE & IT Operations', 18);
  } else if (primary === 'Embodied AI') {
    if (any(headline, [/surgical|tooth cutting|medical robotics?/])) add('Medical, Surgical & Care Robots', 30);
    if (any(headline, [/drone|autonomous (?:vehicle|truck|delivery)|air transportation|industrial vehicle|underwater robotic/])) add('Vehicles, Drones & Navigation', 28);
    if (any(headline, [/defen[sc]e|military|counter-uas|strike systems/])) add('Defense, Aerospace & Space Systems', 28);
    if (any(headline, [/home|chores|personal ai robots?|consumer robot/])) add('Home & Consumer Robots', 26);
    if (any(headline, [/warehouse|factory|manufactur|industrial|inspection|maintenance|physical labor|lab automation|fulfillment|food & beverage/])) add('Industrial, Warehouse & Field Robots', 24);
  }
  if (CURATED_LEAF[r.slug]) {
    const target = scored.find((x) => x.leaf === CURATED_LEAF[r.slug]);
    if (target) target.score = Math.max(...scored.map((x) => x.score)) + 12;
  }
  scored.sort((a, b) => b.score - a.score || a.idx - b.idx);
  if (!scored[0] || scored[0].score === 0) {
    const fallback = FALLBACKS[primary];
    const f = scored.find((x) => x.leaf === fallback);
    if (f) f.score = 1;
    scored.sort((a, b) => b.score - a.score || a.idx - b.idx);
  }
  return scored;
}

function cleanSnippet(text) {
  let s = String(text || '').replace(/\s+/g, ' ').trim();
  if (!s) return '';
  const sentence = s.match(/^(.{20,220}?[.!?])(?:\s|$)/);
  s = sentence ? sentence[1] : s.slice(0, 180);
  return s.replace(/^[-–—\s]+|["“”]+/g, '').trim();
}

const assignments = profiles.map((r) => {
  const p = choosePrimary(r);
  const ranked = scoreRules(r, p.primary);
  const winner = ranked[0];
  const second = ranked[1];
  const meta = leafMeta.get(winner.leaf);
  const leafMargin = winner.score - (second?.score || 0);
  const evidenceQuality = (r.tagline ? 0.01 : 0) + (r.description ? 0.01 : 0) + (r.executiveSummary || r.customerProfile ? 0.01 : 0);
  let confidence = 0.54 + Math.min(0.18, winner.score / 200) + Math.min(0.08, Math.max(0, leafMargin) / 150) + evidenceQuality;
  if (p.primaryMargin < 0) confidence -= 0.07;
  else if (p.primaryMargin < 3) confidence -= 0.03;
  if (winner.score <= 1) confidence = Math.min(confidence, 0.58);
  confidence = Math.max(0.50, Math.min(0.90, confidence));
  const snippet = cleanSnippet(r.tagline || r.description || r.executiveSummary) || 'Public positioning is sparse';
  const altPrimary = Object.entries(p.scores).filter(([name]) => name !== p.primary).sort((a, b) => b[1] - a[1])[0];
  let adjacentMeta = second ? leafMeta.get(second.leaf) : null;
  if (altPrimary && altPrimary[1] > 0 && altPrimary[1] >= (p.scores[p.primary] || 0) - 3) {
    adjacentMeta = leafMeta.get(scoreRules(r, altPrimary[0])[0].leaf);
  }
  const adjacent = adjacentMeta ? `${adjacentMeta.primary} > ${adjacentMeta.secondary} > ${adjacentMeta.tertiary}` : '';
  const rationale = `“${snippet}” Core deliverable maps to ${winner.leaf}${adjacentMeta ? `; ${adjacentMeta.tertiary} is the nearest adjacency` : ''}.`;
  return {
    slug: r.slug,
    company_name: r.name,
    primary_segment: meta.primary,
    secondary_segment: meta.secondary,
    tertiary_segment: meta.tertiary,
    cluster_path: `${meta.primary} > ${meta.secondary} > ${meta.tertiary}`,
    confidence: Number(confidence.toFixed(2)),
    short_rationale: rationale,
    adjacent_cluster: adjacent,
    evidence_tagline: r.tagline,
    yc_industries: r.industries.join(', '),
    batch: r.batch,
    status: r.status,
    country: r.country,
    _primary_scores: p.scores,
    _leaf_score: winner.score,
    _leaf_margin: leafMargin,
  };
});

function groupStats(levels) {
  const map = new Map();
  for (const a of assignments) {
    const key = levels.map((x) => a[x]).join(' > ');
    map.set(key, (map.get(key) || 0) + 1);
  }
  return [...map.entries()].map(([pathName, count]) => ({
    path: pathName,
    count,
    share: count / assignments.length,
    density_signal: count / assignments.length >= 0.06 ? 'Very crowded' : count / assignments.length >= 0.03 ? 'Crowded' : count / assignments.length >= 0.01 ? 'Established' : count / assignments.length >= 0.004 ? 'Emerging / niche' : 'Sparse',
  })).sort((a, b) => b.count - a.count || a.path.localeCompare(b.path));
}

const stats = {
  primary: groupStats(['primary_segment']),
  secondary: groupStats(['primary_segment', 'secondary_segment']),
  tertiary: groupStats(['primary_segment', 'secondary_segment', 'tertiary_segment']),
};

const candidateAxes = [
  {
    axis: 'Technical stack layer',
    structure: 'Compute → models → data → orchestration → deployment → applications.',
    why_it_works: 'Strong for builder economics, technical dependencies, and the  developer-tool-heavy portion of the corpus.',
    where_it_fails: 'Most companies sell outcomes rather than layers; a healthcare agent and a sales agent can use the same stack while competing in unrelated markets.',
  },
  {
    axis: 'Customer and market locus (chosen)',
    structure: 'Enabling AI → horizontal work → vertical intelligence → personal AI → embodied AI.',
    why_it_works: 'Best matches buyer, budget, distribution, regulatory burden, data advantage, and product substitutability—the dimensions that define real market competition.',
    where_it_fails: 'Multi-product platforms and vertical infrastructure span loci; they require a best-home rule and an explicit adjacency.',
  },
  {
    axis: 'Workflow or job-to-be-done',
    structure: 'Create → search/analyze → decide → communicate → transact → act.',
    why_it_works: 'Captures user behavior and autonomy depth; useful for comparing agents with copilots.',
    where_it_fails: 'The same workflow appears in every industry, masking distribution and domain moats; broad agents traverse several stages.',
  },
  {
    axis: 'Autonomy and interaction mode',
    structure: 'Insight → copilot → workflow agent → autonomous service → physical autonomy.',
    why_it_works: 'Explains product ambition, trust requirements, and human-in-the-loop design.',
    where_it_fails: 'Autonomy is a product attribute, not a stable market: vendors move along it rapidly and still sell to different buyers.',
  },
];

const boundaries = [
  {
    primary: 'Enabling AI',
    included: 'Products whose direct buyer is building or operating AI: compute, models, data, agent tooling, deployment, evaluation, and AI-specific controls.',
    excluded: 'Generic software-development tools and finished business applications, even when powered by LLMs.',
    fuzzy_edges: 'Coding agents, data platforms, browser agents, and AI security products may be both developer tools and finished workflows.',
    adjacent: 'Horizontal Work / Software Engineering & IT; Embodied AI / Robotics Platforms.',
    rule: 'Place here only when AI builders are the principal customer and the reusable technical primitive is the SKU.',
  },
  {
    primary: 'Horizontal Work',
    included: 'Cross-industry products for common functions such as software engineering, sales, marketing, support, finance, legal, HR, collaboration, and back office.',
    excluded: 'Products requiring industry-native data, regulation, or workflow depth to deliver their core value.',
    fuzzy_edges: 'Finance versus fintech; legal function versus legal industry; generic voice agents versus vertical call workflows; broad agents versus point solutions.',
    adjacent: 'Enabling AI; Vertical Intelligence.',
    rule: 'Use when the same product can sell with limited redesign across several unrelated industries.',
  },
  {
    primary: 'Vertical Intelligence',
    included: 'Industry-native AI for healthcare, life sciences, financial institutions, industrial markets, the built world, logistics, commerce, public sector, education, and media.',
    excluded: 'Horizontal department tools and consumer-first experiences that merely mention an industry.',
    fuzzy_edges: 'Consumer health and learning; robotics deployed in a vertical; general document agents packaged for one launch market.',
    adjacent: 'Horizontal Work; Personal AI; Embodied AI.',
    rule: 'Use when domain workflow, proprietary industry data, regulation, or vertical distribution is central to product-market fit.',
  },
  {
    primary: 'Personal AI',
    included: 'Products primarily adopted, paid for, or experienced by an individual for daily assistance, creation, learning, wellbeing, relationships, play, or life management.',
    excluded: 'Employer-, school-, provider-, or institution-bought systems even when an individual is the end user.',
    fuzzy_edges: 'Prosumer creation, consumer health, career tools, and products monetized through both subscriptions and enterprise channels.',
    adjacent: 'Horizontal Work / Knowledge & Creation; Vertical Intelligence / Healthcare or Education.',
    rule: 'Classify by the economic buyer and adoption motion, not merely the interface user.',
  },
  {
    primary: 'Embodied AI',
    included: 'Robots, autonomous vehicles, drones, and physical machines in which sensing and action are the product.',
    excluded: 'Software that observes physical assets but does not control a machine, and compute hardware that only runs models.',
    fuzzy_edges: 'Industrial autonomy, medical robots, defense systems, and robot-enabling sensors can resemble vertical software or AI infrastructure.',
    adjacent: 'Vertical Intelligence / Industrial, Healthcare, or Public Sector; Enabling AI / Compute & Silicon.',
    rule: 'Place here when the core SKU closes the perception-decision-action loop in the physical world.',
  },
];

const confidenceStats = {
  high_080_plus: assignments.filter((a) => a.confidence >= 0.8).length,
  medium_065_079: assignments.filter((a) => a.confidence >= 0.65 && a.confidence < 0.8).length,
  low_below_065: assignments.filter((a) => a.confidence < 0.65).length,
};

const tertiaryCount = (leaf) => stats.tertiary.find((x) => x.path.endsWith(`> ${leaf}`))?.count || 0;
const whiteSpaces = [
  { segment: 'Synthetic & Multimodal Data', count: tertiaryCount('Synthetic & Multimodal Data'), interpretation: 'Strategically important for simulation, privacy, and rare-event coverage, but rarely the standalone best-home SKU in this corpus.' },
  { segment: 'Edge & Specialized Compute', count: tertiaryCount('Edge & Specialized Compute'), interpretation: 'On-device inference is structurally important, yet the sample remains dominated by cloud and application companies.' },
  { segment: 'AI Security, Safety & Governance', count: tertiaryCount('AI Security, Safety & Governance'), interpretation: 'Controls are underrepresented relative to the number of agent and application builders, suggesting a lagging assurance layer.' },
  { segment: 'Workforce & Skills Training', count: tertiaryCount('Workforce & Skills Training'), interpretation: 'Enterprise reskilling and simulation are mostly features inside HR or education products rather than independent markets.' },
  { segment: 'Labs, Trials & Biomanufacturing', count: tertiaryCount('Labs, Trials & Biomanufacturing'), interpretation: 'Life-science discovery is visible, but downstream lab, trial, and manufacturing workflows remain thin.' },
  { segment: 'Medical, Surgical & Care Robots', count: tertiaryCount('Medical, Surgical & Care Robots'), interpretation: 'High regulation and hardware intensity make this strategically distinctive but numerically sparse.' },
  { segment: 'Agriculture & Food Systems', count: tertiaryCount('Agriculture & Food Systems'), interpretation: 'Large economic surface with limited pure-software representation; many adjacent companies appear instead in logistics, climate, or robotics.' },
];

const marketSynthesis = {
  crowded: stats.tertiary.slice(0, 10).map((x) => ({ segment: x.path, count: x.count, share: x.share })),
  emerging: [
    { segment: 'Agent Frameworks & Orchestration', count: tertiaryCount('Agent Frameworks & Orchestration'), signal: 'A distinct builder market is forming, but boundaries with app builders and enterprise-agent products remain fluid.' },
    { segment: 'Evaluation, Observability & FinOps', count: tertiaryCount('Evaluation, Observability & FinOps'), signal: 'Production adoption is pulling spend toward quality, reliability, and economics rather than model access alone.' },
    { segment: 'Browser & Computer-Use Infrastructure', count: tertiaryCount('Browser & Computer-Use Infrastructure'), signal: 'Small but structurally central to action-taking agents; reliability and permissioning are the gating constraints.' },
    { segment: 'Embodied AI', count: stats.primary.find((x) => x.path === 'Embodied AI')?.count || 0, signal: 'Still a minority of the sample, but it creates the sharpest new market boundary because hardware and safety dominate software-style distribution.' },
  ],
  fuzzy_boundaries: [
    'AI app builder vs. finished workflow product: classify by whether the reusable developer primitive or the end-user outcome is the SKU.',
    'Corporate finance vs. financial services: CFO/accounting/procurement tools are horizontal; banking, lending, payments, investing, and insurance are vertical.',
    'Personal health/learning vs. institutional health/education: classify by the economic buyer and adoption motion.',
    'Robotics infrastructure vs. embodied product: data, eval, and developer platforms belong upstream; the machine belongs in Embodied AI.',
    'Broad enterprise agents vs. point solutions: breadth is real only when the product spans several functions without a dominant departmental wedge.',
  ],
  final_takeaway: 'AI is not one application market. The dataset is bifurcating into reusable technical primitives, horizontal labor substitutes, domain-native operating systems, personal experiences, and physical autonomy. The densest application clusters are already feature-convergent; defensibility increasingly comes from proprietary workflow data, distribution, regulation, and the right to take action—not from model access. The thinnest but strategically necessary layers are assurance, specialized compute, synthetic data, and regulated physical deployment.',
};

const result = {
  metadata: {
    title: 'AI Market Cartography — 1,310 YC AI Companies',
    generated_date: new Date().toISOString().slice(0, 10),
    company_count: assignments.length,
    source_list: 'data/ai_companies_analyzed.txt',
    evidence_root: 'yc_companies/<slug>/company.yaml and analysis.md',
    primary_axis: 'Customer and market locus',
    assignment_rule: 'One best-home cluster per company; adjacent cluster preserves the strongest overlap.',
    source_coverage: { taglines: profiles.filter((r) => r.tagline).length, descriptions: profiles.filter((r) => r.description).length, company_memos: profiles.length },
  },
  executive_summary: 'The most defensible map is organized by where the product captures value and who buys it—not by model modality or agent buzzword. Five primary markets emerge: reusable enabling infrastructure, cross-industry work systems, industry-native vertical intelligence, consumer-owned personal AI, and embodied systems that act in the physical world. Technical stack position remains essential inside Enabling AI; buyer workflow is the stronger secondary axis elsewhere. This separates true competitors from companies that merely share an underlying model and makes crowding, distribution, regulation, and data moats visible.',
  candidate_axes: candidateAxes,
  taxonomy: TAXONOMY,
  boundaries,
  assignments,
  stats,
  confidence_stats: confidenceStats,
  white_spaces: whiteSpaces,
  market_synthesis: marketSynthesis,
};

fs.writeFileSync(path.join(outputDir, 'market_cartography_working.json'), JSON.stringify(result, null, 2));

console.log(`Assigned ${assignments.length} companies.`);
console.log('\nPrimary distribution');
for (const row of stats.primary) console.log(`${row.count}\t${(row.share * 100).toFixed(1)}%\t${row.path}`);
console.log('\nTop tertiary clusters');
for (const row of stats.tertiary.slice(0, 20)) console.log(`${row.count}\t${(row.share * 100).toFixed(1)}%\t${row.path}`);
console.log('\nLowest-confidence examples');
for (const a of [...assignments].sort((a, b) => a.confidence - b.confidence || a.slug.localeCompare(b.slug)).slice(0, 30)) {
  console.log(`${a.confidence.toFixed(2)}\t${a.slug}\t${a.cluster_path}\t${a.evidence_tagline}`);
}
