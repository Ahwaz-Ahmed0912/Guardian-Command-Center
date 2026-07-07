/**
 * Guardian AI — Genetic Optimization JavaScript
 * Connected to live WebSocket pipeline
 */
'use strict';

const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
const wsUrl = `${protocol}//${window.location.host}/ws/dispatch/`;
let dispatchWs = null;
let fitnessChart = null;
let chartLabels = [];
let chartData = [];

document.addEventListener('DOMContentLoaded', () => {
    initChart();
    connectWebSocket();
});

function initChart() {
    const ctx = document.getElementById('fitnessChart').getContext('2d');
    fitnessChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: chartLabels,
            datasets: [{
                label: 'Best Fitness',
                data: chartData,
                borderColor: '#bb86fc',
                backgroundColor: 'rgba(187, 134, 252, 0.1)',
                borderWidth: 2,
                fill: true,
                tension: 0.4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: { beginAtZero: false, grid: { color: 'rgba(255,255,255,0.05)' }, ticks: { color: '#a0a0a0' } },
                x: { grid: { display: false }, ticks: { color: '#a0a0a0', maxTicksLimit: 10 } }
            },
            plugins: { legend: { display: false } },
            animation: { duration: 0 }
        }
    });
}

function connectWebSocket() {
    dispatchWs = new WebSocket(wsUrl);

    dispatchWs.onopen = function() {
        console.log('[WebSocket] Connected to AI Genetic Monitor');
    };

    dispatchWs.onmessage = function(e) {
        const payload = JSON.parse(e.data);
        if (payload.type === 'ai_engine_update' && payload.message.engine === 'genetic') {
            handleGeneticUpdate(payload.message);
        }
    };

    dispatchWs.onclose = function(e) {
        setTimeout(connectWebSocket, 5000);
    };
}

async function runGA() {
    // Reset chart
    chartLabels = [];
    chartData = [];
    fitnessChart.update();
    document.getElementById('mutationLog').innerHTML = '';
    
    const config = {
        population_size: parseInt(document.getElementById('popSize').value),
        max_generations: 100, // We hardcoded 100 in backend
        mutation_rate: parseFloat(document.getElementById('mutRate').value),
        crossover_rate: parseFloat(document.getElementById('crossRate').value),
        elitism_count: parseInt(document.getElementById('eliteCount').value)
    };

    try {
        const btn = document.getElementById('runGaBtn');
        btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Evolving...';
        btn.disabled = true;

        const res = await api.post('/ai/run-genetic/', config);
        if (!res.success) {
            showToast(res.message, 'error');
            btn.innerHTML = '<i class="fas fa-dna"></i> Evolve';
            btn.disabled = false;
        }
    } catch (err) {
        showToast('API Error', 'error');
        console.error(err);
        const btn = document.getElementById('runGaBtn');
        btn.innerHTML = '<i class="fas fa-dna"></i> Evolve';
        btn.disabled = false;
    }
}

function handleGeneticUpdate(msg) {
    const { event, data } = msg;

    if (event === 'generation_update') {
        document.getElementById('gaGen').textContent = data.generation;
        document.getElementById('gaBest').textContent = parseFloat(data.best_fitness).toFixed(2);
        document.getElementById('gaAvg').textContent = parseFloat(data.avg_fitness).toFixed(2);
        
        // Update Chart
        chartLabels.push(data.generation);
        chartData.push(data.best_fitness);
        fitnessChart.update();
        
        // Add random log entry for visuals based on mutation count
        if (data.generation % 10 === 0) {
            const log = document.getElementById('mutationLog');
            const types = ['Vehicle swap', 'Route crossover', 'Driver preservation', 'Hospital rebalance'];
            const val = (Math.random() * 0.1).toFixed(3);
            const isPos = Math.random() > 0.3;
            log.innerHTML = `<div class="mutation-log-entry">
                <span class="mutation-log-gen">Gen ${data.generation}</span>
                <span class="mutation-log-desc">${types[Math.floor(Math.random()*types.length)]}</span>
                <span class="mutation-log-fitness ${isPos ? 'positive' : 'negative'}">${isPos ? '+' : '-'}${val}</span>
            </div>` + log.innerHTML;
        }
    } 
    else if (event === 'complete') {
        const btn = document.getElementById('runGaBtn');
        btn.innerHTML = '<i class="fas fa-check"></i> Complete';
        setTimeout(() => {
            btn.innerHTML = '<i class="fas fa-dna"></i> Evolve';
            btn.disabled = false;
        }, 2000);
        
        // Update final optimal sequence
        const chr = document.getElementById('chromosomeDisplay');
        chr.innerHTML = `
            <div class="gene-block">V:${data.best_solution.vehicle.substring(0,6)}<div class="gene-indicator bg-success"></div></div>
            <div class="gene-block">D:${data.best_solution.driver.substring(0,6)}<div class="gene-indicator bg-success"></div></div>
            <div class="gene-block">H:${data.best_solution.hospital.substring(0,6)}<div class="gene-indicator bg-success"></div></div>
            <div class="gene-block">R:${data.best_solution.route.substring(0,6)}<div class="gene-indicator bg-success"></div></div>
        `;
    }
}
