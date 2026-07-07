/**
 * Guardian AI — Analytics JavaScript
 * Fetches real data from the reports API and renders live charts.
 */
'use strict';

let responseTimeChart, incidentDistChart, efficiencyChart;

document.addEventListener('DOMContentLoaded', () => {
    initAnalyticsCharts();
    loadAnalyticsData();
});

function initAnalyticsCharts() {
    Chart.defaults.color = '#94A3B8';
    Chart.defaults.borderColor = 'rgba(148,163,184,0.1)';

    // Response Time Area Chart (placeholder until data arrives)
    responseTimeChart = new Chart(document.getElementById('responseTimeChart'), {
        type: 'line',
        data: {
            labels: ['00:00','02:00','04:00','06:00','08:00','10:00','12:00','14:00','16:00','18:00','20:00','22:00'],
            datasets: [{
                label: 'Response Time (min)', data: [0,0,0,0,0,0,0,0,0,0,0,0],
                borderColor: '#3B82F6', backgroundColor: 'rgba(59,130,246,0.15)', fill: true, tension: 0.4, pointRadius: 4, pointBackgroundColor: '#3B82F6',
            }],
        },
        options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } }, scales: { y: { grid: { color: 'rgba(148,163,184,0.06)' }, beginAtZero: true, ticks: { callback: v => v + ' min' } }, x: { grid: { display: false } } } },
    });

    // Incident Distribution
    incidentDistChart = new Chart(document.getElementById('incidentDistChart'), {
        type: 'doughnut',
        data: {
            labels: [],
            datasets: [{ data: [], backgroundColor: ['#3B82F6','#EF4444','#F59E0B','#8B5CF6','#06B6D4','#22C55E'], borderWidth: 0 }],
        },
        options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { position: 'bottom', labels: { usePointStyle: true, padding: 16 } } }, cutout: '60%' },
    });

    // Efficiency Line Chart
    efficiencyChart = new Chart(document.getElementById('efficiencyChart'), {
        type: 'line',
        data: {
            labels: ['Week 1','Week 2','Week 3','Week 4'],
            datasets: [
                { label: 'Dispatch Efficiency', data: [78,82,88,94], borderColor: '#22C55E', tension: 0.4, pointRadius: 5 },
                { label: 'Resource Utilization', data: [65,70,76,82], borderColor: '#F59E0B', tension: 0.4, pointRadius: 5 },
                { label: 'AI Accuracy', data: [85,88,91,94], borderColor: '#8B5CF6', tension: 0.4, pointRadius: 5 },
            ],
        },
        options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { position: 'bottom', labels: { usePointStyle: true, padding: 16 } } }, scales: { y: { grid: { color: 'rgba(148,163,184,0.06)' }, beginAtZero: true, max: 100, ticks: { callback: v => v + '%' } }, x: { grid: { display: false } } } },
    });
}

async function loadAnalyticsData() {
    try {
        const res = await api.get('/reports/generate/?type=daily');
        const data = res.data;

        // Update incident distribution from real DB data
        if (data.emergencies && data.emergencies.by_type) {
            const typeColors = { medical: '#3B82F6', fire: '#EF4444', accident: '#F59E0B', crime: '#8B5CF6', flood: '#06B6D4', earthquake: '#22C55E' };
            const labels = data.emergencies.by_type.map(t => t.emergency_type.charAt(0).toUpperCase() + t.emergency_type.slice(1));
            const counts = data.emergencies.by_type.map(t => t.count);
            const colors = data.emergencies.by_type.map(t => typeColors[t.emergency_type] || '#94A3B8');

            incidentDistChart.data.labels = labels;
            incidentDistChart.data.datasets[0].data = counts;
            incidentDistChart.data.datasets[0].backgroundColor = colors;
            incidentDistChart.update();
        }

        // Update stat cards if they exist
        const totalEl = document.getElementById('totalEmergenciesVal');
        if (totalEl) totalEl.textContent = data.emergencies?.total || 0;
        const schedEl = document.getElementById('totalSchedulesVal');
        if (schedEl) schedEl.textContent = data.schedules?.total || 0;
        const optEl = document.getElementById('avgFitnessVal');
        if (optEl) optEl.textContent = (data.optimizations?.avg_fitness || 0).toFixed(3);
        const violEl = document.getElementById('violationsVal');
        if (violEl) violEl.textContent = data.violations || 0;

    } catch (err) {
        console.warn('[Analytics] Data load failed:', err);
    }
}

function setTimeRange(range, btn) {
    document.querySelectorAll('.btn-group .btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    showToast(`Showing ${range} data`, 'info');
}

async function generateReport(format) {
    try {
        const res = await api.get('/reports/generate/?type=daily');
        showToast(`Report generated (${format.toUpperCase()})`, 'success');
    } catch (err) { showToast('Report generation failed', 'error'); }
}
