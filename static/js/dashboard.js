/**
 * ======================================================================
 * Guardian AI — Dashboard JavaScript
 * Loads stats, initializes map, creates charts
 * ======================================================================
 */

'use strict';

document.addEventListener('DOMContentLoaded', () => {
    loadDashboardStats();
    initDashboardMap();
    initDashboardCharts();
    connectDashboardWebSocket();
});

// ---------------------------------------------------------------
// WEBSOCKET — Real-time dashboard updates
// ---------------------------------------------------------------
function connectDashboardWebSocket() {
    const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
    const wsUrl = `${protocol}//${window.location.host}/ws/dispatch/`;
    const ws = new WebSocket(wsUrl);

    ws.onopen = () => console.log('[Dashboard WS] Connected');

    ws.onmessage = (e) => {
        const payload = JSON.parse(e.data);
        if (payload.type === 'dispatch_update') {
            const msg = payload.message;
            // Refresh stats when a pipeline stage completes
            if (msg.status === 'completed') {
                loadDashboardStats();
                if (msg.stage === 'Final Dispatch') {
                    showToast(`Emergency dispatched — ${msg.data?.assigned_vehicle || 'Vehicle'} en route`, 'success');
                }
            }
        } else if (payload.type === 'ai_engine_update') {
            const msg = payload.message;
            if (msg.event === 'complete') {
                showToast(`${msg.engine.toUpperCase()} engine completed`, 'info');
            }
        }
    };

    ws.onclose = () => setTimeout(connectDashboardWebSocket, 5000);
}

// ---------------------------------------------------------------
// LOAD DASHBOARD STATS
// ---------------------------------------------------------------
async function loadDashboardStats() {
    try {
        const res = await api.get('/dashboard/stats/');
        const d = res.data;

        document.getElementById('valActiveEmergencies').textContent = d.emergencies.active;
        document.getElementById('valResolved').textContent = d.emergencies.resolved;
        document.getElementById('valAvailableUnits').textContent = d.vehicles.available;
        document.getElementById('valResponseTime').textContent = d.performance.avg_response_time + ' min';
    } catch (err) {
        console.warn('[Dashboard] Stats load failed:', err);
    }
}

// ---------------------------------------------------------------
// INITIALIZE MAP
// ---------------------------------------------------------------
async function initDashboardMap() {
    const map = initMap('dashboardMap');
    const markers = [];

    // Load vehicles
    try {
        const res = await api.get('/vehicles/');
        const vehicles = res.results || res;
        vehicles.forEach(v => {
            const icon = v.vehicle_type === 'ambulance' ? MARKER_ICONS.ambulance :
                         v.vehicle_type === 'fire_truck' ? MARKER_ICONS.fire_station :
                         MARKER_ICONS.vehicle;
            const popup = createPopupHtml(v.vehicle_code, [
                { label: 'Type', value: v.vehicle_type },
                { label: 'Status', value: v.status },
                { label: 'Fuel', value: v.fuel_level + '%' },
            ], 'vehicle');
            const m = addMarker(map, v.latitude, v.longitude, popup, icon);
            markers.push(m);
        });
    } catch (err) {
        console.warn('[Dashboard] Vehicle markers load failed:', err);
    }

    // Load emergencies
    try {
        const res = await api.get('/emergencies/');
        const emergencies = res.results || res;
        emergencies.forEach(e => {
            if (e.status !== 'resolved' && e.status !== 'cancelled') {
                const popup = createPopupHtml(e.emergency_code, [
                    { label: 'Type', value: e.emergency_type },
                    { label: 'Priority', value: e.priority },
                    { label: 'Location', value: e.location_name },
                ], 'emergency');
                const m = addMarker(map, e.latitude, e.longitude, popup, MARKER_ICONS.emergency);
                markers.push(m);
            }
        });
    } catch (err) {
        console.warn('[Dashboard] Emergency markers load failed:', err);
    }

    // Load hospitals
    try {
        const res = await api.get('/hospitals/');
        const hospitals = res.results || res;
        hospitals.forEach(h => {
            const popup = createPopupHtml(h.name, [
                { label: 'Beds', value: `${h.current_patients}/${h.total_beds}` },
                { label: 'ICU', value: `${h.icu_patients}/${h.icu_beds}` },
                { label: 'Status', value: h.status },
            ], 'hospital');
            const m = addMarker(map, h.latitude, h.longitude, popup, MARKER_ICONS.hospital);
            markers.push(m);
        });
    } catch (err) {
        console.warn('[Dashboard] Hospital markers load failed:', err);
    }

    if (markers.length > 0) {
        fitMapToMarkers(map, markers);
    }
}

