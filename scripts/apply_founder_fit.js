const fs = require('fs');
const path = require('path');
const yaml = require('js-yaml');

const root = path.resolve(__dirname, '..');
const yamlRoot = path.join(root, 'yc_company_yamls');
const outputDir = path.join(root, 'outputs', 'founder_fit');

const ASSESSMENT_VERSION = 'problem_founder_fit_v1';
const PROFILE_ARCHETYPE = 'Technical AI/ML, statistics, product, education and enterprise-consulting founder based in Mumbai/Pune';
const EVALUATION_LENS = 'Asset-light, software-first, consulting-to-product path with early B2B revenue, measurable ROI, India-first or India-sellable entry, and low-to-medium regulatory burden';

const L3_PROFILES = {
  'Finance, Accounting & Procurement': {
    base: 88,
    buyer: 'CFOs, finance operations, controllers, procurement heads and FP&A teams',
    wedge: 'Start with Mumbai/Pune finance or shared-services teams that still reconcile, forecast, approve or report manually.',
    roi: 'Weeks-to-months ROI through reduced analyst hours, faster closes, fewer reconciliation errors and better management reporting.',
  },
  'General Workflow & Back Office': {
    base: 86,
    buyer: 'operations heads, business-unit leaders and enterprise transformation teams',
    wedge: 'Pick one repetitive back-office workflow in Indian mid-market or enterprise teams and sell an automation audit plus implementation sprint.',
    roi: 'Fast ROI from cycle-time reduction, fewer handoffs and lower manual coordination cost.',
  },
  'Enterprise Agents & AI Coworkers': {
    base: 82,
    buyer: 'COOs, function heads, IT leaders and transformation teams',
    wedge: 'Deploy narrow internal agents around a costly, document-heavy workflow before expanding to a broader agent platform.',
    roi: 'ROI can be shown by tasks completed, hours saved, SLA improvement and reduced dependency on manual follow-up.',
  },
  'Sales & Prospecting': {
    base: 80,
    buyer: 'B2B sales leaders, founders, revenue operations and SDR teams',
    wedge: 'Offer a done-with-you outbound intelligence and prospecting workflow for Indian B2B companies selling higher-ticket products.',
    roi: 'ROI can be measured quickly through qualified meetings, pipeline created and reduction in manual research effort.',
  },
  'Customer Support & Success': {
    base: 82,
    buyer: 'support leaders, customer success heads, contact-center operators and SaaS operations teams',
    wedge: 'Start with ticket triage, response drafting, QA or knowledge-base automation for support teams with visible queues.',
    roi: 'Fast ROI from lower handle time, deflected tickets, better SLA adherence and improved QA coverage.',
  },
  'Marketing, Advertising & Growth': {
    base: 70,
    buyer: 'growth, marketing operations and demand-generation teams',
    wedge: 'Position around measurable campaign operations, lead enrichment or content production with attribution rather than generic AI content.',
    roi: 'ROI is possible through faster campaign cycles and lower agency or production cost, but attribution can be noisy.',
  },
  'Search, Research & Analytics': {
    base: 84,
    buyer: 'strategy, research, analytics, consulting, investment and enterprise knowledge teams',
    wedge: 'Sell research automation, data synthesis or decision-support pilots to teams already paying for analysts or consultants.',
    roi: 'Strong ROI from faster research cycles, improved coverage and reduced senior analyst time.',
  },
  'Meetings, Documents & Collaboration': {
    base: 80,
    buyer: 'enterprise teams with meeting-heavy, document-heavy or cross-functional workflows',
    wedge: 'Start with board packs, management reviews, customer-call synthesis or operating cadence automation.',
    roi: 'ROI comes from time saved for expensive employees and better follow-through on decisions.',
  },
  'Content, Design & Media Production': {
    base: 64,
    buyer: 'marketing, content, media and creative operations teams',
    wedge: 'Avoid generic generation; focus on production workflow, brand compliance or localization for businesses with recurring content demand.',
    roi: 'ROI can exist through production throughput and lower vendor cost, but differentiation and willingness to pay are harder.',
  },
  'HR, Recruiting & Workforce': {
    base: 74,
    buyer: 'talent acquisition, HR operations and workforce planning leaders',
    wedge: 'Start with recruiting operations, interview workflow automation or internal talent analytics for Indian growth companies.',
    roi: 'ROI can be shown through recruiter productivity, faster screening and reduced coordination work.',
  },
  'Coding, Build & Documentation': {
    base: 78,
    buyer: 'engineering leaders, developer-platform teams, agencies and software teams',
    wedge: 'Offer codebase-specific automation, internal tool generation or documentation modernization for Indian engineering teams.',
    roi: 'ROI can be measured by reduced engineering hours, faster delivery and better maintainability.',
  },
  'Testing, Quality & App Security': {
    base: 82,
    buyer: 'engineering, QA, AppSec, DevOps and platform teams',
    wedge: 'Start with test generation, regression automation, vulnerability triage or release-quality dashboards for software teams.',
    roi: 'Clear ROI through fewer escaped defects, faster releases and reduced manual QA or triage time.',
  },
  'DevOps, SRE & IT Operations': {
    base: 78,
    buyer: 'SRE, DevOps, IT operations and platform engineering leaders',
    wedge: 'Begin with incident summarization, runbook automation, log triage or cloud-cost operations for teams with recurring incidents.',
    roi: 'ROI is visible through lower downtime, faster incident response and reduced toil.',
  },
  'AI App Builders & APIs': {
    base: 72,
    buyer: 'software teams, agencies, product teams and AI builders',
    wedge: 'Find a narrow business-app category where consulting delivery can reveal repeatable templates before building a platform.',
    roi: 'ROI depends on faster app delivery, but the market is crowded and platform differentiation must be proven.',
  },
  'Agent Frameworks & Orchestration': {
    base: 70,
    buyer: 'AI engineering teams, platform teams and startups building agentic products',
    wedge: 'Use services to solve reliability, integration or evaluation issues inside real agent deployments rather than selling a broad framework first.',
    roi: 'ROI is plausible when reliability failures are expensive, though sales may require technical trust and crowded positioning.',
  },
  'Evaluation, Observability & FinOps': {
    base: 84,
    buyer: 'AI platform, ML engineering, product, risk and finance teams running production AI systems',
    wedge: 'Sell audits and dashboards for AI quality, cost, latency and failure modes to teams already spending on LLM usage.',
    roi: 'Strong ROI from reduced model cost, fewer failures, better governance and clearer production accountability.',
  },
  'AI Security, Safety & Governance': {
    base: 74,
    buyer: 'security, risk, compliance, AI platform and enterprise IT leaders',
    wedge: 'Start with AI risk assessment, policy-to-control mapping or red-team style evaluation for enterprises adopting AI.',
    roi: 'ROI can be strong where AI risk is board-visible, but sales often needs security/compliance credibility.',
  },
  'Retrieval, Memory & Knowledge': {
    base: 84,
    buyer: 'enterprise knowledge, support, sales engineering, legal operations and analytics teams',
    wedge: 'Build retrieval and knowledge-work pilots on private enterprise documents with measurable answer quality and time saved.',
    roi: 'Strong ROI from faster knowledge access, better support quality and reduced repeated expert interruptions.',
  },
  'Data Acquisition & Labeling': {
    base: 72,
    buyer: 'AI teams, data operations, product teams and enterprises building proprietary datasets',
    wedge: 'Start with a managed data-quality or labeling workflow in one vertical where quality matters more than cheap labor.',
    roi: 'ROI exists through better model quality and reduced rework, but operations can become labor-heavy.',
  },
  'Data Pipelines & Transformation': {
    base: 80,
    buyer: 'data engineering, analytics, operations and AI platform teams',
    wedge: 'Offer data cleanup, integration and workflow automation projects that create reusable connectors and transformation recipes.',
    roi: 'Clear ROI from faster reporting, fewer broken pipelines and better data readiness for AI use cases.',
  },
  'Voice & Speech Infrastructure': {
    base: 72,
    buyer: 'contact centers, sales teams, support teams, healthcare admin teams and voice-app builders',
    wedge: 'Use India call-center and inside-sales workflows as the first wedge, with narrow QA, transcription or agent-assist outcomes.',
    roi: 'ROI can be measured through call handling, QA coverage and conversion lift, but voice quality and integration are demanding.',
  },
  'Training, Fine-tuning & Optimization': {
    base: 68,
    buyer: 'AI platform teams, enterprises customizing models and AI-native product teams',
    wedge: 'Offer model evaluation and optimization services tied to one workflow rather than competing as generic training infrastructure.',
    roi: 'ROI depends on measurable quality or cost gains and requires strong technical proof.',
  },
  'Foundation & Domain Models': {
    base: 36,
    buyer: 'large enterprises, AI labs and specialized technical teams',
    wedge: 'Only approach as a narrow domain adaptation or application layer, not as a foundation-model company.',
    roi: 'ROI may exist, but the core model path usually needs capital, data access and long R&D cycles.',
  },
  'AI Research & Reasoning Systems': {
    base: 34,
    buyer: 'AI labs, advanced engineering teams and research-heavy organizations',
    wedge: 'Avoid a pure research company; explore applied reasoning in a paid enterprise workflow if a narrow use case emerges.',
    roi: 'ROI is hard to prove quickly unless attached to a concrete operational workflow.',
  },
  'Inference, Serving & MLOps': {
    base: 78,
    buyer: 'AI platform, ML engineering, infrastructure and product engineering teams',
    wedge: 'Start with LLM cost, latency and reliability optimization audits for production AI teams.',
    roi: 'ROI can be quantified through lower inference cost, faster response times and fewer production failures.',
  },
  'Banking, Lending, Payments & Investing': {
    base: 58,
    buyer: 'banks, NBFCs, fintechs, payment companies, investment teams and finance operations leaders',
    wedge: 'Focus on analytics, workflow automation or decision support around financial operations, not regulated lending or custody.',
    roi: 'ROI can be material, but compliance, trust and procurement slow down the path.',
  },
  'Fraud, Identity & Financial Compliance': {
    base: 64,
    buyer: 'risk, compliance, fraud, identity and financial operations teams',
    wedge: 'Start with monitoring, analyst-assist or alert-triage workflows where your statistics and ML background are credible.',
    roi: 'ROI can be strong through reduced fraud loss and analyst workload, but compliance stakes are high.',
  },
  'Insurance Distribution & Operations': {
    base: 54,
    buyer: 'insurers, brokers, TPAs and insurance operations teams',
    wedge: 'Limit the first wedge to claims operations, document processing or broker productivity with a domain partner.',
    roi: 'ROI can exist through faster claims and lower operations cost, but domain complexity and regulation are meaningful.',
  },
  'Administration, RCM & Patient Access': {
    base: 52,
    buyer: 'hospitals, clinics, healthcare BPOs, billing teams and patient-access operations',
    wedge: 'Only consider non-clinical admin workflows such as intake, scheduling, documentation or billing operations with a healthcare partner.',
    roi: 'ROI can be visible in admin time saved, but healthcare compliance and domain trust are still heavy.',
  },
  'Clinical Care, Diagnostics & Documentation': {
    base: 18,
    buyer: 'clinicians, hospitals, diagnostics providers and care-delivery organizations',
    wedge: 'Do not pursue the core clinical problem without a strong clinical cofounder and regulated-market strategy.',
    roi: 'Potential value is high, but validation, safety, liability and clinical credibility are major blockers.',
  },
  'Drug Discovery & Biological R&D': {
    base: 10,
    buyer: 'biotech, pharma, academic labs and life-sciences R&D teams',
    wedge: 'Avoid the core biology/R&D company unless joining with a deep life-sciences partner and nontrivial capital.',
    roi: 'Revenue cycles and scientific validation are usually too slow for your early cash-flow constraints.',
  },
  'Labs, Trials & Biomanufacturing': {
    base: 12,
    buyer: 'biotech labs, pharma operations, CROs and biomanufacturing teams',
    wedge: 'Avoid direct entry unless you only sell generic software tooling to labs with a domain partner.',
    roi: 'Operational value exists, but domain expertise, validation and sales cycles are heavy.',
  },
  'Retail & E-commerce Operations': {
    base: 78,
    buyer: 'retailers, e-commerce operators, marketplaces, brands and merchandising teams',
    wedge: 'Start with catalog, merchandising, demand planning, support or operations automation for Indian commerce teams.',
    roi: 'ROI can be quick through better conversion, fewer manual ops hours and faster catalog or support workflows.',
  },
  'Logistics, Supply Chain & Fleet': {
    base: 74,
    buyer: 'logistics companies, manufacturers, distributors, fleet operators and supply-chain teams',
    wedge: 'Begin with route, dispatch, document, exception or ETA workflows where software can improve operations without owning assets.',
    roi: 'ROI is tangible through fewer delays, better utilization and reduced manual coordination.',
  },
  'Restaurants, Hospitality & Travel': {
    base: 70,
    buyer: 'hotel chains, travel operators, restaurant groups and hospitality operations teams',
    wedge: 'Focus on back-office, revenue, support or staffing workflows rather than low-ticket consumer discovery.',
    roi: 'ROI can be practical through labor savings and better occupancy or booking operations.',
  },
  'Construction & Field Operations': {
    base: 74,
    buyer: 'construction firms, contractors, project managers and field operations teams',
    wedge: 'Start with site reporting, document control, estimation, procurement or progress-tracking automation in Indian construction teams.',
    roi: 'ROI can be clear through fewer delays, better reporting and reduced rework, though field adoption is uneven.',
  },
  'Real Estate, Architecture & Property': {
    base: 70,
    buyer: 'real-estate operators, property managers, architects, brokers and facilities teams',
    wedge: 'Pick document-heavy property operations, leasing, due diligence or portfolio analytics before touching regulated transactions.',
    roi: 'ROI is plausible through faster analysis, better tenant operations and reduced manual document review.',
  },
  'Manufacturing, Quality & Maintenance': {
    base: 76,
    buyer: 'manufacturers, plant heads, quality leaders, maintenance teams and industrial operations teams',
    wedge: 'Start with inspection analytics, maintenance triage, SOP assistants or quality reporting where deployment is software-led.',
    roi: 'ROI can be strong through downtime reduction, fewer defects and better compliance documentation.',
  },
  'Energy, Climate & Utilities': {
    base: 58,
    buyer: 'energy companies, utilities, facilities teams and sustainability operations leaders',
    wedge: 'Stay at the software analytics layer: forecasting, reporting, maintenance or optimization for existing operators.',
    roi: 'ROI can be real, but domain complexity, procurement and infrastructure dependencies can slow early revenue.',
  },
  'Materials & Scientific Engineering': {
    base: 28,
    buyer: 'materials companies, industrial R&D teams and scientific engineering groups',
    wedge: 'Avoid core scientific discovery; only consider analytics tooling with a deep domain partner.',
    roi: 'Scientific validation and specialized domain knowledge make this a poor direct founder fit.',
  },
  'Agriculture & Food Systems': {
    base: 62,
    buyer: 'agribusinesses, food processors, distributors, cooperatives and farm operations teams',
    wedge: 'Focus on supply-chain, quality, forecasting or procurement workflows rather than capital-heavy field deployment.',
    roi: 'ROI can exist, but fragmented buyers and on-ground operations make execution harder.',
  },
  'Institutional Learning & Teaching': {
    base: 82,
    buyer: 'schools, colleges, training institutes, edtech operators and learning administrators',
    wedge: 'Use your teaching strength for AI-enabled assessment, tutoring operations, curriculum support or educator productivity in India.',
    roi: 'ROI is visible through teacher time saved, better outcomes, lower content cost and improved learner support.',
  },
  'Workforce & Skills Training': {
    base: 84,
    buyer: 'enterprises, training providers, HR leaders and workforce-development teams',
    wedge: 'Start with role-specific AI training, assessment or performance-support systems for Indian enterprise teams.',
    roi: 'Strong ROI from faster onboarding, measurable skill improvement and reduced training delivery cost.',
  },
  'Government & Public Administration': {
    base: 16,
    buyer: 'government departments, public agencies and civic administrators',
    wedge: 'Avoid as an initial company from Mumbai/Pune unless selling a generic workflow layer to private contractors.',
    roi: 'Procurement, eligibility, politics and geography make early cash-flow fit weak.',
  },
  'Defense, Aerospace & Public Safety': {
    base: 8,
    buyer: 'defense agencies, aerospace primes, public safety agencies and regulated contractors',
    wedge: 'Do not pursue directly; restrictions, trust requirements and procurement cycles conflict with your constraints.',
    roi: 'The stakes and access barriers are too high for a consulting-first India entry.',
  },
  'Media, Creator & Entertainment Operations': {
    base: 62,
    buyer: 'media companies, creator platforms, studios and entertainment operations teams',
    wedge: 'Focus on B2B workflow automation such as localization, rights, metadata or production operations, not creator-consumer tools.',
    roi: 'ROI can be shown in production speed, but budgets and urgency vary.',
  },
  'Gaming & Sports Industry Tools': {
    base: 58,
    buyer: 'game studios, sports organizations, esports operators and media teams',
    wedge: 'Only consider B2B analytics, tooling or operations workflows with paying teams, not consumer games.',
    roi: 'ROI is possible but often less urgent than finance, support or operations automation.',
  },
  'Personal Finance, Shopping & Home': {
    base: 34,
    buyer: 'consumers and, secondarily, financial or commerce partners',
    wedge: 'Avoid consumer-first entry; only revisit as B2B tooling for financial operations or commerce businesses.',
    roi: 'Consumer distribution and trust make fast paid validation hard.',
  },
  'Personal Health, Fitness & Wellness': {
    base: 26,
    buyer: 'consumers, wellness platforms and health-adjacent providers',
    wedge: 'Avoid consumer health unless it is clearly non-clinical B2B wellness operations with a domain partner.',
    roi: 'Health trust, liability and consumer retention are poor fits for your constraints.',
  },
  'Personal Assistants & Search': {
    base: 32,
    buyer: 'consumers or broad prosumer audiences',
    wedge: 'Avoid a broad assistant; only pursue if it becomes a paid enterprise knowledge or workflow assistant.',
    roi: 'Broad consumer AI has weak distribution fit and unclear early revenue.',
  },
  'Personal Creation & Productivity': {
    base: 36,
    buyer: 'consumers, prosumers and small creative teams',
    wedge: 'Avoid generic consumer productivity; look for paid team workflows if anything.',
    roi: 'Willingness to pay and distribution are usually too weak for your immediate cash-flow needs.',
  },
  'Learning, Tutoring & Career': {
    base: 60,
    buyer: 'learners, coaching businesses, training institutes and career platforms',
    wedge: 'Use your education strength only if the buyer is an institution, employer or training provider rather than individual consumers.',
    roi: 'ROI can be tangible in B2B learning, but consumer acquisition is a major caveat.',
  },
  'Games & Entertainment': {
    base: 18,
    buyer: 'consumers, players and entertainment audiences',
    wedge: 'Avoid unless it becomes B2B tooling for studios with clear budgets.',
    roi: 'Consumer entertainment rarely matches your enterprise, early-revenue, consulting-first profile.',
  },
  'Social, Companionship & Communication': {
    base: 20,
    buyer: 'consumers and social communities',
    wedge: 'Avoid consumer social/companionship as a core company.',
    roi: 'Distribution, moderation, retention and monetization risks are too large.',
  },
  'Industrial, Warehouse & Field Robots': {
    base: 14,
    buyer: 'industrial, warehouse, logistics and field operations buyers',
    wedge: 'Avoid hardware robotics; consider only the software analytics layer for existing fleets.',
    roi: 'Capital intensity, deployment complexity and physical-world reliability are poor fits.',
  },
  'General Robotics & Enabling Hardware': {
    base: 12,
    buyer: 'robotics companies, labs and industrial automation teams',
    wedge: 'Avoid hardware platforms; only consider software tools sold to robotics teams.',
    roi: 'Hardware cycles, prototyping and capital needs conflict with your constraints.',
  },
  'Defense, Aerospace & Space Systems': {
    base: 6,
    buyer: 'defense, aerospace and space organizations',
    wedge: 'Do not pursue directly from your current profile and location.',
    roi: 'Procurement restrictions, national-security constraints and capital intensity dominate.',
  },
  'Vehicles, Drones & Navigation': {
    base: 12,
    buyer: 'mobility, drone, logistics and autonomous-systems operators',
    wedge: 'Avoid autonomy hardware; only consider fleet analytics or simulation software if a customer pays early.',
    roi: 'Hardware, safety and regulatory complexity make direct entry unattractive.',
  },
  'Medical, Surgical & Care Robots': {
    base: 6,
    buyer: 'hospitals, surgeons, care providers and medical-device companies',
    wedge: 'Do not pursue without clinical, hardware and regulatory cofounders.',
    roi: 'Medical-device regulation and hardware validation are far outside your stated constraints.',
  },
  'Home & Consumer Robots': {
    base: 10,
    buyer: 'consumers and hardware retail channels',
    wedge: 'Avoid consumer robotics.',
    roi: 'Hardware capital, support burden and consumer distribution are poor fits.',
  },
  'Cloud, GPU & Distributed Compute': {
    base: 24,
    buyer: 'AI teams, infrastructure teams and compute buyers',
    wedge: 'Avoid owning compute; only consider cost-optimization software or advisory services.',
    roi: 'The core business is capital-heavy and operationally complex.',
  },
  'AI Accelerators & Semiconductors': {
    base: 8,
    buyer: 'hardware, cloud, AI infrastructure and semiconductor buyers',
    wedge: 'Do not pursue directly.',
    roi: 'Semiconductor work requires deep hardware expertise, capital and long development cycles.',
  },
  'Edge & Specialized Compute': {
    base: 18,
    buyer: 'device makers, industrial operators and edge-AI teams',
    wedge: 'Avoid hardware-led edge compute; only consider software optimization if a customer funds it.',
    roi: 'Hardware dependencies and specialized engineering make early consulting revenue harder.',
  },
};

