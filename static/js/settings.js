/**
 * Guardian AI — Settings JavaScript
 */
'use strict';

async function saveSettings() {
    showToast('Saving system configuration...', 'info');
    try {
        const settings = {
            mutation_rate: parseFloat(document.getElementById('setMutRate').value),
            search_depth: parseInt(document.getElementById('setSearchDepth').value),
            neural_pruning: document.getElementById('neuralPruning').checked,
            feedback_learning: document.getElementById('feedbackLearning').checked,
        };
        // Save each setting
        for (const [key, value] of Object.entries(settings)) {
            try {
                await api.put(`/settings/${key}/`, { key, value, description: '' });
            } catch {
                await api.post('/settings/', { key, value, description: '' });
            }
        }
        showToast('Configuration applied successfully', 'success');
    } catch (err) {
        showToast('Failed to save settings: ' + err.message, 'error');
    }
}
