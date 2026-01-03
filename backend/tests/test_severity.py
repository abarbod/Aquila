"""Tests for severity engine"""
import pytest
from app.engine.severity import (
    calculate_severity,
    calculate_coverage_scope_factor,
    calculate_deductible_elasticity,
    calculate_safety_mitigation
)
from app.schemas.quote_request import CoverageType
from app.engine.canonicalization import CanonicalInput
from app.schemas.quote_request import QuoteRequest, QuoteContext, DriverInput, VehicleInput, PolicyInput
from app.schemas.quote_request import VehicleUse, AcquisitionState
from datetime import date


@pytest.fixture
def canonical_input():
    """Create a canonical input for testing"""
    request = QuoteRequest(
        context=QuoteContext(quote_date=date(2026, 1, 1), rate_book_version="RB-2026.01.0"),
        driver=DriverInput(
            driver_id="D-001",
            birth_date=date(1990, 1, 1),
            license_issue_ym="2010-01",
            insured_years=5,
            other_vehicles_count=0
        ),
        vehicle=VehicleInput(
            vehicle_id="V-001",
            model_code="TEST",
            engine_power=100,
            number_of_doors=4,
            use=VehicleUse.PERSONAL,
            acquisition_state=AcquisitionState.NEW,
            buy_ym="2022-01",
            registration_ym="2022-01"
        ),
        policy=PolicyInput(coverage=CoverageType.COMPREHENSIVE, deductible=1000, addons=[])
    )
    from app.engine.canonicalization import canonicalize
    return canonicalize(request)


def test_coverage_scope_factor():
    """Test coverage scope factor calculation"""
    assert calculate_coverage_scope_factor(CoverageType.COMPREHENSIVE) == 1.15
    assert calculate_coverage_scope_factor(CoverageType.THIRD_PARTY) == 0.8
    assert calculate_coverage_scope_factor(CoverageType.FIRE_THEFT) == 1.0


def test_deductible_elasticity():
    """Test deductible elasticity calculation"""
    # High deductible should reduce severity
    assert calculate_deductible_elasticity(5000) == 0.85
    assert calculate_deductible_elasticity(2000) == 0.92
    assert calculate_deductible_elasticity(1000) == 0.96
    assert calculate_deductible_elasticity(500) == 1.0


def test_safety_mitigation():
    """Test safety mitigation calculation"""
    # High safety index should reduce severity
    assert calculate_safety_mitigation(1.0) == 1.0  # 0.6 + (1.0 * 0.4)
    assert calculate_safety_mitigation(0.88) == pytest.approx(0.952, abs=0.01)  # 0.6 + (0.88 * 0.4)
    assert calculate_safety_mitigation(0.5) == 0.8  # 0.6 + (0.5 * 0.4)
    assert calculate_safety_mitigation(0.0) == 0.6  # 0.6 + (0.0 * 0.4)


def test_calculate_severity_basic(canonical_input):
    """Test basic severity calculation"""
    base_severity = 22000.0
    repair_cost_index = 0.65
    safety_index = 0.88
    car_model_severity_factor = 0.92
    deductible = 2000
    coverage = CoverageType.COMPREHENSIVE
    
    factors = calculate_severity(
        canonical_input,
        base_severity,
        repair_cost_index,
        safety_index,
        car_model_severity_factor,
        deductible,
        coverage
    )
    
    assert factors.expected_severity > 0
    assert factors.base_severity == base_severity
    assert factors.repair_cost_index == repair_cost_index
    assert factors.coverage_scope_factor == 1.15
    assert factors.deductible_elasticity == 0.92
    assert factors.safety_mitigation > 0.9
    assert factors.car_model_severity_factor == car_model_severity_factor


def test_calculate_severity_third_party(canonical_input):
    """Test severity calculation for third party coverage"""
    base_severity = 15000.0
    repair_cost_index = 1.0
    safety_index = 1.0
    car_model_severity_factor = 1.0
    deductible = 1000
    coverage = CoverageType.THIRD_PARTY
    
    factors = calculate_severity(
        canonical_input,
        base_severity,
        repair_cost_index,
        safety_index,
        car_model_severity_factor,
        deductible,
        coverage
    )
    
    # Third party should have lower coverage scope factor
    assert factors.coverage_scope_factor == 0.8
    assert factors.expected_severity < base_severity


def test_calculate_severity_high_deductible(canonical_input):
    """Test severity with high deductible"""
    base_severity = 22000.0
    repair_cost_index = 1.0
    safety_index = 1.0
    car_model_severity_factor = 1.0
    deductible = 5000  # High deductible
    coverage = CoverageType.COMPREHENSIVE
    
    factors = calculate_severity(
        canonical_input,
        base_severity,
        repair_cost_index,
        safety_index,
        car_model_severity_factor,
        deductible,
        coverage
    )
    
    # High deductible should reduce severity
    assert factors.deductible_elasticity == 0.85
    assert factors.expected_severity < base_severity