const L1_DEFAULTS = {
  'Horizontal Work': {
    base: 76,
    buyer: 'enterprise or mid-market functional leaders',
    wedge: 'Start with one expensive workflow and deliver an AI automation pilot as a paid service.',
    roi: 'ROI should be measurable through time saved, cost avoided, faster throughput or quality improvement.',
  },
  'Enabling AI': {
    base: 68,
    buyer: 'AI, data, engineering and platform teams',
    wedge: 'Begin with audits or implementation support for teams already deploying AI systems.',
    roi: 'ROI depends on cost, reliability, quality or delivery-speed improvements.',
  },
  'Vertical Intelligence': {
    base: 58,
    buyer: 'vertical-specific operations, technology and business leaders',
    wedge: 'Choose a narrow workflow where software and analytics solve a clear operational pain without needing licenses.',
    roi: 'ROI can be strong when the pain is operational and measurable.',
  },
  'Personal AI': {
    base: 30,
    buyer: 'consumers or prosumers',
    wedge: 'Avoid consumer-first distribution; only revisit if the idea can be reframed as a B2B workflow.',
    roi: 'Fast paid validation is hard without an existing distribution advantage.',
  },
  'Embodied AI': {
    base: 10,
    buyer: 'physical-world operators, robotics buyers or hardware customers',
    wedge: 'Avoid direct hardware entry; consider software for existing operators only.',
    roi: 'Deployment complexity and capital needs are too high for your constraints.',
  },
};

