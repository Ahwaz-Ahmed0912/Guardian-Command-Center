/**
 * ======================================================================
 * Guardian AI — Emergency Center JavaScript
 * CRUD operations, map, and alert list
 * ======================================================================
 */

'use strict';

let emergencyMap = null;

document.addEventListener('DOMContentLoaded', () => {
    loadEmergencies();
    emergencyMap = initMap('emergencyMap');
});

async function loadEmergencies() {
    try {
        const res = await api.get('/emergencies/');
        const emergencies = res.results || res;
        renderAlertsList(emergencies);
        renderEmergenciesTable(emergencies);
        renderEmergencyMarkers(emergencies);
        document.getElementById('alertCount').textContent =
            emergencies.filter(e => e.status !== 'resolved' && e.status !== 'cancelled').length;
    } catch (err) {
        console.error('[Emergencies] Load failed:', err);
        showToast('Failed to load emergencies', 'error');
    }
}

function renderAlertsList(emergencies) {
    const container = document.getElementById('alertsList');
    const active = emergencies.filter(e => e.status !== 'resolved' && e.status !== 'cancelled');

    if (active.length === 0) {
        container.innerHTML = '<div class="empty-state"><i class="fas fa-shield-check"></i><p>No active alerts</p></div>';
        return;
    }

    container.innerHTML = active.map(e => `
        <div class="d-flex align-items-start gap-3 p-3 mb-2" style="background:var(--primary); border-radius:var(--radius-sm); border-left:3px solid ${e.priority === 'critical' ? 'var(--danger)' : e.priority === 'high' ? 'var(--warning)' : 'var(--info)'}; cursor:pointer;" onclick="emergencyMap.setView([${e.latitude}, ${e.longitude}], 15)">
            <div class="flex-grow-1">
                <div class="d-flex justify-content-between align-items-center mb-1">
                    <span style="font-family:var(--font-mono); font-size:0.8rem; color:var(--text-white);">${e.emergency_code}</span>
                    ${createPriorityBadge(e.priority)}
                </div>
                <div style="font-size:0.82rem; color:var(--text-secondary);">${e.location_name}</div>
                <div style="font-size:0.75rem; color:var(--text-muted); margin-top:4px;">
                    <i class="fas fa-${e.emergency_type === 'fire' ? 'fire' : e.emergency_type === 'medical' ? 'heart-pulse' : 'car-burst'} me-1"></i>
                    ${e.emergency_type.charAt(0).toUpperCase() + e.emergency_type.slice(1)} &bull; ${e.victim_count} victim(s)
                </div>
            </div>
        </div>
    `).join('');
}

function renderEmergenciesTable(emergencies) {
    const tbody = document.getElementById('emergenciesTableBody');
    tbody.innerHTML = emergencies.map(e => `
        <tr>
            <td><span class="font-mono">${e.emergency_code}</span></td>
            <td>${e.emergency_type}</td>
            <td>${createPriorityBadge(e.priority)}</td>
            <td>${e.location_name}</td>
            <td>${createBadge(e.status)}</td>
            <td>${createActionButtons(`editEmergency(${e.id})`, `deleteEmergency(${e.id}, '${e.emergency_code}')`)}</td>
        </tr>
    `).join('');
}

function renderEmergencyMarkers(emergencies) {
    if (!emergencyMap) return;
    const markers = [];
    emergencies.forEach(e => {
        if (e.status !== 'resolved' && e.status !== 'cancelled') {
            const popup = createPopupHtml(e.emergency_code, [
                { label: 'Type', value: e.emergency_type },
                { label: 'Priority', value: e.priority },
                { label: 'Victims', value: e.victim_count },
            ], 'emergency');
            markers.push(addMarker(emergencyMap, e.latitude, e.longitude, popup, MARKER_ICONS.emergency));
        }
    });
    if (markers.length > 0) fitMapToMarkers(emergencyMap, markers);
}

