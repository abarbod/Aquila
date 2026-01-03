<template>
  <div class="quote-result">
    <h2>Quote Result</h2>
    <div class="quote-header">
      <div class="quote-id">Quote ID: {{ quote.quote_id }}</div>
      <div class="decision-badge" :class="decisionClass">
        {{ quote.decision }}
      </div>
    </div>

    <div class="quote-summary">
      <div class="summary-item">
        <label>Premium</label>
        <div class="value">{{ Number(quote.premium).toLocaleString() }} {{ quote.currency }}</div>
      </div>
      <div class="summary-item">
        <label>Technical Premium</label>
        <div class="value">{{ Number(quote.technical_premium).toLocaleString() }} {{ quote.currency }}</div>
      </div>
      <div class="summary-item">
        <label>Expected Loss</label>
        <div class="value">{{ Number(quote.expected_loss).toLocaleString() }} {{ quote.currency }}</div>
      </div>
      <div class="summary-item">
        <label>Frequency</label>
        <div class="value">{{ Number(quote.frequency).toFixed(3) }} claims/year</div>
      </div>
      <div class="summary-item">
        <label>Severity</label>
        <div class="value">{{ Number(quote.severity).toLocaleString() }} {{ quote.currency }}</div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { QuoteResponse } from '../types/quote'

const props = defineProps<{
  quote: QuoteResponse
}>()

const decisionClass = computed(() => {
  const decision = props.quote.decision
  return {
    'decision-approve': decision === 'APPROVE',
    'decision-refer': decision === 'REFER',
    'decision-decline': decision === 'DECLINE'
  }
})
</script>

<style scoped>
.quote-result {
  max-width: 1200px;
  margin: 0 auto;
  padding: 25px;
  background: white;
  border-radius: 12px;
  box-shadow: 0 4px 6px rgba(0,0,0,0.1);
}

.quote-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
  padding: 20px;
  background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
  border-radius: 12px;
  border: 2px solid #dee2e6;
}

.quote-id {
  font-weight: bold;
  color: #333;
}

.decision-badge {
  padding: 8px 16px;
  border-radius: 20px;
  font-weight: bold;
  text-transform: uppercase;
}

.decision-approve {
  background: #28a745;
  color: white;
}

.decision-refer {
  background: #ffc107;
  color: #333;
}

.decision-decline {
  background: #dc3545;
  color: white;
}

.quote-summary {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
}

.summary-item {
  padding: 20px;
  background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
  border: 2px solid #e0e0e0;
  border-radius: 12px;
  transition: transform 0.2s, box-shadow 0.2s;
}

.summary-item:hover {
  transform: translateY(-4px);
  box-shadow: 0 6px 12px rgba(0,0,0,0.15);
  border-color: #007bff;
}

.summary-item label {
  display: block;
  font-size: 0.9em;
  color: #666;
  margin-bottom: 8px;
}

.summary-item .value {
  display: block;
  font-size: 1.5em;
  font-weight: bold;
  color: #333;
}
</style>