function cleanText(value) {
  return String(value ?? '')
    .replace(/\s+/g, ' ')
    .replace(/[^\x20-\x7E]/g, '')
    .trim();
}

function sentence(value, fallback) {
  const cleaned = cleanText(value);
  if (!cleaned) return fallback;
  const first = cleaned.split(/(?<=[.!?])\s+/)[0] || cleaned;
  return first.length > 220 ? `${first.slice(0, 217).trim()}...` : first;
}

function compactList(items) {
  const seen = new Set();
  return items.filter((item) => {
    const value = cleanText(item);
    if (!value || seen.has(value)) return false;
    seen.add(value);
    return true;
  });
}

function levelFromScore(score, highAt, mediumAt) {
  if (score >= highAt) return 'high';
  if (score >= mediumAt) return 'medium';
  return 'low';
}

function profileFor(segment) {
  const l3 = segment?.l3;
  const l1 = segment?.l1;
  return L3_PROFILES[l3] || L1_DEFAULTS[l1] || {
    base: 62,
    buyer: 'enterprise or serious mid-market buyers',
    wedge: 'Start with a narrow paid workflow pilot and validate ROI before building a product platform.',
    roi: 'ROI must be proven through measurable time, cost, quality or risk reduction.',
  };
}

function containsAny(text, patterns) {
  return patterns.some((pattern) => pattern.test(text));
}

