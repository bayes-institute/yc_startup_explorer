import json, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('C:/Users/udassag/OneDrive - MSCI Office 365/Desktop/yc/outputs/market_cartography/corpus/ai.json', 'r', encoding='utf-8') as f:
    companies = json.load(f)

with open('C:/Users/udassag/OneDrive - MSCI Office 365/Desktop/yc/outputs/ai_market_cartography/ai_market_cartography.json', 'r', encoding='utf-8') as f:
    old_data = json.load(f)

old_assignments = old_data.get('assignments', [])
old_slugs = set(a['slug'] for a in old_assignments)
new_companies = [c for c in companies if c['slug'] not in old_slugs]
print('New companies count:', len(new_companies))

def classify(company):
    tagline = company.get('tagline', '') or ''
    desc = company.get('description', '') or ''
    text = (tagline + ' ' + desc).lower()

    # Enabling AI - Compute & Silicon
    if any(kw in text for kw in ['accelerator chip', 'ai chip', 'gpu cloud', 'semiconductor', 'silicon for ai', 'custom silicon', 'cloud gpu', 'distributed training']):
        return ('Enabling AI', 'Compute & Silicon', 'Cloud, GPU & Distributed Compute')

    # Enabling AI - Models & Training
    if any(kw in text for kw in ['fine-tun', 'model training', 'training data curation', 'model optimization', 'model compression', 'rlhf', 'preference learning']):
        return ('Enabling AI', 'Models & Training', 'Training, Fine-tuning & Optimization')
    if any(kw in text for kw in ['foundation model', 'frontier model', 'base model', 'large language model provider']):
        return ('Enabling AI', 'Models & Training', 'Foundation & Domain Models')

    # Enabling AI - Data & Context
    if any(kw in text for kw in ['synthetic data', 'data annotation', 'data labeling', 'data for ai', 'training dataset', 'human feedback data']):
        return ('Enabling AI', 'Data & Context', 'Synthetic & Multimodal Data')
    if any(kw in text for kw in ['vector database', 'embedding store', 'rag pipeline', 'retrieval augmented', 'memory layer', 'knowledge graph for ai']):
        return ('Enabling AI', 'Data & Context', 'Retrieval, Memory & Knowledge')
    if any(kw in text for kw in ['data pipeline', 'etl for ai', 'data integration', 'data warehouse', 'data platform for ml']):
        return ('Enabling AI', 'Data & Context', 'Data Pipelines & Transformation')
    if any(kw in text for kw in ['data acquisition', 'data collection for ai', 'web scraping for ai']):
        return ('Enabling AI', 'Data & Context', 'Data Acquisition & Labeling')

    # Enabling AI - Build & Orchestrate
    if any(kw in text for kw in ['agent framework', 'agent orchestration', 'multi-agent system', 'agent runtime', 'mcp server', 'agent protocol']):
        return ('Enabling AI', 'Build & Orchestrate', 'Agent Frameworks & Orchestration')
    if any(kw in text for kw in ['voice ai platform', 'voice agent infrastructure', 'speech synthesis api', 'text-to-speech api', 'speech recognition api', 'voice model provider', 'audio ai model', 'audio data for ai labs', 'voice sdk']):
        return ('Enabling AI', 'Build & Orchestrate', 'Voice & Speech Infrastructure')
    if any(kw in text for kw in ['ai app builder', 'ai api platform', 'no-code ai', 'low-code ai', 'react component for ai', 'ai component library', 'ai sdk']):
        return ('Enabling AI', 'Build & Orchestrate', 'AI App Builders & APIs')
    if any(kw in text for kw in ['browser automation', 'computer use agent', 'desktop automation', 'web agent', 'browser agent']):
        return ('Enabling AI', 'Build & Orchestrate', 'Browser & Computer-Use Infrastructure')

    # Enabling AI - Deploy & Control
    if any(kw in text for kw in ['model serving', 'inference infrastructure', 'mlops', 'model deployment', 'llm serving']):
        return ('Enabling AI', 'Deploy & Control', 'Inference, Serving & MLOps')
    if any(kw in text for kw in ['llm evaluation', 'ai observability', 'ai monitoring', 'ai testing platform', 'ai quality', 'benchmark for llm', 'eval framework']):
        return ('Enabling AI', 'Deploy & Control', 'Evaluation, Observability & FinOps')
    if any(kw in text for kw in ['ai security platform', 'ai safety', 'ai governance platform', 'ai red team', 'ai guardrail', 'agent authorization', 'zero-trust for ai', 'ai access control']):
        return ('Enabling AI', 'Deploy & Control', 'AI Security, Safety & Governance')

    # Healthcare
    if any(kw in text for kw in ['clinical documentation', 'medical imaging', 'clinical decision', 'ehr integration', 'radiology ai', 'pathology ai', 'clinical workflow']):
        return ('Vertical Intelligence', 'Healthcare Delivery', 'Clinical Care, Diagnostics & Documentation')
    if any(kw in text for kw in ['revenue cycle', 'prior authorization', 'medical billing', 'patient scheduling', 'patient intake', 'claims processing', 'healthcare administration']):
        return ('Vertical Intelligence', 'Healthcare Delivery', 'Administration, RCM & Patient Access')
    if any(kw in text for kw in ['drug discovery', 'protein folding', 'genomics ai', 'molecular biology ai', 'computational biology', 'therapeutic discovery', 'biopharma ai']):
        return ('Vertical Intelligence', 'Life Sciences', 'Drug Discovery & Biological R&D')
    if any(kw in text for kw in ['clinical trial', 'lab automation ai', 'biomanufacturing', 'pharma manufacturing', 'laboratory informatics']):
        return ('Vertical Intelligence', 'Life Sciences', 'Labs, Trials & Biomanufacturing')

    # Financial Services
    if any(kw in text for kw in ['insurance claim', 'insurance underwriting', 'insurtech', 'insurance broker ai', 'insurance operations']):
        return ('Vertical Intelligence', 'Financial Services & Insurance', 'Insurance Distribution & Operations')
    if any(kw in text for kw in ['fraud detection', 'kyc automation', 'aml compliance', 'identity verification ai', 'financial crime']):
        return ('Vertical Intelligence', 'Financial Services & Insurance', 'Fraud, Identity & Financial Compliance')
    if any(kw in text for kw in ['banking ai', 'lending ai', 'payment ai', 'wealth management ai', 'trading ai', 'credit underwriting', 'debt collection ai', 'collections ai']):
        return ('Vertical Intelligence', 'Financial Services & Insurance', 'Banking, Lending, Payments & Investing')

    # Built World
    if any(kw in text for kw in ['construction ai', 'contractor ai', 'jobsite ai', 'estimating software', 'construction workflow']):
        return ('Vertical Intelligence', 'Built World', 'Construction & Field Operations')
    if any(kw in text for kw in ['real estate ai', 'property management ai', 'proptech ai', 'architecture ai', 'building management']):
        return ('Vertical Intelligence', 'Built World', 'Real Estate, Architecture & Property')

    # Industrial
    if any(kw in text for kw in ['energy management ai', 'grid optimization', 'utility ai', 'solar optimization', 'battery optimization', 'climate intelligence', 'carbon tracking']):
        return ('Vertical Intelligence', 'Industrial & Natural World', 'Energy, Climate & Utilities')
    if any(kw in text for kw in ['manufacturing ai', 'factory automation ai', 'industrial inspection', 'predictive maintenance', 'quality control ai']):
        return ('Vertical Intelligence', 'Industrial & Natural World', 'Manufacturing, Quality & Maintenance')
    if any(kw in text for kw in ['farm ai', 'crop ai', 'agriculture ai', 'livestock ai', 'food system ai']):
        return ('Vertical Intelligence', 'Industrial & Natural World', 'Agriculture & Food Systems')
    if any(kw in text for kw in ['materials science ai', 'material discovery', 'simulation for engineering']):
        return ('Vertical Intelligence', 'Industrial & Natural World', 'Materials & Scientific Engineering')

    # Movement & Commerce
    if any(kw in text for kw in ['logistics ai', 'supply chain ai', 'fleet management ai', 'freight ai', 'warehouse ai', 'route optimization']):
        return ('Vertical Intelligence', 'Movement & Commerce', 'Logistics, Supply Chain & Fleet')
    if any(kw in text for kw in ['automotive ai', 'car dealership ai', 'mobility service ai']):
        return ('Vertical Intelligence', 'Movement & Commerce', 'Automotive & Mobility Services')
    if any(kw in text for kw in ['ecommerce ai', 'retail ai', 'merchandising ai', 'pricing ai', 'marketplace ai']):
        return ('Vertical Intelligence', 'Movement & Commerce', 'Retail & E-commerce Operations')
    if any(kw in text for kw in ['restaurant ai', 'hospitality ai', 'hotel ai', 'travel ai', 'food ordering ai']):
        return ('Vertical Intelligence', 'Movement & Commerce', 'Restaurants, Hospitality & Travel')

    # Public Sector
    if any(kw in text for kw in ['government ai', 'civic ai', 'public sector ai', 'permitting ai']):
        return ('Vertical Intelligence', 'Public Sector', 'Government & Public Administration')
    if any(kw in text for kw in ['defense ai', 'aerospace ai', 'military ai', 'space ai', 'satellite ai', 'public safety ai']):
        return ('Vertical Intelligence', 'Public Sector', 'Defense, Aerospace & Public Safety')

    # Education
    if any(kw in text for kw in ['classroom ai', 'teacher ai', 'curriculum ai', 'k-12 ai', 'school ai', 'university ai']):
        return ('Vertical Intelligence', 'Education & Training', 'Institutional Learning & Teaching')
    if any(kw in text for kw in ['workforce training ai', 'employee training ai', 'upskilling ai', 'skill simulation']):
        return ('Vertical Intelligence', 'Education & Training', 'Workforce & Skills Training')

    # Media & Entertainment
    if any(kw in text for kw in ['media production ai', 'film ai', 'studio ai', 'rights management ai', 'content distribution ai']):
        return ('Vertical Intelligence', 'Media & Entertainment', 'Media, Creator & Entertainment Operations')
    if any(kw in text for kw in ['game studio ai', 'esports ai', 'sports analytics ai']):
        return ('Vertical Intelligence', 'Media & Entertainment', 'Gaming & Sports Industry Tools')

    # Horizontal Work - Software Engineering
    if any(kw in text for kw in ['coding assistant', 'code generation', 'developer productivity', 'code review ai', 'documentation ai']):
        return ('Horizontal Work', 'Software Engineering & IT', 'Coding, Build & Documentation')
    if any(kw in text for kw in ['software testing ai', 'qa ai', 'quality assurance ai', 'application security ai', 'pentest ai']):
        return ('Horizontal Work', 'Software Engineering & IT', 'Testing, Quality & App Security')
    if any(kw in text for kw in ['devops ai', 'sre ai', 'incident response ai', 'cloud ops ai', 'it operations ai']):
        return ('Horizontal Work', 'Software Engineering & IT', 'DevOps, SRE & IT Operations')

    # Horizontal Work - Revenue
    if any(kw in text for kw in ['sales ai', 'sales automation', 'lead generation ai', 'sdr ai', 'outbound sales ai', 'crm ai', 'sales intelligence', 'b2b sales ai']):
        return ('Horizontal Work', 'Revenue', 'Sales & Prospecting')
    if any(kw in text for kw in ['marketing ai', 'advertising ai', 'seo ai', 'brand ai', 'campaign ai', 'growth marketing ai']):
        return ('Horizontal Work', 'Revenue', 'Marketing, Advertising & Growth')
    if any(kw in text for kw in ['customer support ai', 'customer service ai', 'contact center ai', 'helpdesk ai', 'support chatbot']):
        return ('Horizontal Work', 'Revenue', 'Customer Support & Success')

    # Horizontal Work - Knowledge & Creation
    if any(kw in text for kw in ['enterprise search ai', 'business intelligence ai', 'research ai', 'analytics ai', 'decision support ai']):
        return ('Horizontal Work', 'Knowledge & Creation', 'Search, Research & Analytics')
    if any(kw in text for kw in ['meeting ai', 'document ai', 'collaboration ai', 'note-taking ai', 'email ai', 'communication ai']):
        return ('Horizontal Work', 'Knowledge & Creation', 'Meetings, Documents & Collaboration')
    if any(kw in text for kw in ['content creation ai', 'design ai', 'video creation ai', 'image generation ai', 'creative ai']):
        return ('Horizontal Work', 'Knowledge & Creation', 'Content, Design & Media Production')

    # Horizontal Work - Business Operations
    if any(kw in text for kw in ['accounting ai', 'accounts payable ai', 'procurement ai', 'spend management ai', 'invoice ai', 'finance workflow ai']):
        return ('Horizontal Work', 'Business Operations', 'Finance, Accounting & Procurement')
    if any(kw in text for kw in ['legal ai', 'contract ai', 'compliance ai', 'audit ai', 'risk management ai']):
        return ('Horizontal Work', 'Business Operations', 'Legal, Compliance & Risk')
    if any(kw in text for kw in ['recruiting ai', 'hiring ai', 'hr ai', 'people analytics ai', 'workforce ai']):
        return ('Horizontal Work', 'Business Operations', 'HR, Recruiting & Workforce')
    if any(kw in text for kw in ['workflow automation', 'business process ai', 'back office ai', 'rpa ai', 'process automation ai']):
        return ('Horizontal Work', 'Business Operations', 'General Workflow & Back Office')
    if any(kw in text for kw in ['ai coworker', 'digital worker', 'ai employee', 'enterprise agent platform']):
        return ('Horizontal Work', 'Business Operations', 'Enterprise Agents & AI Coworkers')

    # Personal AI
    if any(kw in text for kw in ['personal assistant', 'consumer assistant', 'personal search']):
        return ('Personal AI', 'Assist & Discover', 'Personal Assistants & Search')
    if any(kw in text for kw in ['personal creation', 'consumer creation', 'personal design tool', 'personal productivity']):
        return ('Personal AI', 'Create & Produce', 'Personal Creation & Productivity')
    if any(kw in text for kw in ['tutoring ai', 'personal tutor', 'language learning ai', 'study ai', 'career ai']):
        return ('Personal AI', 'Learn & Advance', 'Learning, Tutoring & Career')
    if any(kw in text for kw in ['personal health ai', 'fitness ai', 'nutrition ai', 'mental health ai', 'wellness ai']):
        return ('Personal AI', 'Health & Wellbeing', 'Personal Health, Fitness & Wellness')
    if any(kw in text for kw in ['social ai', 'companion ai', 'dating ai', 'community ai']):
        return ('Personal AI', 'Relate & Belong', 'Social, Companionship & Communication')
    if any(kw in text for kw in ['consumer gaming', 'entertainment consumer', 'interactive fiction']):
        return ('Personal AI', 'Play & Experience', 'Games & Entertainment')
    if any(kw in text for kw in ['personal finance ai', 'shopping ai', 'home assistant ai']):
        return ('Personal AI', 'Manage Life', 'Personal Finance, Shopping & Home')

    # Embodied AI
    if any(kw in text for kw in ['humanoid robot', 'robotic arm', 'robot platform', 'robotics foundation']):
        return ('Embodied AI', 'Robotics Platforms', 'General Robotics & Enabling Hardware')
    if any(kw in text for kw in ['industrial robot', 'warehouse robot', 'agricultural robot', 'field robot']):
        return ('Embodied AI', 'Industrial Autonomy', 'Industrial, Warehouse & Field Robots')
    if any(kw in text for kw in ['autonomous vehicle', 'self-driving', 'autonomous drone', 'delivery robot', 'autonomous navigation']):
        return ('Embodied AI', 'Autonomous Mobility', 'Vehicles, Drones & Navigation')
    if any(kw in text for kw in ['surgical robot', 'medical robot', 'rehabilitation robot', 'care robot']):
        return ('Embodied AI', 'Medical & Care Robotics', 'Medical, Surgical & Care Robots')
    if any(kw in text for kw in ['defense robot', 'military drone system', 'autonomous defense hardware']):
        return ('Embodied AI', 'Defense & Space Autonomy', 'Defense, Aerospace & Space Systems')
    if any(kw in text for kw in ['home robot', 'consumer robot', 'domestic robot']):
        return ('Embodied AI', 'Consumer Robotics', 'Home & Consumer Robots')

    return None

unclassified = []
classified_counts = {}
for c in new_companies:
    result = classify(c)
    if result:
        path = ' > '.join(result)
        classified_counts[path] = classified_counts.get(path, 0) + 1
    else:
        unclassified.append(c)

print('\nClassified new companies:')
for path, cnt in sorted(classified_counts.items(), key=lambda x: x[1], reverse=True):
    print(f'  {cnt:4d}  {path}')
print(f'\nUnclassified: {len(unclassified)}')
print('\nSample unclassified (first 30):')
for c in unclassified[:30]:
    tagline = c.get('tagline', '') or ''
    print(f"  {c['slug']}: {c['name']} | {tagline[:70]}")
