/** Quote request and response types matching backend schemas */

export type CoverageType = 'COMPREHENSIVE' | 'THIRD_PARTY' | 'FIRE_THEFT'
export type ClaimType = 'COLLISION' | 'THIRD_PARTY' | 'FIRE' | 'THEFT' | 'OTHER'
export type ClaimSeverity = 'MINOR' | 'MEDIUM' | 'MAJOR' | 'TOTAL_LOSS'
export type VehicleUse = 'PERSONAL' | 'COMMERCIAL' | 'TAXI'
export type AcquisitionState = 'NEW' | 'USED'
export type Decision = 'APPROVE' | 'REFER' | 'DECLINE'

export interface QuoteContext {
  quote_date: string  // YYYY-MM-DD
  rate_book_version: string
}

export interface DriverInput {
  driver_id: string
  birth_date: string  // YYYY-MM-DD
  license_issue_ym: string  // YYYY-MM
  insured_years: number
  other_vehicles_count: number
}

export interface VehicleInput {
  vehicle_id: string
  model_code: string
  engine_power: number
  number_of_doors: number
  use: VehicleUse
  acquisition_state: AcquisitionState
  buy_ym: string  // YYYY-MM
  registration_ym: string  // YYYY-MM
}

export interface PolicyInput {
  coverage: CoverageType
  deductible: number
  addons: string[]
}

export interface ClaimInput {
  claim_id: string
  date: string  // YYYY-MM-DD
  driver_id: string
  vehicle_id: string
  claim_type: ClaimType
  severity: ClaimSeverity
  at_fault_ratio: number
}

export interface QuoteRequest {
  context: QuoteContext
  driver: DriverInput
  vehicle: VehicleInput
  policy: PolicyInput
  claims: ClaimInput[]
}

export interface FaultMetrics {
  driver_afr_60m: number
  vehicle_afr_60m: number
  interaction_afr_60m: number
}

export interface FrequencyFactor {
  name: string
  value?: number
  multiplier?: number
}

export interface SeverityFactor {
  name: string
  value?: number
  multiplier?: number
}

export interface Loading {
  name: string
  amount: number
}

export interface Breakdown {
  frequency_factors: FrequencyFactor[]
  severity_factors: SeverityFactor[]
  loadings: Loading[]
}

export interface TopDriver {
  reason: string
  impact: string
}

export interface Explainability {
  top_drivers: TopDriver[]
}

export interface QuoteResponse {
  quote_id: string
  decision: Decision
  currency: string
  premium: number
  technical_premium: number
  expected_loss: number
  frequency: number
  severity: number
  fault_metrics: FaultMetrics
  breakdown: Breakdown
  explainability: Explainability
  rate_book_version: string
  input_hash: string
  quote_hash: string
  explainability_level: string
}