function assess(company) {
  const segment = company.market_industries?.segment || {};
  const l1 = cleanText(segment.l1 || 'AI');
  const l2 = cleanText(segment.l2 || 'Unspecified AI');
  const l3 = cleanText(segment.l3 || 'Unspecified AI workflow');
  const pathLabel = [l1, l2, l3].filter(Boolean).join(' > ');
  const profile = profileFor(segment);
  const combined = cleanText([
    company.name,
    company.tagline,
    company.description,
    ...(company.industries || []),
    segment.rationale,
    l1,
    l2,
    l3,
  ].join(' ')).toLowerCase();

  const flags = {
    healthcare: /\b(healthcare|health tech|clinical|patient|hospital|doctor|physician|diagnos|medical|therapeutic|care delivery)\b/.test(combined) || l2.includes('Healthcare'),
    clinical: containsAny(combined, [/clinical/, /diagnos/, /doctor/, /physician/, /patient care/, /medical device/, /radiolog/, /surgery/, /therapeutic/]) || l3 === 'Clinical Care, Diagnostics & Documentation',
    biology: containsAny(combined, [/biotech/, /biology/, /genomics?/, /gene /, /protein/, /drug discovery/, /wet[- ]?lab/, /cell line/, /biomanufactur/, /clinical trial/]) || l2 === 'Life Sciences',
    publicSector: l2 === 'Public Sector' || containsAny(combined, [/government/, /public sector/, /municipal/, /civic/]),
    defense: containsAny(combined, [/defen[cs]e/, /military/, /aerospace/, /space systems?/, /public safety/, /drones?/, /weapons?/]) || l3.includes('Defense'),
    hardware: l1 === 'Embodied AI' || l2 === 'Compute & Silicon' || containsAny(combined, [/robot/, /hardware/, /semiconductor/, /chip\b/, /sensor/, /drone/, /vehicle/, /gpu/, /device/]),
    consumer: l1 === 'Personal AI' || containsAny(combined, [/\bconsumer\b(?!-grade)/, /personal assistant/, /\bsocial\b/, /companionship/, /\bgames?\b/, /entertainment/]),
    regulatedFinance: l2 === 'Financial Services & Insurance' || containsAny(combined, [/\bbank(?:ing)?\b/, /\blending\b/, /\bloan\b/, /\bpayments?\b/, /\binsurance\b/, /\bfraud\b/, /\bkyc\b/, /\baml\b/, /\binvesting\b/, /\btrading\b/, /\bbrokerage\b/, /\bunderwriting\b/]),
    legal: containsAny(combined, [/legal/, /law firm/, /lawyer/, /attorney/, /contract review/, /litigation/]) || l3 === 'Legal, Compliance & Risk',
    education: l2 === 'Education & Training' || containsAny(combined, [/\beducation\b/, /\bedtech\b/, /\btraining\b/, /\btutor\b/, /\bteacher\b/, /\bcurriculum\b/, /\bcourse\b/, /\bschool\b/, /\bcollege\b/, /\bupskill\b/, /\bskills\b/]),
  };

  let score = profile.base;
  const scoreReasons = [];

  if (l1 === 'Horizontal Work') {
    score += 8;
    scoreReasons.push('horizontal B2B workflow surface');
  }
  if (l1 === 'Vertical Intelligence' && !flags.healthcare && !flags.publicSector && !flags.biology && !flags.defense) {
    score += 4;
    scoreReasons.push('vertical operational workflow with possible India relevance');
  }
  if (['Business Operations', 'Revenue', 'Knowledge & Creation', 'Software Engineering & IT', 'Education & Training'].includes(l2)) {
    score += 5;
    scoreReasons.push('buyer/workflow aligns with enterprise consulting-led delivery');
  }
  if (flags.education) {
    score += 4;
    scoreReasons.push('teaching and explanation strength is relevant');
  }
  if (flags.regulatedFinance) {
    score -= 10;
    scoreReasons.push('financial regulation and trust burden');
  }
  if (flags.legal) {
    score -= 12;
    scoreReasons.push('legal/compliance domain expertise burden');
  }
  if (flags.healthcare) {
    score -= 10;
    scoreReasons.push('healthcare trust and compliance burden');
  }
  if (flags.clinical) {
    score -= 26;
    scoreReasons.push('clinical safety/liability barrier');
  }
  if (flags.biology) {
    score -= 35;
    scoreReasons.push('deep biology or wet-lab expertise barrier');
  }
  if (flags.publicSector) {
    score -= 28;
    scoreReasons.push('public-sector procurement/geography barrier');
  }
  if (flags.defense) {
    score -= 40;
    scoreReasons.push('defense/aerospace restriction and trust barrier');
  }
  if (flags.hardware) {
    score -= l1 === 'Embodied AI' || l2 === 'Compute & Silicon' ? 34 : 14;
    scoreReasons.push('hardware or compute capital intensity');
  }
  if (flags.consumer) {
    score -= l1 === 'Personal AI' ? 24 : 8;
    scoreReasons.push('consumer distribution and monetization risk');
  }
  if (company.status === 'Inactive') {
    score -= 2;
    scoreReasons.push('inactive company status is a weak negative signal only');
  }

  score = Math.max(0, Math.min(100, Math.round(score)));

  const hardNo = flags.defense ||
    flags.biology ||
    (flags.clinical && flags.healthcare) ||
    l1 === 'Embodied AI' ||
    l2 === 'Public Sector' ||
    l2 === 'Compute & Silicon';

  let verdict = 'maybe';
  if (hardNo || score < 40) verdict = 'definitely_no';
  else if (score >= 78 && !flags.consumer && !flags.clinical && !flags.biology && !flags.publicSector && !flags.hardware) verdict = 'definitely_yes';

  const capitalIntensity = l1 === 'Embodied AI' || l2 === 'Compute & Silicon' || flags.biology ? 'high'
    : ['Manufacturing, Quality & Maintenance', 'Logistics, Supply Chain & Fleet', 'Energy, Climate & Utilities', 'Construction & Field Operations'].includes(l3) ? 'medium'
      : 'low';
  const regulatoryBurden = (flags.defense || flags.clinical || flags.biology || l2 === 'Public Sector') ? 'high'
    : (flags.healthcare || flags.regulatedFinance || flags.legal) ? 'medium'
      : 'low';
  const domainExpertise = (flags.clinical || flags.biology || flags.defense || l2 === 'Compute & Silicon' || l2 === 'Public Sector') ? 'high'
    : (flags.healthcare || flags.regulatedFinance || flags.legal || ['Manufacturing, Quality & Maintenance', 'Energy, Climate & Utilities', 'Materials & Scientific Engineering'].includes(l3)) ? 'medium'
      : 'low';
  const consultingFeasibility = (l1 === 'Horizontal Work' || ['Retail & E-commerce Operations', 'Logistics, Supply Chain & Fleet', 'Construction & Field Operations', 'Manufacturing, Quality & Maintenance', 'Institutional Learning & Teaching', 'Workforce & Skills Training'].includes(l3)) ? 'high'
    : (l1 === 'Enabling AI' || (l1 === 'Vertical Intelligence' && !hardNo)) ? 'medium'
      : 'low';
  const earlyRevenue = consultingFeasibility === 'high' && capitalIntensity === 'low' && regulatoryBurden !== 'high' ? 'high'
    : consultingFeasibility !== 'low' && capitalIntensity !== 'high' && regulatoryBurden !== 'high' ? 'medium'
      : 'low';
  const indiaRelevance = flags.publicSector || flags.defense ? 'low'
    : ['Finance, Accounting & Procurement', 'General Workflow & Back Office', 'Sales & Prospecting', 'Customer Support & Success', 'Retail & E-commerce Operations', 'Logistics, Supply Chain & Fleet', 'Construction & Field Operations', 'Manufacturing, Quality & Maintenance', 'Institutional Learning & Teaching', 'Workforce & Skills Training'].includes(l3) ? 'high'
      : flags.consumer || flags.biology || l2 === 'Compute & Silicon' ? 'low'
        : 'medium';
  const procurement = flags.publicSector || flags.defense || flags.healthcare || flags.regulatedFinance || flags.biology || capitalIntensity === 'high' ? 'high'
    : l1 === 'Horizontal Work' || l1 === 'Enabling AI' ? 'medium'
      : 'medium';

  const positiveSignals = compactList([
    `${pathLabel} is ${l1 === 'Horizontal Work' ? 'a cross-industry software workflow' : l1 === 'Vertical Intelligence' ? 'a vertical workflow category' : l1 === 'Enabling AI' ? 'an AI tooling/infrastructure category' : 'an AI category'}; your AI/ML and systems background is technically relevant.`,
    consultingFeasibility === 'high'
      ? 'The first version can plausibly be sold as a paid diagnostic, automation pilot or productized service before a full SaaS build.'
      : consultingFeasibility === 'medium'
        ? 'A services-led entry is possible if the scope is narrowed to a specific production workflow with an urgent buyer.'
        : 'There is limited natural fit with a consulting-first entry, which weakens the cash-flow profile.',
    earlyRevenue === 'high'
      ? 'The buyer should be able to see measurable ROI quickly, which fits your need for revenue before leaving MSCI.'
      : earlyRevenue === 'medium'
        ? 'ROI may be provable, but the sales motion likely needs tighter qualification and a very narrow pilot.'
        : 'Fast revenue is unlikely unless the idea is reframed away from the core category.',
    indiaRelevance === 'high'
      ? 'Mumbai/Pune and broader India should have reachable buyers with similar operating pain.'
      : indiaRelevance === 'medium'
        ? 'India entry is plausible but not automatic; the wedge must be chosen around local buyers, not only US startup demand.'
        : 'The natural buyer or deployment context is weakly aligned with an India-first start.',
  ]);

  const riskFlags = compactList([
    regulatoryBurden === 'high'
      ? 'High regulatory, safety, procurement or eligibility burden conflicts with your stated preference to avoid license-heavy markets.'
      : regulatoryBurden === 'medium'
        ? 'Some regulated-domain trust is needed, so scope must stay on workflow automation and avoid licensed decisions.'
        : 'Regulatory burden appears manageable if the product remains a workflow/decision-support layer.',
    capitalIntensity === 'high'
      ? 'Capital intensity is high; this does not fit your EMI pressure or asset-light path.'
      : capitalIntensity === 'medium'
        ? 'Some deployment or domain complexity may slow implementation even if the product is mostly software.'
        : 'Capital intensity appears low enough for a technical founder to begin with software and services.',
    domainExpertise === 'high'
      ? 'The category needs deep specialist credibility beyond AI/ML, making a strong domain cofounder or partner mandatory.'
      : domainExpertise === 'medium'
        ? 'A domain partner, advisor or design-customer champion would materially reduce execution risk.'
        : 'Domain expertise requirements look learnable through customer discovery and focused pilots.',
    procurement === 'high'
      ? 'Procurement and trust cycles may be slow, so this is risky unless there is paid consulting revenue during validation.'
      : 'Competitive noise and enterprise adoption friction still matter; differentiation must be tied to a costly workflow.',
  ]);

  const partnerRequired = domainExpertise === 'high' || regulatoryBurden === 'high' || (regulatoryBurden === 'medium' && ['Healthcare Delivery', 'Financial Services & Insurance'].includes(l2));
  const noCore = verdict === 'definitely_no';
  const summary = verdict === 'definitely_yes'
    ? `${company.name} maps to a strong founder-fit pattern: ${l3} has a software-first B2B workflow, measurable ROI, and a plausible consulting-to-product entry from India. The main risks are execution, focus and buyer access rather than a fundamental mismatch with your profile.`
    : verdict === 'maybe'
      ? `${company.name} is a conditional fit: the AI and systems work is relevant, but ${riskFlags[0]?.toLowerCase() || 'the category has material execution risk'}. You should only pursue this kind of company with a narrow paid wedge, clear ROI proof and the right domain access.`
      : `${company.name} is a poor direct fit for your stated constraints. Even if the market is attractive, the category carries too much regulation, domain specialization, capital intensity, geography mismatch or consumer-distribution risk for a Mumbai/Pune-based, early-revenue, asset-light start.`;

  return {
    assessment_version: ASSESSMENT_VERSION,
    verdict,
    fit_score: score,
    confidence: hardNo || verdict === 'definitely_yes' ? 'high' : 'medium',
    one_line_reason: summary,
    founder_profile_lens: {
      archetype: PROFILE_ARCHETYPE,
      evaluation_lens: EVALUATION_LENS,
      location_constraint: 'Founder is based in Mumbai/Pune and prefers India-first or India-sellable opportunities.',
      cashflow_constraint: 'Founder needs early revenue and cannot support a long burn before leaving MSCI.',
    },
    company_problem: {
      yc_status: company.status || null,
      ai_market_segment: {
        l1,
        l2,
        l3,
      },
      problem_summary: sentence(company.description || company.tagline, `${company.name} works in ${pathLabel}.`),
      likely_buyer: profile.buyer,
      india_entry_read: indiaRelevance === 'high'
        ? 'Strong India-first possibility if positioned around urgent operational ROI.'
        : indiaRelevance === 'medium'
          ? 'Possible from India, but the first wedge must be chosen carefully and validated with reachable local or remote B2B buyers.'
          : 'Weak India-first fit; the natural buyer or market access is likely outside the founder location advantage.',
    },
    fit_dimensions: {
      ai_ml_leverage: levelFromScore(score + (l1 === 'Enabling AI' ? 10 : 0), 75, 50),
      systems_thinking_leverage: levelFromScore(score + (l1 !== 'Personal AI' ? 8 : -5), 75, 50),
      enterprise_buyer_fit: l1 === 'Personal AI' ? 'low' : l1 === 'Embodied AI' || flags.publicSector || flags.defense ? 'medium' : 'high',
      india_market_fit: indiaRelevance,
      consulting_first_feasibility: consultingFeasibility,
      early_revenue_potential: earlyRevenue,
      software_first_feasibility: capitalIntensity === 'high' ? 'low' : capitalIntensity === 'medium' ? 'medium' : 'high',
      regulatory_burden: regulatoryBurden,
      capital_intensity: capitalIntensity,
      domain_expertise_required: domainExpertise,
      procurement_complexity: procurement,
      distribution_difficulty: flags.consumer ? 'high' : procurement === 'high' ? 'high' : 'medium',
    },
    positive_signals: positiveSignals,
    risk_flags: riskFlags,
    conservative_reasoning: `Scored conservatively using your profile: positives came from ${scoreReasons.filter((r) => !/burden|barrier|risk|negative|intensity|restriction/.test(r)).join(', ') || 'technical AI relevance'}, while penalties came from ${scoreReasons.filter((r) => /burden|barrier|risk|negative|intensity|restriction/.test(r)).join(', ') || 'normal enterprise execution risk'}. The verdict favors opportunities that can become paid workflow automation before becoming a product.`,
    suggested_wedge: {
      india_first_wedge: noCore ? `No recommended direct wedge. If you revisit it, stay adjacent to software tooling and avoid the regulated/capital-heavy core of ${l3}.` : profile.wedge,
      service_to_product_path: noCore
        ? 'Do not start with the full YC-company-style problem. Only consider a paid software-services layer for customers who already own the regulated, hardware or domain-heavy burden.'
        : 'Begin with consulting, workflow diagnosis and a paid pilot; convert repeated implementation patterns into reusable software modules and then a narrower SaaS product.',
      first_90_day_validation: noCore
        ? 'Validate only if you can find 3-5 paying design partners without licenses, heavy capital or specialist approvals; otherwise reject quickly.'
        : 'Interview 15-25 target buyers, sell 2-3 paid pilots, measure time/cost/quality improvement, and only then build repeatable product surface area.',
      roi_hypothesis: profile.roi,
    },
    decision_gate: {
      pursue_if: noCore ? [
        'A strong domain partner owns the regulated, clinical, hardware or public-sector credibility gap.',
        'The first paid project is pure software with no heavy capital commitment.',
        'A reachable India or remote B2B buyer can pay before a long product build.',
      ] : [
        'You can sell a paid pilot before building a full platform.',
        'The buyer has a painful workflow with measurable ROI in weeks or a few months.',
        'The solution stays software-first and does not require licenses, heavy compliance approvals or large upfront capital.',
      ],
      avoid_if: noCore ? [
        'The core product requires clinical, biological, defense, hardware, public-sector or other licensed expertise from day one.',
        'Revenue depends on long procurement or research validation before any services income.',
        'The first market is mainly US-government, defense, consumer-only or capital-heavy infrastructure.',
      ] : [
        'The buyer treats AI as a demo rather than an urgent budgeted workflow fix.',
        'Procurement cannot be bridged with paid consulting or a narrow pilot.',
        'The work drifts into regulated decisions, custom services with no repeatability, or capital-heavy deployment.',
      ],
      partner_needed: {
        required: partnerRequired,
        reason: partnerRequired
          ? 'A domain partner or senior design-customer champion is needed to cover trust, workflow nuance, compliance and buyer access.'
          : 'No mandatory licensed-domain partner is apparent if the first wedge remains a narrow B2B workflow automation problem.',
      },
    },
  };
}

