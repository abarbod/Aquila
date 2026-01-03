"""Explainability artifact generation"""
from typing import List, Dict
from app.engine.frequency import FrequencyFactors
from app.engine.severity import SeverityFactors
from app.engine.premium import PremiumComponents


class TopDriver:
    """Top driver explanation"""
    def __init__(self, reason: str, impact: str):
        self.reason = reason
        self.impact = impact


def generate_explainability(
    frequency_factors: FrequencyFactors,
    severity_factors: SeverityFactors,
    premium_components: PremiumComponents,
    fault_metrics
) -> List[TopDriver]:
    """
    Generate explainability top drivers based on factors
    
    Returns list of explanations with impact percentages
    """
    top_drivers = []
    
    # Frequency drivers
    driver_fault_impact = (frequency_factors.driver_fault_factor - 1.0) * 100
    if driver_fault_impact > 5:
        top_drivers.append(TopDriver(
            reason="Elevated at-fault responsibility (60m)",
            impact=f"+{driver_fault_impact:.0f}%"
        ))
    
    interaction_impact = (frequency_factors.interaction_fault_factor - 1.0) * 100
    if interaction_impact > 5:
        top_drivers.append(TopDriver(
            reason="Repeated claims on same vehicle",
            impact=f"+{interaction_impact:.0f}%"
        ))
    
    exposure_impact = (frequency_factors.exposure_units - 1.0) * 100
    if exposure_impact > 10:
        top_drivers.append(TopDriver(
            reason="High exposure profile",
            impact=f"+{exposure_impact:.0f}%"
        ))
    
    # Severity drivers
    safety_impact = (severity_factors.safety_mitigation - 1.0) * 100
    if safety_impact < -3:
        top_drivers.append(TopDriver(
            reason="Strong vehicle safety score",
            impact=f"{safety_impact:.0f}%"
        ))
    
    deductible_impact = (severity_factors.deductible_elasticity - 1.0) * 100
    if deductible_impact < -3:
        top_drivers.append(TopDriver(
            reason="Deductible reduces expected severity",
            impact=f"{deductible_impact:.0f}%"
        ))
    
    return top_drivers


def generate_breakdown(
    frequency_factors: FrequencyFactors,
    severity_factors: SeverityFactors,
    premium_components: PremiumComponents
) -> Dict:
    """Generate breakdown structure for response"""
    from app.schemas.quote_response import FrequencyFactor, SeverityFactor, Loading
    
    frequency_factors_list = [
        FrequencyFactor(name="Base frequency", value=frequency_factors.base_frequency),
        FrequencyFactor(name="Driver maturity", multiplier=frequency_factors.driver_maturity_factor),
        FrequencyFactor(name="Exposure units", multiplier=frequency_factors.exposure_units),
        FrequencyFactor(name="Car model frequency factor", multiplier=frequency_factors.car_model_frequency_factor),
        FrequencyFactor(name="Driver fault factor", multiplier=frequency_factors.driver_fault_factor),
        FrequencyFactor(name="Vehicle fault factor", multiplier=frequency_factors.vehicle_fault_factor),
        FrequencyFactor(name="Interaction fault factor", multiplier=frequency_factors.interaction_fault_factor),
    ]
    
    severity_factors_list = [
        SeverityFactor(name="Base severity", value=severity_factors.base_severity),
        SeverityFactor(name="Repair cost index", multiplier=severity_factors.repair_cost_index),
        SeverityFactor(name="Coverage scope", multiplier=severity_factors.coverage_scope_factor),
        SeverityFactor(name="Deductible elasticity", multiplier=severity_factors.deductible_elasticity),
        SeverityFactor(name="Safety mitigation", multiplier=severity_factors.safety_mitigation),
        SeverityFactor(name="Car model severity factor", multiplier=severity_factors.car_model_severity_factor),
    ]
    
    loadings_list = [
        Loading(name="Fixed expenses", amount=premium_components.fixed_expenses),
        Loading(name="Variable expenses", amount=premium_components.variable_expenses),
        Loading(name="Risk margin", amount=premium_components.risk_margin),
        Loading(name="Profit margin", amount=premium_components.profit_margin),
        Loading(name="Statutory charges", amount=premium_components.statutory_charges),
    ]
    
    return {
        "frequency_factors": frequency_factors_list,
        "severity_factors": severity_factors_list,
        "loadings": loadings_list
    }


