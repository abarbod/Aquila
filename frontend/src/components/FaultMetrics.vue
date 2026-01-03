<template>
  <div class="fault-metrics">
    <h3>Fault Metrics</h3>
    <div class="metrics-grid">
      <div class="metric-item">
        <label>Driver AFR (60m)</label>
        <div class="metric-value">{{ Number(metrics.driver_afr_60m).toFixed(3) }}</div>
        <div class="metric-bar">
          <div class="metric-fill" :style="{ width: (Number(metrics.driver_afr_60m) * 100) + '%' }"></div>
        </div>
      </div>
      <div class="metric-item">
        <label>Vehicle AFR (60m)</label>
        <div class="metric-value">{{ Number(metrics.vehicle_afr_60m).toFixed(3) }}</div>
        <div class="metric-bar">
          <div class="metric-fill" :style="{ width: (Number(metrics.vehicle_afr_60m) * 100) + '%' }"></div>
        </div>
      </div>
      <div class="metric-item">
        <label>Interaction AFR (60m)</label>
        <div class="metric-value">{{ Number(metrics.interaction_afr_60m).toFixed(3) }}</div>
        <div class="metric-bar">
          <div class="metric-fill" :style="{ width: (Number(metrics.interaction_afr_60m) * 100) + '%' }"></div>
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
  padding: 25px;
  background: white;
  border: 2px solid #e0e0e0;
  border-radius: 12px;
  margin-bottom: 20px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.metrics-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
}

.metric-item {
  padding: 20px;
  background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
  border-radius: 12px;
  border: 2px solid #dee2e6;
  transition: transform 0.2s, box-shadow 0.2s;
}

.metric-item:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 8px rgba(0,0,0,0.15);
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


