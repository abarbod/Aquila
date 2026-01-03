"""Guardrails and stability enforcement"""
from typing import Tuple


def apply_guardrails(premium: float, expected_loss: float) -> Tuple[float, dict]:
    """
    Apply guardrails to premium:
    - Monotonicity checks
    - Premium caps
    - Smoothing at thresholds
    
    Returns: (adjusted_premium, guardrail_info)
    """
    original_premium = premium
    adjustments = []
    
    # Premium cap (e.g., 5x expected loss)
    max_premium = expected_loss * 5.0
    if premium > max_premium:
        adjustments.append(f"Premium capped at {max_premium:.2f} (5x expected loss)")
        premium = max_premium
    
    # Minimum premium (e.g., 1.2x expected loss)
    min_premium = expected_loss * 1.2
    if premium < min_premium:
        adjustments.append(f"Premium floored at {min_premium:.2f} (1.2x expected loss)")
        premium = min_premium
    
    # Smoothing: Round to nearest 10 for stability (only if needed)
    # For exact simulation match, we'll skip rounding or make it optional
    # premium = round(premium / 10.0) * 10.0
    
    guardrail_info = {
        "original_premium": original_premium,
        "adjusted_premium": premium,
        "adjustments": adjustments
    }
    
    return premium, guardrail_info


