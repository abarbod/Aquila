<template>
  <div class="quote-form-container">
    <div class="form-header">
      <h2>Request Quote</h2>
      <div class="form-actions-top">
        <button type="button" @click="loadSampleData" class="btn-secondary">📋 Load Sample Data</button>
        <button type="button" @click="clearForm" class="btn-secondary">🗑️ Clear Form</button>
      </div>
    </div>

    <form @submit.prevent="handleSubmit" class="quote-form">
      <div class="form-grid">
        <!-- Left Column -->
        <div class="form-column">
          <!-- Context Section -->
          <div class="form-section compact">
            <h3 class="section-title">📅 Context</h3>
            <div class="form-row">
              <div class="form-group">
                <label>Quote Date</label>
                <input v-model="formData.context.quote_date" type="date" required />
              </div>
              <div class="form-group">
                <label>Rate Book Version</label>
                <input v-model="formData.context.rate_book_version" type="text" required />
              </div>
            </div>
          </div>

          <!-- Driver Section -->
          <div class="form-section compact">
            <h3 class="section-title">👤 Driver</h3>
            <div class="form-row">
              <div class="form-group">
                <label>Driver ID</label>
                <input v-model="formData.driver.driver_id" type="text" required />
              </div>
              <div class="form-group">
                <label>Birth Date</label>
                <input v-model="formData.driver.birth_date" type="date" required />
              </div>
            </div>
            <div class="form-row">
              <div class="form-group">
                <label>License Issue (YYYY-MM)</label>
                <input v-model="formData.driver.license_issue_ym" type="text" pattern="\d{4}-\d{2}" required />
              </div>
              <div class="form-group">
                <label>Insured Years</label>
                <input v-model.number="formData.driver.insured_years" type="number" min="0" required />
              </div>
              <div class="form-group">
                <label>Other Vehicles</label>
                <input v-model.number="formData.driver.other_vehicles_count" type="number" min="0" />
              </div>
            </div>
          </div>

          <!-- Vehicle Section -->
          <div class="form-section compact">
            <h3 class="section-title">🚗 Vehicle</h3>
            <div class="form-row">
              <div class="form-group">
                <label>Vehicle ID</label>
                <input v-model="formData.vehicle.vehicle_id" type="text" required />
              </div>
              <div class="form-group">
                <label>Model Code</label>
                <input v-model="formData.vehicle.model_code" type="text" required />
              </div>
            </div>
            <div class="form-row">
              <div class="form-group">
                <label>Engine Power (HP)</label>
                <input v-model.number="formData.vehicle.engine_power" type="number" min="1" required />
              </div>
              <div class="form-group">
                <label>Doors</label>
                <input v-model.number="formData.vehicle.number_of_doors" type="number" min="2" max="5" required />
              </div>
              <div class="form-group">
                <label>Use</label>
                <select v-model="formData.vehicle.use" required>
                  <option value="PERSONAL">Personal</option>
                  <option value="COMMERCIAL">Commercial</option>
                  <option value="TAXI">Taxi</option>
                </select>
              </div>
            </div>
            <div class="form-row">
              <div class="form-group">
                <label>Acquisition</label>
                <select v-model="formData.vehicle.acquisition_state" required>
                  <option value="NEW">New</option>
                  <option value="USED">Used</option>
                </select>
              </div>
              <div class="form-group">
                <label>Buy Date (YYYY-MM)</label>
                <input v-model="formData.vehicle.buy_ym" type="text" pattern="\d{4}-\d{2}" required />
              </div>
              <div class="form-group">
                <label>Registration (YYYY-MM)</label>
                <input v-model="formData.vehicle.registration_ym" type="text" pattern="\d{4}-\d{2}" required />
              </div>
            </div>
          </div>
        </div>

        <!-- Right Column -->
        <div class="form-column">
          <!-- Policy Section -->
          <div class="form-section compact">
            <h3 class="section-title">📋 Policy</h3>
            <div class="form-row">
              <div class="form-group">
                <label>Coverage</label>
                <select v-model="formData.policy.coverage" required>
                  <option value="COMPREHENSIVE">Comprehensive</option>
                  <option value="THIRD_PARTY">Third Party</option>
                  <option value="FIRE_THEFT">Fire & Theft</option>
                </select>
              </div>
              <div class="form-group">
                <label>Deductible (SAR)</label>
                <input v-model.number="formData.policy.deductible" type="number" min="1" required />
              </div>
            </div>
            <div class="form-group">
              <label>Add-ons (comma-separated)</label>
              <input v-model="addonsInput" type="text" placeholder="AGENCY_REPAIR, etc." />
            </div>
          </div>

          <!-- Claims Section -->
          <div class="form-section compact">
            <div class="section-header">
              <h3 class="section-title">📝 Claims</h3>
              <button type="button" @click="addClaim" class="btn-add">+ Add Claim</button>
            </div>
            <div v-if="formData.claims.length === 0" class="no-claims">
              <p>No claims added. Click "Add Claim" to add one.</p>
            </div>
            <div v-for="(claim, index) in formData.claims" :key="index" class="claim-item">
              <div class="claim-header">
                <span class="claim-number">Claim {{ index + 1 }}</span>
                <button type="button" @click="removeClaim(index)" class="btn-remove">×</button>
              </div>
              <div class="form-row">
                <div class="form-group">
                  <label>Claim ID</label>
                  <input v-model="claim.claim_id" type="text" required />
                </div>
                <div class="form-group">
                  <label>Date</label>
                  <input v-model="claim.date" type="date" required />
                </div>
              </div>
              <div class="form-row">
                <div class="form-group">
                  <label>Driver ID</label>
                  <input v-model="claim.driver_id" type="text" required />
                </div>
                <div class="form-group">
                  <label>Vehicle ID</label>
                  <input v-model="claim.vehicle_id" type="text" required />
                </div>
              </div>
              <div class="form-row">
                <div class="form-group">
                  <label>Type</label>
                  <select v-model="claim.claim_type" required>
                    <option value="COLLISION">Collision</option>
                    <option value="THIRD_PARTY">Third Party</option>
                    <option value="FIRE">Fire</option>
                    <option value="THEFT">Theft</option>
                    <option value="OTHER">Other</option>
                  </select>
                </div>
                <div class="form-group">
                  <label>Severity</label>
                  <select v-model="claim.severity" required>
                    <option value="MINOR">Minor</option>
                    <option value="MEDIUM">Medium</option>
                    <option value="MAJOR">Major</option>
                    <option value="TOTAL_LOSS">Total Loss</option>
                  </select>
                </div>
                <div class="form-group">
                  <label>At-Fault Ratio</label>
                  <input v-model.number="claim.at_fault_ratio" type="number" min="0" max="1" step="0.1" required />
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Sticky Submit Button -->
      <div class="submit-container">
        <button type="submit" :disabled="loading" class="btn-submit">
          <span v-if="!loading">🚀 Submit Quote</span>
          <span v-else>⏳ Processing...</span>
        </button>
      </div>
    </form>
  </div>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue'