function removeManagedBlock(text) {
  const match = /^founder_fit:\r?\n/m.exec(text);
  if (!match) return text;
  const start = match.index;
  const nextTopLevel = /^[A-Za-z_][A-Za-z0-9_]*:/mg;
  nextTopLevel.lastIndex = start + match[0].length;
  const next = nextTopLevel.exec(text);
  const end = next ? next.index : text.length;
  return text.slice(0, start) + text.slice(end);
}

function dumpFounderFit(fit, newline) {
  return yaml.dump(
    { founder_fit: fit },
    {
      noRefs: true,
      sortKeys: false,
      lineWidth: 110,
      quotingType: "'",
    },
  ).replace(/\n/g, newline);
}

function increment(map, key) {
  map.set(key, (map.get(key) || 0) + 1);
}

function sortCounts(map) {
  return [...map.entries()].sort((a, b) => b[1] - a[1] || String(a[0]).localeCompare(String(b[0])));
}

const yamlFiles = fs.readdirSync(yamlRoot).filter((name) => name.endsWith('.yaml')).sort();
const prepared = [];

for (const file of yamlFiles) {
  const filePath = path.join(yamlRoot, file);
  const original = fs.readFileSync(filePath, 'utf8');
  const parsed = yaml.load(original) || {};
  if (parsed.market_industries?.primary !== 'AI') continue;

  const newline = original.includes('\r\n') ? '\r\n' : '\n';
  const withoutExisting = removeManagedBlock(original);
  const tagMatches = withoutExisting.match(/^tags:/gm) || [];
  if (tagMatches.length !== 1) throw new Error(`Expected one top-level tags key in ${file}; found ${tagMatches.length}.`);

  const fit = assess(parsed);
  const block = dumpFounderFit(fit, newline);
  const proposed = withoutExisting.replace(/^tags:/m, `${block}tags:`);
  const parsedAfter = yaml.load(proposed) || {};

  if (removeManagedBlock(proposed) !== withoutExisting) {
    throw new Error(`Managed-block preservation check failed before writing ${file}.`);
  }
  if (parsedAfter.market_industries?.primary !== 'AI') {
    throw new Error(`AI primary tag changed in proposed document for ${file}.`);
  }
  if (parsedAfter.founder_fit?.assessment_version !== ASSESSMENT_VERSION) {
    throw new Error(`Founder-fit block failed schema check in ${file}.`);
  }
  prepared.push({ file, filePath, proposed, originalWithoutBlock: withoutExisting, fit });
}

