"""Underwriting decision engine"""
from app.engine.claims_modeling import FaultMetrics
from app.schemas.quote_request import ClaimInput
from datetime import date, timedelta
from typing import List


def make_underwriting_decision(
    fault_metrics: FaultMetrics,
    expected_loss: float,
    claims: List[ClaimInput],
    quote_date: date,
    premium: float
) -> str:
    """
    Make underwriting decision: APPROVE, REFER, or DECLINE
    
    Rules from simulation:
    - if IAFR > 0.80 and last 24m has major at-fault → REFER
    - if DAFR > 0.70 and trend worsening → REFER/DECLINE
    - Default: APPROVE for MVP
    """
    
    # Check for major at-fault claims in last 24 months
    cutoff_date = quote_date - timedelta(days=730)  # ~24 months
    
    recent_major_at_fault = False
    for claim in claims:
        if (claim.date >= cutoff_date and 
            claim.severity.value == "MAJOR" and 
            claim.at_fault_ratio > 0.5):
            recent_major_at_fault = True
            break
    
    # Rule 1: IAFR > 0.80 and recent major at-fault → REFER
    if fault_metrics.interaction_afr_60m > 0.80 and recent_major_at_fault:
        return "REFER"
    
    # Rule 2: DAFR > 0.70 → REFER (could be DECLINE in production)
    if fault_metrics.driver_afr_60m > 0.70:
        return "REFER"
    
    # Rule 3: Extreme expected loss → REFER
    if expected_loss > 50000:  # Very high expected loss
        return "REFER"
    
    # Default: APPROVE
    return "APPROVE"


