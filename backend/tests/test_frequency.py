"""Tests for frequency engine"""
import pytest
from datetime import date
from app.engine.frequency import calculate_frequency, calculate_driver_maturity_factor
from app.engine.canonicalization import CanonicalInput
from app.engine.claims_modeling import FaultMetrics
from app.schemas.quote_request import QuoteRequest, QuoteContext, DriverInput, VehicleInput, PolicyInput
from app.schemas.quote_request import CoverageType, VehicleUse, AcquisitionState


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


def test_driver_maturity_factor_young():
    """Test driver maturity factor for young driver"""
    request = QuoteRequest(
        context=QuoteContext(quote_date=date(2026, 1, 1), rate_book_version="RB-2026.01.0"),
        driver=DriverInput(
            driver_id="D-001",
            birth_date=date(2005, 1, 1),  # 21 years old
            license_issue_ym="2024-01",  # New license
            insured_years=0,
            other_vehicles_count=0
        ),
        vehicle=VehicleInput(
            vehicle_id="V-001",
            model_code="TEST",
            engine_power=100,
            number_of_doors=4,
            use=VehicleUse.PERSONAL,
            acquisition_state=AcquisitionState.NEW,
            buy_ym="2025-01",
            registration_ym="2025-01"
        ),
        policy=PolicyInput(coverage=CoverageType.COMPREHENSIVE, deductible=1000, addons=[])
    )
    from app.engine.canonicalization import canonicalize
    canonical = canonicalize(request)
    
    factor = calculate_driver_maturity_factor(canonical)
    
    # Young, inexperienced driver should have higher factor (higher risk)
    assert factor >= 1.0


def test_driver_maturity_factor_mature():
    """Test driver maturity factor for mature driver"""
    request = QuoteRequest(
        context=QuoteContext(quote_date=date(2026, 1, 1), rate_book_version="RB-2026.01.0"),
        driver=DriverInput(
            driver_id="D-001",
            birth_date=date(1980, 1, 1),  # 46 years old
            license_issue_ym="2000-01",  # 26 years of experience
            insured_years=20,
            other_vehicles_count=0
        ),
        vehicle=VehicleInput(
            vehicle_id="V-001",
            model_code="TEST",
            engine_power=100,
            number_of_doors=4,
            use=VehicleUse.PERSONAL,
            acquisition_state=AcquisitionState.NEW,
            buy_ym="2025-01",
            registration_ym="2025-01"
        ),
        policy=PolicyInput(coverage=CoverageType.COMPREHENSIVE, deductible=1000, addons=[])
    )
    from app.engine.canonicalization import canonicalize
    canonical = canonicalize(request)
    
    factor = calculate_driver_maturity_factor(canonical)
    
    # Mature, experienced driver should have lower factor (lower risk)
    assert factor < 1.0


def test_calculate_frequency_basic(canonical_input):
    """Test basic frequency calculation"""
    fault_metrics = FaultMetrics(
        driver_afr_60m=0.5,
        vehicle_afr_60m=0.5,
        interaction_afr_60m=0.5
    )
    exposure_units = 1.0
    base_frequency = 0.12
    car_model_frequency_factor = 1.0
    fault_coefficients = {"alpha": 0.35, "beta": 0.20, "gamma": 0.15}
    
    factors = calculate_frequency(
        canonical_input,
        fault_metrics,
        exposure_units,
        base_frequency,
        car_model_frequency_factor,
        fault_coefficients
    )
    
    assert factors.annual_frequency > 0
    assert factors.base_frequency == base_frequency
    assert factors.exposure_units == exposure_units
    assert factors.driver_fault_factor > 1.0  # Should increase frequency
    assert factors.vehicle_fault_factor > 1.0
    assert factors.interaction_fault_factor > 1.0


def test_calculate_frequency_no_fault(canonical_input):
    """Test frequency calculation with no fault history"""
    fault_metrics = FaultMetrics(
        driver_afr_60m=0.0,
        vehicle_afr_60m=0.0,
        interaction_afr_60m=0.0
    )
    exposure_units = 1.0
    base_frequency = 0.12
    car_model_frequency_factor = 1.0
    fault_coefficients = {"alpha": 0.35, "beta": 0.20, "gamma": 0.15}
    
    factors = calculate_frequency(
        canonical_input,
        fault_metrics,
        exposure_units,
        base_frequency,
        car_model_frequency_factor,
        fault_coefficients
    )
    
    # With no fault, fault factors should be 1.0
    assert factors.driver_fault_factor == 1.0
    assert factors.vehicle_fault_factor == 1.0
    assert factors.interaction_fault_factor == 1.0
    
    # Frequency should be base * maturity * exposure * car_model
    assert factors.annual_frequency > 0


def test_calculate_frequency_high_fault(canonical_input):
    """Test frequency calculation with high fault history"""
    fault_metrics = FaultMetrics(
        driver_afr_60m=1.0,  # Always at fault
        vehicle_afr_60m=1.0,
        interaction_afr_60m=1.0
    )
    exposure_units = 1.0
    base_frequency = 0.12
    car_model_frequency_factor = 1.0
    fault_coefficients = {"alpha": 0.35, "beta": 0.20, "gamma": 0.15}
    
    factors = calculate_frequency(
        canonical_input,
        fault_metrics,
        exposure_units,
        base_frequency,
        car_model_frequency_factor,
        fault_coefficients
    )
    
    # With full fault, factors should be: 1 + coefficient
    assert factors.driver_fault_factor == pytest.approx(1.35, abs=0.01)  # 1 + 0.35
    assert factors.vehicle_fault_factor == pytest.approx(1.20, abs=0.01)  # 1 + 0.20
    assert factors.interaction_fault_factor == pytest.approx(1.15, abs=0.01)  # 1 + 0.15
    
    # Frequency should be significantly higher
    assert factors.annual_frequency > base_frequency * 1.5

