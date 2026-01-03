"""Quote request schemas"""
from datetime import date
from typing import List, Optional
from pydantic import BaseModel, Field, field_validator
from enum import Enum


class CoverageType(str, Enum):
    """Coverage type enum"""
    COMPREHENSIVE = "COMPREHENSIVE"
    THIRD_PARTY = "THIRD_PARTY"
    FIRE_THEFT = "FIRE_THEFT"


class ClaimType(str, Enum):
    """Claim type enum"""
    COLLISION = "COLLISION"
    THIRD_PARTY = "THIRD_PARTY"
    FIRE = "FIRE"
    THEFT = "THEFT"
    OTHER = "OTHER"


class ClaimSeverity(str, Enum):
    """Claim severity enum"""
    MINOR = "MINOR"
    MEDIUM = "MEDIUM"
    MAJOR = "MAJOR"
    TOTAL_LOSS = "TOTAL_LOSS"


class VehicleUse(str, Enum):
    """Vehicle use enum"""
    PERSONAL = "PERSONAL"
    COMMERCIAL = "COMMERCIAL"
    TAXI = "TAXI"


class AcquisitionState(str, Enum):
    """Acquisition state enum"""
    NEW = "NEW"
    USED = "USED"


class QuoteContext(BaseModel):
    """Quote context"""
    quote_date: date
    rate_book_version: str = Field(default="RB-2026.01.0")


class DriverInput(BaseModel):
    """Driver input data"""
    driver_id: str
    birth_date: date
    license_issue_ym: str = Field(pattern=r"^\d{4}-\d{2}$")
    insured_years: int = Field(ge=0)
    other_vehicles_count: int = Field(default=0, ge=0)


class VehicleInput(BaseModel):
    """Vehicle input data"""
    vehicle_id: str
    model_code: str
    engine_power: int = Field(gt=0)
    number_of_doors: int = Field(ge=2, le=5)
    use: VehicleUse
    acquisition_state: AcquisitionState
    buy_ym: str = Field(pattern=r"^\d{4}-\d{2}$")
    registration_ym: str = Field(pattern=r"^\d{4}-\d{2}$")
    
    model_config = {"protected_namespaces": ()}  # Allow 'model_code' field name


class PolicyInput(BaseModel):
    """Policy input data"""
    coverage: CoverageType
    deductible: int = Field(gt=0)
    addons: List[str] = Field(default_factory=list)


class ClaimInput(BaseModel):
    """Claim input data"""
    claim_id: str
    date: date
    driver_id: str
    vehicle_id: str
    claim_type: ClaimType
    severity: ClaimSeverity
    at_fault_ratio: float = Field(ge=0.0, le=1.0)


class QuoteRequest(BaseModel):
    """Complete quote request"""
    context: QuoteContext
    driver: DriverInput
    vehicle: VehicleInput
    policy: PolicyInput
    claims: List[ClaimInput] = Field(default_factory=list)


