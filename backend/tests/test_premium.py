"""Tests for premium composition"""
import pytest
from app.engine.premium import calculate_expected_loss, calculate_premium


def test_calculate_expected_loss():
    """Test expected loss calculation"""
    frequency = 0.2
    severity = 10000.0
    
    expected_loss = calculate_expected_loss(frequency, severity)
    
    assert expected_loss == 2000.0  # 0.2 * 10000


def test_calculate_premium_basic():
    """Test basic premium calculation"""
    expected_loss = 2000.0
    expenses = {
        "fixed_expenses": 300.0,
        "variable_expenses": 220.0,
        "risk_margin": 180.0,
        "profit_margin": 290.0,
        "statutory_charges": 100.0
    }
    
    components = calculate_premium(expected_loss, expenses)
    
    assert components.expected_loss == expected_loss
    assert components.fixed_expenses == 300.0
    assert components.variable_expenses == 220.0
    assert components.risk_margin == 180.0
    assert components.profit_margin == 290.0
    assert components.statutory_charges == 100.0
    
    # Technical premium should be sum of all components
    expected_premium = 2000.0 + 300.0 + 220.0 + 180.0 + 290.0 + 100.0
    assert components.technical_premium == expected_premium


def test_calculate_premium_missing_expenses():
    """Test premium calculation with missing expense components"""
    expected_loss = 2000.0
    expenses = {
        "fixed_expenses": 300.0
        # Other expenses missing
    }
    
    components = calculate_premium(expected_loss, expenses)
    
    assert components.expected_loss == expected_loss
    assert components.fixed_expenses == 300.0
    assert components.variable_expenses == 0.0  # Default to 0
    assert components.technical_premium == 2300.0  # 2000 + 300


def test_calculate_premium_zero_expected_loss():
    """Test premium calculation with zero expected loss"""
    expected_loss = 0.0
    expenses = {
        "fixed_expenses": 300.0,
        "variable_expenses": 220.0,
        "risk_margin": 180.0,
        "profit_margin": 290.0,
        "statutory_charges": 100.0
    }
    
    components = calculate_premium(expected_loss, expenses)
    
    # Premium should still include expenses even with zero expected loss
    assert components.technical_premium == 1090.0  # Sum of all expenses

