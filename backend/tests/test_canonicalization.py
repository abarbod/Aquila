"""Tests for canonicalization module"""
import pytest
from datetime import date
from app.engine.canonicalization import canonicalize, CanonicalInput
from app.schemas.quote_request import (
    QuoteRequest, QuoteContext, DriverInput, VehicleInput,
    PolicyInput, CoverageType, VehicleUse, AcquisitionState
)


def test_canonicalize_basic():
    """Test basic canonicalization"""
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
            model_code="TOYOTA_CAMRY_2021",
            engine_power=180,
            number_of_doors=4,
            use=VehicleUse.PERSONAL,
            acquisition_state=AcquisitionState.NEW,
            buy_ym="2022-01",
            registration_ym="2022-02"
        ),
        policy=PolicyInput(coverage=CoverageType.COMPREHENSIVE, deductible=2000, addons=[])
    )
    
    canonical = canonicalize(request)
    
    assert canonical.driver_age == 36  # 2026 - 1990
    assert canonical.license_age_years > 15
    assert canonical.insured_years == 5
    assert canonical.vehicle_age_months == 47  # From 2022-02 to 2026-01
    assert canonical.ownership_age_months == 48  # From 2022-01 to 2026-01
    assert canonical.engine_power == 180
    assert canonical.vehicle_use == "PERSONAL"
    assert canonical.model_code == "TOYOTA_CAMRY_2021"


def test_canonicalize_age_calculation():
    """Test age calculation edge cases"""
    request = QuoteRequest(
        context=QuoteContext(quote_date=date(2026, 1, 15), rate_book_version="RB-2026.01.0"),
        driver=DriverInput(
            driver_id="D-001",
            birth_date=date(2000, 1, 20),  # Birthday hasn't passed yet
            license_issue_ym="2020-01",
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
    
    canonical = canonicalize(request)
    # Age should be 25 (not 26) because birthday hasn't passed
    assert canonical.driver_age == 25


def test_canonicalize_input_hash():
    """Test input hash generation"""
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
    
    canonical = canonicalize(request)
    hash1 = canonical.generate_input_hash()
    hash2 = canonical.generate_input_hash()
    
    # Hash should be deterministic
    assert hash1 == hash2
    assert len(hash1) == 64  # SHA256 produces 64 hex characters


def test_canonicalize_with_claims():
    """Test canonicalization with claims"""
    from app.schemas.quote_request import ClaimInput, ClaimType, ClaimSeverity
    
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
        policy=PolicyInput(coverage=CoverageType.COMPREHENSIVE, deductible=1000, addons=[]),
        claims=[
            ClaimInput(
                claim_id="C-001",
                date=date(2024, 1, 1),
                driver_id="D-001",
                vehicle_id="V-001",
                claim_type=ClaimType.COLLISION,
                severity=ClaimSeverity.MINOR,
                at_fault_ratio=1.0
            )
        ]
    )
    
    canonical = canonicalize(request)
    assert len(canonical.original_request.claims) == 1
    hash_value = canonical.generate_input_hash()
    assert len(hash_value) == 64

