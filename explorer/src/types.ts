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
}

export interface ActiveFilters {
  batches: Set<string>
  statuses: Set<string>
  countries: Set<string>
  teamSize: string | null  // 'tiny' | 'small' | 'mid' | 'large' | null
}

export interface MarketScope {
  industry: string | null
  l1: string | null
  l2: string | null
  l3: string | null
}
