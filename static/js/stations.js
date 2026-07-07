/**
 * Guardian AI — Stations JavaScript
 */
'use strict';
document.addEventListener('DOMContentLoaded', () => { loadStations(); });

async function loadStations() {
    const map = initMap('stationsMap');
    const markers = [];
    try {
        const fireRes = await api.get('/fire-stations/');
        const fire = fireRes.results || fireRes;
        const policeRes = await api.get('/police-stations/');
        const police = policeRes.results || policeRes;

        document.getElementById('sFire').textContent = fire.length;
        document.getElementById('sPolice').textContent = police.length;
        const all = [...fire, ...police];
        document.getElementById('sUnits').textContent = all.reduce((s, st) => s + st.available_vehicles, 0);
        const avgReady = all.length > 0 ? (all.reduce((s, st) => s + parseFloat(st.readiness_pct), 0) / all.length).toFixed(1) : 0;
        document.getElementById('sReady').textContent = avgReady + '%';

        document.getElementById('fireStationsList').innerHTML = fire.map(s => `
            <div class="d-flex align-items-center justify-content-between p-2 mb-2" style="background:var(--primary); border-radius:var(--radius-sm);">
                <div>
                    <div style="font-size:0.85rem; color:var(--text-white);">${s.name}</div>
                    <div style="font-size:0.75rem; color:var(--text-muted);">${s.station_code} &bull; ${s.personnel_count} personnel</div>
                </div>
                <div class="text-end">
                    <div style="font-size:0.85rem; font-weight:600; color:var(--warning);">${s.available_vehicles} units</div>
                    ${createBadge(s.status)}
                </div>
            </div>
        `).join('');

        document.getElementById('policeStationsList').innerHTML = police.map(s => `
            <div class="d-flex align-items-center justify-content-between p-2 mb-2" style="background:var(--primary); border-radius:var(--radius-sm);">
                <div>
                    <div style="font-size:0.85rem; color:var(--text-white);">${s.name}</div>
                    <div style="font-size:0.75rem; color:var(--text-muted);">${s.station_code} &bull; ${s.personnel_count} personnel</div>
                </div>
                <div class="text-end">
                    <div style="font-size:0.85rem; font-weight:600; color:var(--info);">${s.available_vehicles} units</div>
                    ${createBadge(s.status)}
                </div>
            </div>
        `).join('');

        fire.forEach(s => { markers.push(addMarker(map, s.latitude, s.longitude, createPopupHtml(s.name, [{label:'Code',value:s.station_code},{label:'Units',value:s.available_vehicles},{label:'Ready',value:s.readiness_pct+'%'}], 'station'), MARKER_ICONS.fire_station)); });
        police.forEach(s => { markers.push(addMarker(map, s.latitude, s.longitude, createPopupHtml(s.name, [{label:'Code',value:s.station_code},{label:'Units',value:s.available_vehicles},{label:'Ready',value:s.readiness_pct+'%'}], 'station'), MARKER_ICONS.police_station)); });
        if (markers.length > 0) fitMapToMarkers(map, markers);
    } catch (err) { showToast('Failed to load stations', 'error'); }
}
