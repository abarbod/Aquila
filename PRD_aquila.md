📘 PRD — FINAL
Aquila-X
Enterprise-Grade, Claim-Aware, Fault-Weighted
Car Insurance Pricing & Underwriting Engine
1. Product Definition

Aquila-X is an API-first, deterministic pricing and underwriting engine for motor insurance.

It computes, for every quote request:

claim frequency (how often accidents occur)

claim severity (how costly they are)

expected loss

technical premium

underwriting decision (approve / refer / decline)

full explainability and audit artifacts

The engine is:

claim-aware

fault-weighted

driver-vehicle coupled

configuration-driven

fully auditable

ML-ready but not ML-dependent

2. Problem Statement (Industry Reality)

Most car insurance pricing systems today:

rely on static rating tables

treat claims as simple counts

ignore fault responsibility

mix pricing logic with underwriting logic

cannot reproduce or audit historical quotes

struggle to evolve without breaking regulation

As a result:

good drivers are over-penalized

unlucky drivers are mispriced

risky behavior is under-detected

regulators lack transparency

pricing teams depend heavily on engineering

3. Core Idea (What Makes Aquila-X Different)

Risk is not accidents.
Risk is behavior, responsibility, and interaction.

Aquila-X models risk across three dimensions simultaneously:

Driver behavioral risk

Vehicle intrinsic risk

Fault-weighted claim history linking driver and vehicle

Claims are treated as first-class risk signals, not counters.

Responsibility (at-fault ratio) matters more than incident count.

4. Design Principles (Non-Negotiable)

Determinism

Same input + same configuration ⇒ same output

Explicit transformations

No hidden logic, no black boxes

Actuarial correctness

Frequency × Severity is the anchor

Configuration over code

Actuaries change rate books, not source files

Explainability by construction

Auditability & replay

API-first, UI-agnostic

5. System Scope
In Scope

Pricing

Risk evaluation

Underwriting decisioning

Explainability

Audit & replay

Simulation & stress testing

Out of Scope

Claims handling

Policy administration

Billing & payments

Telematics ingestion (future phase)

6. Technology Stack
Backend

Python 3.12+

FastAPI (API-first)

Pydantic (strict DTO enforcement)

PostgreSQL (claims, aggregates, rate books, audit)

Redis (optional caching)

NumPy / SciPy (deterministic math)

Optional ML (scikit-learn, isolated)

Frontend

Vue 3 + TypeScript

Used only for:

quote visualization

explainability

simulations

configuration management

Frontend never affects pricing logic.

7. High-Level Architecture
Client (Vue)
  ↓
API Layer (FastAPI)
  ↓
Pricing Engine Core (Pure Python)
  ↓
Claims & Risk Aggregates (PostgreSQL)
  ↓
Audit / Replay Store


The pricing core is stateless and side-effect free.

8. Logical Pricing Pipeline
1. Input validation & canonicalization
2. Feature engineering
3. Claims & fault aggregation
4. Exposure modeling
5. Frequency modeling
6. Severity modeling
7. Expected loss calculation
8. Technical premium composition
9. Underwriting decision
10. Guardrails & stability enforcement
11. Explainability artifact generation
12. Quote hashing & audit logging


Each step is:

deterministic

testable

independently replaceable

9. Input Domains
9.1 Driver Inputs

birth date

license issue date

insurance tenure

prior claims (linked, not aggregated)

traffic behavior indicators (optional)

9.2 Vehicle Inputs

model code

engine power

registration date

structural attributes (doors, class)

link to vehicle risk intelligence

9.3 Policy Inputs

coverage type

deductible

add-ons

payment structure

9.4 Claims & Accidents (Critical)

Each claim provides:

date

severity

driver involved

vehicle involved

at-fault ratio (0.0–1.0)

Claims are linked:

driver ↔ claim

vehicle ↔ claim

driver ↔ vehicle ↔ claim

10. Claims & Fault Modeling (Core Innovation)
10.1 Fault Ratio

