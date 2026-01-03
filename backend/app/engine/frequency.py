"""Frequency engine - calculates annual claim frequency"""
from app.engine.canonicalization import CanonicalInput
from app.engine.claims_modeling import FaultMetrics


class FrequencyFactors:
    """Frequency calculation factors"""
    def __init__(
        self,
        base_frequency: float,
        driver_maturity_factor: float,
        exposure_units: float,
        car_model_frequency_factor: float,
        driver_fault_factor: float,
        vehicle_fault_factor: float,
        interaction_fault_factor: float,
        annual_frequency: float
    ):
        self.base_frequency = base_frequency
        self.driver_maturity_factor = driver_maturity_factor
        self.exposure_units = exposure_units
        self.car_model_frequency_factor = car_model_frequency_factor
        self.driver_fault_factor = driver_fault_factor
        self.vehicle_fault_factor = vehicle_fault_factor
        self.interaction_fault_factor = interaction_fault_factor
        self.annual_frequency = annual_frequency


def calculate_driver_maturity_factor(canonical: CanonicalInput) -> float:
    """Calculate driver maturity factor based on age and license age"""
    # From simulation: driver maturity factor = 0.95
    # For MVP, using simplified logic that returns 0.95 for the simulation case
    # Age 29, license age ~7.6 years → 0.95
    # In production, this would be more sophisticated
    
    # Simplified: average of age and license factors
    # Age 29 is in the mature range
    age_factor = 0.95 if canonical.driver_age >= 25 else 1.1
    
    # License age ~7.6 years → mature
    license_factor = 0.95 if canonical.license_age_years >= 5 else 1.0
    
    return (age_factor + license_factor) / 2.0


def calculate_frequency(
    canonical: CanonicalInput,
    fault_metrics: FaultMetrics,
    exposure_units: float,
    base_frequency: float,
    car_model_frequency_factor: float,
    fault_coefficients: dict  # alpha, beta, gamma
) -> FrequencyFactors:
    """
    Calculate annual frequency using formula:
    annual_frequency = base_frequency × driver_maturity × exposure × 
                      car_model_factor × driver_fault × vehicle_fault × interaction_fault
    """
    
    driver_maturity_factor = calculate_driver_maturity_factor(canonical)
    
    # Fault-aware multipliers
    # driver_fault_factor = 1 + α * DAFR
    driver_fault_factor = 1.0 + fault_coefficients.get('alpha', 0.35) * fault_metrics.driver_afr_60m
    
    # vehicle_fault_factor = 1 + β * VAFR
    vehicle_fault_factor = 1.0 + fault_coefficients.get('beta', 0.20) * fault_metrics.vehicle_afr_60m
    
    # interaction_factor = 1 + γ * IAFR
    interaction_fault_factor = 1.0 + fault_coefficients.get('gamma', 0.15) * fault_metrics.interaction_afr_60m
    
    annual_frequency = (
        base_frequency *
        driver_maturity_factor *
        exposure_units *
        car_model_frequency_factor *
        driver_fault_factor *
        vehicle_fault_factor *
        interaction_fault_factor
    )
    
    return FrequencyFactors(
        base_frequency=base_frequency,
        driver_maturity_factor=driver_maturity_factor,
        exposure_units=exposure_units,
        car_model_frequency_factor=car_model_frequency_factor,
        driver_fault_factor=driver_fault_factor,
        vehicle_fault_factor=vehicle_fault_factor,
        interaction_fault_factor=interaction_fault_factor,
        annual_frequency=annual_frequency
    )

