/**
 * Guardian AI — Routes JavaScript
 */
'use strict';
document.addEventListener('DOMContentLoaded', loadRoutes);

async function loadRoutes() {
    const map = initMap('routeMap');
    try {
        const res = await api.get('/routes/');
        const routes = res.results || res;
        document.getElementById('routesTableBody').innerHTML = routes.map(r => `
            <tr>
                <td>${r.route_name}</td>
                <td style="font-size:0.82rem;">${r.start_point}</td>
                <td style="font-size:0.82rem;">${r.end_point}</td>
                <td>${r.distance_km} km</td>
                <td>${r.estimated_time_min} min</td>
                <td>${createBadge(r.traffic_level)}</td>
                <td>${createBadge(r.road_status)}</td>
                <td>${createActionButtons(`editRoute(${r.id})`, `deleteRoute(${r.id}, '${r.route_name}')`)}</td>
            </tr>
        `).join('');

        routes.forEach(r => {
            addRouteLine(map, [[parseFloat(r.start_lat), parseFloat(r.start_lng)], [parseFloat(r.end_lat), parseFloat(r.end_lng)]],
                r.traffic_level === 'heavy' || r.traffic_level === 'gridlock' ? '#EF4444' : '#3B82F6');
        });

        // Load traffic events
        const evRes = await api.get('/traffic-events/');
        const events = evRes.results || evRes;
        document.getElementById('trafficAlertsList').innerHTML = events.length > 0 ? events.map(e => `
            <div class="d-flex align-items-start gap-3 p-2 mb-2" style="background:rgba(${e.severity==='critical'?'239,68,68':e.severity==='high'?'245,158,11':'6,182,212'},0.08); border-radius:var(--radius-sm); border-left:3px solid ${e.severity==='critical'?'var(--danger)':e.severity==='high'?'var(--warning)':'var(--info)'};">
                <div><div style="font-size:0.82rem; color:var(--text-white);">${e.event_type}</div><div style="font-size:0.75rem; color:var(--text-muted);">${e.description || ''}</div></div>
            </div>
        `).join('') : '<p class="text-muted">No active traffic events</p>';
    } catch (err) { showToast('Failed to load routes', 'error'); }
}

function openCreateRouteModal() {
    const form = `<form id="routeForm" class="guardian-form"><div class="row g-3">
        <div class="col-12"><label class="form-label">Route Name</label><input type="text" class="form-control" name="route_name" required></div>
        <div class="col-md-6"><label class="form-label">Start Point</label><input type="text" class="form-control" name="start_point" required></div>
        <div class="col-md-6"><label class="form-label">End Point</label><input type="text" class="form-control" name="end_point" required></div>
        <div class="col-md-3"><label class="form-label">Start Lat</label><input type="number" class="form-control" name="start_lat" step="0.000001" value="33.6844"></div>
        <div class="col-md-3"><label class="form-label">Start Lng</label><input type="number" class="form-control" name="start_lng" step="0.000001" value="73.0479"></div>
        <div class="col-md-3"><label class="form-label">End Lat</label><input type="number" class="form-control" name="end_lat" step="0.000001" value="33.7000"></div>
        <div class="col-md-3"><label class="form-label">End Lng</label><input type="number" class="form-control" name="end_lng" step="0.000001" value="73.0500"></div>
        <div class="col-md-4"><label class="form-label">Distance (km)</label><input type="number" class="form-control" name="distance_km" step="0.01" required></div>
        <div class="col-md-4"><label class="form-label">ETA (min)</label><input type="number" class="form-control" name="estimated_time_min" step="0.01" required></div>
        <div class="col-md-4"><label class="form-label">Fuel (L)</label><input type="number" class="form-control" name="fuel_required" step="0.01" required></div>
    </div></form>`;
    openModal('Add Route', form, async () => {
        const fd = Object.fromEntries(new FormData(document.getElementById('routeForm')));
        for (const k of ['start_lat','start_lng','end_lat','end_lng','distance_km','estimated_time_min','fuel_required']) fd[k] = parseFloat(fd[k]);
        try { await api.post('/routes/', fd); showToast('Route created', 'success'); closeModal(); loadRoutes(); }
        catch (err) { showToast('Failed: ' + err.message, 'error'); }
    }, 'Add Route');
}

async function editRoute(id) { showToast('Edit route modal — coming soon', 'info'); }
function deleteRoute(id, name) {
    openDeleteModal(`Delete route ${name}?`, async () => {
        try { await api.delete(`/routes/${id}/`); showToast('Deleted', 'success'); loadRoutes(); } catch { showToast('Failed', 'error'); }
    });
}
