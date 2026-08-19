export interface Founder {
  name: string
  role: string
  avatar: string | null
}

export interface MarketIndustries {
  primary: string | null
  secondary: string | null
  segment: {
    l1: string | null
    l2?: string | null
    l3?: string | null
    confidence?: number | null
    adjacent?: string | null
    rationale?: string | null
  } | null
}

export type FounderFitVerdict = 'definitely_yes' | 'maybe' | 'definitely_no' | 'not_analyzed'

export interface FounderFit {
  assessment_version: string
  verdict: Exclude<FounderFitVerdict, 'not_analyzed'>
  fit_score: number
  confidence: 'high' | 'medium' | 'low' | string
  one_line_reason: string
  founder_profile_lens: {
    archetype: string
    evaluation_lens: string
    location_constraint: string
    cashflow_constraint: string
  }
  company_problem: {
    yc_status: string | null
    ai_market_segment: {
      l1: string | null
      l2: string | null
      l3: string | null
    }
    problem_summary: string
    likely_buyer: string
    india_entry_read: string
  }
  fit_dimensions: Record<string, string>
  positive_signals: string[]
  risk_flags: string[]
  conservative_reasoning: string
  suggested_wedge: {
    india_first_wedge: string
    service_to_product_path: string
    first_90_day_validation: string
    roi_hypothesis: string
  }
  decision_gate: {
    pursue_if: string[]
    avoid_if: string[]
    partner_needed: {
      required: boolean
      reason: string
    }
  }
}

export interface Company {
  slug: string
  name: string
  tagline: string | null
  description: string | null
  batch: string | null
  batch_name: string | null
  status: string | null
  year_founded: number | null
  team_size: number | null
  location: string | null
  city: string | null
  country: string | null
  market_industries: MarketIndustries
  logo_url: string | null
  website: string | null
  linkedin: string | null
  twitter: string | null
  founders: Founder[]
  has_analysis: boolean
  founder_fit: FounderFit | null
}

export interface ActiveFilters {
  batches: Set<string>
  statuses: Set<string>
  countries: Set<string>
  teamSize: string | null  // 'tiny' | 'small' | 'mid' | 'large' | null
  founderFit: Set<FounderFitVerdict>
}

export interface MarketScope {
  industry: string | null
  l1: string | null
  l2: string | null
  l3: string | null
}
