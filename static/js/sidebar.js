/**
 * ======================================================================
 * Guardian AI — Sidebar Interactions
 * Toggle, mobile responsiveness, active state management
 * ======================================================================
 */

'use strict';

document.addEventListener('DOMContentLoaded', () => {
    const sidebar = document.getElementById('sidebar');
    const toggleBtn = document.getElementById('sidebarToggle');

    // Mobile sidebar toggle
    if (toggleBtn && sidebar) {
        toggleBtn.addEventListener('click', () => {
            sidebar.classList.toggle('open');

            // Create/toggle overlay
            let overlay = document.querySelector('.sidebar-overlay');
            if (!overlay) {
                overlay = document.createElement('div');
                overlay.className = 'sidebar-overlay';
                document.body.appendChild(overlay);
                overlay.addEventListener('click', () => {
                    sidebar.classList.remove('open');
                    overlay.classList.remove('show');
                });
            }

            if (sidebar.classList.contains('open')) {
                overlay.classList.add('show');
            } else {
                overlay.classList.remove('show');
            }
        });
    }

    // Emergency mode button pulse effect
    const emergencyBtn = document.getElementById('emergencyModeBtn');
    if (emergencyBtn) {
        emergencyBtn.addEventListener('mouseenter', () => {
            emergencyBtn.style.animation = 'none';
        });
        emergencyBtn.addEventListener('mouseleave', () => {
            emergencyBtn.style.animation = '';
        });
    }
});
