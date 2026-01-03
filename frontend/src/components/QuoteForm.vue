<template>
  <div class="quote-form">
    <h2>Request Quote</h2>
    <form @submit.prevent="handleSubmit">
      <div class="form-section">
        <h3>Context</h3>
        <div class="form-group">
          <label>Quote Date</label>
          <input v-model="formData.context.quote_date" type="date" required />
        </div>
        <div class="form-group">
          <label>Rate Book Version</label>
          <input v-model="formData.context.rate_book_version" type="text" required />
        </div>
      </div>

      <div class="form-section">
        <h3>Driver</h3>
        <div class="form-group">
          <label>Driver ID</label>
          <input v-model="formData.driver.driver_id" type="text" required />
        </div>
        <div class="form-group">
          <label>Birth Date</label>
          <input v-model="formData.driver.birth_date" type="date" required />
        </div>
        <div class="form-group">
          <label>License Issue (YYYY-MM)</label>
          <input v-model="formData.driver.license_issue_ym" type="text" pattern="\d{4}-\d{2}" required />
        </div>
        <div class="form-group">
          <label>Insured Years</label>
          <input v-model.number="formData.driver.insured_years" type="number" min="0" required />
        </div>
        <div class="form-group">
          <label>Other Vehicles Count</label>
          <input v-model.number="formData.driver.other_vehicles_count" type="number" min="0" />
        </div>
      </div>

      <div class="form-section">
        <h3>Vehicle</h3>
        <div class="form-group">
          <label>Vehicle ID</label>
          <input v-model="formData.vehicle.vehicle_id" type="text" required />
        </div>
        <div class="form-group">
          <label>Model Code</label>
          <input v-model="formData.vehicle.model_code" type="text" required />
        </div>
        <div class="form-group">
          <label>Engine Power (HP)</label>
          <input v-model.number="formData.vehicle.engine_power" type="number" min="1" required />
        </div>
        <div class="form-group">
          <label>Number of Doors</label>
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
        <div class="form-group">
          <label>Acquisition State</label>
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
          <label>Registration Date (YYYY-MM)</label>
          <input v-model="formData.vehicle.registration_ym" type="text" pattern="\d{4}-\d{2}" required />
        </div>
      </div>

      <div class="form-section">
        <h3>Policy</h3>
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
        <div class="form-group">
          <label>Add-ons (comma-separated)</label>
          <input v-model="addonsInput" type="text" placeholder="AGENCY_REPAIR, etc." />
        </div>
      </div>

      <div class="form-section">
        <h3>Claims</h3>
        <button type="button" @click="addClaim">Add Claim</button>
        <div v-for="(claim, index) in formData.claims" :key="index" class="claim-item">
          <h4>Claim {{ index + 1 }}</h4>
          <div class="form-group">
            <label>Claim ID</label>
            <input v-model="claim.claim_id" type="text" required />
          </div>
          <div class="form-group">
            <label>Date</label>
            <input v-model="claim.date" type="date" required />
          </div>
          <div class="form-group">
            <label>Driver ID</label>
            <input v-model="claim.driver_id" type="text" required />
          </div>
          <div class="form-group">
            <label>Vehicle ID</label>
            <input v-model="claim.vehicle_id" type="text" required />
          </div>
          <div class="form-group">
            <label>Claim Type</label>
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
            <label>At-Fault Ratio (0.0-1.0)</label>
            <input v-model.number="claim.at_fault_ratio" type="number" min="0" max="1" step="0.1" required />
          </div>
          <button type="button" @click="removeClaim(index)">Remove</button>
        </div>
      </div>

      <button type="submit" :disabled="loading">Submit Quote</button>
    </form>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch } from 'vue'
import type { QuoteRequest, ClaimInput } from '../types/quote'

const emit = defineEmits<{
  submit: [request: QuoteRequest]
}>()

const loading = ref(false)
const addonsInput = ref('')

const formData = ref<QuoteRequest>({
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
</script>

<style scoped>
.quote-form {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}

.form-section {
  margin-bottom: 30px;
  padding: 20px;
  border: 1px solid #ddd;
  border-radius: 8px;
}

.form-group {
  margin-bottom: 15px;
}

.form-group label {
  display: block;
  margin-bottom: 5px;
  font-weight: bold;
}

.form-group input,
.form-group select {
  width: 100%;
  padding: 8px;
  border: 1px solid #ddd;
  border-radius: 4px;
}

.claim-item {
  margin-bottom: 20px;
  padding: 15px;
  background: #f9f9f9;
  border-radius: 4px;
}

button {
  padding: 10px 20px;
  background: #007bff;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

button:disabled {
  background: #ccc;
  cursor: not-allowed;
}

button[type="button"] {
  background: #6c757d;
  margin-right: 10px;
}
</style>