if (prepared.length !== 2603) {
  throw new Error(`Expected 2,603 AI companies; found ${prepared.length}.`);
}

for (const item of prepared) {
  fs.writeFileSync(item.filePath, item.proposed, 'utf8');
}

const verdictCounts = new Map();
const statusCounts = new Map();
const segmentCounts = new Map();
const verdictBySegment = new Map();

for (const item of prepared) {
  const written = fs.readFileSync(item.filePath, 'utf8');
  const parsed = yaml.load(written) || {};
  if (removeManagedBlock(written) !== item.originalWithoutBlock) {
    throw new Error(`Post-write preservation check failed for ${item.file}.`);
  }
  if (parsed.founder_fit?.assessment_version !== ASSESSMENT_VERSION) {
    throw new Error(`Post-write founder_fit schema check failed for ${item.file}.`);
  }
  const verdict = parsed.founder_fit.verdict;
  const segment = parsed.founder_fit.company_problem.ai_market_segment;
  const segmentPath = [segment.l1, segment.l2, segment.l3].filter(Boolean).join(' > ');
  increment(verdictCounts, verdict);
  increment(statusCounts, parsed.status || '(unknown)');
  increment(segmentCounts, segmentPath);
  const key = `${segmentPath} :: ${verdict}`;
  increment(verdictBySegment, key);
}

