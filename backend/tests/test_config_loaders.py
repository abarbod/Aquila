"""Tests for configuration loaders"""
import pytest
from app.config.rate_book_loader import (
    get_default_rate_book_parameters,
    load_vehicle_intelligence,
    get_vehicle_profile
)
from app.database import SessionLocal, engine, Base
from app.models.database import RateBook
from datetime import datetime


def test_get_default_rate_book_parameters():
    """Test default rate book parameters"""
    params = get_default_rate_book_parameters()
    
    assert "claim_recency_decay_lambda" in params
    assert params["claim_recency_decay_lambda"] == 0.07
    
    assert "severity_weights" in params
    assert params["severity_weights"]["MINOR"] == 0.6
    assert params["severity_weights"]["MAJOR"] == 1.5
    
    assert "base_frequency" in params
    assert "base_severity" in params
    assert "fault_coefficients" in params
    assert "expenses" in params
    
    # Check fault coefficients
    assert params["fault_coefficients"]["alpha"] == 0.35
    assert params["fault_coefficients"]["beta"] == 0.20
    assert params["fault_coefficients"]["gamma"] == 0.15


def test_load_vehicle_intelligence():
    """Test loading vehicle intelligence"""
    vehicle_intel = load_vehicle_intelligence()
    
    assert "TOYOTA_CAMRY_2021" in vehicle_intel
    assert "DEFAULT" in vehicle_intel
    
    # Check TOYOTA_CAMRY_2021 structure
    camry = vehicle_intel["TOYOTA_CAMRY_2021"]
    assert "safety_index" in camry
    assert "repair_cost_index" in camry
    assert "base_frequency_factor" in camry
    assert "base_severity_factor" in camry
    
    assert camry["safety_index"] == 0.88
    assert camry["repair_cost_index"] == 0.65


def test_get_vehicle_profile_existing():
    """Test getting existing vehicle profile"""
    profile = get_vehicle_profile("TOYOTA_CAMRY_2021")
    
    assert profile["safety_index"] == 0.88
    assert profile["repair_cost_index"] == 0.65
    assert profile["base_frequency_factor"] == 1.05
    assert profile["base_severity_factor"] == 0.92


def test_get_vehicle_profile_default():
    """Test getting default vehicle profile for unknown model"""
    profile = get_vehicle_profile("UNKNOWN_MODEL")
    
    # Should return DEFAULT profile
    assert profile["safety_index"] == 1.0
    assert profile["repair_cost_index"] == 1.0
    assert profile["base_frequency_factor"] == 1.0
    assert profile["base_severity_factor"] == 1.0


def test_load_rate_book_from_db():
    """Test loading rate book from database"""
    from app.config.rate_book_loader import load_rate_book
    
    # Ensure database is set up
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        # Ensure rate book exists
        existing = db.query(RateBook).filter(RateBook.version == "RB-2026.01.0").first()
        if not existing:
            rate_book = RateBook(
                version="RB-2026.01.0",
                parameters=get_default_rate_book_parameters(),
                effective_date=datetime(2026, 1, 1)
            )
            db.add(rate_book)
            db.commit()
        
        # Load rate book
        rate_book = load_rate_book(db, "RB-2026.01.0")
        
        assert rate_book is not None
        assert "claim_recency_decay_lambda" in rate_book
        assert rate_book["claim_recency_decay_lambda"] == 0.07
    finally:
        db.close()


def test_load_rate_book_default():
    """Test loading default rate book when not in database"""
    from app.config.rate_book_loader import load_rate_book
    
    db = SessionLocal()
    try:
        # Try to load non-existent rate book
        rate_book = load_rate_book(db, "NONEXISTENT")
        
        # Should return default parameters
        assert rate_book is not None
        assert "claim_recency_decay_lambda" in rate_book
    finally:
        db.close()

