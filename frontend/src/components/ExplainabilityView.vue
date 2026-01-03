<template>
  <div class="explainability-view">
    <h3>Explainability</h3>
    <div class="top-drivers">
      <h4>Top Drivers</h4>
      <ul>
        <li v-for="(driver, index) in explainability.top_drivers" :key="index" class="driver-item">
          <span class="driver-reason">{{ driver.reason }}</span>
          <span class="driver-impact" :class="impactClass(driver.impact)">
            {{ driver.impact }}
          </span>
        </li>
      </ul>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { Explainability } from '../types/quote'

const props = defineProps<{
  explainability: Explainability
}>()

const impactClass = (impact: string) => {
  if (impact.startsWith('+')) {
    return 'impact-positive'
  } else if (impact.startsWith('-')) {
    return 'impact-negative'
  }
  return 'impact-neutral'
}
</script>

<style scoped>
.explainability-view {
  padding: 20px;
  background: white;
  border: 1px solid #ddd;
  border-radius: 8px;
  margin-bottom: 20px;
}

.top-drivers h4 {
  margin-bottom: 15px;
  color: #333;
}

.top-drivers ul {
  list-style: none;
  padding: 0;
}

.driver-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px;
  margin-bottom: 10px;
  background: #f8f9fa;
  border-radius: 4px;
}

.driver-reason {
  flex: 1;
  color: #333;
}

.driver-impact {
  font-weight: bold;
  padding: 4px 12px;
  border-radius: 4px;
}

.impact-positive {
  background: #fff3cd;
  color: #856404;
}

.impact-negative {
  background: #d1ecf1;
  color: #0c5460;
}

.impact-neutral {
  background: #e2e3e5;
  color: #383d41;
}
</style>

