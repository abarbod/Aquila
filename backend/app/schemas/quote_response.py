"""Quote response schemas"""
from typing import List, Literal, Optional
from pydantic import BaseModel


class Decision(str):
    """Underwriting decision"""
    APPROVE = "APPROVE"
    REFER = "REFER"
    DECLINE = "DECLINE"


class FaultMetrics(BaseModel):
    """Fault metrics"""
    driver_afr_60m: float
    vehicle_afr_60m: float
    interaction_afr_60m: float


class FrequencyFactor(BaseModel):
    """Frequency factor breakdown"""
    name: str
    value: Optional[float] = None
    multiplier: Optional[float] = None


class SeverityFactor(BaseModel):
    """Severity factor breakdown"""
    name: str
    value: Optional[float] = None
    multiplier: Optional[float] = None


class Loading(BaseModel):
    """Premium loading component"""
    name: str
    amount: float


class Breakdown(BaseModel):
    """Premium breakdown"""
    frequency_factors: List[FrequencyFactor]
    severity_factors: List[SeverityFactor]
    loadings: List[Loading]


class TopDriver(BaseModel):
    """Top driver explanation"""
    reason: str
    impact: str


class Explainability(BaseModel):
    """Explainability artifact"""
    top_drivers: List[TopDriver]


class QuoteResponse(BaseModel):
    """Complete quote response"""
    quote_id: str
    decision: Literal["APPROVE", "REFER", "DECLINE"]
    currency: str = "SAR"
    
    premium: float
    technical_premium: float
    
    expected_loss: float
    frequency: float
    severity: float
    
    fault_metrics: FaultMetrics
    
    breakdown: Breakdown
    
    explainability: Explainability
    
    rate_book_version: str
    input_hash: str
    quote_hash: str
    explainability_level: Literal["FULL"] = "FULL"