fs.mkdirSync(outputDir, { recursive: true });
const reportLines = [
  '# Founder Fit Assessment',
  '',
  `Updated AI companies: ${prepared.length.toLocaleString('en-US')}`,
  `Assessment version: ${ASSESSMENT_VERSION}`,
  '',
  '## Verdict Distribution',
  '',
  '| Verdict | Companies |',
  '|---|---:|',
  ...sortCounts(verdictCounts).map(([verdict, count]) => `| ${verdict} | ${count.toLocaleString('en-US')} |`),
  '',
  '## Status Distribution',
  '',
  '| YC status | Companies |',
  '|---|---:|',
  ...sortCounts(statusCounts).map(([status, count]) => `| ${status} | ${count.toLocaleString('en-US')} |`),
  '',
  '## Largest AI Segments',
  '',
  '| Segment | Companies |',
  '|---|---:|',
  ...sortCounts(segmentCounts).slice(0, 40).map(([segment, count]) => `| ${segment} | ${count.toLocaleString('en-US')} |`),
  '',
  '## Segment Verdict Detail',
  '',
  '| Segment / Verdict | Companies |',
  '|---|---:|',
  ...sortCounts(verdictBySegment).map(([segmentVerdict, count]) => `| ${segmentVerdict} | ${count.toLocaleString('en-US')} |`),
  '',
];

fs.writeFileSync(path.join(outputDir, 'README.md'), reportLines.join('\n'), 'utf8');

console.log(`Wrote and verified founder_fit in ${prepared.length} AI YAML files.`);
console.log(`Verdicts: ${sortCounts(verdictCounts).map(([k, v]) => `${k}=${v}`).join(', ')}`);
console.log(`Report: ${path.join(outputDir, 'README.md')}`);
