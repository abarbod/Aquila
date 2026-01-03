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
        <value>{{ quote.premium.toLocaleString() }} {{ quote.currency }}</value>
      </div>
      <div class="summary-item">
        <label>Technical Premium</label>
        <value>{{ quote.technical_premium.toLocaleString() }} {{ quote.currency }}</value>
      </div>
      <div class="summary-item">
        <label>Expected Loss</label>
        <value>{{ quote.expected_loss.toLocaleString() }} {{ quote.currency }}</value>
      </div>
      <div class="summary-item">
        <label>Frequency</label>
        <value>{{ quote.frequency.toFixed(3) }} claims/year</value>
      </div>
      <div class="summary-item">
        <label>Severity</label>
        <value>{{ quote.severity.toLocaleString() }} {{ quote.currency }}</value>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { QuoteResponse, Decision } from '../types/quote'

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
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}

.quote-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
  padding: 15px;
  background: #f8f9fa;
  border-radius: 8px;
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
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
}

.summary-item {
  padding: 15px;
  background: white;
  border: 1px solid #ddd;
  border-radius: 8px;
}

.summary-item label {
  display: block;
  font-size: 0.9em;
  color: #666;
  margin-bottom: 8px;
}

.summary-item value {
  display: block;
  font-size: 1.5em;
  font-weight: bold;
  color: #333;
}
</style>

