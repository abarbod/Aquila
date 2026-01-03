<template>
  <div class="breakdown-view">
    <h3>Premium Breakdown</h3>
    
    <div class="breakdown-section">
      <h4>Frequency Factors</h4>
      <table>
        <thead>
          <tr>
            <th>Factor</th>
            <th>Value</th>
            <th>Multiplier</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(factor, index) in breakdown.frequency_factors" :key="index">
            <td>{{ factor.name }}</td>
            <td>{{ formatNumber(factor.value) }}</td>
            <td>{{ formatNumber(factor.multiplier) }}</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="breakdown-section">
      <h4>Severity Factors</h4>
      <table>
        <thead>
          <tr>
            <th>Factor</th>
            <th>Value</th>
            <th>Multiplier</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(factor, index) in breakdown.severity_factors" :key="index">
            <td>{{ factor.name }}</td>
            <td>{{ formatCurrency(factor.value) }}</td>
            <td>{{ formatNumber(factor.multiplier) }}</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="breakdown-section">
      <h4>Loadings</h4>
      <table>
        <thead>
          <tr>
            <th>Component</th>
            <th>Amount (SAR)</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(loading, index) in breakdown.loadings" :key="index">
            <td>{{ loading.name }}</td>
            <td>{{ formatCurrency(loading.amount) }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { Breakdown } from '../types/quote'

const props = defineProps<{
  breakdown: Breakdown
}>()

// Helper function to safely format numbers
const formatNumber = (value: number | null | undefined, decimals: number = 3): string => {
  if (value === null || value === undefined) {
    return '-'
  }
  const num = Number(value)
  if (isNaN(num)) {
    return '-'
  }
  return num.toFixed(decimals)
}

const formatCurrency = (value: number | null | undefined): string => {
  if (value === null || value === undefined) {
    return '-'
  }
  const num = Number(value)
  if (isNaN(num)) {
    return '-'
  }
  return num.toLocaleString()
}
</script>

<style scoped>
.breakdown-view {
  padding: 25px;
  background: white;
  border: 2px solid #e0e0e0;
  border-radius: 12px;
  margin-bottom: 20px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.breakdown-section {
  margin-bottom: 30px;
}

.breakdown-section:last-child {
  margin-bottom: 0;
}

.breakdown-section h4 {
  margin-bottom: 15px;
  color: #333;
}

table {
  width: 100%;
  border-collapse: collapse;
}

thead {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

th, td {
  padding: 12px;
  text-align: left;
  border-bottom: 1px solid #ddd;
}

th {
  font-weight: bold;
  color: #333;
}
</style>