Each accident assigns a fault ratio:

1.0 → fully at fault

0.5 → shared responsibility

0.0 → not at fault

This allows Aquila-X to:

penalize responsibility, not misfortune

avoid unfair pricing

align with legal and actuarial reality

10.2 Fault-Weighted Claim Contribution

Each claim contributes:

claim_score =
recency_weight
× severity_weight
× at_fault_ratio


Where:

recency_weight = exponential decay

severity_weight = banded multiplier

at_fault_ratio ∈ [0, 1]

11. Risk Models
11.1 Driver Risk Model

Captures behavioral risk:

driver_risk_factor =
experience_curve
× behavior_curve
× fault_weighted_claim_factor


Repeated at-fault behavior increases risk sharply.
Repeated not-at-fault claims do not.

11.2 Vehicle Risk Model

Captures intrinsic and historical vehicle risk:

vehicle_risk_factor =
intrinsic_vehicle_index
× historical_vehicle_fault_factor


Allows:

identifying risky vehicle models

separating driver fault from vehicle characteristics

11.3 Driver ↔ Vehicle Interaction Model

Models how a driver behaves on a specific vehicle:

interaction_factor =
1 + γ × interaction_at_fault_ratio


Detects:

mismatches between driver and vehicle

abusive or aggressive usage patterns

vehicles that amplify risky behavior

12. Exposure Engine

Estimates annual exposure units using:

vehicle use

ownership age

environment proxies

Feeds frequency, never price directly.

13. Frequency Engine (How Often)
annual_frequency =
base_frequency
× exposure_units
× driver_risk_factor
× vehicle_risk_factor
× interaction_factor
× multi_driver_adjustment


This is claim-aware and fault-aware.

14. Severity Engine (How Costly)

Severity depends on:

vehicle repair index

coverage scope

deductible elasticity

historical severity mix

Fault ratio does not inflate severity
(it reflects behavior, not cost).

15. Expected Loss (Actuarial Anchor)
expected_loss = annual_frequency × expected_severity


This is the single most important value in the system.

16. Technical Premium Composition
technical_premium =
expected_loss
+ fixed_expenses
+ variable_expenses
+ risk_margin
+ profit_margin
+ statutory_charges


Each component is:

configurable

versioned

auditable

17. Underwriting Decision Engine

Outputs:

APPROVE

REFER

DECLINE

Rules use:

expected loss

fault ratios

claim trends

interaction risk signals

Pricing and underwriting share one data truth.

18. Guardrails & Stability

The engine enforces:

monotonicity (risk ↑ ⇒ price ↑)

smoothing at thresholds

premium caps

controlled deltas vs segment baseline

Prevents:

pricing cliffs

regulator rejection

customer distrust

19. Explainability (Regulator-Grade)

Every quote returns:

expected loss

frequency drivers

severity drivers

fault-based explanations

underwriting flags

rate book version

deterministic hashes

Explainability is computed, not written.

20. Configuration & Rate Books

All pricing logic lives in versioned rate books:

curves

weights

decay rates

fault coefficients

thresholds

caps

No redeploy required to change pricing.

21. Audit, Replay & Simulation

Every quote is reproducible

Historical quotes can be replayed exactly

Batch simulation under alternative rate books

Stress testing for regulation and planning

22. Non-Functional Requirements

p95 latency < 100ms

stateless horizontal scaling

full test coverage

property-based testing (monotonicity, stability)

deterministic builds

clear failure modes

23. Why This Is Enterprise-Grade

Aquila-X:

prices behavior, not accidents

distinguishes driver risk from vehicle risk

treats responsibility as a first-class signal

is explainable, auditable, and deterministic

can evolve without breaking regulation

can integrate ML safely later

This is how modern car insurance pricing should be built.

24. Why This Gets the CTO Call

Because this PRD proves you can:

design core insurance infrastructure

think like an actuary and an engineer

respect regulation and audit needs

build scalable, future-proof systems

