/**
 * ======================================================================
 * Guardian AI — Leaflet Map Utilities
 * Dark-themed map initialization, markers, and helpers
 * ======================================================================
 */

'use strict';

// ---------------------------------------------------------------
// MAP TILE PROVIDERS (Dark Themes)
// ---------------------------------------------------------------
const MAP_TILES = {
    dark: {
        url: 'https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png',
        attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OSM</a> &copy; <a href="https://carto.com/">CARTO</a>',
    },
};

// ---------------------------------------------------------------
// DEFAULT CENTER (Islamabad, Pakistan)
// ---------------------------------------------------------------
const DEFAULT_CENTER = [33.6844, 73.0479];
const DEFAULT_ZOOM = 12;

// ---------------------------------------------------------------
// CUSTOM MARKER ICONS
// ---------------------------------------------------------------
function createMarkerIcon(color, iconClass = 'fa-location-dot') {
    return L.divIcon({
        html: `<div style="
            background: ${color};
            width: 28px;
            height: 28px;
            border-radius: 50%;
            border: 3px solid rgba(255,255,255,0.3);
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 2px 12px ${color}66;
        "><i class="fas ${iconClass}" style="color:white; font-size:12px;"></i></div>`,
        className: 'custom-marker',
        iconSize: [28, 28],
        iconAnchor: [14, 14],
    });
}

// Predefined marker icons
const MARKER_ICONS = {
    emergency: createMarkerIcon('#EF4444', 'fa-triangle-exclamation'),
    vehicle: createMarkerIcon('#3B82F6', 'fa-truck-medical'),
    hospital: createMarkerIcon('#22C55E', 'fa-hospital'),
    fire_station: createMarkerIcon('#F59E0B', 'fa-fire'),
    police_station: createMarkerIcon('#06B6D4', 'fa-shield-halved'),
    ambulance: createMarkerIcon('#8B5CF6', 'fa-truck-medical'),
};

// ---------------------------------------------------------------
// INITIALIZE MAP
// ---------------------------------------------------------------
function initMap(elementId, options = {}) {
    const center = options.center || DEFAULT_CENTER;
    const zoom = options.zoom || DEFAULT_ZOOM;

    const map = L.map(elementId, {
        center: center,
        zoom: zoom,
        zoomControl: true,
        attributionControl: false,
    });

    // Add dark tile layer
    L.tileLayer(MAP_TILES.dark.url, {
        attribution: MAP_TILES.dark.attribution,
        maxZoom: 19,
    }).addTo(map);

    return map;
}

// ---------------------------------------------------------------
// ADD MARKERS
// ---------------------------------------------------------------
function addMarker(map, lat, lng, popupHtml, icon = null) {
    const marker = L.marker([lat, lng], {
        icon: icon || MARKER_ICONS.vehicle,
    }).addTo(map);

    if (popupHtml) {
        marker.bindPopup(popupHtml, {
            className: 'guardian-popup',
            maxWidth: 250,
        });
    }

    return marker;
}

// ---------------------------------------------------------------
// ADD ROUTE LINE
// ---------------------------------------------------------------
function addRouteLine(map, points, color = '#3B82F6', weight = 3) {
    return L.polyline(points, {
        color: color,
        weight: weight,
        opacity: 0.8,
        dashArray: '8, 8',
    }).addTo(map);
}

// ---------------------------------------------------------------
// FIT MAP TO MARKERS
// ---------------------------------------------------------------
function fitMapToMarkers(map, markers) {
    if (markers.length > 0) {
        const group = L.featureGroup(markers);
        map.fitBounds(group.getBounds().pad(0.1));
    }
}

// ---------------------------------------------------------------
// CREATE POPUP HTML
// ---------------------------------------------------------------
function createPopupHtml(title, details, type = 'info') {
    const colorMap = {
        emergency: 'var(--danger)',
        vehicle: 'var(--accent)',
        hospital: 'var(--success)',
        station: 'var(--warning)',
        info: 'var(--info)',
    };

    const color = colorMap[type] || colorMap.info;

    return `
        <div style="font-family: 'Inter', sans-serif; font-size: 13px;">
            <div style="font-weight:600; color:${color}; margin-bottom:6px; font-size:14px;">
                ${title}
            </div>
            ${details.map(d => `
                <div style="display:flex; justify-content:space-between; padding:3px 0; color:#94A3B8;">
                    <span>${d.label}:</span>
                    <span style="color:#F1F5F9; font-weight:500;">${d.value}</span>
                </div>
            `).join('')}
        </div>
    `;
}
