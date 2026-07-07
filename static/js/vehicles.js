/**
 * Guardian AI — Vehicles JavaScript (CRUD + Stats)
 */
'use strict';
document.addEventListener('DOMContentLoaded', loadVehicles);

async function loadVehicles() {
    try {
        const res = await api.get('/vehicles/');
        const vehicles = res.results || res;
        const total = vehicles.length;
        document.getElementById('vTotalFleet').textContent = total;
        document.getElementById('vAvailable').textContent = vehicles.filter(v => v.status === 'available').length;
        document.getElementById('vActive').textContent = vehicles.filter(v => v.status === 'active_mission').length;
        document.getElementById('vMaintenance').textContent = vehicles.filter(v => v.status === 'maintenance').length;

        const tbody = document.getElementById('vehiclesTableBody');
        tbody.innerHTML = vehicles.map(v => `
            <tr>
                <td><span class="font-mono">${v.vehicle_code}</span></td>
                <td>${v.vehicle_name}</td>
                <td>${v.vehicle_type}</td>
                <td>${v.driver_name || '<span class="text-muted">Unassigned</span>'}</td>
                <td>${createFuelBar(v.fuel_level)}</td>
                <td>${createBadge(v.status)}</td>
                <td><span class="font-mono text-muted" style="font-size:0.75rem;">${parseFloat(v.latitude).toFixed(4)}, ${parseFloat(v.longitude).toFixed(4)}</span></td>
                <td>${createActionButtons(`editVehicle(${v.id})`, `deleteVehicle(${v.id}, '${v.vehicle_code}')`)}</td>
            </tr>
        `).join('');
    } catch (err) { showToast('Failed to load vehicles', 'error'); }
}

function openCreateVehicleModal() {
    const form = `<form id="vehicleForm" class="guardian-form"><div class="row g-3">
        <div class="col-md-6"><label class="form-label">Vehicle Code</label><input type="text" class="form-control" name="vehicle_code" placeholder="AEGIS-XXX-000" required></div>
        <div class="col-md-6"><label class="form-label">Vehicle Name</label><input type="text" class="form-control" name="vehicle_name" required></div>
        <div class="col-md-6"><label class="form-label">Type</label><select class="form-select" name="vehicle_type"><option value="ambulance">Ambulance</option><option value="fire_truck">Fire Truck</option><option value="police_car">Police Car</option><option value="rescue_van">Rescue Van</option></select></div>
        <div class="col-md-6"><label class="form-label">Fuel Level (%)</label><input type="number" class="form-control" name="fuel_level" value="100" min="0" max="100"></div>
        <div class="col-md-4"><label class="form-label">Capacity</label><input type="number" class="form-control" name="capacity" value="4" min="1"></div>
        <div class="col-md-4"><label class="form-label">Latitude</label><input type="number" class="form-control" name="latitude" step="0.000001" value="33.6844"></div>
        <div class="col-md-4"><label class="form-label">Longitude</label><input type="number" class="form-control" name="longitude" step="0.000001" value="73.0479"></div>
        <div class="col-md-6"><label class="form-label">Status</label><select class="form-select" name="status"><option value="available">Available</option><option value="active_mission">Active Mission</option><option value="maintenance">Maintenance</option></select></div>
        <div class="col-md-6"><label class="form-label">Max Range (km)</label><input type="number" class="form-control" name="maximum_range" value="500"></div>
    </div></form>`;
    openModal('Add Vehicle', form, async () => {
        const fd = Object.fromEntries(new FormData(document.getElementById('vehicleForm')));
        fd.latitude = parseFloat(fd.latitude); fd.longitude = parseFloat(fd.longitude);
        fd.fuel_level = parseFloat(fd.fuel_level); fd.capacity = parseInt(fd.capacity);
        fd.maximum_range = parseFloat(fd.maximum_range);
        try { await api.post('/vehicles/', fd); showToast('Vehicle created', 'success'); closeModal(); loadVehicles(); }
        catch (err) { showToast('Failed: ' + err.message, 'error'); }
    }, 'Add Vehicle');
}

async function editVehicle(id) {
    try {
        const v = await api.get(`/vehicles/${id}/`);
        const form = `<form id="vehicleForm" class="guardian-form"><div class="row g-3">
            <div class="col-md-6"><label class="form-label">Vehicle Code</label><input type="text" class="form-control" name="vehicle_code" value="${v.vehicle_code}" required></div>
            <div class="col-md-6"><label class="form-label">Vehicle Name</label><input type="text" class="form-control" name="vehicle_name" value="${v.vehicle_name}" required></div>
            <div class="col-md-6"><label class="form-label">Type</label><select class="form-select" name="vehicle_type">${['ambulance','fire_truck','police_car','rescue_van'].map(t=>`<option value="${t}" ${v.vehicle_type===t?'selected':''}>${t}</option>`).join('')}</select></div>
            <div class="col-md-6"><label class="form-label">Fuel Level</label><input type="number" class="form-control" name="fuel_level" value="${v.fuel_level}" min="0" max="100"></div>
            <div class="col-md-4"><label class="form-label">Capacity</label><input type="number" class="form-control" name="capacity" value="${v.capacity}"></div>
            <div class="col-md-4"><label class="form-label">Latitude</label><input type="number" class="form-control" name="latitude" step="0.000001" value="${v.latitude}"></div>
            <div class="col-md-4"><label class="form-label">Longitude</label><input type="number" class="form-control" name="longitude" step="0.000001" value="${v.longitude}"></div>
            <div class="col-md-6"><label class="form-label">Status</label><select class="form-select" name="status">${['available','active_mission','maintenance','critical_fuel'].map(s=>`<option value="${s}" ${v.status===s?'selected':''}>${s}</option>`).join('')}</select></div>
            <div class="col-md-6"><label class="form-label">Max Range</label><input type="number" class="form-control" name="maximum_range" value="${v.maximum_range}"></div>
        </div></form>`;
        openModal(`Edit ${v.vehicle_code}`, form, async () => {
            const fd = Object.fromEntries(new FormData(document.getElementById('vehicleForm')));
            fd.latitude = parseFloat(fd.latitude); fd.longitude = parseFloat(fd.longitude);
            fd.fuel_level = parseFloat(fd.fuel_level); fd.capacity = parseInt(fd.capacity); fd.maximum_range = parseFloat(fd.maximum_range);
            try { await api.put(`/vehicles/${id}/`, fd); showToast('Vehicle updated', 'success'); closeModal(); loadVehicles(); }
            catch (err) { showToast('Update failed: ' + err.message, 'error'); }
        }, 'Save');
    } catch (err) { showToast('Failed to load vehicle', 'error'); }
}

function deleteVehicle(id, code) {
    openDeleteModal(`Delete vehicle ${code}?`, async () => {
        try { await api.delete(`/vehicles/${id}/`); showToast('Vehicle deleted', 'success'); loadVehicles(); }
        catch (err) { showToast('Delete failed', 'error'); }
    });
}
