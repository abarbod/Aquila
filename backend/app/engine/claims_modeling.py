"""Claims and fault modeling"""
import math
from datetime import date
from typing import List, Tuple
from app.schemas.quote_request import ClaimInput, QuoteRequest


class FaultMetrics:
    """Fault-weighted metrics"""
    def __init__(self, driver_afr_60m: float, vehicle_afr_60m: float, interaction_afr_60m: float):
        self.driver_afr_60m = driver_afr_60m
        self.vehicle_afr_60m = vehicle_afr_60m
        self.interaction_afr_60m = interaction_afr_60m


def calculate_recency_weight(claim_date: date, quote_date: date, decay_lambda: float) -> float:
    """Calculate recency weight using exponential decay"""
    months_since = _months_between(claim_date, quote_date)
    return math.exp(-decay_lambda * months_since)


def _months_between(start_date: date, end_date: date) -> int:
    """Calculate months between two dates"""
    if start_date > end_date:
        return 0
    years = end_date.year - start_date.year
    months = end_date.month - start_date.month
    total_months = years * 12 + months
    # Adjust if day hasn't passed yet in the end month
    if end_date.day < start_date.day:
        total_months -= 1
    return max(0, total_months)


SEVERITY_WEIGHTS = {
    "MINOR": 0.6,
    "MEDIUM": 1.0,
    "MAJOR": 1.5,
    "TOTAL_LOSS": 2.0
}


def calculate_claim_contribution(
    claim: ClaimInput,
    quote_date: date,
    decay_lambda: float
) -> float:
    """Calculate fault-weighted claim contribution"""
    recency_weight = calculate_recency_weight(claim.date, quote_date, decay_lambda)
    severity_weight = SEVERITY_WEIGHTS.get(claim.severity.value, 1.0)
    return recency_weight * severity_weight * claim.at_fault_ratio


def calculate_fault_metrics(
    claims: List[ClaimInput],
    quote_date: date,
    driver_id: str,
    vehicle_id: str,
    decay_lambda: float
) -> FaultMetrics:
    """
    Calculate Driver AFR, Vehicle AFR, and Interaction AFR
    
    Formula from simulation:
    - Claim contribution = recency_weight × severity_weight × at_fault_ratio
    - AFR = Σ(contributions) / Σ(recency_weight × severity_weight)
    """
    
    # Filter claims by driver
    driver_claims = [c for c in claims if c.driver_id == driver_id]
    
    # Filter claims by vehicle
    vehicle_claims = [c for c in claims if c.vehicle_id == vehicle_id]
    
    # Filter claims by driver AND vehicle (interaction)
    interaction_claims = [c for c in claims if c.driver_id == driver_id and c.vehicle_id == vehicle_id]
    
    def calculate_afr(filtered_claims: List[ClaimInput]) -> float:
        """Calculate At-Fault Ratio for a set of claims"""
        if not filtered_claims:
            return 0.0
        
        numerator = 0.0
        denominator = 0.0
        
        for claim in filtered_claims:
            recency_weight = calculate_recency_weight(claim.date, quote_date, decay_lambda)
            severity_weight = SEVERITY_WEIGHTS.get(claim.severity.value, 1.0)
            
            numerator += recency_weight * severity_weight * claim.at_fault_ratio
            denominator += recency_weight * severity_weight
        
        if denominator == 0:
            return 0.0
        
        return numerator / denominator
    
    driver_afr = calculate_afr(driver_claims)
    vehicle_afr = calculate_afr(vehicle_claims)
    interaction_afr = calculate_afr(interaction_claims)
    
    return FaultMetrics(
        driver_afr_60m=driver_afr,
        vehicle_afr_60m=vehicle_afr,
        interaction_afr_60m=interaction_afr
    )


def calculate_claim_intensity(
    claims: List[ClaimInput],
    quote_date: date,
    decay_lambda: float
) -> float:
    """Calculate fault-weighted claim intensity (sum of contributions)"""
    total = 0.0
    for claim in claims:
        total += calculate_claim_contribution(claim, quote_date, decay_lambda)
    return total