import type { QuoteRequest, ClaimInput } from '../types/quote'

const emit = defineEmits<{
  submit: [request: QuoteRequest]
}>()

const loading = ref(false)
const addonsInput = ref('AGENCY_REPAIR')

// Pre-filled with PRD simulation example data for faster testing
const formData = ref<QuoteRequest>({
  context: {
    quote_date: '2026-01-01',
    rate_book_version: 'RB-2026.01.0'
  },
  driver: {
    driver_id: 'D-10291',
    birth_date: '1996-02-11',
    license_issue_ym: '2018-06',
    insured_years: 5,
    other_vehicles_count: 1
  },
  vehicle: {
    vehicle_id: 'V-88901',
    model_code: 'TOYOTA_CAMRY_2021',
    engine_power: 180,
    number_of_doors: 4,
    use: 'PERSONAL',
    acquisition_state: 'NEW',
    buy_ym: '2022-03',
    registration_ym: '2022-04'
  },
  policy: {
    coverage: 'COMPREHENSIVE',
    deductible: 2000,
    addons: ['AGENCY_REPAIR']
  },
  claims: [
    {
      claim_id: 'C-2024-00123',
      date: '2024-01-12',
      driver_id: 'D-10291',
      vehicle_id: 'V-88901',
      claim_type: 'COLLISION',
      severity: 'MINOR',
      at_fault_ratio: 1.0
    },
    {
      claim_id: 'C-2023-00611',
      date: '2023-09-20',
      driver_id: 'D-10291',
      vehicle_id: 'V-88901',
      claim_type: 'COLLISION',
      severity: 'MAJOR',
      at_fault_ratio: 0.5
    },
    {
      claim_id: 'C-2022-00204',
      date: '2022-07-03',
      driver_id: 'D-10291',
      vehicle_id: 'V-77710',
      claim_type: 'THIRD_PARTY',
      severity: 'MEDIUM',
      at_fault_ratio: 0.0
    }
  ]
})