function openCreateEmergencyModal() {
    const form = `
        <form id="emergencyForm" class="guardian-form">
            <div class="row g-3">
                <div class="col-md-6">
                    <label class="form-label">Emergency Type</label>
                    <select class="form-select" name="emergency_type" required>
                        <option value="medical">Medical</option>
                        <option value="fire">Fire</option>
                        <option value="accident">Accident</option>
                        <option value="crime">Crime</option>
                        <option value="flood">Flood</option>
                        <option value="earthquake">Earthquake</option>
                    </select>
                </div>
                <div class="col-md-6">
                    <label class="form-label">Priority</label>
                    <select class="form-select" name="priority" required>
                        <option value="low">Low</option>
                        <option value="medium" selected>Medium</option>
                        <option value="high">High</option>
                        <option value="critical">Critical</option>
                    </select>
                </div>
                <div class="col-12">
                    <label class="form-label">Location Name</label>
                    <input type="text" class="form-control" name="location_name" placeholder="e.g. Sector 7G - Hwy 101" required>
                </div>
                <div class="col-md-6">
                    <label class="form-label">Latitude</label>
                    <input type="number" class="form-control" name="latitude" step="0.000001" value="33.6844" required>
                </div>
                <div class="col-md-6">
                    <label class="form-label">Longitude</label>
                    <input type="number" class="form-control" name="longitude" step="0.000001" value="73.0479" required>
                </div>
                <div class="col-md-6">
                    <label class="form-label">Victim Count</label>
                    <input type="number" class="form-control" name="victim_count" value="1" min="0" required>
                </div>
                <div class="col-md-6">
                    <label class="form-label">Status</label>
                    <select class="form-select" name="status">
                        <option value="pending" selected>Pending</option>
                        <option value="dispatched">Dispatched</option>
                        <option value="in_progress">In Progress</option>
                    </select>
                </div>
                <div class="col-12">
                    <label class="form-label">Description</label>
                    <textarea class="form-control" name="description" rows="3" placeholder="Describe the emergency..."></textarea>
                </div>
            </div>
        </form>
    `;

    openModal('Create Emergency', form, async () => {
        const formData = Object.fromEntries(new FormData(document.getElementById('emergencyForm')));
        formData.latitude = parseFloat(formData.latitude);
        formData.longitude = parseFloat(formData.longitude);
        formData.victim_count = parseInt(formData.victim_count);
        try {
            await api.post('/emergencies/', formData);
            showToast('Emergency created successfully', 'success');
            closeModal();
            loadEmergencies();
        } catch (err) {
            showToast('Failed to create emergency: ' + err.message, 'error');
        }
    }, 'Create Emergency');
}

async function editEmergency(id) {
    try {
        const e = await api.get(`/emergencies/${id}/`);
        const form = `
            <form id="emergencyForm" class="guardian-form">
                <div class="row g-3">
                    <div class="col-md-6">
                        <label class="form-label">Emergency Type</label>
                        <select class="form-select" name="emergency_type">
                            ${['medical','fire','accident','crime','flood','earthquake'].map(t =>
                                `<option value="${t}" ${e.emergency_type===t?'selected':''}>${t}</option>`
                            ).join('')}
                        </select>
                    </div>
                    <div class="col-md-6">
                        <label class="form-label">Priority</label>
                        <select class="form-select" name="priority">
                            ${['low','medium','high','critical'].map(p =>
                                `<option value="${p}" ${e.priority===p?'selected':''}>${p}</option>`
                            ).join('')}
                        </select>
                    </div>
                    <div class="col-12">
                        <label class="form-label">Location</label>
                        <input type="text" class="form-control" name="location_name" value="${e.location_name}">
                    </div>
                    <div class="col-md-4">
                        <label class="form-label">Latitude</label>
                        <input type="number" class="form-control" name="latitude" step="0.000001" value="${e.latitude}">
                    </div>
                    <div class="col-md-4">
                        <label class="form-label">Longitude</label>
                        <input type="number" class="form-control" name="longitude" step="0.000001" value="${e.longitude}">
                    </div>
                    <div class="col-md-4">
                        <label class="form-label">Victims</label>
                        <input type="number" class="form-control" name="victim_count" value="${e.victim_count}" min="0">
                    </div>
                    <div class="col-md-6">
                        <label class="form-label">Status</label>
                        <select class="form-select" name="status">
                            ${['pending','dispatched','in_progress','resolved','cancelled'].map(s =>
                                `<option value="${s}" ${e.status===s?'selected':''}>${s}</option>`
                            ).join('')}
                        </select>
                    </div>
                    <div class="col-12">
                        <label class="form-label">Description</label>
                        <textarea class="form-control" name="description" rows="3">${e.description || ''}</textarea>
                    </div>
                </div>
            </form>
        `;
        openModal(`Edit ${e.emergency_code}`, form, async () => {
            const formData = Object.fromEntries(new FormData(document.getElementById('emergencyForm')));
            formData.latitude = parseFloat(formData.latitude);
            formData.longitude = parseFloat(formData.longitude);
            formData.victim_count = parseInt(formData.victim_count);
            try {
                await api.put(`/emergencies/${id}/`, formData);
                showToast('Emergency updated', 'success');
                closeModal();
                loadEmergencies();
            } catch (err) {
                showToast('Update failed: ' + err.message, 'error');
            }
        }, 'Save Changes');
    } catch (err) {
        showToast('Failed to load emergency', 'error');
    }
}

