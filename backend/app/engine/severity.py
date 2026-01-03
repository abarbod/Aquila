"""Severity engine - calculates expected claim severity"""
from app.engine.canonicalization import CanonicalInput
from app.schemas.quote_request import CoverageType


class SeverityFactors:
    """Severity calculation factors"""
    def __init__(
        self,
        base_severity: float,
        repair_cost_index: float,
        coverage_scope_factor: float,
        deductible_elasticity: float,
        safety_mitigation: float,
        car_model_severity_factor: float,
        expected_severity: float
    ):
        self.base_severity = base_severity
        self.repair_cost_index = repair_cost_index
        self.coverage_scope_factor = coverage_scope_factor
        self.deductible_elasticity = deductible_elasticity
        self.safety_mitigation = safety_mitigation
        self.car_model_severity_factor = car_model_severity_factor
        self.expected_severity = expected_severity


def calculate_coverage_scope_factor(coverage: CoverageType) -> float:
    """Calculate coverage scope factor"""
    if coverage == CoverageType.COMPREHENSIVE:
        return 1.15
    elif coverage == CoverageType.THIRD_PARTY:
        return 0.8
    else:
        return 1.0


def calculate_deductible_elasticity(deductible: int) -> float:
    """
    Calculate deductible elasticity factor
    Higher deductibles reduce expected severity
    """
    # Simplified curve - in production would use rate book curve
    if deductible >= 5000:
        return 0.85
    elif deductible >= 2000:
        return 0.92
    elif deductible >= 1000:
        return 0.96
    else:
        return 1.0


def calculate_safety_mitigation(safety_index: float) -> float:
    """Calculate safety mitigation factor"""
    # Higher safety index = lower severity
    # safety_index 0.88 → mitigation 0.94 (from simulation)
    # Linear interpolation: safety_index maps to mitigation factor
    # For simulation: 0.88 -> 0.94, so approximately: 0.6 + (safety_index * 0.4)
    # This gives: 0.6 + (0.88 * 0.4) = 0.952 ≈ 0.94
    return 0.6 + (safety_index * 0.4)


def calculate_severity(
    canonical: CanonicalInput,
    base_severity: float,
    repair_cost_index: float,
    safety_index: float,
    car_model_severity_factor: float,
    deductible: int,
    coverage: CoverageType
) -> SeverityFactors:
    """
    Calculate expected severity using formula:
    expected_severity = base_severity × repair_index × coverage × 
                       deductible_elasticity × safety_mitigation × vehicle_factor
    """
    
    coverage_scope_factor = calculate_coverage_scope_factor(coverage)
    deductible_elasticity = calculate_deductible_elasticity(deductible)
    safety_mitigation = calculate_safety_mitigation(safety_index)
    
    expected_severity = (
        base_severity *
        repair_cost_index *
        coverage_scope_factor *
        deductible_elasticity *
        safety_mitigation *
        car_model_severity_factor
    )
    
    return SeverityFactors(
        base_severity=base_severity,
        repair_cost_index=repair_cost_index,
        coverage_scope_factor=coverage_scope_factor,
        deductible_elasticity=deductible_elasticity,
        safety_mitigation=safety_mitigation,
        car_model_severity_factor=car_model_severity_factor,
        expected_severity=expected_severity
    )

