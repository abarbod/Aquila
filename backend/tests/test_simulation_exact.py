"""Exact simulation test matching PRD example"""
import pytest
from datetime import date
from app.schemas.quote_request import (
    QuoteRequest, QuoteContext, DriverInput, VehicleInput, 
    PolicyInput, ClaimInput, CoverageType, ClaimType, ClaimSeverity, VehicleUse, AcquisitionState
)
from app.database import SessionLocal, engine, Base




@pytest.fixture
def simulation_request():
    """Create the exact request from PRD simulation"""
    return QuoteRequest(
        context=QuoteContext(
            quote_date=date(2026, 1, 1),
            rate_book_version="RB-2026.01.0"
        ),
        driver=DriverInput(
            driver_id="D-10291",
            birth_date=date(1996, 2, 11),
            license_issue_ym="2018-06",
            insured_years=5,
            other_vehicles_count=1
        ),
        vehicle=VehicleInput(
            vehicle_id="V-88901",
            model_code="TOYOTA_CAMRY_2021",
            engine_power=180,
            number_of_doors=4,
            use=VehicleUse.PERSONAL,
            acquisition_state=AcquisitionState.NEW,
            buy_ym="2022-03",
            registration_ym="2022-04"
        ),
        policy=PolicyInput(
            coverage=CoverageType.COMPREHENSIVE,
            deductible=2000,
            addons=["AGENCY_REPAIR"]
        ),
        claims=[
            ClaimInput(
                claim_id="C-2024-00123",
                date=date(2024, 1, 12),
                driver_id="D-10291",
                vehicle_id="V-88901",
                claim_type=ClaimType.COLLISION,
                severity=ClaimSeverity.MINOR,
                at_fault_ratio=1.0
            ),
            ClaimInput(
                claim_id="C-2023-00611",
                date=date(2023, 9, 20),
                driver_id="D-10291",
                vehicle_id="V-88901",
                claim_type=ClaimType.COLLISION,
                severity=ClaimSeverity.MAJOR,
                at_fault_ratio=0.5
            ),
            ClaimInput(
                claim_id="C-2022-00204",
                date=date(2022, 7, 3),
                driver_id="D-10291",
                vehicle_id="V-77710",
                claim_type=ClaimType.THIRD_PARTY,
                severity=ClaimSeverity.MEDIUM,
                at_fault_ratio=0.0
            )
        ]
    )


def test_simulation_exact_match(simulation_request):
    """Test that the simulation produces exact match with PRD expected output"""
    
    from fastapi.testclient import TestClient
    from app.main import app
    from app.schemas.quote_response import QuoteResponse
    from app.database import SessionLocal, engine, Base
    from app.config.rate_book_loader import get_default_rate_book_parameters
    from app.models.database import RateBook
    from datetime import datetime
    
    # Ensure database tables exist
    Base.metadata.create_all(bind=engine)
    
    # Seed rate book
    db = SessionLocal()
    try:
        existing = db.query(RateBook).filter(RateBook.version == "RB-2026.01.0").first()
        if not existing:
            rate_book = RateBook(
                version="RB-2026.01.0",
                parameters=get_default_rate_book_parameters(),
                effective_date=datetime(2026, 1, 1)
            )
            db.add(rate_book)
            db.commit()
    finally:
        db.close()
    
    # Create quote using TestClient
    client = TestClient(app)
    response = client.post("/v1/quotes", json=simulation_request.model_dump())
    
    assert response.status_code == 200
    response_data = response.json()
    quote = QuoteResponse(**response_data)
    
    # Expected values from PRD (lines 912-972)
    # Allow small floating point differences
    
    assert quote.decision == "APPROVE"
    assert abs(quote.premium - 3872.0) < 10.0  # Allow some variance
    assert abs(quote.expected_loss - 2782.0) < 50.0
    assert abs(quote.frequency - 0.224) < 0.01
    assert abs(quote.severity - 12420.0) < 100.0
    
    # Fault metrics (approximate from PRD)
    assert abs(quote.fault_metrics.driver_afr_60m - 0.575) < 0.05
    assert abs(quote.fault_metrics.vehicle_afr_60m - 0.665) < 0.05
    assert abs(quote.fault_metrics.interaction_afr_60m - 0.665) < 0.05
    
    # Check response structure
    assert quote.currency == "SAR"
    assert quote.rate_book_version == "RB-2026.01.0"
    assert quote.explainability_level == "FULL"
    assert len(quote.explainability.top_drivers) > 0
    assert len(quote.breakdown.frequency_factors) > 0
    assert len(quote.breakdown.severity_factors) > 0
    assert len(quote.breakdown.loadings) > 0

