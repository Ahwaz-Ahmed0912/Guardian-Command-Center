/**
 * ======================================================================
 * Guardian AI — Main JavaScript
 * Global utilities, CSRF handling, API fetch wrapper, toast notifications
 * ======================================================================
 */

'use strict';

// ---------------------------------------------------------------
// API CONFIGURATION
// ---------------------------------------------------------------
const API_BASE = '/api/v1';

// ---------------------------------------------------------------
// CSRF TOKEN HELPER
// ---------------------------------------------------------------
function getCSRFToken() {
    // First try the template-injected token
    if (typeof CSRF_TOKEN !== 'undefined' && CSRF_TOKEN) {
        return CSRF_TOKEN;
    }
    // Fallback: read from cookie
    const cookie = document.cookie.split('; ')
        .find(row => row.startsWith('csrftoken='));
    return cookie ? cookie.split('=')[1] : '';
}

// ---------------------------------------------------------------
// FETCH WRAPPER — Standard API calls
// ---------------------------------------------------------------
async function apiFetch(endpoint, options = {}) {
    const url = endpoint.startsWith('http') ? endpoint : `${API_BASE}${endpoint}`;

    const config = {
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': getCSRFToken(),
            ...options.headers,
        },
        ...options,
    };

    if (config.body && typeof config.body === 'object') {
        config.body = JSON.stringify(config.body);
    }

    try {
        const response = await fetch(url, config);

        if (!response.ok) {
            const errorData = await response.json().catch(() => ({}));
            throw new Error(errorData.message || `HTTP ${response.status}: ${response.statusText}`);
        }

        return await response.json();
    } catch (error) {
        console.error(`[Guardian AI] API Error:`, error);
        throw error;
    }
}

// Convenience methods
const api = {
    get: (endpoint) => apiFetch(endpoint, { method: 'GET' }),
    post: (endpoint, data) => apiFetch(endpoint, { method: 'POST', body: data }),
    put: (endpoint, data) => apiFetch(endpoint, { method: 'PUT', body: data }),
    patch: (endpoint, data) => apiFetch(endpoint, { method: 'PATCH', body: data }),
    delete: (endpoint) => apiFetch(endpoint, { method: 'DELETE' }),
};

// ---------------------------------------------------------------
// TOAST NOTIFICATIONS
// ---------------------------------------------------------------
function showToast(message, type = 'info', duration = 4000) {
    const container = document.getElementById('toastContainer');
    if (!container) return;

    const icons = {
        success: 'fa-check-circle',
        error: 'fa-circle-xmark',
        warning: 'fa-triangle-exclamation',
        info: 'fa-circle-info',
    };

    const toast = document.createElement('div');
    toast.className = `toast guardian-toast ${type} show`;
    toast.setAttribute('role', 'alert');
    toast.innerHTML = `
        <div class="d-flex align-items-center p-3">
            <i class="fas ${icons[type] || icons.info} me-3" style="font-size:1.2rem;"></i>
            <div class="flex-grow-1">
                <strong style="font-size:0.85rem;">${type.charAt(0).toUpperCase() + type.slice(1)}</strong>
                <p class="mb-0 mt-1" style="font-size:0.82rem; color:var(--text-secondary);">${message}</p>
            </div>
            <button type="button" class="btn-close btn-close-white ms-3" onclick="this.closest('.toast').remove()"></button>
        </div>
    `;

    container.appendChild(toast);

    // Auto-dismiss
    setTimeout(() => {
        toast.classList.remove('show');
        setTimeout(() => toast.remove(), 300);
    }, duration);
}

// ---------------------------------------------------------------
// MODAL HELPERS
// ---------------------------------------------------------------
function openModal(title, bodyHtml, onSubmit = null, submitLabel = 'Confirm') {
    const modal = document.getElementById('globalModal');
    if (!modal) return;

    document.getElementById('modalTitle').textContent = title;
    document.getElementById('modalBody').innerHTML = bodyHtml;

    const submitBtn = document.getElementById('modalSubmitBtn');
    submitBtn.textContent = submitLabel;

    // Remove old handler
    const newBtn = submitBtn.cloneNode(true);
    submitBtn.parentNode.replaceChild(newBtn, submitBtn);

    if (onSubmit) {
        newBtn.addEventListener('click', onSubmit);
    }

    const bsModal = new bootstrap.Modal(modal);
    bsModal.show();
}

function closeModal() {
    const modal = document.getElementById('globalModal');
    if (modal) {
        const bsModal = bootstrap.Modal.getInstance(modal);
        if (bsModal) bsModal.hide();
    }
}

