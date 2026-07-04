<template>
  <svg viewBox="0 0 42 42" role="img" :aria-label="title">
    <circle cx="21" cy="21" r="15.915" fill="transparent" stroke="#e5e7eb" stroke-width="3" />
    <template v-for="(segment, index) in segments" :key="segment.label">
      <circle
        cx="21"
        cy="21"
        r="15.915"
        fill="transparent"
        :stroke="segment.color"
        stroke-width="3"
        :stroke-dasharray="`${segment.percentage} ${100 - segment.percentage}`"
        :stroke-dashoffset="segment.offset"
        transform="rotate(-90 21 21)"
      />
    </template>
  </svg>
  <div class="chart-legend">
    <div v-for="segment in segments" :key="segment.label" class="legend-item">
      <span class="legend-swatch" :style="{ background: segment.color }"></span>
      <span>{{ segment.label }} ({{ segment.count }})</span>
    </div>
    <p v-if="!segments.length" class="job-detail">No data available.</p>
  </div>
</template>

<script>
const COLORS = ['#2563eb', '#7c3aed', '#059669', '#d97706', '#dc2626', '#0891b2', '#9333ea', '#ca8a04']

export default {
  name: 'PieChart',
  props: {
    title: {
      type: String,
      default: 'Chart',
    },
    data: {
      type: Array,
      default: () => [],
    },
    labelKey: {
      type: String,
      required: true,
    },
  },
  computed: {
    segments() {
      const total = this.data.reduce((sum, item) => sum + item.count, 0)
      if (!total) {
        return []
      }

      let cumulative = 0
      return this.data.map((item, index) => {
        const percentage = (item.count / total) * 100
        const offset = 25 - cumulative
        cumulative += percentage
        return {
          label: item[this.labelKey],
          count: item.count,
          percentage,
          offset,
          color: COLORS[index % COLORS.length],
        }
      })
    },
  },
}
</script>

<style scoped>
.pie-chart {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
}
</style>
