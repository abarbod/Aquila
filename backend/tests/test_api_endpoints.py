"""Tests for API endpoints"""
import pytest
from fastapi.testclient import TestClient
from datetime import date
from app.main import app
from app.schemas.quote_request import (
    QuoteRequest, QuoteContext, DriverInput, VehicleInput,
    PolicyInput, ClaimInput, CoverageType, ClaimType, ClaimSeverity,
    VehicleUse, AcquisitionState
)
from app.database import SessionLocal, engine, Base
from app.config.rate_book_loader import get_default_rate_book_parameters
from app.models.database import RateBook


@pytest.fixture
def client():
    """Create test client"""
    return TestClient(app)


@pytest.fixture
def db_setup():
    """Set up database for testing"""
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        # Seed rate book if needed
        existing = db.query(RateBook).filter(RateBook.version == "RB-2026.01.0").first()
        if not existing:
            from datetime import datetime
            rate_book = RateBook(
                version="RB-2026.01.0",
                parameters=get_default_rate_book_parameters(),
                effective_date=datetime(2026, 1, 1)
            )
            db.add(rate_book)
            db.commit()
    finally:
        db.close()


def test_health_endpoint(client):
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_quote_basic(client, db_setup):
    """Test basic quote creation"""
    request_data = {
        "context": {
            "quote_date": "2026-01-01",
            "rate_book_version": "RB-2026.01.0"
        },
        "driver": {
            "driver_id": "D-TEST-001",
            "birth_date": "1990-01-01",
            "license_issue_ym": "2010-01",
            "insured_years": 5,
            "other_vehicles_count": 0
        },
        "vehicle": {
            "vehicle_id": "V-TEST-001",
            "model_code": "TOYOTA_CAMRY_2021",
            "engine_power": 180,
            "number_of_doors": 4,
            "use": "PERSONAL",
            "acquisition_state": "NEW",
            "buy_ym": "2022-01",
            "registration_ym": "2022-01"
        },
        "policy": {
            "coverage": "COMPREHENSIVE",
            "deductible": 2000,
            "addons": []
        },
        "claims": []
    }
    
    response = client.post("/v1/quotes", json=request_data)
    
    assert response.status_code == 200
    data = response.json()
    
    # Check response structure
    assert "quote_id" in data
    assert "decision" in data
    assert "premium" in data
    assert "expected_loss" in data
    assert "frequency" in data
    assert "severity" in data
    assert "fault_metrics" in data
    assert "breakdown" in data
    assert "explainability" in data
    
    # Check values are reasonable
    assert data["premium"] > 0
    assert data["expected_loss"] > 0
    assert data["frequency"] > 0
    assert data["severity"] > 0
    assert data["currency"] == "SAR"


def test_create_quote_with_claims(client, db_setup):
    """Test quote creation with claims"""
    request_data = {
        "context": {
            "quote_date": "2026-01-01",
            "rate_book_version": "RB-2026.01.0"
        },
        "driver": {
            "driver_id": "D-TEST-002",
            "birth_date": "1990-01-01",
            "license_issue_ym": "2010-01",
            "insured_years": 5,
            "other_vehicles_count": 0
        },
        "vehicle": {
            "vehicle_id": "V-TEST-002",
            "model_code": "TOYOTA_CAMRY_2021",
            "engine_power": 180,
            "number_of_doors": 4,
            "use": "PERSONAL",
            "acquisition_state": "NEW",
            "buy_ym": "2022-01",
            "registration_ym": "2022-01"
        },
        "policy": {
            "coverage": "COMPREHENSIVE",
            "deductible": 2000,
            "addons": []
        },
        "claims": [
            {
                "claim_id": "C-TEST-001",
                "date": "2024-01-01",
                "driver_id": "D-TEST-002",
                "vehicle_id": "V-TEST-002",
                "claim_type": "COLLISION",
                "severity": "MINOR",
                "at_fault_ratio": 1.0
            }
        ]
    }
    
    response = client.post("/v1/quotes", json=request_data)
    
    assert response.status_code == 200
    data = response.json()
    
    # With at-fault claim, premium should be higher
    assert data["premium"] > 0
    assert data["fault_metrics"]["driver_afr_60m"] > 0
    assert data["fault_metrics"]["vehicle_afr_60m"] > 0


def test_create_quote_invalid_input(client, db_setup):
    """Test quote creation with invalid input"""
    request_data = {
        "context": {
            "quote_date": "invalid-date",
            "rate_book_version": "RB-2026.01.0"
        },
        "driver": {
            "driver_id": "D-TEST",
            "birth_date": "1990-01-01",
            "license_issue_ym": "2010-01",
            "insured_years": 5,
            "other_vehicles_count": 0
        },
        "vehicle": {
            "vehicle_id": "V-TEST",
            "model_code": "TEST",
            "engine_power": 180,
            "number_of_doors": 4,
            "use": "PERSONAL",
            "acquisition_state": "NEW",
            "buy_ym": "2022-01",
            "registration_ym": "2022-01"
        },
        "policy": {
            "coverage": "COMPREHENSIVE",
            "deductible": 2000,
            "addons": []
        },
        "claims": []
    }
    
    response = client.post("/v1/quotes", json=request_data)
    
    # Should return validation error
    assert response.status_code == 422


def test_get_quote_not_found(client):
    """Test getting non-existent quote"""
    response = client.get("/v1/quotes/NONEXISTENT")
    
    assert response.status_code == 404


def test_get_quote_existing(client, db_setup):
    """Test getting existing quote"""
    # First create a quote
    request_data = {
        "context": {
            "quote_date": "2026-01-01",
            "rate_book_version": "RB-2026.01.0"
        },
        "driver": {
            "driver_id": "D-TEST-003",
            "birth_date": "1990-01-01",
            "license_issue_ym": "2010-01",
            "insured_years": 5,
            "other_vehicles_count": 0
        },
        "vehicle": {
            "vehicle_id": "V-TEST-003",
            "model_code": "TOYOTA_CAMRY_2021",
            "engine_power": 180,
            "number_of_doors": 4,
            "use": "PERSONAL",
            "acquisition_state": "NEW",
            "buy_ym": "2022-01",
            "registration_ym": "2022-01"
        },
        "policy": {
            "coverage": "COMPREHENSIVE",
            "deductible": 2000,
            "addons": []
        },
        "claims": []
    }
    
    create_response = client.post("/v1/quotes", json=request_data)
    assert create_response.status_code == 200
    quote_id = create_response.json()["quote_id"]
    
    # Now retrieve it
    get_response = client.get(f"/v1/quotes/{quote_id}")
    assert get_response.status_code == 200
    assert get_response.json()["quote_id"] == quote_id

