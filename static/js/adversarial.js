/**
 * Guardian AI — Adversarial Search JavaScript
 */
'use strict';

const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
const wsUrl = `${protocol}//${window.location.host}/ws/dispatch/`;
let dispatchWs = null;

let treeNodes = [];
let treeEdges = [];
let adCanvas = null;
let adCtx = null;
let nodeCount = 0;
let lastLevelNodes = {};

document.addEventListener('DOMContentLoaded', () => { 
    initMap('adversarialMap');
    setTimeout(initAdversarialTree, 500);
    connectWebSocket();
});

function connectWebSocket() {
    dispatchWs = new WebSocket(wsUrl);

    dispatchWs.onopen = function() {
        console.log('[WebSocket] Connected to AI Adversarial Monitor');
    };

    dispatchWs.onmessage = function(e) {
        const payload = JSON.parse(e.data);
        if (payload.type === 'ai_engine_update' && payload.message.engine === 'minimax') {
            handleAdversarialUpdate(payload.message);
        }
    };

    dispatchWs.onclose = function(e) {
        setTimeout(connectWebSocket, 5000);
    };
}

function initAdversarialTree() {
    adCanvas = document.getElementById('minimaxTreeCanvas');
    if (!adCanvas) return;
    adCtx = adCanvas.getContext('2d');
    
    const container = adCanvas.parentElement;
    adCanvas.width = container.clientWidth || 500;
    adCanvas.height = 350;
    
    treeNodes = [];
    treeEdges = [];
    nodeCount = 0;
    lastLevelNodes = {};
}

function addTreeNode(depth, nodeName, isMax, alpha, beta) {
    if (!adCanvas) return;
    
    const levelY = 40 + (depth * 70);
    if (!lastLevelNodes[depth]) lastLevelNodes[depth] = [];
    
    const siblings = depth === 0 ? 0 : (lastLevelNodes[depth].length);
    // Alternate left/right offset based on sibling count to build a tree shape
    const offset = depth === 0 ? 0 : (siblings % 2 === 0 ? -1 : 1) * Math.ceil(siblings / 2) * (200 / depth);
    
    // Find parent logic - simple approach: connect to the last node in the previous depth level
    const parent = depth === 0 ? null : lastLevelNodes[depth-1][lastLevelNodes[depth-1].length - 1];
    
    const xPos = parent ? Math.max(30, Math.min(adCanvas.width - 30, parent.x + offset)) : adCanvas.width / 2;
    
    const newNode = {
        id: `node-${nodeCount++}`,
        x: xPos,
        y: levelY,
        label: nodeName.substring(0, 8),
        isMax: isMax,
        alpha: alpha,
        beta: beta
    };
    
    lastLevelNodes[depth].push(newNode);
    treeNodes.push(newNode);
    
    if (parent) {
        treeEdges.push({ from: parent, to: newNode });
    }
    
    drawAdversarialTree();
}

function drawAdversarialTree() {
    if (!adCtx) return;
    adCtx.clearRect(0, 0, adCanvas.width, adCanvas.height);
    
    // Draw edges
    adCtx.lineWidth = 2;
    for (let e of treeEdges) {
        adCtx.beginPath();
        adCtx.moveTo(e.from.x, e.from.y);
        adCtx.lineTo(e.to.x, e.to.y);
        adCtx.strokeStyle = 'rgba(255, 255, 255, 0.2)';
        adCtx.stroke();
    }
    
    // Draw nodes
    for (let n of treeNodes) {
        adCtx.fillStyle = 'var(--bg-card)';
        adCtx.strokeStyle = n.isMax ? 'var(--primary)' : 'var(--warning)';
        adCtx.lineWidth = 2;
        
        adCtx.beginPath();
        if (n.isMax) {
            // Square for MAX node
            adCtx.rect(n.x - 16, n.y - 16, 32, 32);
        } else {
            // Circle for MIN node
            adCtx.arc(n.x, n.y, 16, 0, Math.PI * 2);
        }
        adCtx.fill();
        adCtx.stroke();
        
        adCtx.fillStyle = '#fff';
        adCtx.font = '10px monospace';
        adCtx.textAlign = 'center';
        adCtx.textBaseline = 'middle';
        adCtx.fillText(n.label, n.x, n.y);
    }
}

function handleAdversarialUpdate(msg) {
    const { event, data } = msg;
    const console_el = document.getElementById('adConsole');
    
    if (event === 'node_visit') {
        document.getElementById('adNodes').textContent = parseInt(document.getElementById('adNodes').textContent || '0') + 1;
        console_el.innerHTML += `<div><span class="prompt">[EVAL]</span> Depth ${data.depth}: ${data.node_name} (α:${data.alpha}, β:${data.beta})</div>`;
        addTreeNode(data.depth, data.node_name, data.is_maximizing, data.alpha, data.beta);
    } 
    else if (event === 'complete') {
        document.getElementById('adPruned').textContent = data.nodes_pruned;
        document.getElementById('adScore').textContent = data.evaluation_score;
        console_el.innerHTML += `<div><span class="decision">[DECISION]</span> Search complete. Robustness Score: ${data.evaluation_score}</div>`;
        
        const btn = document.getElementById('runMinimaxBtn');
        if (btn) {
            btn.disabled = false;
            btn.innerHTML = '<i class="fas fa-chess-knight"></i> Run Minimax';
        }
    }
    
    console_el.scrollTop = console_el.scrollHeight;
}

async function runMinimax() {
    const btn = document.getElementById('runMinimaxBtn');
    if (btn) {
        btn.disabled = true;
        btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Computing...';
    }
    
    const console_el = document.getElementById('adConsole');
    console_el.innerHTML = '<div><span class="prompt">[ENGINE]</span> Starting Minimax with Alpha-Beta pruning...</div>';
    
    // Reset stats
    document.getElementById('adNodes').textContent = '0';
    document.getElementById('adPruned').textContent = '0';
    document.getElementById('adScore').textContent = '—';
    
    initAdversarialTree();
    
    try {
        await api.post('/dispatch/manual_minimax/', { search_depth: 4 });
    } catch (err) {
        console_el.innerHTML += `<div><span class="prompt">[ERROR]</span> ${err}</div>`;
        if (btn) {
            btn.disabled = false;
            btn.innerHTML = '<i class="fas fa-chess-knight"></i> Run Minimax';
        }
    }
}
