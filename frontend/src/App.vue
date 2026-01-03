<template>
  <div id="app">
    <header>
      <h1>Aquila Pricing Engine</h1>
    </header>
    <main>
      <div v-if="loading" class="loading">
        Processing quote...
      </div>
      <div v-else-if="error" class="error">
        <h3>Error</h3>
        <p>{{ error }}</p>
        <button @click="reset">Try Again</button>
      </div>
      <div v-else-if="quote">
        <QuoteResult :quote="quote" />
        <FaultMetrics :metrics="quote.fault_metrics" />
        <BreakdownView :breakdown="quote.breakdown" />
        <ExplainabilityView :explainability="quote.explainability" />
        <button @click="reset">New Quote</button>
      </div>
      <QuoteForm v-else @submit="handleQuoteSubmit" />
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
  quote.value = null  // Clear previous quote
  
  try {
    const response = await quoteService.createQuote(request)
    console.log('Quote response:', response)  // Debug log
    quote.value = response
  } catch (err: any) {
    console.error('Quote error:', err)
    error.value = err.response?.data?.detail || err.message || 'Failed to create quote'
    quote.value = null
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
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
  min-height: 100vh;
}

#app {
  min-height: 100vh;
}

header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 25px 20px;
  text-align: center;
  box-shadow: 0 4px 6px rgba(0,0,0,0.1);
}

header h1 {
  margin: 0;
  font-size: 2em;
  font-weight: 700;
  text-shadow: 0 2px 4px rgba(0,0,0,0.2);
}

main {
  max-width: 1600px;
  margin: 0 auto;
  padding: 30px 20px;
}

.error {
  padding: 20px;
  background: linear-gradient(135deg, #f8d7da 0%, #f5c6cb 100%);
  color: #721c24;
  border: 2px solid #f5c6cb;
  border-radius: 8px;
  margin: 20px 0;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.error h3 {
  margin-bottom: 10px;
}

.loading {
  padding: 30px;
  text-align: center;
  color: #495057;
  font-size: 1.1em;
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

button {
  padding: 12px 24px;
  background: linear-gradient(135deg, #007bff 0%, #0056b3 100%);
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  margin-top: 20px;
  font-weight: 600;
  transition: transform 0.2s, box-shadow 0.2s;
  box-shadow: 0 4px 6px rgba(0, 123, 255, 0.3);
}

button:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 12px rgba(0, 123, 255, 0.4);
}

button:active {
  transform: translateY(0);
}

.quote-results {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.results-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}

.results-header h2 {
  color: #2c3e50;
  font-size: 1.8em;
}

.btn-new-quote {
  background: linear-gradient(135deg, #28a745 0%, #20c997 100%);
  margin-top: 0;
}

.btn-new-quote:hover {
  box-shadow: 0 6px 12px rgba(40, 167, 69, 0.4);
}
</style>


