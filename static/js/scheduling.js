/**
 * Guardian AI — CSP Scheduling JavaScript
 */
'use strict';

const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
const wsUrl = `${protocol}//${window.location.host}/ws/dispatch/`;
let dispatchWs = null;

document.addEventListener('DOMContentLoaded', () => {
    // Initial fetch to show some data
    loadCSPDomains();
    // Connect to WebSocket
    connectWebSocket();
    // Initialize Canvas
    setTimeout(initCSPTree, 500);
});

async function loadCSPDomains() {
    try {
        const [vRes, dRes, hRes] = await Promise.all([api.get('/vehicles/'), api.get('/drivers/'), api.get('/hospitals/')]);
        const vehicles = vRes.results || vRes, drivers = dRes.results || dRes, hospitals = hRes.results || hRes;
        document.getElementById('domainVehicles').innerHTML = vehicles.filter(v => v.status === 'available').map(v => `<span class="csp-domain-tag">${v.vehicle_code}</span>`).join('');
        document.getElementById('domainDrivers').innerHTML = drivers.filter(d => d.availability).map(d => `<span class="csp-domain-tag">${d.full_name}</span>`).join('');
        document.getElementById('domainHospitals').innerHTML = hospitals.filter(h => h.status === 'receiving').map(h => `<span class="csp-domain-tag">${h.name}</span>`).join('');
    } catch (err) { console.warn('Domain load failed:', err); }
}

async function runCSP() {
    const btn = document.getElementById('runCspBtn');
    btn.disabled = true;
    btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Initializing...';
    
    // Clear previous log
    document.getElementById('cspLog').innerHTML = '';
    document.getElementById('cspNodes').textContent = '0';
    document.getElementById('cspBacktracks').textContent = '0';
    document.getElementById('cspTime').textContent = '—';
    document.getElementById('cspAssignments').innerHTML = '<p class="text-muted" style="font-size:0.82rem;">Solving...</p>';
    
    initCSPTree(); // Reset canvas
    
    try {
        await api.post('/ai/run-csp/');
    } catch (err) {
        console.error('CSP Engine error:', err);
        btn.disabled = false;
        btn.innerHTML = '<i class="fas fa-play"></i> Run CSP';
        alert('Failed to start CSP Engine. See console.');
    }
}

function connectWebSocket() {
    dispatchWs = new WebSocket(wsUrl);

    dispatchWs.onopen = function() {
        console.log('[WebSocket] Connected to AI Scheduling Monitor');
    };

    dispatchWs.onmessage = function(e) {
        const payload = JSON.parse(e.data);
        if (payload.type === 'ai_engine_update' && payload.message.engine === 'csp') {
            handleCSPUpdate(payload.message);
        } else if (payload.type === 'dispatch_update') {
            handleGeneralDispatch(payload.message);
        }
    };

    dispatchWs.onclose = function(e) {
        setTimeout(connectWebSocket, 5000);
    };
}

function handleGeneralDispatch(msg) {
    const badge = document.getElementById('pipelineStatusBadge');
    if (msg.stage === 'CSP Execution') {
        if (msg.status === 'in_progress') {
            badge.className = 'badge bg-warning p-2';
            badge.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Engine Active';
            document.getElementById('cspLog').innerHTML = '<div class="log-info">[SYSTEM] CSP Execution Triggered...</div>';
        } else if (msg.status === 'completed') {
            badge.className = 'badge bg-success p-2';
            badge.innerHTML = '<i class="fas fa-check"></i> Engine Complete';
        }
    }
}

function handleCSPUpdate(msg) {
    const log = document.getElementById('cspLog');
    const { event, data } = msg;

    if (event === 'init') {
        log.innerHTML += `<div class="log-info">[INFO] Initialized Variables: ${data.variables.join(', ')}</div>`;
        log.innerHTML += `<div class="log-info">[INFO] Domain Sizes: ${JSON.stringify(data.domains_count)}</div>`;
    } 
    else if (event === 'attempt') {
        log.innerHTML += `<div class="log-step"><span class="text-primary">[ASSIGN]</span> ${data.variable} <- ${data.value}</div>`;
        updateVariableUI(data.variable, data.value);
        addCSPNode(data.variable, data.value, 'valid');
    } 
    else if (event === 'reject') {
        log.innerHTML += `<div class="log-fail"><span class="text-warning">[REJECT]</span> ${data.variable} = ${data.value} (constraint violated)</div>`;
        // Add a dead-end node (red, not pushed to path)
        addCSPRejectNode(data.variable, data.value);
    }
    else if (event === 'backtrack') {
        log.innerHTML += `<div class="log-fail"><span class="text-danger">[BACKTRACK]</span> Constraints failed for ${data.variable}</div>`;
        updateVariableUI(data.variable, 'Ø');
        markCSPNodeBacktrack(data.variable);
    }
    else if (event === 'success') {
        log.innerHTML += `<div class="log-success">[SUCCESS] Valid configuration found!</div>`;
        document.getElementById('cspAssignments').innerHTML = renderAssignments(data.assignment);
        updateHealth(data.nodes, data.backtracks, data.time);
        resetCspBtn();
    }
    else if (event === 'failure') {
        log.innerHTML += `<div class="log-fail">[FAILED] Exhausted all domains. No valid configuration.</div>`;
        updateHealth(data.nodes, data.backtracks, data.time);
        resetCspBtn();
    }
    
    // Auto scroll log to bottom
    log.scrollTop = log.scrollHeight;
}

