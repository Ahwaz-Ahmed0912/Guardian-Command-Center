/**
 * Guardian AI — Minimax Decision Engine JavaScript
 * vis.js interactive tree with auto-fit and proper parent tracking
 */
'use strict';

const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
const wsUrl = `${protocol}//${window.location.host}/ws/dispatch/`;
let dispatchWs = null;
let network, nodes, edges;

// Parent tracking stack — mirrors the recursive call stack
let parentStack = ['root'];

document.addEventListener('DOMContentLoaded', () => {
    initTree();
    connectWebSocket();
});

function initTree() {
    nodes = new vis.DataSet([
        {
            id: 'root',
            label: 'Dispatch\nPlan',
            level: 0,
            color: { background: '#0f2027', border: '#03dac6', highlight: { background: '#0f2027', border: '#03dac6' } },
            font: { color: '#ffffff', size: 12, face: 'Inter, sans-serif' },
            shape: 'box',
            borderWidth: 2,
        }
    ]);
    edges = new vis.DataSet([]);
    parentStack = ['root'];

    const container = document.getElementById('minimaxTree');
    const data = { nodes, edges };
    const options = {
        layout: {
            hierarchical: {
                direction: 'UD',
                sortMethod: 'directed',
                levelSeparation: 80,
                nodeSpacing: 40,
                treeSpacing: 60,
                blockShifting: true,
                edgeMinimization: true,
                parentCentralization: true,
            }
        },
        physics: false,
        interaction: {
            dragNodes: false,
            zoomView: true,
            dragView: true,
            hover: true,
            tooltipDelay: 100,
        },
        nodes: {
            shape: 'box',
            margin: { top: 6, bottom: 6, left: 8, right: 8 },
            borderWidth: 2,
            shadow: { enabled: true, color: 'rgba(0,0,0,0.3)', size: 6 },
            font: { color: '#ffffff', size: 10, face: 'JetBrains Mono, monospace' },
        },
        edges: {
            arrows: { to: { enabled: true, scaleFactor: 0.5 } },
            color: { color: 'rgba(255,255,255,0.15)', highlight: '#03dac6' },
            smooth: { type: 'cubicBezier', forceDirection: 'vertical', roundness: 0.4 },
            width: 1.5,
        }
    };
    network = new vis.Network(container, data, options);
}

function connectWebSocket() {
    dispatchWs = new WebSocket(wsUrl);

    dispatchWs.onopen = function() {
        console.log('[WebSocket] Connected to AI Minimax Monitor');
    };

    dispatchWs.onmessage = function(e) {
        const payload = JSON.parse(e.data);
        if (payload.type === 'ai_engine_update' && payload.message.engine === 'minimax') {
            handleMinimaxUpdate(payload.message);
        }
    };

    dispatchWs.onclose = function(e) {
        setTimeout(connectWebSocket, 5000);
    };
}

async function runMinimax() {
    nodes.clear();
    edges.clear();
    parentStack = ['root'];

    nodes.add({
        id: 'root',
        label: 'Dispatch\nPlan',
        level: 0,
        color: { background: '#0f2027', border: '#03dac6' },
        font: { color: '#ffffff', size: 12 },
    });

    document.getElementById('nodesVisited').textContent = '0';
    document.getElementById('nodesPruned').textContent = '0';
    document.getElementById('finalScore').textContent = '—';
    document.getElementById('bestDecision').textContent = 'Evaluating...';

    // Update depth display
    const depth = parseInt(document.getElementById('searchDepth').value);
    const depthEl = document.getElementById('adDepth');
    if (depthEl) depthEl.textContent = depth;

    // Update console
    const console_el = document.getElementById('adConsole');
    if (console_el) {
        console_el.innerHTML = `
            <div><span class="prompt">[SYSTEM]</span> Minimax engine started — depth ${depth}</div>
            <div><span class="prompt">[INFO]</span> Pruning: Alpha-Beta | Heuristic: Multi-factor weighted</div>
        `;
    }

    try {
        const btn = document.getElementById('runMmBtn');
        btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Analyzing...';
        btn.disabled = true;

        const res = await api.post('/ai/run-minimax/', { search_depth: depth });
        if (!res.success) {
            showToast(res.message, 'error');
            btn.innerHTML = '<i class="fas fa-chess-knight"></i> Run Minimax';
            btn.disabled = false;
        }
    } catch (err) {
        showToast('API Error', 'error');
        const btn = document.getElementById('runMmBtn');
        btn.innerHTML = '<i class="fas fa-chess-knight"></i> Run Minimax';
        btn.disabled = false;
    }
}