// ---------------------------------------------------------------
// INITIALIZE CHARTS
// ---------------------------------------------------------------
function initDashboardCharts() {
    // Chart.js dark defaults
    Chart.defaults.color = '#94A3B8';
    Chart.defaults.borderColor = 'rgba(148, 163, 184, 0.1)';
    Chart.defaults.font.family = "'Inter', sans-serif";

    // Emergency Load Bar Chart
    const loadCtx = document.getElementById('emergencyLoadChart');
    if (loadCtx) {
        new Chart(loadCtx, {
            type: 'bar',
            data: {
                labels: ['Medical', 'Fire', 'Accident', 'Crime', 'Flood', 'Earthquake'],
                datasets: [{
                    label: 'Incidents',
                    data: [12, 8, 15, 6, 3, 2],
                    backgroundColor: [
                        'rgba(59, 130, 246, 0.7)',
                        'rgba(239, 68, 68, 0.7)',
                        'rgba(245, 158, 11, 0.7)',
                        'rgba(139, 92, 246, 0.7)',
                        'rgba(6, 182, 212, 0.7)',
                        'rgba(34, 197, 94, 0.7)',
                    ],
                    borderRadius: 6,
                    maxBarThickness: 40,
                }],
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { display: false } },
                scales: {
                    y: { grid: { color: 'rgba(148,163,184,0.06)' }, beginAtZero: true },
                    x: { grid: { display: false } },
                },
            },
        });
    }

    // Vehicle Utilization Line Chart
    const utilCtx = document.getElementById('vehicleUtilChart');
    if (utilCtx) {
        new Chart(utilCtx, {
            type: 'line',
            data: {
                labels: ['00:00', '04:00', '08:00', '12:00', '16:00', '20:00', 'Now'],
                datasets: [
                    {
                        label: 'Ambulances',
                        data: [30, 25, 60, 85, 70, 55, 65],
                        borderColor: '#8B5CF6',
                        backgroundColor: 'rgba(139, 92, 246, 0.1)',
                        fill: true,
                        tension: 0.4,
                        pointRadius: 3,
                    },
                    {
                        label: 'Fire Trucks',
                        data: [20, 15, 40, 60, 50, 35, 45],
                        borderColor: '#EF4444',
                        backgroundColor: 'rgba(239, 68, 68, 0.1)',
                        fill: true,
                        tension: 0.4,
                        pointRadius: 3,
                    },
                    {
                        label: 'Police',
                        data: [45, 40, 55, 70, 65, 60, 58],
                        borderColor: '#3B82F6',
                        backgroundColor: 'rgba(59, 130, 246, 0.1)',
                        fill: true,
                        tension: 0.4,
                        pointRadius: 3,
                    },
                ],
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: { usePointStyle: true, padding: 20, font: { size: 11 } },
                    },
                },
                scales: {
                    y: {
                        grid: { color: 'rgba(148,163,184,0.06)' },
                        beginAtZero: true,
                        max: 100,
                        ticks: { callback: v => v + '%' },
                    },
                    x: { grid: { display: false } },
                },
            },
        });
    }
}

// ---------------------------------------------------------------
// DEMO MODE
// ---------------------------------------------------------------
async function startDemoMode() {
    const btn = document.getElementById('demoBtn');
    try {
        btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Running...';
        btn.disabled = true;
        const res = await api.post('/ai/run-demo/');
        showToast(`Demo mode started — ${res.data?.scenarios || 3} emergency scenarios queued`, 'success');
        setTimeout(() => {
            btn.innerHTML = '<i class="fas fa-film"></i> Demo Mode';
            btn.disabled = false;
        }, 20000); // Re-enable after ~20 seconds (3 scenarios × 5s gap + pipeline time)
    } catch (err) {
        showToast('Demo mode failed: ' + err.message, 'error');
        btn.innerHTML = '<i class="fas fa-film"></i> Demo Mode';
        btn.disabled = false;
    }
}