function resetCspBtn() {
    const btn = document.getElementById('runCspBtn');
    if (btn) {
        btn.disabled = false;
        btn.innerHTML = '<i class="fas fa-play"></i> Run CSP';
    }
}

function updateVariableUI(variable, value) {
    const vars = document.getElementById('cspVariables').children;
    for (let el of vars) {
        if (el.textContent.toLowerCase().includes(variable.toLowerCase())) {
            el.children[1].textContent = value;
            if (value !== 'Ø') {
                el.children[1].className = 'text-success fw-bold';
            } else {
                el.children[1].className = 'text-muted';
            }
        }
    }
}

function renderAssignments(assignment) {
    return Object.entries(assignment).map(([k, v]) => `
        <div class="mb-2">
            <span class="text-muted d-block" style="font-size:0.75rem;">${k.toUpperCase()}</span>
            <span class="fw-bold">${v}</span>
        </div>
    `).join('');
}

function updateHealth(nodes, backtracks, time) {
    document.getElementById('cspNodes').textContent = nodes;
    document.getElementById('cspBacktracks').textContent = backtracks;
    document.getElementById('cspTime').textContent = time + 's';
}

// --- CSP Canvas Tree Visualization (Full Branching Tree) ---
let cspTreeNodes = [];
let cspEdges = [];
let cspCanvas = null;
let cspCtx = null;
let currentPath = [];   // Stack: tracks depth. currentPath[i] = node at level i. Last = current parent for next child.
const NODE_RADIUS = 16;
const LEVEL_HEIGHT = 60;
const MIN_NODE_GAP = 50; // minimum horizontal gap between sibling nodes

// Color map for variable types
const VAR_COLORS = {
    vehicle:        { valid: '#3B82F6', backtrack: '#cf6679' },  // blue
    driver:         { valid: '#F59E0B', backtrack: '#cf6679' },  // amber
    hospital:       { valid: '#22C55E', backtrack: '#cf6679' },  // green
    route:          { valid: '#8B5CF6', backtrack: '#cf6679' },  // purple
    departure_time: { valid: '#06B6D4', backtrack: '#cf6679' },  // cyan
};

function initCSPTree() {
    cspCanvas = document.getElementById('cspTreeCanvas');
    if (!cspCanvas) return;
    cspCtx = cspCanvas.getContext('2d');

    const container = cspCanvas.parentElement;
    cspCanvas.width = container.clientWidth || 600;
    cspCanvas.height = 400;

    const rootNode = {
        id: 'root',
        x: cspCanvas.width / 2,
        y: 30,
        color: 'rgba(255,255,255,0.3)',
        label: 'START',
        variable: 'root',
        level: 0,
        childCount: 0,
        parent: null
    };

    cspTreeNodes = [rootNode];
    cspEdges = [];
    currentPath = [rootNode]; // Stack: [root]

    drawCSPTree();

    // Placeholder text
    cspCtx.fillStyle = 'rgba(148, 163, 184, 0.4)';
    cspCtx.font = '14px Inter, sans-serif';
    cspCtx.textAlign = 'center';
    cspCtx.fillText('Press "Run CSP" to visualize the backtracking tree', cspCanvas.width / 2, cspCanvas.height / 2);
    cspCtx.textAlign = 'start';
}

function addCSPNode(variable, value, status) {
    if (!cspCanvas || currentPath.length === 0) return;

    const parent = currentPath[currentPath.length - 1];
    const level = parent.level + 1;

    // Count how many children this parent already has (for horizontal spreading)
    parent.childCount = (parent.childCount || 0) + 1;
    const childIndex = parent.childCount;

    // Calculate horizontal position: spread children evenly around parent
    // Use an alternating left-right pattern: child 1 = center, 2 = left, 3 = right, 4 = far-left, etc.
    const spreadWidth = Math.max(MIN_NODE_GAP, 300 / Math.pow(1.6, level));
    let offsetX;
    if (childIndex === 1) {
        offsetX = 0;
    } else {
        const side = (childIndex % 2 === 0) ? -1 : 1;
        const magnitude = Math.ceil((childIndex - 1) / 2);
        offsetX = side * magnitude * spreadWidth;
    }

    const newX = Math.max(NODE_RADIUS + 5, Math.min(cspCanvas.width - NODE_RADIUS - 5, parent.x + offsetX));
    const newY = parent.y + LEVEL_HEIGHT;

    // Auto-expand canvas height if needed
    if (newY + LEVEL_HEIGHT > cspCanvas.height) {
        const oldHeight = cspCanvas.height;
        cspCanvas.height = oldHeight + LEVEL_HEIGHT * 2;
        // Canvas resize clears it, so we redraw after adding the node
    }

    const varColor = VAR_COLORS[variable] || { valid: '#03dac6', backtrack: '#cf6679' };

    const newNode = {
        id: `${variable}-${value}-${Date.now()}-${Math.random().toString(36).substr(2,4)}`,
        x: newX,
        y: newY,
        color: varColor.valid,
        label: String(value).substring(0, 5),
        variable: variable,
        level: level,
        childCount: 0,
        parent: parent
    };

    cspTreeNodes.push(newNode);
    cspEdges.push({ from: parent, to: newNode, color: varColor.valid });
    currentPath.push(newNode);

    drawCSPTree();
}

