"""Premium composition engine"""
from typing import Dict


class PremiumComponents:
    """Premium composition components"""
    def __init__(
        self,
        expected_loss: float,
        fixed_expenses: float,
        variable_expenses: float,
        risk_margin: float,
        profit_margin: float,
        statutory_charges: float,
        technical_premium: float
    ):
        self.expected_loss = expected_loss
        self.fixed_expenses = fixed_expenses
        self.variable_expenses = variable_expenses
        self.risk_margin = risk_margin
        self.profit_margin = profit_margin
        self.statutory_charges = statutory_charges
        self.technical_premium = technical_premium


def calculate_expected_loss(annual_frequency: float, expected_severity: float) -> float:
    """Calculate expected loss: frequency × severity"""
    return annual_frequency * expected_severity


def calculate_premium(
    expected_loss: float,
    expenses: Dict[str, float]
) -> PremiumComponents:
    """
    Calculate technical premium:
    technical_premium = expected_loss + fixed_expenses + variable_expenses + 
                        risk_margin + profit_margin + statutory_charges
    """
    
    fixed_expenses = expenses.get('fixed_expenses', 0.0)
    variable_expenses = expenses.get('variable_expenses', 0.0)
    risk_margin = expenses.get('risk_margin', 0.0)
    profit_margin = expenses.get('profit_margin', 0.0)
    statutory_charges = expenses.get('statutory_charges', 0.0)
    
    technical_premium = (
        expected_loss +
        fixed_expenses +
        variable_expenses +
        risk_margin +
        profit_margin +
        statutory_charges
    )
    
    return PremiumComponents(
        expected_loss=expected_loss,
        fixed_expenses=fixed_expenses,
        variable_expenses=variable_expenses,
        risk_margin=risk_margin,
        profit_margin=profit_margin,
        statutory_charges=statutory_charges,
        technical_premium=technical_premium
    )


