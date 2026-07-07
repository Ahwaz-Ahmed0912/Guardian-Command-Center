/**
 * Guardian AI — Hospitals JavaScript (CRUD)
 */
'use strict';
document.addEventListener('DOMContentLoaded', loadHospitals);

async function loadHospitals() {
    try {
        const res = await api.get('/hospitals/');
        const hospitals = res.results || res;
        let totalBeds = 0, totalICU = 0, totalPatients = 0, atCap = 0;
        hospitals.forEach(h => { totalBeds += h.total_beds; totalICU += h.icu_patients; totalPatients += h.current_patients; if (h.status === 'at_capacity') atCap++; });
        document.getElementById('hBeds').textContent = formatNumber(totalBeds);
        document.getElementById('hICU').textContent = totalICU;
        document.getElementById('hAvail').textContent = formatNumber(totalBeds - totalPatients);
        document.getElementById('hCapacity').textContent = atCap;

        document.getElementById('hospitalsTableBody').innerHTML = hospitals.map(h => `
            <tr>
                <td>${h.name}</td>
                <td style="font-size:0.82rem;">${h.district}</td>
                <td>${createFuelBar(h.bed_occupancy_pct)}</td>
                <td><span class="badge-status badge-${h.icu_load_label === 'CRITICAL' ? 'danger' : h.icu_load_label === 'STABLE' ? 'info' : 'success'}">${h.icu_load_label}</span> <span class="text-muted" style="font-size:0.78rem;">${h.icu_patients}/${h.icu_beds}</span></td>
                <td>${h.has_trauma_center ? '<i class="fas fa-check text-success"></i>' : '<i class="fas fa-minus text-muted"></i>'}</td>
                <td>${createBadge(h.status)}</td>
                <td>${createActionButtons(`editHospital(${h.id})`, `deleteHospital(${h.id}, '${h.name}')`)}</td>
            </tr>
        `).join('');
    } catch (err) { showToast('Failed to load hospitals', 'error'); }
}

function openCreateHospitalModal() {
    const form = `<form id="hospitalForm" class="guardian-form"><div class="row g-3">
        <div class="col-md-6"><label class="form-label">Name</label><input type="text" class="form-control" name="name" required></div>
        <div class="col-md-6"><label class="form-label">District</label><input type="text" class="form-control" name="district"></div>
        <div class="col-md-4"><label class="form-label">Total Beds</label><input type="number" class="form-control" name="total_beds" value="100"></div>
        <div class="col-md-4"><label class="form-label">Emergency Beds</label><input type="number" class="form-control" name="emergency_beds" value="20"></div>
        <div class="col-md-4"><label class="form-label">ICU Beds</label><input type="number" class="form-control" name="icu_beds" value="10"></div>
        <div class="col-md-4"><label class="form-label">Latitude</label><input type="number" class="form-control" name="latitude" step="0.000001" value="33.6844"></div>
        <div class="col-md-4"><label class="form-label">Longitude</label><input type="number" class="form-control" name="longitude" step="0.000001" value="73.0479"></div>
        <div class="col-md-4"><label class="form-label">Has Trauma Center</label><select class="form-select" name="has_trauma_center"><option value="false">No</option><option value="true">Yes</option></select></div>
    </div></form>`;
    openModal('Add Hospital', form, async () => {
        const fd = Object.fromEntries(new FormData(document.getElementById('hospitalForm')));
        fd.latitude = parseFloat(fd.latitude); fd.longitude = parseFloat(fd.longitude);
        fd.total_beds = parseInt(fd.total_beds); fd.emergency_beds = parseInt(fd.emergency_beds); fd.icu_beds = parseInt(fd.icu_beds);
        fd.has_trauma_center = fd.has_trauma_center === 'true';
        try { await api.post('/hospitals/', fd); showToast('Hospital added', 'success'); closeModal(); loadHospitals(); }
        catch (err) { showToast('Failed: ' + err.message, 'error'); }
    }, 'Add Hospital');
}

async function editHospital(id) {
    try {
        const h = await api.get(`/hospitals/${id}/`);
        const form = `<form id="hospitalForm" class="guardian-form"><div class="row g-3">
            <div class="col-md-6"><label class="form-label">Name</label><input type="text" class="form-control" name="name" value="${h.name}"></div>
            <div class="col-md-6"><label class="form-label">District</label><input type="text" class="form-control" name="district" value="${h.district}"></div>
            <div class="col-md-3"><label class="form-label">Total Beds</label><input type="number" class="form-control" name="total_beds" value="${h.total_beds}"></div>
            <div class="col-md-3"><label class="form-label">Emergency</label><input type="number" class="form-control" name="emergency_beds" value="${h.emergency_beds}"></div>
            <div class="col-md-3"><label class="form-label">ICU Beds</label><input type="number" class="form-control" name="icu_beds" value="${h.icu_beds}"></div>
            <div class="col-md-3"><label class="form-label">ICU Patients</label><input type="number" class="form-control" name="icu_patients" value="${h.icu_patients}"></div>
            <div class="col-md-4"><label class="form-label">Patients</label><input type="number" class="form-control" name="current_patients" value="${h.current_patients}"></div>
            <div class="col-md-4"><label class="form-label">Status</label><select class="form-select" name="status">${['receiving','at_capacity','closed'].map(s=>`<option value="${s}" ${h.status===s?'selected':''}>${s}</option>`).join('')}</select></div>
            <div class="col-md-4"><label class="form-label">Trauma</label><select class="form-select" name="has_trauma_center"><option value="true" ${h.has_trauma_center?'selected':''}>Yes</option><option value="false" ${!h.has_trauma_center?'selected':''}>No</option></select></div>
        </div></form>`;
        openModal(`Edit ${h.name}`, form, async () => {
            const fd = Object.fromEntries(new FormData(document.getElementById('hospitalForm')));
            fd.total_beds = parseInt(fd.total_beds); fd.emergency_beds = parseInt(fd.emergency_beds); fd.icu_beds = parseInt(fd.icu_beds);
            fd.current_patients = parseInt(fd.current_patients); fd.icu_patients = parseInt(fd.icu_patients);
            fd.has_trauma_center = fd.has_trauma_center === 'true';
            fd.latitude = h.latitude; fd.longitude = h.longitude;
            try { await api.put(`/hospitals/${id}/`, fd); showToast('Hospital updated', 'success'); closeModal(); loadHospitals(); }
            catch (err) { showToast('Update failed', 'error'); }
        }, 'Save');
    } catch (err) { showToast('Failed to load hospital', 'error'); }
}

function deleteHospital(id, name) {
    openDeleteModal(`Remove ${name}?`, async () => {
        try { await api.delete(`/hospitals/${id}/`); showToast('Hospital removed', 'success'); loadHospitals(); }
        catch (err) { showToast('Delete failed', 'error'); }
    });
}
