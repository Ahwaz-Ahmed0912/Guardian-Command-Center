/**
 * Guardian AI — Drivers JavaScript (CRUD + Stats)
 */
'use strict';
document.addEventListener('DOMContentLoaded', loadDrivers);

async function loadDrivers() {
    try {
        const res = await api.get('/drivers/');
        const drivers = res.results || res;
        document.getElementById('dActive').textContent = drivers.filter(d => d.status === 'active_duty').length;
        document.getElementById('dCritical').textContent = drivers.filter(d => d.status === 'relief_required').length;
        document.getElementById('dStandby').textContent = drivers.filter(d => d.status === 'standby').length;
        document.getElementById('dOffDuty').textContent = drivers.filter(d => d.status === 'off_duty').length;

        const tbody = document.getElementById('driversTableBody');
        tbody.innerHTML = drivers.map(d => `
            <tr>
                <td>${d.full_name}</td>
                <td><span class="font-mono" style="font-size:0.8rem;">${d.license_number}</span></td>
                <td>${d.license_class}</td>
                <td>${d.experience_tier || d.experience_years + ' yrs'}</td>
                <td>${createShiftBar(d.current_hours, d.max_working_hours)}</td>
                <td>${createBadge(d.status)}</td>
                <td>${createActionButtons(`editDriver(${d.id})`, `deleteDriver(${d.id}, '${d.full_name}')`)}</td>
            </tr>
        `).join('');
    } catch (err) { showToast('Failed to load drivers', 'error'); }
}

function openCreateDriverModal() {
    const form = `<form id="driverForm" class="guardian-form"><div class="row g-3">
        <div class="col-md-6"><label class="form-label">Full Name</label><input type="text" class="form-control" name="full_name" required></div>
        <div class="col-md-6"><label class="form-label">Phone</label><input type="text" class="form-control" name="phone" required></div>
        <div class="col-md-4"><label class="form-label">Age</label><input type="number" class="form-control" name="age" value="25" min="18"></div>
        <div class="col-md-4"><label class="form-label">License Number</label><input type="text" class="form-control" name="license_number" required></div>
        <div class="col-md-4"><label class="form-label">License Class</label><select class="form-select" name="license_class"><option>CLASS A-I</option><option>CLASS B-X</option></select></div>
        <div class="col-md-4"><label class="form-label">Experience (yrs)</label><input type="number" class="form-control" name="experience_years" value="1"></div>
        <div class="col-md-4"><label class="form-label">Max Hours</label><input type="number" class="form-control" name="max_working_hours" value="8.0" step="0.5"></div>
        <div class="col-md-4"><label class="form-label">Status</label><select class="form-select" name="status"><option value="standby">Standby</option><option value="active_duty">Active Duty</option><option value="off_duty">Off Duty</option></select></div>
    </div></form>`;
    openModal('Add Driver', form, async () => {
        const fd = Object.fromEntries(new FormData(document.getElementById('driverForm')));
        fd.age = parseInt(fd.age); fd.experience_years = parseInt(fd.experience_years);
        fd.max_working_hours = parseFloat(fd.max_working_hours); fd.current_hours = 0;
        fd.availability = fd.status === 'standby';
        try { await api.post('/drivers/', fd); showToast('Driver created', 'success'); closeModal(); loadDrivers(); }
        catch (err) { showToast('Failed: ' + err.message, 'error'); }
    }, 'Add Driver');
}

async function editDriver(id) {
    try {
        const d = await api.get(`/drivers/${id}/`);
        const form = `<form id="driverForm" class="guardian-form"><div class="row g-3">
            <div class="col-md-6"><label class="form-label">Full Name</label><input type="text" class="form-control" name="full_name" value="${d.full_name}"></div>
            <div class="col-md-6"><label class="form-label">Phone</label><input type="text" class="form-control" name="phone" value="${d.phone}"></div>
            <div class="col-md-4"><label class="form-label">Age</label><input type="number" class="form-control" name="age" value="${d.age}"></div>
            <div class="col-md-4"><label class="form-label">License</label><input type="text" class="form-control" name="license_number" value="${d.license_number}"></div>
            <div class="col-md-4"><label class="form-label">Class</label><select class="form-select" name="license_class">${['CLASS A-I','CLASS B-X'].map(c=>`<option ${d.license_class===c?'selected':''}>${c}</option>`).join('')}</select></div>
            <div class="col-md-3"><label class="form-label">Exp (yrs)</label><input type="number" class="form-control" name="experience_years" value="${d.experience_years}"></div>
            <div class="col-md-3"><label class="form-label">Max Hrs</label><input type="number" class="form-control" name="max_working_hours" value="${d.max_working_hours}" step="0.5"></div>
            <div class="col-md-3"><label class="form-label">Current Hrs</label><input type="number" class="form-control" name="current_hours" value="${d.current_hours}" step="0.1"></div>
            <div class="col-md-3"><label class="form-label">Status</label><select class="form-select" name="status">${['active_duty','standby','off_duty','relief_required'].map(s=>`<option value="${s}" ${d.status===s?'selected':''}>${s}</option>`).join('')}</select></div>
        </div></form>`;
        openModal(`Edit ${d.full_name}`, form, async () => {
            const fd = Object.fromEntries(new FormData(document.getElementById('driverForm')));
            fd.age = parseInt(fd.age); fd.experience_years = parseInt(fd.experience_years);
            fd.max_working_hours = parseFloat(fd.max_working_hours); fd.current_hours = parseFloat(fd.current_hours);
            fd.availability = fd.status === 'standby';
            try { await api.put(`/drivers/${id}/`, fd); showToast('Driver updated', 'success'); closeModal(); loadDrivers(); }
            catch (err) { showToast('Update failed', 'error'); }
        }, 'Save');
    } catch (err) { showToast('Failed to load driver', 'error'); }
}

function deleteDriver(id, name) {
    openDeleteModal(`Remove ${name} from roster?`, async () => {
        try { await api.delete(`/drivers/${id}/`); showToast('Driver removed', 'success'); loadDrivers(); }
        catch (err) { showToast('Delete failed', 'error'); }
    });
}