challenge legacy pricing architecture correctly

This is not a portfolio project.
This is a replacement architecture.



Below is a full black-box simulation for Aquila-X v6 (claim-aware + fault-weighted):

You’ll see:

Client request (POST /v1/quotes)

What happens inside the engine (pipeline steps)

Final response (premium + underwriting + explainability + hashes)

I’ll use driver + vehicle + linked claims where each claim has at_fault_ratio and is linked to both driver_id and vehicle_id.

1) Client → API Request
HTTP
POST /v1/quotes
Content-Type: application/json
X-Request-Id: 2c1a6c1c-5f8a-4c87-9a48-8e7d2d2fd8b1

Request Body
{
  "context": {
    "quote_date": "2026-01-01",
    "rate_book_version": "RB-2026.01.0"
  },
  "driver": {
    "driver_id": "D-10291",
    "birth_date": "1996-02-11",
    "license_issue_ym": "2018-06",
    "insured_years": 5,
    "other_vehicles_count": 1
  },
  "vehicle": {
    "vehicle_id": "V-88901",
    "model_code": "TOYOTA_CAMRY_2021",
    "engine_power": 180,
    "number_of_doors": 4,
    "use": "PERSONAL",
    "acquisition_state": "NEW",
    "buy_ym": "2022-03",
    "registration_ym": "2022-04"
  },
  "policy": {
    "coverage": "COMPREHENSIVE",
    "deductible": 2000,
    "addons": ["AGENCY_REPAIR"]
  },
  "claims": [
    {
      "claim_id": "C-2024-00123",
      "date": "2024-01-12",
      "driver_id": "D-10291",
      "vehicle_id": "V-88901",
      "claim_type": "COLLISION",
      "severity": "MINOR",
      "at_fault_ratio": 1.0
    },
    {
      "claim_id": "C-2023-00611",
      "date": "2023-09-20",
      "driver_id": "D-10291",
      "vehicle_id": "V-88901",
      "claim_type": "COLLISION",
      "severity": "MAJOR",
      "at_fault_ratio": 0.5
    },
    {
      "claim_id": "C-2022-00204",
      "date": "2022-07-03",
      "driver_id": "D-10291",
      "vehicle_id": "V-77710",
      "claim_type": "THIRD_PARTY",
      "severity": "MEDIUM",
      "at_fault_ratio": 0.0
    }
  ]
}


Note: In production, you might not send claims directly; the service can load them from DB by driver_id & vehicle_id. This example includes them to show the black box clearly.

2) Inside Aquila-X (Black-Box Execution)
Step 2.1 — DTO validation (FastAPI + Pydantic)

checks formats (YYYY-MM-DD, YYYY-MM)

validates enums (COMPREHENSIVE, severity bands)

validates 0 ≤ at_fault_ratio ≤ 1

✅ passes

Step 2.2 — Canonicalization (normalize input)

Engine converts the request into canonical numeric signals:

Driver

driver_age (at quote date 2026-01-01): 29

license_age_years: from 2018-06 to 2026-01 → ~7.6

insured_years: 5

Vehicle

vehicle_age_months: from 2022-04 to 2026-01 → ~45

ownership_age_months: from 2022-03 to 2026-01 → ~46

engine_power_band: 150–200 HP

vehicle_use_class: PERSONAL

Canonical input hash

input_hash = sha256(canonical_json)
→ "6c3a87e1f5e0c7c1b09d8d0d8d8f7a8a..."

Step 2.3 — Load Rate Book (configuration-driven)

Rate book: RB-2026.01.0

Key parameters used here (example):

claim recency decay λ (monthly): 0.07

severity weights:

MINOR 0.6, MEDIUM 1.0, MAJOR 1.5, TOTAL_LOSS 2.0

fault ratio used directly (0..1)

base frequency (comprehensive): 0.12

base severity (comprehensive): 22,000 SAR

deductible elasticity curve returns factor 0.92 for 2,000 SAR

