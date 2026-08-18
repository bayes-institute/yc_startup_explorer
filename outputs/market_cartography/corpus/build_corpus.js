const fs = require('fs'), path = require('path'), yaml = require('js-yaml')
const yamlDir = 'C:/Users/udassag/OneDrive - MSCI Office 365/Desktop/yc/yc_company_yamls'
const outDir  = 'C:/Users/udassag/OneDrive - MSCI Office 365/Desktop/yc/outputs/market_cartography/corpus'
const slugMap = {
  'AI': 'ai',
  'Software': 'software',
  'Financial Services': 'financial_services',
  'Healthcare': 'healthcare',
  'Commerce & Marketplaces': 'commerce_and_marketplaces',
  'Manufacturing': 'manufacturing',
  'Media & Entertainment': 'media_and_entertainment',
  'Professional Services': 'professional_services',
  'Consumer Services': 'consumer_services',
  'Transportation & Logistics': 'transportation_and_logistics',
  'Education': 'education',
  'Energy & Climate': 'energy_and_climate',
  'Real Estate & Construction': 'real_estate_and_construction',
  'Hospitality & Travel': 'hospitality_and_travel',
  'Government & Public Sector': 'government_and_public_sector',
  'Agriculture': 'agriculture',
  'Nonprofit & Social Impact': 'nonprofit_and_social_impact',
  'Telecommunications': 'telecommunications'
}
fs.mkdirSync(outDir, { recursive: true })
const files = fs.readdirSync(yamlDir).filter(f => f.endsWith('.yaml'))
const groups = {}
for (const f of files) {
  try {
    const d = yaml.load(fs.readFileSync(path.join(yamlDir, f), 'utf8'))
    if (!d || typeof d !== 'object') continue
    const pri = d.market_industries && d.market_industries.primary
    if (!pri) continue
    const slug = slugMap[pri]
    if (!slug) continue
    if (!groups[slug]) groups[slug] = []
    groups[slug].push({
      slug: String(d.slug || f.replace('.yaml','')),
      name: String(d.name || ''),
      tagline: d.tagline ? String(d.tagline).slice(0,200) : null,
      description: d.description ? String(d.description).slice(0,500) : null,
      status: d.status ? String(d.status) : null,
      batch: d.batch ? String(d.batch) : null,
      city: d.city ? String(d.city) : null,
      country: d.country ? String(d.country) : null,
    })
  } catch(e) { /* skip bad files */ }
}
const manifest = { industries: [] }
for (const [slug, companies] of Object.entries(groups)) {
  companies.sort((a,b) => a.slug.localeCompare(b.slug))
  fs.writeFileSync(path.join(outDir, slug + '.json'), JSON.stringify(companies, null, 2))
  const ind = [{"name":"AI","slug":"ai"},{"name":"Software","slug":"software"},{"name":"Financial Services","slug":"financial_services"},{"name":"Healthcare","slug":"healthcare"},{"name":"Commerce & Marketplaces","slug":"commerce_and_marketplaces"},{"name":"Manufacturing","slug":"manufacturing"},{"name":"Media & Entertainment","slug":"media_and_entertainment"},{"name":"Professional Services","slug":"professional_services"},{"name":"Consumer Services","slug":"consumer_services"},{"name":"Transportation & Logistics","slug":"transportation_and_logistics"},{"name":"Education","slug":"education"},{"name":"Energy & Climate","slug":"energy_and_climate"},{"name":"Real Estate & Construction","slug":"real_estate_and_construction"},{"name":"Hospitality & Travel","slug":"hospitality_and_travel"},{"name":"Government & Public Sector","slug":"government_and_public_sector"},{"name":"Agriculture","slug":"agriculture"},{"name":"Nonprofit & Social Impact","slug":"nonprofit_and_social_impact"},{"name":"Telecommunications","slug":"telecommunications"}].find(i => i.slug === slug)
  manifest.industries.push({ name: ind ? ind.name : slug, slug, company_count: companies.length })
}
manifest.industries.sort((a,b) => b.company_count - a.company_count)
fs.writeFileSync(path.join(outDir, 'manifest.json'), JSON.stringify(manifest, null, 2))
for (const i of manifest.industries) console.log(i.name + ': ' + i.company_count)