watch(addonsInput, (value) => {
  formData.value.policy.addons = value.split(',').map(s => s.trim()).filter(s => s.length > 0)
})

const addClaim = () => {
  formData.value.claims.push({
    claim_id: '',
    date: '',
    driver_id: formData.value.driver.driver_id,
    vehicle_id: formData.value.vehicle.vehicle_id,
    claim_type: 'COLLISION',
    severity: 'MINOR',
    at_fault_ratio: 0.0
  })
}

const removeClaim = (index: number) => {
  formData.value.claims.splice(index, 1)
}

const handleSubmit = () => {
  emit('submit', formData.value)
}

const loadSampleData = () => {
  formData.value = {
    context: {
      quote_date: '2026-01-01',
      rate_book_version: 'RB-2026.01.0'
    },
    driver: {
      driver_id: 'D-10291',
      birth_date: '1996-02-11',
      license_issue_ym: '2018-06',
      insured_years: 5,
      other_vehicles_count: 1
    },
    vehicle: {
      vehicle_id: 'V-88901',
      model_code: 'TOYOTA_CAMRY_2021',
      engine_power: 180,
      number_of_doors: 4,
      use: 'PERSONAL',
      acquisition_state: 'NEW',
      buy_ym: '2022-03',
      registration_ym: '2022-04'
    },
    policy: {
      coverage: 'COMPREHENSIVE',
      deductible: 2000,
      addons: ['AGENCY_REPAIR']
    },
    claims: [
      {
        claim_id: 'C-2024-00123',
        date: '2024-01-12',
        driver_id: 'D-10291',
        vehicle_id: 'V-88901',
        claim_type: 'COLLISION',
        severity: 'MINOR',
        at_fault_ratio: 1.0
      },
      {
        claim_id: 'C-2023-00611',
        date: '2023-09-20',
        driver_id: 'D-10291',
        vehicle_id: 'V-88901',
        claim_type: 'COLLISION',
        severity: 'MAJOR',
        at_fault_ratio: 0.5
      },
      {
        claim_id: 'C-2022-00204',
        date: '2022-07-03',
        driver_id: 'D-10291',
        vehicle_id: 'V-77710',
        claim_type: 'THIRD_PARTY',
        severity: 'MEDIUM',
        at_fault_ratio: 0.0
      }
    ]
  }
  addonsInput.value = 'AGENCY_REPAIR'
}

const clearForm = () => {
  formData.value = {
    context: {
      quote_date: new Date().toISOString().split('T')[0],
      rate_book_version: 'RB-2026.01.0'
    },
    driver: {
      driver_id: '',
      birth_date: '',
      license_issue_ym: '',
      insured_years: 0,
      other_vehicles_count: 0
    },
    vehicle: {
      vehicle_id: '',
      model_code: '',
      engine_power: 0,
      number_of_doors: 4,
      use: 'PERSONAL',
      acquisition_state: 'NEW',
      buy_ym: '',
      registration_ym: ''
    },
    policy: {
      coverage: 'COMPREHENSIVE',
      deductible: 2000,
      addons: []
    },
    claims: []
  }
  addonsInput.value = ''
}
</script>

<style scoped>
.quote-form-container {
  max-width: 1400px;
  margin: 0 auto;
  padding: 20px;
}