expense/margins: fixed 300, variable 220, risk 180, profit 290, statutory 100

3) Claims & Fault Modeling (Driver + Vehicle + Interaction)

We compute fault-weighted claim score per claim:

Step 3.1 — Recency weights

Use months since claim from quote date (2026-01-01):

2024-01-12 → ~24 months
w_rec = exp(-0.07*24) ≈ exp(-1.68) ≈ 0.186

2023-09-20 → ~27 months
w_rec = exp(-0.07*27) ≈ exp(-1.89) ≈ 0.151

2022-07-03 → ~42 months
w_rec = exp(-0.07*42) ≈ exp(-2.94) ≈ 0.053

Step 3.2 — Severity weights

MINOR → 0.6

MAJOR → 1.5

MEDIUM → 1.0

Step 3.3 — Claim contributions (key formula)
claim_contribution = w_rec × severity_weight × at_fault_ratio


Claim 2024 MINOR at fault 1.0
0.186 × 0.6 × 1.0 = 0.1116

Claim 2023 MAJOR at fault 0.5
0.151 × 1.5 × 0.5 = 0.11325

Claim 2022 MEDIUM at fault 0.0
0.053 × 1.0 × 0.0 = 0

Fault-weighted claim intensity (driver)
claim_intensity_driver = 0.1116 + 0.11325 + 0 = 0.22485

Step 3.4 — Driver At-Fault Ratio (DAFR)

Weighted average fault ratio:

Numerator = Σ (w_rec × severity_weight × at_fault_ratio) = 0.22485
Denominator = Σ (w_rec × severity_weight)
= 0.186×0.6 + 0.151×1.5 + 0.053×1.0
= 0.1116 + 0.2265 + 0.053 = 0.3911

So:

DAFR = 0.22485 / 0.3911 ≈ 0.575


Meaning: in a weighted sense, driver has ~57.5% fault responsibility in historical incidents.

Step 3.5 — Vehicle AFR (VAFR)

For this request we have 2 claims on vehicle V-88901 (the 2024 + 2023 ones). Compute similarly:

Numerator vehicle = 0.1116 + 0.11325 = 0.22485
Denominator vehicle = 0.1116 + 0.2265 = 0.3381

VAFR ≈ 0.22485 / 0.3381 ≈ 0.665

Step 3.6 — Interaction AFR (IAFR)

Since both claims are the same driver on the same vehicle, interaction equals the vehicle subset here:

IAFR ≈ 0.665

4) Cars Intelligence Lookup

From car_risk_profiles for TOYOTA_CAMRY_2021 (example):

safety_index 0.88

repair_cost_index 0.65

theft_index 0.40

performance_index 0.55

base frequency factor 1.05

base severity factor 0.92

5) Exposure Engine

Inputs:

vehicle_use PERSONAL

ownership_age_months 46

optional: occasional driver not provided here (so none)

Output:

exposure_units = 1.18

6) Frequency Engine (claim + fault aware)
Baseline
base_frequency = 0.12

Factors (example)

driver maturity factor (age + license age): 0.95

exposure units: 1.18

car model frequency factor: 1.05

Fault-aware multipliers (config-driven):

driver fault factor: 1 + α * DAFR with α = 0.35
1 + 0.35*0.575 ≈ 1.201

vehicle fault factor: 1 + β * VAFR with β = 0.20
1 + 0.20*0.665 ≈ 1.133

interaction factor: 1 + γ * IAFR with γ = 0.15
1 + 0.15*0.665 ≈ 1.100

Calculation
annual_frequency =
0.12 × 0.95 × 1.18 × 1.05 × 1.201 × 1.133 × 1.100
≈ 0.224 claims/year

7) Severity Engine (cost-aware)
Baseline
base_severity = 22,000 SAR


Factors:

repair_cost_index: 0.65

coverage_scope_factor (comprehensive): 1.15

deductible_elasticity (2,000 SAR): 0.92

safety_mitigation (0.88 safety): 0.94

