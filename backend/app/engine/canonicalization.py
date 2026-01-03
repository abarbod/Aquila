"""Input canonicalization and normalization"""
import hashlib
import json
from datetime import date
from typing import Dict, Any
from app.schemas.quote_request import QuoteRequest


class CanonicalInput:
    """Canonical input representation"""
    def __init__(self, request: QuoteRequest):
        self.quote_date = request.context.quote_date
        self.driver_age = self._calculate_age(request.driver.birth_date, self.quote_date)
        self.license_age_years = self._calculate_license_age(request.driver.license_issue_ym, self.quote_date)
        self.insured_years = request.driver.insured_years
        self.other_vehicles_count = request.driver.other_vehicles_count
        
        # Parse YYYY-MM format
        registration_ym = request.vehicle.registration_ym.split("-")
        buy_ym = request.vehicle.buy_ym.split("-")
        
        registration_date = date(int(registration_ym[0]), int(registration_ym[1]), 1)
        buy_date = date(int(buy_ym[0]), int(buy_ym[1]), 1)
        
        self.vehicle_age_months = self._months_between(registration_date, self.quote_date)
        self.ownership_age_months = self._months_between(buy_date, self.quote_date)
        self.engine_power = request.vehicle.engine_power
        self.vehicle_use = request.vehicle.use.value
        self.model_code = request.vehicle.model_code
        
        # Store original request for reference
        self.original_request = request
    
    @staticmethod
    def _calculate_age(birth_date: date, reference_date: date) -> int:
        """Calculate age in years"""
        age = reference_date.year - birth_date.year
        if (reference_date.month, reference_date.day) < (birth_date.month, birth_date.day):
            age -= 1
        return age
    
    @staticmethod
    def _calculate_license_age(license_issue_ym: str, reference_date: date) -> float:
        """Calculate license age in years from YYYY-MM format"""
        parts = license_issue_ym.split("-")
        license_date = date(int(parts[0]), int(parts[1]), 1)
        
        years = reference_date.year - license_date.year
        months = reference_date.month - license_date.month
        
        if months < 0:
            years -= 1
            months += 12
        
        # Add fractional month
        days = reference_date.day - license_date.day
        fractional_month = days / 30.0
        
        return years + (months + fractional_month) / 12.0
    
    @staticmethod
    def _months_between(start_date: date, end_date: date) -> int:
        """Calculate months between two dates"""
        years = end_date.year - start_date.year
        months = end_date.month - start_date.month
        total_months = years * 12 + months
        
        # Adjust if day hasn't passed yet
        if end_date.day < start_date.day:
            total_months -= 1
        
        return max(0, total_months)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for hashing"""
        return {
            "quote_date": self.quote_date.isoformat(),
            "driver_age": self.driver_age,
            "license_age_years": self.license_age_years,
            "insured_years": self.insured_years,
            "other_vehicles_count": self.other_vehicles_count,
            "vehicle_age_months": self.vehicle_age_months,
            "ownership_age_months": self.ownership_age_months,
            "engine_power": self.engine_power,
            "vehicle_use": self.vehicle_use,
            "model_code": self.model_code,
            "driver_id": self.original_request.driver.driver_id,
            "vehicle_id": self.original_request.vehicle.vehicle_id,
            "coverage": self.original_request.policy.coverage.value,
            "deductible": self.original_request.policy.deductible,
            "addons": sorted(self.original_request.policy.addons),
            "claims": [
                {
                    "claim_id": c.claim_id,
                    "date": c.date.isoformat(),
                    "driver_id": c.driver_id,
                    "vehicle_id": c.vehicle_id,
                    "claim_type": c.claim_type.value,
                    "severity": c.severity.value,
                    "at_fault_ratio": c.at_fault_ratio
                }
                for c in sorted(self.original_request.claims, key=lambda x: (x.date, x.claim_id))
            ]
        }
    
    def generate_input_hash(self) -> str:
        """Generate SHA256 hash of canonical input"""
        canonical_dict = self.to_dict()
        canonical_json = json.dumps(canonical_dict, sort_keys=True, separators=(',', ':'))
        return hashlib.sha256(canonical_json.encode('utf-8')).hexdigest()


def canonicalize(request: QuoteRequest) -> CanonicalInput:
    """Canonicalize quote request"""
    return CanonicalInput(request)

