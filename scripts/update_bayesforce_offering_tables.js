const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const sourcePath = path.join(root, 'outputs', 'geography_fit', 'universal_competition_clusters.md');
const suitePath = path.join(root, 'outputs', 'bayesforce_fit', 'bayesforce_offering_suite.md');

const source = fs.readFileSync(sourcePath, 'utf8');
let suite = fs.readFileSync(suitePath, 'utf8');

const functionIds = new Map([
  ['AI outbound sales development and personalized outreach', 'F01'],
  ['GTM intent, lead intelligence and ABM prioritization', 'F02'],
  ['Website inbound lead capture, qualification and booking', 'F03'],
  ['Sales CRM and revenue workflow automation', 'F04'],
  ['Sales call intelligence, coaching and enablement', 'F05'],
  ['Sales relationship intelligence and introductions', 'F06'],
  ['Sales collateral, proposals, RFPs and deal rooms', 'F07'],
  ['Customer success, renewals and expansion', 'F08'],
  ['B2B software implementation and onboarding automation', 'F09'],
  ['Customer support ticket resolution and helpdesk agents', 'F10'],
  ['Support knowledge bases and customer-facing documentation', 'F11'],
  ['CX conversation analysis and customer intelligence', 'F12'],
  ['AI-moderated user research and interviews', 'F13'],
  ['Product analytics and user-behavior diagnosis', 'F14'],
  ['Product discovery, feedback synthesis and roadmap prioritization', 'F15'],
  ['Business intelligence and AI data analysis', 'F16'],
  ['Decision intelligence and semantic business data models', 'F17'],
  ['Automated management reports and strategy deliverables', 'F18'],
  ['Meeting capture, notes and follow-up automation', 'F19'],
  ['Presentation and slide-deck generation', 'F20'],
  ['Spreadsheet, Excel and programmable modeling', 'F21'],
  ['Document intake, extraction and workflow execution', 'F22'],
  ['General enterprise workflow and AI-agent automation', 'F23'],
  ['Workflow discovery and process redesign', 'F24'],
  ['Company brain and AI workforce orchestration', 'F25'],
  ['Enterprise knowledge search and contextual answers', 'F26'],
  ['Work management, projects and goals', 'F27'],
  ['Internal tools and custom business applications', 'F28'],
  ['Product management and product development lifecycle', 'F29'],
  ['Product adoption and in-app guidance', 'F30'],
  ['AI recruiting, sourcing and candidate screening', 'F31'],
  ['Recruiting ATS, CRM and executive-search operations', 'F32'],
  ['Employee service desk and HR operations', 'F33'],
  ['Workforce planning, compensation and headcount management', 'F34'],
  ['Workplace wellbeing and organizational culture analytics', 'F35'],
  ['Translation and language operations', 'F36'],
  ['Contact-center training and quality assurance', 'F37'],
  ['Event guest and in-person networking intelligence', 'F38'],
  ['Appointment filling and local service lead generation', 'F39'],
]);

const tableLines = source
  .split(/\r?\n/)
  .filter(line => line.startsWith('| ') && !line.startsWith('| Function |') && !line.startsWith('|---'));

const rows = new Map();
const functionNames = new Map();
for (const line of tableLines) {
  const cells = line.split('|').slice(1, -1).map(cell => cell.trim());
  if (cells.length !== 4) throw new Error(`Unexpected source table row: ${line}`);
  const functionName = cells[0].split('<br>')[0].trim();
  const id = functionIds.get(functionName);
  if (!id) throw new Error(`No canonical function ID for ${functionName}`);
  rows.set(functionName, { id, cells });
  functionNames.set(id, functionName);
}

function functionBullets(ids) {
  const missing = ids.filter(id => !functionNames.has(id));
  if (missing.length) throw new Error(`Missing requested function names: ${missing.join(', ')}`);
  return ids.map(id => `- (${id}) ${functionNames.get(id)}`).join('\n');
}

