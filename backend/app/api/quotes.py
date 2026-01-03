"""Quote API endpoints"""
import hashlib
import json
import uuid
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.quote_request import QuoteRequest
from app.schemas.quote_response import QuoteResponse, FaultMetrics, Breakdown, Explainability, TopDriver
from app.engine.canonicalization import canonicalize
from app.engine.claims_modeling import calculate_fault_metrics
from app.engine.exposure import calculate_exposure_units
from app.engine.frequency import calculate_frequency
from app.engine.severity import calculate_severity
from app.engine.premium import calculate_expected_loss, calculate_premium
from app.engine.underwriting import make_underwriting_decision
from app.engine.guardrails import apply_guardrails
from app.engine.explainability import generate_explainability, generate_breakdown
from app.config.rate_book_loader import load_rate_book, get_vehicle_profile
from app.models.database import QuoteAuditLog

router = APIRouter()


def generate_quote_id(quote_date: datetime) -> str:
    """Generate quote ID in format Q-YYYYMMDD-NNNNNNNN"""
    date_str = quote_date.strftime("%Y%m%d")
    unique_part = str(uuid.uuid4().int)[:8]
    return f"Q-{date_str}-{unique_part}"


def generate_quote_hash(input_hash: str, rate_book_version: str, output_dict: dict) -> str:
    """Generate quote hash from input hash, rate book version, and output"""
    canonical_output = json.dumps(output_dict, sort_keys=True, separators=(',', ':'))
    combined = f"{input_hash}{rate_book_version}{canonical_output}"
    return hashlib.sha256(combined.encode('utf-8')).hexdigest()[:16]  # First 16 chars for brevity


@router.post("/quotes", response_model=QuoteResponse)
async def create_quote(request: QuoteRequest, db: Session = Depends(get_db)):
    """Create a new insurance quote"""
    
    # 1. Canonicalize input
    canonical = canonicalize(request)
    input_hash = canonical.generate_input_hash()
    
    # 2. Load rate book
    rate_book = load_rate_book(db, request.context.rate_book_version)
    
    # 3. Load vehicle intelligence
    vehicle_profile = get_vehicle_profile(request.vehicle.model_code)
    
    # 4. Calculate fault metrics
    decay_lambda = rate_book["claim_recency_decay_lambda"]
    fault_metrics = calculate_fault_metrics(
        request.claims,
        request.context.quote_date,
        request.driver.driver_id,
        request.vehicle.vehicle_id,
        decay_lambda
    )
    
    # 5. Calculate exposure
    exposure_units = calculate_exposure_units(canonical)
    
    # 6. Calculate frequency
    base_frequency = rate_book["base_frequency"].get(request.policy.coverage.value, 0.12)
    car_model_frequency_factor = vehicle_profile.get("base_frequency_factor", 1.0)
    fault_coefficients = rate_book["fault_coefficients"]
    
    frequency_factors = calculate_frequency(
        canonical,
        fault_metrics,
        exposure_units,
        base_frequency,
        car_model_frequency_factor,
        fault_coefficients
    )
    
    # 7. Calculate severity
    base_severity = rate_book["base_severity"].get(request.policy.coverage.value, 22000.0)
    repair_cost_index = vehicle_profile.get("repair_cost_index", 1.0)
    safety_index = vehicle_profile.get("safety_index", 1.0)
    car_model_severity_factor = vehicle_profile.get("base_severity_factor", 1.0)
    
    severity_factors = calculate_severity(
        canonical,
        base_severity,
        repair_cost_index,
        safety_index,
        car_model_severity_factor,
        request.policy.deductible,
        request.policy.coverage
    )
    
    # 8. Calculate expected loss
    expected_loss = calculate_expected_loss(
        frequency_factors.annual_frequency,
        severity_factors.expected_severity
    )
    
    # 9. Calculate premium
    premium_components = calculate_premium(expected_loss, rate_book["expenses"])
    
    # 10. Underwriting decision
    decision = make_underwriting_decision(
        fault_metrics,
        expected_loss,
        request.claims,
        request.context.quote_date,
        premium_components.technical_premium
    )
    
    # 11. Apply guardrails
    final_premium, guardrail_info = apply_guardrails(
        premium_components.technical_premium,
        expected_loss
    )
    
    # 12. Generate explainability
    top_drivers = generate_explainability(
        frequency_factors,
        severity_factors,
        premium_components,
        fault_metrics
    )
    
    breakdown = generate_breakdown(
        frequency_factors,
        severity_factors,
        premium_components
    )
    
    # 13. Generate quote ID and hashes
    quote_id = generate_quote_id(request.context.quote_date)
    
    # Prepare response dict for quote hash (simplified for hashing)
    response_dict = {
        "premium": round(final_premium, 2),
        "expected_loss": round(expected_loss, 2),
        "frequency": round(frequency_factors.annual_frequency, 6),
        "severity": round(severity_factors.expected_severity, 2),
        "decision": decision
    }
    
    quote_hash = generate_quote_hash(input_hash, request.context.rate_book_version, response_dict)
    
    # 14. Build response
    response = QuoteResponse(
        quote_id=quote_id,
        decision=decision,
        currency="SAR",
        premium=final_premium,
        technical_premium=final_premium,
        expected_loss=expected_loss,
        frequency=frequency_factors.annual_frequency,
        severity=severity_factors.expected_severity,
        fault_metrics=FaultMetrics(
            driver_afr_60m=fault_metrics.driver_afr_60m,
            vehicle_afr_60m=fault_metrics.vehicle_afr_60m,
            interaction_afr_60m=fault_metrics.interaction_afr_60m
        ),
        breakdown=Breakdown(**breakdown),
        explainability=Explainability(
            top_drivers=[TopDriver(reason=td.reason, impact=td.impact) for td in top_drivers]
        ),
        rate_book_version=request.context.rate_book_version,
        input_hash=input_hash,
        quote_hash=quote_hash,
        explainability_level="FULL"
    )
    
    # 15. Audit logging
    try:
        audit_log = QuoteAuditLog(
            quote_id=quote_id,
            input_hash=input_hash,
            quote_hash=quote_hash,
            request_json=request.model_dump(mode='json'),  # Convert dates/enums to JSON-serializable
            response_json=response.model_dump(mode='json'),  # Convert dates/enums to JSON-serializable
            rate_book_version=request.context.rate_book_version
        )
        db.add(audit_log)
        db.commit()
    except Exception as e:
        db.rollback()
        # Log error but don't fail the request
        print(f"Error logging audit: {e}")
    
    return response


@router.get("/quotes/{quote_id}", response_model=QuoteResponse)
async def get_quote(quote_id: str, db: Session = Depends(get_db)):
    """Get quote by ID from audit log"""
    audit_log = db.query(QuoteAuditLog).filter(QuoteAuditLog.quote_id == quote_id).first()
    
    if not audit_log:
        raise HTTPException(status_code=404, detail="Quote not found")
    
    return audit_log.response_json

