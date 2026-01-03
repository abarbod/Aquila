"""Tests for underwriting decision engine"""
import pytest
from datetime import date, timedelta
from app.engine.underwriting import make_underwriting_decision
from app.engine.claims_modeling import FaultMetrics
from app.schemas.quote_request import ClaimInput, ClaimType, ClaimSeverity


def test_underwriting_approve_low_risk():
    """Test underwriting decision for low risk case"""
    fault_metrics = FaultMetrics(
        driver_afr_60m=0.3,
        vehicle_afr_60m=0.3,
        interaction_afr_60m=0.3
    )
    expected_loss = 2000.0
    claims = []
    quote_date = date(2026, 1, 1)
    premium = 3000.0
    
    decision = make_underwriting_decision(
        fault_metrics, expected_loss, claims, quote_date, premium
    )
    
    assert decision == "APPROVE"


def test_underwriting_refer_high_iafr():
    """Test underwriting decision for high IAFR with recent major claim"""
    fault_metrics = FaultMetrics(
        driver_afr_60m=0.5,
        vehicle_afr_60m=0.5,
        interaction_afr_60m=0.85  # High IAFR
    )
    expected_loss = 2000.0
    claims = [
        ClaimInput(
            claim_id="C-001",
            date=date(2025, 11, 1),  # Recent (2 months ago)
            driver_id="D-001",
            vehicle_id="V-001",
            claim_type=ClaimType.COLLISION,
            severity=ClaimSeverity.MAJOR,
            at_fault_ratio=1.0  # At fault
        )
    ]
    quote_date = date(2026, 1, 1)
    premium = 3000.0
    
    decision = make_underwriting_decision(
        fault_metrics, expected_loss, claims, quote_date, premium
    )
    
    assert decision == "REFER"


def test_underwriting_refer_high_dafr():
    """Test underwriting decision for high DAFR"""
    fault_metrics = FaultMetrics(
        driver_afr_60m=0.75,  # High DAFR
        vehicle_afr_60m=0.5,
        interaction_afr_60m=0.5
    )
    expected_loss = 2000.0
    claims = []
    quote_date = date(2026, 1, 1)
    premium = 3000.0
    
    decision = make_underwriting_decision(
        fault_metrics, expected_loss, claims, quote_date, premium
    )
    
    assert decision == "REFER"


def test_underwriting_refer_extreme_loss():
    """Test underwriting decision for extreme expected loss"""
    fault_metrics = FaultMetrics(
        driver_afr_60m=0.3,
        vehicle_afr_60m=0.3,
        interaction_afr_60m=0.3
    )
    expected_loss = 60000.0  # Very high expected loss
    claims = []
    quote_date = date(2026, 1, 1)
    premium = 70000.0
    
    decision = make_underwriting_decision(
        fault_metrics, expected_loss, claims, quote_date, premium
    )
    
    assert decision == "REFER"


def test_underwriting_approve_old_major_claim():
    """Test that old major claims don't trigger refer"""
    fault_metrics = FaultMetrics(
        driver_afr_60m=0.5,
        vehicle_afr_60m=0.5,
        interaction_afr_60m=0.85  # High IAFR
    )
    expected_loss = 2000.0
    claims = [
        ClaimInput(
            claim_id="C-001",
            date=date(2023, 1, 1),  # Old (3 years ago, > 24 months)
            driver_id="D-001",
            vehicle_id="V-001",
            claim_type=ClaimType.COLLISION,
            severity=ClaimSeverity.MAJOR,
            at_fault_ratio=1.0
        )
    ]
    quote_date = date(2026, 1, 1)
    premium = 3000.0
    
    decision = make_underwriting_decision(
        fault_metrics, expected_loss, claims, quote_date, premium
    )
    
    # Should still be REFER because of high IAFR, but not because of recent major claim
    # Actually, the rule checks for recent major claim, so this should be APPROVE
    # Let me check the logic - it requires BOTH high IAFR AND recent major claim
    # Since the claim is old, it should be APPROVE
    assert decision == "APPROVE"

