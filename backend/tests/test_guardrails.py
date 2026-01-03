"""Tests for guardrails"""
import pytest
from app.engine.guardrails import apply_guardrails


def test_guardrails_normal_premium():
    """Test guardrails with normal premium"""
    premium = 3000.0
    expected_loss = 2000.0
    
    adjusted_premium, info = apply_guardrails(premium, expected_loss)
    
    # Normal premium should pass through unchanged (rounding disabled)
    assert adjusted_premium == premium
    assert len(info["adjustments"]) == 0


def test_guardrails_premium_cap():
    """Test guardrails premium cap"""
    premium = 15000.0  # Very high premium
    expected_loss = 2000.0
    max_premium = expected_loss * 5.0  # 10000
    
    adjusted_premium, info = apply_guardrails(premium, expected_loss)
    
    # Premium should be capped at 5x expected loss
    assert adjusted_premium == max_premium
    assert len(info["adjustments"]) > 0
    assert "capped" in info["adjustments"][0].lower()


def test_guardrails_premium_floor():
    """Test guardrails premium floor"""
    premium = 1000.0  # Very low premium
    expected_loss = 2000.0
    min_premium = expected_loss * 1.2  # 2400
    
    adjusted_premium, info = apply_guardrails(premium, expected_loss)
    
    # Premium should be floored at 1.2x expected loss
    assert adjusted_premium == min_premium
    assert len(info["adjustments"]) > 0
    assert "floored" in info["adjustments"][0].lower()


def test_guardrails_within_bounds():
    """Test guardrails when premium is within bounds"""
    expected_loss = 2000.0
    min_premium = expected_loss * 1.2  # 2400
    max_premium = expected_loss * 5.0  # 10000
    premium = 3000.0  # Between min and max
    
    adjusted_premium, info = apply_guardrails(premium, expected_loss)
    
    # Premium should be unchanged
    assert adjusted_premium == premium
    assert len(info["adjustments"]) == 0


def test_guardrails_info_structure():
    """Test guardrails return info structure"""
    premium = 3000.0
    expected_loss = 2000.0
    
    adjusted_premium, info = apply_guardrails(premium, expected_loss)
    
    assert "original_premium" in info
    assert "adjusted_premium" in info
    assert "adjustments" in info
    assert isinstance(info["adjustments"], list)
    assert info["original_premium"] == premium
    assert info["adjusted_premium"] == adjusted_premium