car model severity factor: 0.92

Calculation:

expected_severity =
22000 × 0.65 × 1.15 × 0.92 × 0.94 × 0.92
≈ 12,420 SAR

8) Expected Loss
expected_loss = 0.224 × 12,420 ≈ 2,782 SAR

9) Premium Composition

Loadings:

fixed_expenses 300

variable_expenses 220

risk_margin 180

profit_margin 290

statutory_charges 100

technical_premium =
2782 + 300 + 220 + 180 + 290 + 100
= 3,872 SAR

10) Underwriting Decision

Rules (example):

if IAFR > 0.80 and last 24m has major at-fault → REFER

if DAFR > 0.70 and trend worsening → REFER/DECLINE

Here:

IAFR ≈ 0.665 (below)

DAFR ≈ 0.575

Decision:

APPROVE

11) Guardrails & Stability

monotonicity: OK

cap checks: OK

smoothing: no threshold cliffs triggered

Premium unchanged.

12) Explainability Artifact (structured)

Top contributors (frequency drivers):

“Fault responsibility elevated over 60 months (+~20%)”

“Repeated claims on this vehicle (+~10%)”

“High exposure (+18%)”

Severity drivers:

“Repair cost index moderate (+)”

“Safety index strong (−)”

“Deductible reduces severity (−)”

13) Quote Hash & Audit
quote_hash = sha256(input_hash + rate_book_version + output_canonical)
→ "b2a97c0e7d3c4c9a..."


Stored in quote_audit_logs, replayable.

✅ Final API Response
HTTP 200
{
  "quote_id": "Q-20260101-00004219",
  "decision": "APPROVE",
  "currency": "SAR",

  "premium": 3872,
  "technical_premium": 3872,

  "expected_loss": 2782,
  "frequency": 0.224,
  "severity": 12420,

  "fault_metrics": {
    "driver_afr_60m": 0.575,
    "vehicle_afr_60m": 0.665,
    "interaction_afr_60m": 0.665
  },

  "breakdown": {
    "frequency_factors": [
      { "name": "Base frequency", "value": 0.12 },
      { "name": "Driver maturity", "multiplier": 0.95 },
      { "name": "Exposure units", "multiplier": 1.18 },
      { "name": "Car model frequency factor", "multiplier": 1.05 },
      { "name": "Driver fault factor", "multiplier": 1.201 },
      { "name": "Vehicle fault factor", "multiplier": 1.133 },
      { "name": "Interaction fault factor", "multiplier": 1.100 }
    ],
    "severity_factors": [
      { "name": "Base severity", "value": 22000 },
      { "name": "Repair cost index", "multiplier": 0.65 },
      { "name": "Coverage scope", "multiplier": 1.15 },
      { "name": "Deductible elasticity", "multiplier": 0.92 },
      { "name": "Safety mitigation", "multiplier": 0.94 },
      { "name": "Car model severity factor", "multiplier": 0.92 }
    ],
    "loadings": [
      { "name": "Fixed expenses", "amount": 300 },
      { "name": "Variable expenses", "amount": 220 },
      { "name": "Risk margin", "amount": 180 },
      { "name": "Profit margin", "amount": 290 },
      { "name": "Statutory charges", "amount": 100 }
    ]
  },

  "explainability": {
    "top_drivers": [
      { "reason": "Elevated at-fault responsibility (60m)", "impact": "+20%" },
      { "reason": "Repeated claims on same vehicle", "impact": "+10%" },
      { "reason": "High exposure profile", "impact": "+18%" },
      { "reason": "Strong vehicle safety score", "impact": "-6%" },
      { "reason": "Deductible reduces expected severity", "impact": "-8%" }
    ]
  },

  "rate_book_version": "RB-2026.01.0",
  "input_hash": "6c3a87e1f5e0c7c1b09d8d0d8d8f7a8a",
  "quote_hash": "b2a97c0e7d3c4c9a",
  "explainability_level": "FULL"
}
