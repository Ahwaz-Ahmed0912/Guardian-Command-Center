"""
Guardian AI — Simulation Engine
Orchestrates adversarial disruption events and triggers the Decision Engine for re-planning.
Returns structured JSON suitable for frontend visualization.
"""
import time
import random
import threading
import logging
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

logger = logging.getLogger(__name__)

# Module-level simulation state
_simulation_active = False
_simulation_thread = None


class SimulationEngine:
    """
    Simulation engine that injects adversarial environmental events
    (traffic jams, hospital capacity changes, vehicle breakdowns) and
    triggers Minimax re-planning via the Decision Engine.
    """
    DISRUPTION_EVENTS = [
        {"type": "traffic_jam", "label": "Sudden Traffic Jam on Route A", "severity": "high", "impact": "route"},
        {"type": "hospital_full", "label": "Hospital Reaches Full Capacity", "severity": "critical", "impact": "hospital"},
        {"type": "vehicle_breakdown", "label": "Vehicle Engine Breakdown", "severity": "high", "impact": "vehicle"},
        {"type": "road_closure", "label": "Severe Weather Road Closure", "severity": "critical", "impact": "route"},
        {"type": "mass_casualty", "label": "Multiple Civilian Casualties Discovered", "severity": "critical", "impact": "emergency"},
        {"type": "driver_fatigue", "label": "Driver Approaching Max Working Hours", "severity": "medium", "impact": "driver"},
        {"type": "fuel_critical", "label": "Vehicle Fuel Level Critical", "severity": "high", "impact": "vehicle"},
    ]

    def __init__(self, speed=1.0):
        self.speed = max(0.1, speed)

    def start(self):
        global _simulation_active, _simulation_thread
        if _simulation_active:
            return {'status': 'already_running'}

        _simulation_active = True
        _simulation_thread = threading.Thread(target=self._run_simulation, daemon=True)
        _simulation_thread.start()

        return {'status': 'simulation_running'}

    @staticmethod
    def stop():
        global _simulation_active
        _simulation_active = False
        return {'status': 'stopped'}

    def _run_simulation(self):
        global _simulation_active
        from core.models import EmergencyRequest

        logger.info("[SimulationEngine] Simulation started")

        # Get an active emergency to simulate against
        emergency = EmergencyRequest.objects.filter(
            status__in=['pending', 'dispatched']
        ).order_by('-requested_at').first()

        if not emergency:
            emergency = EmergencyRequest.objects.order_by('-requested_at').first()
            if not emergency:
                logger.warning("[SimulationEngine] No emergencies available to simulate.")
                _simulation_active = False
                return

        channel_layer = get_channel_layer()
        steps = []
        step_index = 0

        # Phase 1: Broadcast simulation start
        self._broadcast(channel_layer, emergency.id, {
            'stage': 'Simulation Engine',
            'status': 'started',
            'event': 'Simulation initialized',
            'emergency_id': emergency.id,
            'statistics': {'total_events': len(self.DISRUPTION_EVENTS), 'speed': self.speed}
        })

        time.sleep(1.0 / self.speed)

        # Phase 2: Inject 2-3 disruption events
        num_events = random.randint(2, 3)
        selected_events = random.sample(self.DISRUPTION_EVENTS, min(num_events, len(self.DISRUPTION_EVENTS)))

        for event in selected_events:
            if not _simulation_active:
                break

            step_index += 1
            step = {
                'step': step_index,
                'event': event['label'],
                'type': event['type'],
                'severity': event['severity'],
                'impact': event['impact'],
                'timestamp': time.time()
            }
            steps.append(step)

            self._broadcast(channel_layer, emergency.id, {
                'stage': 'Simulation Engine',
                'status': 'disruption',
                'event': event['label'],
                'emergency_id': emergency.id,
                'data': step
            })

            time.sleep(1.5 / self.speed)

        # Phase 3: Trigger Minimax re-planning
        if _simulation_active:
            self._broadcast(channel_layer, emergency.id, {
                'stage': 'Simulation Engine',
                'status': 'replanning',
                'event': 'Triggering Decision Engine for adversarial re-planning',
                'emergency_id': emergency.id
            })

            from ai.tasks import run_manual_minimax
            run_manual_minimax(emergency.id, depth=4)

        # Phase 4: Broadcast completion with structured data
        simulation_result = {
            'steps': steps,
            'nodes': [{'id': f'node_{i}', 'label': s['event'], 'severity': s['severity']} for i, s in enumerate(steps)],
            'edges': [{'from': f'node_{i}', 'to': f'node_{i+1}'} for i in range(len(steps)-1)],
            'statistics': {
                'total_disruptions': len(steps),
                'critical_events': sum(1 for s in steps if s['severity'] == 'critical'),
                'execution_time': step_index * (1.5 / self.speed),
                'emergency_id': emergency.id
            }
        }

        self._broadcast(channel_layer, emergency.id, {
            'stage': 'Simulation Engine',
            'status': 'completed',
            'event': 'Simulation complete',
            'emergency_id': emergency.id,
            'data': simulation_result
        })

        _simulation_active = False
        logger.info(f"[SimulationEngine] Simulation completed with {len(steps)} disruption events")

    def _broadcast(self, channel_layer, emergency_id, message):
        async_to_sync(channel_layer.group_send)('dispatch_updates', {
            'type': 'dispatch_update',
            'message': message
        })