// Short labels for display
const SHORT_LABELS = {
    'Initial Dispatch Plan': 'Init',
    'Reroute Vehicle': 'Reroute',
    'Change Hospital': 'Chg Hosp',
    'Proceed Normally': 'Proceed',
    'Sudden Traffic Jam': 'Traffic',
    'Hospital Reaches Capacity': 'Hosp Full',
    'Vehicle Breakdown': 'Breakdown',
};

let nodeCounter = 0;

function handleMinimaxUpdate(msg) {
    const { event, data } = msg;

    if (event === 'node_visit') {
        nodeCounter++;
        const nodeId = 'n_' + nodeCounter;
        const isMax = data.is_maximizing;
        const borderColor = isMax ? '#03dac6' : '#cf6679';
        const bgColor = isMax ? '#0a2a2a' : '#2a0a1a';

        const shortName = SHORT_LABELS[data.node_name] || data.node_name.substring(0, 8);
        const alphaStr = data.alpha === '-∞' ? '-∞' : data.alpha;
        const betaStr = data.beta === '∞' ? '∞' : data.beta;

        nodes.add({
            id: nodeId,
            label: `${shortName}\nα:${alphaStr} β:${betaStr}`,
            title: `${data.node_name}\nDepth: ${data.depth}\nα: ${alphaStr}  β: ${betaStr}\n${isMax ? 'MAX (AI)' : 'MIN (Adversary)'}`,
            level: data.depth,
            color: { background: bgColor, border: borderColor },
            font: { color: '#ffffff', size: 9 },
        });

        // Proper parent tracking using a stack
        // Ensure parentStack matches the depth: parent is at depth-1
        while (parentStack.length > data.depth + 1) {
            parentStack.pop();
        }

        if (data.depth > 0 && parentStack.length > 0) {
            const parentId = parentStack[parentStack.length - 1];
            edges.add({
                from: parentId,
                to: nodeId,
                color: { color: isMax ? 'rgba(3,218,198,0.3)' : 'rgba(207,102,121,0.3)' },
            });
        }

        // Push this node as potential parent for the next deeper level
        if (parentStack.length <= data.depth + 1) {
            parentStack.push(nodeId);
        } else {
            parentStack[data.depth + 1] = nodeId;
        }

        document.getElementById('nodesVisited').textContent = nodeCounter;

        // Log to console
        const console_el = document.getElementById('adConsole');
        if (console_el && nodeCounter <= 30) {
            const typeLabel = isMax ? '<span style="color:#03dac6;">[MAX]</span>' : '<span style="color:#cf6679;">[MIN]</span>';
            console_el.innerHTML += `<div>${typeLabel} d=${data.depth} ${data.node_name} α:${alphaStr} β:${betaStr}</div>`;
            console_el.scrollTop = console_el.scrollHeight;
        }
    }
    else if (event === 'complete') {
        const btn = document.getElementById('runMmBtn');
        btn.innerHTML = '<i class="fas fa-check"></i> Complete';
        setTimeout(() => {
            btn.innerHTML = '<i class="fas fa-chess-knight"></i> Run Minimax';
            btn.disabled = false;
        }, 2000);

        document.getElementById('nodesPruned').textContent = data.nodes_pruned;
        document.getElementById('finalScore').textContent = data.evaluation_score;
        document.getElementById('bestDecision').textContent =
            `Optimal strategy found — Score: ${data.evaluation_score} | Visited: ${data.nodes_visited} | Pruned: ${data.nodes_pruned}`;

        // Auto-fit the tree so everything is visible
        setTimeout(() => {
            if (network) {
                network.fit({ animation: { duration: 800, easingFunction: 'easeInOutQuad' } });
            }
        }, 300);

        // Final console log
        const console_el = document.getElementById('adConsole');
        if (console_el) {
            console_el.innerHTML += `<div><span class="prompt" style="color:#22C55E;">[DONE]</span> Score: ${data.evaluation_score} | Nodes: ${data.nodes_visited} | Pruned: ${data.nodes_pruned}</div>`;
            console_el.scrollTop = console_el.scrollHeight;
        }

        nodeCounter = 0;
    }
}