function openDeleteModal(message, onConfirm) {
    const modal = document.getElementById('deleteModal');
    if (!modal) return;

    document.getElementById('deleteMessage').textContent = message;

    const confirmBtn = document.getElementById('confirmDeleteBtn');
    const newBtn = confirmBtn.cloneNode(true);
    confirmBtn.parentNode.replaceChild(newBtn, confirmBtn);

    newBtn.addEventListener('click', () => {
        onConfirm();
        const bsModal = bootstrap.Modal.getInstance(modal);
        if (bsModal) bsModal.hide();
    });

    const bsModal = new bootstrap.Modal(modal);
    bsModal.show();
}

// ---------------------------------------------------------------
// STATUS BADGE GENERATOR
// ---------------------------------------------------------------
function createBadge(status) {
    const label = status.replace(/_/g, ' ').replace(/\b\w/g, c => c.toUpperCase());
    return `<span class="badge-status badge-${status}">${label}</span>`;
}

function createPriorityBadge(priority) {
    const label = priority.charAt(0).toUpperCase() + priority.slice(1);
    return `<span class="priority-badge priority-${priority}">${label}</span>`;
}

// ---------------------------------------------------------------
// FUEL BAR GENERATOR
// ---------------------------------------------------------------
function createFuelBar(level) {
    const numLevel = parseFloat(level);
    let cls = 'good';
    if (numLevel < 30) cls = 'critical';
    else if (numLevel < 70) cls = 'moderate';

    return `
        <div style="display:flex; align-items:center; gap:8px;">
            <div class="fuel-bar">
                <div class="fuel-bar-fill ${cls}" style="width:${numLevel}%"></div>
            </div>
            <span style="font-size:0.8rem; color:var(--text-muted);">${numLevel}%</span>
        </div>
    `;
}

// ---------------------------------------------------------------
// SHIFT BAR GENERATOR
// ---------------------------------------------------------------
function createShiftBar(current, max) {
    const pct = max > 0 ? Math.round((current / max) * 100) : 0;
    let cls = '';
    if (pct > 90) cls = 'danger';
    else if (pct > 70) cls = 'warning';

    return `
        <div style="display:flex; align-items:center; gap:8px;">
            <div class="shift-bar">
                <div class="shift-bar-fill ${cls}" style="width:${pct}%"></div>
            </div>
            <span style="font-size:0.78rem; color:var(--text-muted);">${current}/${max}h</span>
        </div>
    `;
}

// ---------------------------------------------------------------
// FORMAT HELPERS
// ---------------------------------------------------------------
function formatDate(dateStr) {
    if (!dateStr) return '—';
    const d = new Date(dateStr);
    return d.toLocaleDateString('en-US', {
        year: 'numeric', month: 'short', day: 'numeric'
    });
}

function formatDateTime(dateStr) {
    if (!dateStr) return '—';
    const d = new Date(dateStr);
    return d.toLocaleString('en-US', {
        month: 'short', day: 'numeric',
        hour: '2-digit', minute: '2-digit'
    });
}

function formatNumber(num) {
    return new Intl.NumberFormat().format(num);
}

// ---------------------------------------------------------------
// TABLE ACTION BUTTONS
// ---------------------------------------------------------------
function createActionButtons(editFn, deleteFn) {
    return `
        <div class="d-flex gap-2">
            <button class="btn btn-sm btn-outline-primary" onclick="${editFn}" title="Edit">
                <i class="fas fa-pen-to-square"></i>
            </button>
            <button class="btn btn-sm btn-outline-danger" onclick="${deleteFn}" title="Delete">
                <i class="fas fa-trash-can"></i>
            </button>
        </div>
    `;
}

// ---------------------------------------------------------------
// LOADING STATE
// ---------------------------------------------------------------
function showLoading(containerId) {
    const el = document.getElementById(containerId);
    if (el) {
        el.innerHTML = `
            <div class="empty-state">
                <div class="guardian-spinner mx-auto mb-3"></div>
                <p>Loading data...</p>
            </div>
        `;
    }
}

function showEmpty(containerId, message = 'No data available') {
    const el = document.getElementById(containerId);
    if (el) {
        el.innerHTML = `
            <div class="empty-state">
                <i class="fas fa-inbox"></i>
                <p>${message}</p>
            </div>
        `;
    }
}

// ---------------------------------------------------------------
// INITIALIZE ON DOM READY
// ---------------------------------------------------------------
document.addEventListener('DOMContentLoaded', () => {
    console.log('[Guardian AI] System initialized');
});
