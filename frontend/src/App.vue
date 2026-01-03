<template>
  <div id="app">
    <header>
      <h1>Aquila-X Pricing Engine</h1>
    </header>
    <main>
      <QuoteForm v-if="!quote" @submit="handleQuoteSubmit" />
      <div v-else>
        <QuoteResult :quote="quote" />
        <FaultMetrics :metrics="quote.fault_metrics" />
        <BreakdownView :breakdown="quote.breakdown" />
        <ExplainabilityView :explainability="quote.explainability" />
        <button @click="reset">New Quote</button>
      </div>
      <div v-if="error" class="error">
        {{ error }}
      </div>
      <div v-if="loading" class="loading">
        Processing quote...
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import QuoteForm from './components/QuoteForm.vue'
import QuoteResult from './components/QuoteResult.vue'
import FaultMetrics from './components/FaultMetrics.vue'
import BreakdownView from './components/BreakdownView.vue'
import ExplainabilityView from './components/ExplainabilityView.vue'
import { quoteService } from './services/quoteService'
import type { QuoteRequest, QuoteResponse } from './types/quote'

const quote = ref<QuoteResponse | null>(null)
const loading = ref(false)
const error = ref<string | null>(null)

const handleQuoteSubmit = async (request: QuoteRequest) => {
  loading.value = true
  error.value = null
  
  try {
    const response = await quoteService.createQuote(request)
    quote.value = response
  } catch (err: any) {
    error.value = err.response?.data?.detail || err.message || 'Failed to create quote'
    console.error('Quote error:', err)
  } finally {
    loading.value = false
  }
}

const reset = () => {
  quote.value = null
  error.value = null
}
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
  background: #f5f5f5;
}

#app {
  min-height: 100vh;
}

header {
  background: #2c3e50;
  color: white;
  padding: 20px;
  text-align: center;
}

header h1 {
  margin: 0;
}

main {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

.error {
  padding: 15px;
  background: #f8d7da;
  color: #721c24;
  border: 1px solid #f5c6cb;
  border-radius: 4px;
  margin: 20px 0;
}

.loading {
  padding: 15px;
  text-align: center;
  color: #666;
}

button {
  padding: 10px 20px;
  background: #007bff;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  margin-top: 20px;
}

button:hover {
  background: #0056b3;
}
</style>

