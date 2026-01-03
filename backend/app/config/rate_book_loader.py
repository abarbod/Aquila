"""Rate book loader from database"""
from typing import Dict, Any
from sqlalchemy.orm import Session
from app.models.database import RateBook
from app.config.settings import settings


def load_rate_book(db: Session, version: str = None) -> Dict[str, Any]:
    """Load rate book from database"""
    if version is None:
        version = settings.RATE_BOOK_DEFAULT_VERSION
    
    rate_book = db.query(RateBook).filter(RateBook.version == version).first()
    
    if rate_book is None:
        # Return default parameters matching simulation
        return get_default_rate_book_parameters()
    
    return rate_book.parameters


def get_default_rate_book_parameters() -> Dict[str, Any]:
    """
    Default rate book parameters matching RB-2026.01.0 from simulation
    
    These match the exact values from the PRD simulation
    """
    return {
        "claim_recency_decay_lambda": 0.07,  # Monthly decay rate
        "severity_weights": {
            "MINOR": 0.6,
            "MEDIUM": 1.0,
            "MAJOR": 1.5,
            "TOTAL_LOSS": 2.0
        },
        "base_frequency": {
            "COMPREHENSIVE": 0.12,
            "THIRD_PARTY": 0.08,
            "FIRE_THEFT": 0.05
        },
        "base_severity": {
            "COMPREHENSIVE": 22000.0,
            "THIRD_PARTY": 15000.0,
            "FIRE_THEFT": 18000.0
        },
        "fault_coefficients": {
            "alpha": 0.35,  # Driver fault factor coefficient
            "beta": 0.20,   # Vehicle fault factor coefficient
            "gamma": 0.15   # Interaction fault factor coefficient
        },
        "expenses": {
            "fixed_expenses": 300.0,
            "variable_expenses": 220.0,
            "risk_margin": 180.0,
            "profit_margin": 290.0,
            "statutory_charges": 100.0
        },
        "deductible_elasticity": {
            "1000": 0.96,
            "2000": 0.92,
            "5000": 0.85,
            "default": 1.0
        }
    }


def load_vehicle_intelligence() -> Dict[str, Any]:
    """Load vehicle intelligence data from JSON file"""
    import json
    import os
    
    config_path = os.path.join(
        os.path.dirname(__file__),
        "vehicle_intelligence.json"
    )
    
    with open(config_path, 'r') as f:
        return json.load(f)


def get_vehicle_profile(model_code: str) -> Dict[str, Any]:
    """Get vehicle profile by model code"""
    vehicle_intel = load_vehicle_intelligence()
    return vehicle_intel.get(model_code, vehicle_intel.get("DEFAULT", {}))