.form-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 15px;
  border-bottom: 2px solid #e0e0e0;
}

.form-header h2 {
  margin: 0;
  color: #2c3e50;
  font-size: 1.8em;
}

.form-actions-top {
  display: flex;
  gap: 10px;
}

.quote-form {
  position: relative;
}

.form-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
  margin-bottom: 80px; /* Space for sticky button */
}

.form-column {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.form-section {
  background: white;
  border: 1px solid #e0e0e0;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.05);
  transition: box-shadow 0.2s;
}

.form-section:hover {
  box-shadow: 0 4px 8px rgba(0,0,0,0.1);
}

.form-section.compact {
  padding: 15px;
}

.section-title {
  margin: 0 0 15px 0;
  color: #2c3e50;
  font-size: 1.1em;
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 8px;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.form-row {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 12px;
  margin-bottom: 12px;
}

.form-row:last-child {
  margin-bottom: 0;
}

.form-group {
  display: flex;
  flex-direction: column;
}

.form-group label {
  font-size: 0.85em;
  font-weight: 600;
  color: #555;
  margin-bottom: 5px;
}

.form-group input,
.form-group select {
  padding: 10px 12px;
  border: 2px solid #e0e0e0;
  border-radius: 6px;
  font-size: 0.95em;
  transition: border-color 0.2s;
}

.form-group input:focus,
.form-group select:focus {
  outline: none;
  border-color: #007bff;
  box-shadow: 0 0 0 3px rgba(0, 123, 255, 0.1);
}

.claim-item {
  background: #f8f9fa;
  border: 1px solid #dee2e6;
  border-radius: 8px;
  padding: 15px;
  margin-bottom: 12px;
}

.claim-item:last-child {
  margin-bottom: 0;
}

.claim-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
  padding-bottom: 10px;
  border-bottom: 1px solid #dee2e6;
}

.claim-number {
  font-weight: 600;
  color: #495057;
  font-size: 0.95em;
}

.no-claims {
  text-align: center;
  padding: 30px;
  color: #6c757d;
  font-style: italic;
}

.btn-add {
  background: #28a745;
  color: white;
  border: none;
  padding: 6px 12px;
  border-radius: 6px;
  font-size: 0.85em;
  cursor: pointer;
  font-weight: 500;
  transition: background 0.2s;
}

.btn-add:hover {
  background: #218838;
}

.btn-remove {
  background: #dc3545;
  color: white;
  border: none;
  width: 28px;
  height: 28px;
  border-radius: 50%;
  cursor: pointer;
  font-size: 1.2em;
  line-height: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: background 0.2s;
}

.btn-remove:hover {
  background: #c82333;
}

.btn-secondary {
  background: #6c757d;
  color: white;
  padding: 8px 16px;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.9em;
  font-weight: 500;
  transition: background 0.2s;
}

.btn-secondary:hover {
  background: #5a6268;
}

.submit-container {
  position: sticky;
  bottom: 0;
  background: white;
  padding: 15px 0;
  border-top: 2px solid #e0e0e0;
  margin-top: 20px;
  box-shadow: 0 -4px 6px rgba(0,0,0,0.1);
  z-index: 100;
}

.btn-submit {
  width: 100%;
  padding: 16px 24px;
  background: linear-gradient(135deg, #007bff 0%, #0056b3 100%);
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 1.1em;
  font-weight: 600;
  cursor: pointer;
  transition: transform 0.2s, box-shadow 0.2s;
  box-shadow: 0 4px 6px rgba(0, 123, 255, 0.3);
}

.btn-submit:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 6px 12px rgba(0, 123, 255, 0.4);
}

.btn-submit:active:not(:disabled) {
  transform: translateY(0);
}

.btn-submit:disabled {
  background: #6c757d;
  cursor: not-allowed;
  box-shadow: none;
  opacity: 0.7;
}

/* Responsive */
@media (max-width: 1024px) {
  .form-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 768px) {
  .form-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 15px;
  }

  .form-actions-top {
    width: 100%;
    flex-direction: column;
  }

  .form-row {
    grid-template-columns: 1fr;
  }
}
</style>