function addCSPRejectNode(variable, value) {
    // Creates a red dead-end branch WITHOUT pushing to currentPath
    if (!cspCanvas || currentPath.length === 0) return;

    const parent = currentPath[currentPath.length - 1];
    const level = parent.level + 1;

    parent.childCount = (parent.childCount || 0) + 1;
    const childIndex = parent.childCount;

    const spreadWidth = Math.max(MIN_NODE_GAP, 300 / Math.pow(1.6, level));
    let offsetX;
    if (childIndex === 1) {
        offsetX = 0;
    } else {
        const side = (childIndex % 2 === 0) ? -1 : 1;
        const magnitude = Math.ceil((childIndex - 1) / 2);
        offsetX = side * magnitude * spreadWidth;
    }

    const newX = Math.max(NODE_RADIUS + 5, Math.min(cspCanvas.width - NODE_RADIUS - 5, parent.x + offsetX));
    const newY = parent.y + LEVEL_HEIGHT;

    if (newY + LEVEL_HEIGHT > cspCanvas.height) {
        cspCanvas.height = cspCanvas.height + LEVEL_HEIGHT * 2;
    }

    const rejectNode = {
        id: `reject-${variable}-${value}-${Date.now()}-${Math.random().toString(36).substr(2,4)}`,
        x: newX,
        y: newY,
        color: '#cf6679',  // Red — dead end
        label: String(value).substring(0, 5),
        variable: variable,
        level: level,
        childCount: 0,
        parent: parent
    };

    cspTreeNodes.push(rejectNode);
    cspEdges.push({ from: parent, to: rejectNode, color: '#cf6679' });
    // NOT pushed to currentPath — this is a dead-end leaf

    drawCSPTree();
}

function markCSPNodeBacktrack(variable) {
    if (!cspCanvas || currentPath.length <= 1) return;

    // Pop nodes from the path until we've removed the node for the backtracked variable
    // This correctly handles the case where we backtrack past multiple levels
    let popped = null;
    while (currentPath.length > 1) {
        popped = currentPath.pop();
        // Mark it red
        popped.color = '#cf6679';
        const edge = cspEdges.find(e => e.to.id === popped.id);
        if (edge) edge.color = '#cf6679';

        if (popped.variable === variable) break;
    }

    drawCSPTree();
}

function drawCSPTree() {
    if (!cspCtx) return;
    cspCtx.clearRect(0, 0, cspCanvas.width, cspCanvas.height);

    // Draw edges first (behind nodes)
    for (let e of cspEdges) {
        cspCtx.beginPath();
        cspCtx.moveTo(e.from.x, e.from.y + NODE_RADIUS);
        cspCtx.lineTo(e.to.x, e.to.y - NODE_RADIUS);
        cspCtx.strokeStyle = e.color || 'rgba(255, 255, 255, 0.1)';
        cspCtx.lineWidth = 2;
        cspCtx.stroke();
    }

    // Draw nodes
    for (let n of cspTreeNodes) {
        // Glow effect for valid (non-backtracked) nodes
        if (n.color !== '#cf6679') {
            cspCtx.shadowColor = n.color;
            cspCtx.shadowBlur = 8;
        }

        // Node circle
        cspCtx.beginPath();
        cspCtx.arc(n.x, n.y, NODE_RADIUS, 0, Math.PI * 2);
        cspCtx.fillStyle = '#0f1923';
        cspCtx.fill();
        cspCtx.strokeStyle = n.color;
        cspCtx.lineWidth = 3;
        cspCtx.stroke();

        cspCtx.shadowColor = 'transparent';
        cspCtx.shadowBlur = 0;

        // Label inside node
        cspCtx.fillStyle = '#ffffff';
        cspCtx.font = 'bold 8px JetBrains Mono, monospace';
        cspCtx.textAlign = 'center';
        cspCtx.textBaseline = 'middle';
        cspCtx.fillText(n.label, n.x, n.y);

        // Variable name badge below node (except root)
        if (n.variable !== 'root') {
            cspCtx.fillStyle = 'rgba(148, 163, 184, 0.5)';
            cspCtx.font = '8px Inter, sans-serif';
            cspCtx.fillText(n.variable.substring(0, 4).toUpperCase(), n.x, n.y + NODE_RADIUS + 10);
        }
    }

    // Reset text alignment
    cspCtx.textAlign = 'start';
    cspCtx.textBaseline = 'alphabetic';
}

