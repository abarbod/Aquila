<template>
  <div class="fault-metrics">
    <h3>Fault Metrics</h3>
    <div class="metrics-grid">
      <div class="metric-item">
        <label>Driver AFR (60m)</label>
        <div class="metric-value">{{ metrics.driver_afr_60m.toFixed(3) }}</div>
        <div class="metric-bar">
          <div class="metric-fill" :style="{ width: (metrics.driver_afr_60m * 100) + '%' }"></div>
        </div>
      </div>
      <div class="metric-item">
        <label>Vehicle AFR (60m)</label>
        <div class="metric-value">{{ metrics.vehicle_afr_60m.toFixed(3) }}</div>
        <div class="metric-bar">
          <div class="metric-fill" :style="{ width: (metrics.vehicle_afr_60m * 100) + '%' }"></div>
        </div>
      </div>
      <div class="metric-item">
        <label>Interaction AFR (60m)</label>
        <div class="metric-value">{{ metrics.interaction_afr_60m.toFixed(3) }}</div>
        <div class="metric-bar">
          <div class="metric-fill" :style="{ width: (metrics.interaction_afr_60m * 100) + '%' }"></div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { FaultMetrics } from '../types/quote'

defineProps<{
  metrics: FaultMetrics
}>()
</script>

<style scoped>
.fault-metrics {
  padding: 20px;
  background: white;
  border: 1px solid #ddd;
  border-radius: 8px;
  margin-bottom: 20px;
}

.metrics-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
}

.metric-item {
  padding: 15px;
  background: #f8f9fa;
  border-radius: 8px;
}

.metric-item label {
  display: block;
  font-size: 0.9em;
  color: #666;
  margin-bottom: 8px;
}

.metric-value {
  font-size: 1.8em;
  font-weight: bold;
  color: #333;
  margin-bottom: 10px;
}

.metric-bar {
  height: 20px;
  background: #e9ecef;
  border-radius: 10px;
  overflow: hidden;
}

.metric-fill {
  height: 100%;
  background: linear-gradient(90deg, #28a745, #ffc107, #dc3545);
  transition: width 0.3s ease;
}
</style>

