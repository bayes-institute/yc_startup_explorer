import { Company, FounderFitVerdict } from '../types'

export const FOUNDER_FIT_ORDER: FounderFitVerdict[] = [
  'definitely_yes',
  'maybe',
  'definitely_no',
  'not_analyzed',
]

export const FOUNDER_FIT_LABELS: Record<FounderFitVerdict, string> = {
  definitely_yes: 'Definitely yes',
  maybe: 'Maybe',
  definitely_no: 'Definitely no',
  not_analyzed: 'Not analyzed',
}

export const FOUNDER_FIT_SHORT_LABELS: Record<FounderFitVerdict, string> = {
  definitely_yes: 'Fit: Yes',
  maybe: 'Fit: Maybe',
  definitely_no: 'Fit: No',
  not_analyzed: 'Not analyzed',
}

export const FOUNDER_FIT_STYLES: Record<FounderFitVerdict, string> = {
  definitely_yes: 'bg-emerald-50 text-emerald-700 hover:bg-emerald-100',
  maybe: 'bg-amber-50 text-amber-700 hover:bg-amber-100',
  definitely_no: 'bg-red-50 text-red-700 hover:bg-red-100',
  not_analyzed: 'bg-slate-100 text-slate-500 hover:bg-slate-200',
}

export function founderFitVerdict(company: Company): FounderFitVerdict {
  return company.founder_fit?.verdict ?? 'not_analyzed'
}

export function founderFitScore(company: Company): number {
  if (typeof company.founder_fit?.fit_score === 'number') return company.founder_fit.fit_score
  return -1
}
