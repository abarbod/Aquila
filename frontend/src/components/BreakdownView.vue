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
            <td v-if="factor.value !== undefined">{{ factor.value.toFixed(3) }}</td>
            <td v-else>-</td>
            <td v-if="factor.multiplier !== undefined">{{ factor.multiplier.toFixed(3) }}</td>
            <td v-else>-</td>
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
            <td v-if="factor.value !== undefined">{{ factor.value.toLocaleString() }}</td>
            <td v-else>-</td>
            <td v-if="factor.multiplier !== undefined">{{ factor.multiplier.toFixed(3) }}</td>
            <td v-else>-</td>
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
            <td>{{ loading.amount.toLocaleString() }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { Breakdown } from '../types/quote'

defineProps<{
  breakdown: Breakdown
}>()
</script>

<style scoped>
.breakdown-view {
  padding: 20px;
  background: white;
  border: 1px solid #ddd;
  border-radius: 8px;
  margin-bottom: 20px;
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
  background: #f8f9fa;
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

