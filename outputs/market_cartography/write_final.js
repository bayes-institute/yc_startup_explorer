const fs = require('fs'), path = require('path'), yaml = require('js-yaml')
const slugs  = ["ai","software","financial_services","healthcare","commerce_and_marketplaces","manufacturing","media_and_entertainment","professional_services","consumer_services","transportation_and_logistics","education","energy_and_climate","real_estate_and_construction","hospitality_and_travel","government_and_public_sector","agriculture","nonprofit_and_social_impact","telecommunications"]
const outDir  = 'C:/Users/udassag/OneDrive - MSCI Office 365/Desktop/yc/outputs/market_cartography'
const yamlDir = 'C:/Users/udassag/OneDrive - MSCI Office 365/Desktop/yc/yc_company_yamls'
const assignments = {}
for (const s of slugs) {
  const dir = path.join(outDir, s)
  if (!fs.existsSync(dir)) continue
  fs.readdirSync(dir)
    .filter(f => f.endsWith('.json') && (f.startsWith('assignments_batch_') || f.startsWith('assignments_final_') || f.startsWith('assignments_micro_')))
    .forEach(f => {
      try {
        const items = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8'))
        if (Array.isArray(items)) items.forEach(a => { if (a?.slug) assignments[a.slug] = a })
      } catch(e) {}
    })
}
console.log('Assignments loaded:', Object.keys(assignments).length)
let updated = 0, skipped = 0, errors = 0
for (const [cs, a] of Object.entries(assignments)) {
  const yp = path.join(yamlDir, cs + '.yaml')
  if (!fs.existsSync(yp)) { skipped++; continue }
  try {
    const doc = yaml.load(fs.readFileSync(yp, 'utf8'))
    if (!doc || typeof doc !== 'object') { skipped++; continue }
    if (!doc.market_industries) doc.market_industries = {}
    const seg = { l1: a.l1 || null }
    if (a.l2) seg.l2 = a.l2
    if (a.l3) seg.l3 = a.l3
    seg.confidence = typeof a.confidence === 'number' ? a.confidence : null
    if (a.adjacent) seg.adjacent = a.adjacent
    if (a.rationale) seg.rationale = a.rationale
    doc.market_industries.segment = seg
    fs.writeFileSync(yp, yaml.dump(doc, { lineWidth: -1 }))
    updated++
  } catch(e) { errors++ }
}
console.log('Updated:', updated, 'Skipped:', skipped, 'Errors:', errors)