function deleteEmergency(id, code) {
    openDeleteModal(`Delete emergency ${code}? This cannot be undone.`, async () => {
        try {
            await api.delete(`/emergencies/${id}/`);
            showToast('Emergency deleted', 'success');
            loadEmergencies();
        } catch (err) {
            showToast('Delete failed: ' + err.message, 'error');
        }
    });
}

// --- WebSocket for Live AI Pipeline Updates ---
const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
const wsUrl = `${protocol}//${window.location.host}/ws/dispatch/`;
let dispatchWs = null;

function connectWebSocket() {
    dispatchWs = new WebSocket(wsUrl);

    dispatchWs.onopen = function() {
        console.log('[WebSocket] Connected to AI Dispatch Pipeline');
    };

    dispatchWs.onmessage = function(e) {
        const data = JSON.parse(e.data);
        if (data.type === 'dispatch_update') {
            handlePipelineUpdate(data.message);
        }
    };

    dispatchWs.onclose = function(e) {
        console.error('[WebSocket] Disconnected. Reconnecting in 5s...');
        setTimeout(connectWebSocket, 5000);
    };
}

let currentPipelineTimeline = [];

function handlePipelineUpdate(msg) {
    const timelineContainer = document.getElementById('aiPipelineTimeline');
    if (!timelineContainer) return;

    if (msg.status === 'in_progress' && msg.stage === 'Pipeline Started') {
        currentPipelineTimeline = []; // Reset for new emergency
    }

    currentPipelineTimeline.push(msg);

    // Re-render timeline
    let html = '<div class="d-flex flex-column gap-2">';
    currentPipelineTimeline.forEach((item, index) => {
        const isLast = index === currentPipelineTimeline.length - 1;
        const color = item.status === 'completed' ? 'var(--success)' : 
                      item.status === 'in_progress' ? 'var(--warning)' : 'var(--danger)';
        const icon = item.status === 'completed' ? 'check-circle' :
                     item.status === 'in_progress' ? 'spinner fa-spin' : 'times-circle';

        html += `
            <div class="d-flex align-items-center gap-2 mb-1 p-2" style="background:rgba(255,255,255,0.03); border-radius:4px; border-left:3px solid ${color};">
                <i class="fas fa-${icon}" style="color:${color}; width:20px; text-align:center;"></i>
                <div class="flex-grow-1">
                    <div style="font-weight:600; color:var(--text-white);">${item.stage}</div>
                    ${item.data && Object.keys(item.data).length > 0 ? `<div style="font-size:0.75rem; color:var(--text-muted);">${JSON.stringify(item.data)}</div>` : ''}
                </div>
            </div>
        `;
    });
    html += '</div>';
    
    timelineContainer.innerHTML = html;

    // Reload the emergencies list to reflect new status if it was a final dispatch
    if (msg.stage === 'Final Dispatch') {
        loadEmergencies();
    }
}

// Connect when page loads
if (document.getElementById('aiPipelineTimeline')) {
    connectWebSocket();
}
