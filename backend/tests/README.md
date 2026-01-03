# Test Suite Overview

## Test Coverage

The test suite includes **53 tests** covering all major components of the Aquila-X pricing engine.

### Test Files

1. **test_simulation_exact.py** (1 test)
   - Exact PRD simulation match test
   - Validates end-to-end pipeline with PRD example

2. **test_canonicalization.py** (4 tests)
   - Basic canonicalization
   - Age calculation edge cases
   - Input hash generation and determinism
   - Canonicalization with claims

3. **test_claims_modeling.py** (9 tests)
   - Recency weight calculations (recent, old, normal)
   - Severity weights constants
   - Claim contribution calculations
   - Fault metrics (single claim, no claims, mixed fault)
   - Not-at-fault claim handling

4. **test_frequency.py** (5 tests)
   - Driver maturity factor (young vs mature drivers)
   - Basic frequency calculation
   - Frequency with no fault history
   - Frequency with high fault history
   - Fault coefficient application

5. **test_severity.py** (6 tests)
   - Coverage scope factors (comprehensive, third party)
   - Deductible elasticity calculations
   - Safety mitigation calculations
   - Basic severity calculation
   - Third party coverage handling
   - High deductible scenarios

6. **test_premium.py** (4 tests)
   - Expected loss calculation
   - Basic premium composition
   - Premium with missing expense components
   - Premium with zero expected loss

7. **test_underwriting.py** (5 tests)
   - Approve decision for low risk
   - Refer decision for high IAFR with recent major claim
   - Refer decision for high DAFR
   - Refer decision for extreme expected loss
   - Approve decision with old major claims

8. **test_guardrails.py** (5 tests)
   - Normal premium handling
   - Premium cap enforcement
   - Premium floor enforcement
   - Premium within bounds
   - Guardrail info structure

9. **test_api_endpoints.py** (6 tests)
   - Health check endpoint
   - Basic quote creation
   - Quote creation with claims
   - Invalid input validation
   - Get non-existent quote (404)
   - Get existing quote from audit log

10. **test_config_loaders.py** (6 tests)
    - Default rate book parameters
    - Vehicle intelligence loading
    - Get existing vehicle profile
    - Get default vehicle profile for unknown model
    - Load rate book from database
    - Load default rate book when not in database

11. **test_exposure.py** (2 tests)
    - Exposure units for personal use
    - Exposure units for commercial use

## Running Tests

### Run all tests:
```bash
python -m pytest tests/ -v
```

### Run specific test file:
```bash
python -m pytest tests/test_frequency.py -v
```

### Run specific test:
```bash
python -m pytest tests/test_frequency.py::test_calculate_frequency_basic -v
```

### Run with coverage:
```bash
python -m pytest tests/ -v --cov=app --cov-report=html
```

### Run with detailed output:
```bash
python -m pytest tests/ -v -s
```

## Test Statistics

- **Total Tests**: 53
- **All Passing**: ✅
- **Coverage Areas**:
  - Engine modules (canonicalization, claims, frequency, severity, premium, underwriting, guardrails, exposure)
  - API endpoints (quote creation, retrieval, health check)
  - Configuration loaders (rate books, vehicle intelligence)
  - Edge cases and error handling
  - Integration tests

## Test Quality

- Tests use realistic data
- Edge cases are covered
- Error conditions are tested
- Deterministic behavior is verified
- Integration tests validate end-to-end flow

