import { Company } from '../types'
import { FOUNDER_FIT_LABELS, FOUNDER_FIT_STYLES, founderFitVerdict } from '../lib/founderFit'

interface Props {
  company: Company
  onClose: () => void
}

function Section({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <section className="border-b border-slate-100 px-5 py-5 last:border-b-0">
      <h3 className="text-[11px] font-semibold uppercase tracking-[0.12em] text-slate-400">{title}</h3>
      <div className="mt-3">{children}</div>
    </section>
  )
}

function Metric({ label, value }: { label: string; value: string | number | boolean | null | undefined }) {
  return (
    <div className="rounded-lg border border-slate-100 bg-slate-50 px-3 py-2">
      <p className="text-[10px] font-medium uppercase tracking-wide text-slate-400">{label.replace(/_/g, ' ')}</p>
      <p className="mt-1 text-xs font-semibold text-slate-800">{String(value ?? 'Not available').replace(/_/g, ' ')}</p>
    </div>
  )
}

function ListBlock({ items }: { items: string[] }) {
  return (
    <ul className="space-y-2">
      {items.map((item, index) => (
        <li key={index} className="rounded-lg bg-slate-50 px-3 py-2 text-xs leading-5 text-slate-600">{item}</li>
      ))}
    </ul>
  )
}

export default function FounderFitDetail({ company, onClose }: Props) {
  const fit = company.founder_fit
  const verdict = founderFitVerdict(company)
  const segment = fit?.company_problem.ai_market_segment ?? company.market_industries.segment
  const segmentPath = [segment?.l1, segment?.l2, segment?.l3].filter(Boolean).join(' / ')

  return (
    <div className="fixed inset-0 z-[90] flex items-end justify-center bg-slate-950/35 p-0 backdrop-blur-[2px] sm:items-center sm:p-6" role="dialog" aria-modal="true" aria-label={`${company.name} founder fit`}>
      <div className="flex max-h-[94vh] w-full max-w-3xl flex-col overflow-hidden rounded-t-2xl bg-white shadow-2xl sm:rounded-2xl">
        <div className="shrink-0 border-b border-slate-200 px-5 py-4">
          <div className="flex items-start justify-between gap-4">
            <div className="min-w-0">
              <p className="text-[10px] font-semibold uppercase tracking-[0.14em] text-orange-600">Founder fit</p>
              <h2 className="mt-1 truncate text-lg font-semibold text-slate-900">{company.name}</h2>
              {segmentPath && <p className="mt-1 truncate text-xs text-slate-500">{segmentPath}</p>}
            </div>
            <button onClick={onClose} className="rounded-lg p-2 text-slate-400 hover:bg-slate-100 hover:text-slate-700" aria-label="Close founder fit">
              <svg className="h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M6 6l12 12M18 6L6 18" strokeWidth="2" strokeLinecap="round" /></svg>
            </button>
          </div>

          <div className="mt-4 flex flex-wrap items-center gap-2">
            <span className={`rounded-lg px-2.5 py-1.5 text-xs font-semibold ${FOUNDER_FIT_STYLES[verdict]}`}>{FOUNDER_FIT_LABELS[verdict]}</span>
            {fit && <span className="rounded-lg bg-slate-100 px-2.5 py-1.5 text-xs font-semibold text-slate-700">Score {fit.fit_score}</span>}
            {fit && <span className="rounded-lg bg-slate-100 px-2.5 py-1.5 text-xs font-semibold capitalize text-slate-700">{fit.confidence} confidence</span>}
          </div>
        </div>

        <div className="min-h-0 flex-1 overflow-y-auto">
          {!fit ? (
            <Section title="Not Yet Analyzed">
              <p className="text-sm leading-6 text-slate-600">
                This company does not have a founder-fit assessment yet. Treat it as unanalyzed until its YAML
                receives the standardized assessment block.
              </p>
            </Section>
          ) : (
            <>
              <Section title="Verdict">
                <p className="text-sm leading-6 text-slate-700">{fit.one_line_reason}</p>
              </Section>

              <Section title="Problem Context">
                <div className="grid gap-2 sm:grid-cols-2">
                  <Metric label="YC status" value={fit.company_problem.yc_status} />
                  <Metric label="Likely buyer" value={fit.company_problem.likely_buyer} />
                  <Metric label="India entry" value={fit.company_problem.india_entry_read} />
                  <Metric label="Problem summary" value={fit.company_problem.problem_summary} />
                </div>
              </Section>

              <Section title="Fit Dimensions">
                <div className="grid gap-2 sm:grid-cols-3">
                  {Object.entries(fit.fit_dimensions).map(([key, value]) => <Metric key={key} label={key} value={value} />)}
                </div>
              </Section>

              <Section title="Positive Signals">
                <ListBlock items={fit.positive_signals} />
              </Section>

              <Section title="Risk Flags">
                <ListBlock items={fit.risk_flags} />
              </Section>

              <Section title="Suggested Wedge">
                <div className="space-y-2">
                  <Metric label="India first wedge" value={fit.suggested_wedge.india_first_wedge} />
                  <Metric label="Service to product path" value={fit.suggested_wedge.service_to_product_path} />
                  <Metric label="First 90 day validation" value={fit.suggested_wedge.first_90_day_validation} />
                  <Metric label="ROI hypothesis" value={fit.suggested_wedge.roi_hypothesis} />
                </div>
              </Section>

              <Section title="Decision Gate">
                <div className="grid gap-4 sm:grid-cols-2">
                  <div>
                    <p className="mb-2 text-xs font-semibold text-slate-800">Pursue if</p>
                    <ListBlock items={fit.decision_gate.pursue_if} />
                  </div>
                  <div>
                    <p className="mb-2 text-xs font-semibold text-slate-800">Avoid if</p>
                    <ListBlock items={fit.decision_gate.avoid_if} />
                  </div>
                </div>
                <div className="mt-3 rounded-lg border border-slate-100 bg-slate-50 px-3 py-2">
                  <p className="text-xs font-semibold text-slate-800">
                    Partner needed: {fit.decision_gate.partner_needed.required ? 'Yes' : 'No'}
                  </p>
                  <p className="mt-1 text-xs leading-5 text-slate-600">{fit.decision_gate.partner_needed.reason}</p>
                </div>
              </Section>

              <Section title="Conservative Reasoning">
                <p className="text-xs leading-5 text-slate-600">{fit.conservative_reasoning}</p>
              </Section>
            </>
          )}
        </div>
      </div>
    </div>
  )
}