function functionUniverseTable() {
  return [
    '| Function | Company Count | List of Companies | Additional Inspiration |',
    '|---|---:|---|---|',
    ...tableLines.map(line => {
      const cells = line.split('|').slice(1, -1).map(cell => cell.trim());
      const functionName = cells[0].split('<br>')[0].trim();
      const row = rows.get(functionName);
      return `| (${row.id}) ${cells[0]} | ${cells.slice(1).join(' | ')} |`;
    }),
  ].join('\n');
}

const functionUniverse = [
  '## Bayesforce Function Universe',
  '',
  'The 39 functions below are the shared research and competition universe for Bayesforce. They are not 39 separate products. The five products use selected functions as primary capabilities, while the remaining functions are explicitly treated later in this document.',
  '',
  'The table contains the 186 Universal Class companies and 215 Additional Inspiration references from the competition analysis. Universal companies are the primary function references; Additional Inspiration companies are secondary references that perform a similar kind of job but were not classified as Universal.',
  '',
  'A company is grouped with another company when a buyer could reasonably use either product or service to perform the same primary job. Small differences in model, interface, integrations, or positioning are deliberately ignored; adjacent tools remain separate when one is mainly an input, layer, channel, or downstream consumer of the other.',
  '',
  functionUniverseTable(),
].join('\n');

const universeHeading = '## Bayesforce Function Universe';
const architectureHeading = '## Bayesforce Product Architecture';
const existingUniverseStart = suite.indexOf(universeHeading);
if (existingUniverseStart !== -1) {
  const existingUniverseEnd = suite.indexOf(architectureHeading, existingUniverseStart);
  if (existingUniverseEnd === -1) throw new Error('Could not find Product Architecture after existing Function Universe.');
  suite = `${suite.slice(0, existingUniverseStart)}${functionUniverse}\n\n${suite.slice(existingUniverseEnd)}`;
} else {
  const idNote = 'Function IDs use the canonical order in `outputs/geography_fit/universal_competition_clusters.md` and are written as `(F01)` through `(F39)`.';
  const idNoteEnd = suite.indexOf(idNote);
  if (idNoteEnd === -1) throw new Error('Could not find the canonical function ID note.');
  const insertAt = idNoteEnd + idNote.length;
  suite = `${suite.slice(0, insertAt)}\n\n${functionUniverse}${suite.slice(insertAt)}`;
}

const sections = [
  {
    heading: '**Primary functions from the 39-function map:**',
    next: '**Commercial judgment:**',
    ids: ['F25', 'F26', 'F22', 'F19'],
  },
  {
    heading: '**Primary functions:**',
    next: '**Best initial buyers:**',
    ids: ['F16', 'F17', 'F18', 'F21'],
  },
  {
    heading: '**Primary functions:**',
    next: '**Commercial judgment:**',
    ids: ['F24', 'F23', 'F28', 'F27'],
  },
  {
    heading: '**Primary functions:**',
    next: '**Why it is not first:**',
    ids: ['F02', 'F03', 'F01', 'F04', 'F05', 'F07', 'F06'],
  },
  {
    heading: '**Primary functions:**',
    next: '**Fast proof of value:**',
    ids: ['F10', 'F11', 'F12', 'F08'],
  },
];

let searchFrom = 0;
for (const section of sections) {
  const start = suite.indexOf(section.heading, searchFrom);
  if (start === -1) throw new Error(`Section heading not found: ${section.heading}`);
  const contentStart = start + section.heading.length;
  const next = suite.indexOf(section.next, contentStart);
  if (next === -1) throw new Error(`Section boundary not found: ${section.next}`);
  const replacement = `${section.heading}\n\n${functionBullets(section.ids)}\n\n`;
  suite = `${suite.slice(0, start)}${replacement}${suite.slice(next)}`;
  searchFrom = start + replacement.length;
}

fs.writeFileSync(suitePath, suite, 'utf8');
console.log(`Updated the consolidated function table and ${sections.length} product function lists from ${sourcePath}.`);
