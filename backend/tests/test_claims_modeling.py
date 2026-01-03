"""Tests for claims modeling"""
import pytest
from datetime import date
from app.engine.claims_modeling import (
    calculate_recency_weight,
    calculate_claim_contribution,
    calculate_fault_metrics,
    SEVERITY_WEIGHTS
)
from app.schemas.quote_request import ClaimInput, ClaimType, ClaimSeverity


def test_recency_weight():
    """Test recency weight calculation"""
    quote_date = date(2026, 1, 1)
    claim_date = date(2024, 1, 1)  # 24 months ago
    decay_lambda = 0.07
    
    weight = calculate_recency_weight(claim_date, quote_date, decay_lambda)
    
    # Should be approximately exp(-0.07 * 24) ≈ 0.186
    assert 0.15 < weight < 0.20
    assert weight > 0


def test_recency_weight_recent_claim():
    """Test recency weight for very recent claim"""
    quote_date = date(2026, 1, 1)
    claim_date = date(2025, 12, 1)  # 1 month ago
    decay_lambda = 0.07
    
    weight = calculate_recency_weight(claim_date, quote_date, decay_lambda)
    
    # Recent claim should have high weight
    assert weight > 0.9


def test_recency_weight_old_claim():
    """Test recency weight for very old claim"""
    quote_date = date(2026, 1, 1)
    claim_date = date(2020, 1, 1)  # 6 years ago
    decay_lambda = 0.07
    
    weight = calculate_recency_weight(claim_date, quote_date, decay_lambda)
    
    # Old claim should have very low weight
    assert weight < 0.1


def test_severity_weights():
    """Test severity weight constants"""
    assert SEVERITY_WEIGHTS["MINOR"] == 0.6
    assert SEVERITY_WEIGHTS["MEDIUM"] == 1.0
    assert SEVERITY_WEIGHTS["MAJOR"] == 1.5
    assert SEVERITY_WEIGHTS["TOTAL_LOSS"] == 2.0


def test_claim_contribution():
    """Test claim contribution calculation"""
    claim = ClaimInput(
        claim_id="C-001",
        date=date(2024, 1, 12),
        driver_id="D-001",
        vehicle_id="V-001",
        claim_type=ClaimType.COLLISION,
        severity=ClaimSeverity.MINOR,
        at_fault_ratio=1.0
    )
    quote_date = date(2026, 1, 1)
    decay_lambda = 0.07
    
    contribution = calculate_claim_contribution(claim, quote_date, decay_lambda)
    
    # Should be: recency_weight × severity_weight × at_fault_ratio
    # recency_weight ≈ 0.186, severity_weight = 0.6, at_fault_ratio = 1.0
    # Expected ≈ 0.186 × 0.6 × 1.0 ≈ 0.1116
    assert 0.10 < contribution < 0.12
    assert contribution > 0


def test_claim_contribution_not_at_fault():
    """Test claim contribution for not-at-fault claim"""
    claim = ClaimInput(
        claim_id="C-001",
        date=date(2024, 1, 12),
        driver_id="D-001",
        vehicle_id="V-001",
        claim_type=ClaimType.COLLISION,
        severity=ClaimSeverity.MAJOR,
        at_fault_ratio=0.0  # Not at fault
    )
    quote_date = date(2026, 1, 1)
    decay_lambda = 0.07
    
    contribution = calculate_claim_contribution(claim, quote_date, decay_lambda)
    
    # Should be 0 because at_fault_ratio is 0
    assert contribution == 0.0


def test_fault_metrics_single_claim():
    """Test fault metrics calculation with single claim"""
    claims = [
        ClaimInput(
            claim_id="C-001",
            date=date(2024, 1, 12),
            driver_id="D-001",
            vehicle_id="V-001",
            claim_type=ClaimType.COLLISION,
            severity=ClaimSeverity.MINOR,
            at_fault_ratio=1.0
        )
    ]
    quote_date = date(2026, 1, 1)
    decay_lambda = 0.07
    
    metrics = calculate_fault_metrics(claims, quote_date, "D-001", "V-001", decay_lambda)
    
    # All metrics should be 1.0 (fully at fault)
    assert metrics.driver_afr_60m == 1.0
    assert metrics.vehicle_afr_60m == 1.0
    assert metrics.interaction_afr_60m == 1.0


def test_fault_metrics_no_claims():
    """Test fault metrics with no claims"""
    claims = []
    quote_date = date(2026, 1, 1)
    decay_lambda = 0.07
    
    metrics = calculate_fault_metrics(claims, quote_date, "D-001", "V-001", decay_lambda)
    
    # All metrics should be 0.0
    assert metrics.driver_afr_60m == 0.0
    assert metrics.vehicle_afr_60m == 0.0
    assert metrics.interaction_afr_60m == 0.0


def test_fault_metrics_mixed_fault():
    """Test fault metrics with mixed fault ratios"""
    claims = [
        ClaimInput(
            claim_id="C-001",
            date=date(2024, 1, 12),
            driver_id="D-001",
            vehicle_id="V-001",
            claim_type=ClaimType.COLLISION,
            severity=ClaimSeverity.MINOR,
            at_fault_ratio=1.0  # Fully at fault
        ),
        ClaimInput(
            claim_id="C-002",
            date=date(2023, 6, 1),
            driver_id="D-001",
            vehicle_id="V-001",
            claim_type=ClaimType.COLLISION,
            severity=ClaimSeverity.MEDIUM,
            at_fault_ratio=0.5  # Partially at fault
        ),
        ClaimInput(
            claim_id="C-003",
            date=date(2022, 1, 1),
            driver_id="D-001",
            vehicle_id="V-002",  # Different vehicle
            claim_type=ClaimType.THIRD_PARTY,
            severity=ClaimSeverity.MEDIUM,
            at_fault_ratio=0.0  # Not at fault
        )
    ]
    quote_date = date(2026, 1, 1)
    decay_lambda = 0.07
    
    metrics = calculate_fault_metrics(claims, quote_date, "D-001", "V-001", decay_lambda)
    
    # Driver AFR should be weighted average of all driver claims
    assert 0.0 < metrics.driver_afr_60m < 1.0
    
    # Vehicle AFR should only consider claims on V-001
    assert 0.0 < metrics.vehicle_afr_60m < 1.0
    
    # Interaction AFR should only consider claims on D-001 + V-001
    assert 0.0 < metrics.interaction_afr_60m < 1.0
    
    # Interaction should be same as vehicle for this case (all vehicle claims are also driver claims)
    assert metrics.interaction_afr_60m == metrics.vehicle_afr_60m

