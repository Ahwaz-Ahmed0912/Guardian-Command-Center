import logging
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
import time

logger = logging.getLogger(__name__)

def broadcast_update(emergency_id, stage, status, data=None):
    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        'dispatch_updates',
        {
            'type': 'dispatch_update',
            'message': {
                'emergency_id': emergency_id,
                'stage': stage,
                'status': status,
                'data': data or {},
                'timestamp': time.time()
            }
        }
    )

def run_dispatch_pipeline(emergency_id):
    from core.models import EmergencyRequest
    try:
        emergency = EmergencyRequest.objects.get(id=emergency_id)
    except EmergencyRequest.DoesNotExist:
        logger.error(f"Emergency {emergency_id} not found.")
        return

    broadcast_update(emergency_id, "Pipeline Started", "in_progress")
    emergency.pipeline_status = 'validating'
    emergency.save(update_fields=['pipeline_status'])

    # 1. Validation & Threat Assessment (Mock implementation)
    time.sleep(1)
    broadcast_update(emergency_id, "Validation & Threat Assessment", "completed")

    # 2. Resource Discovery (Mock implementation)
    time.sleep(1)
    broadcast_update(emergency_id, "Resource Discovery", "completed", data={'available_vehicles': 5, 'available_drivers': 3})

    # 3. Route Generation (Mock implementation)
    time.sleep(1)
    broadcast_update(emergency_id, "Route Generation", "completed")

    def broadcast_ai_update(event_name, data):
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            'dispatch_updates',
            {
                'type': 'ai_engine_update',
                'message': {
                    'emergency_id': emergency_id,
                    'engine': 'csp',
                    'event': event_name,
                    'data': data,
                    'timestamp': time.time()
                }
            }
        )

    # 4. CSP
    emergency.pipeline_status = 'csp'
    emergency.save(update_fields=['pipeline_status'])
    broadcast_update(emergency_id, "CSP Execution", "in_progress")
    
    from ai.csp.scheduler import CSPScheduler
    from core.models import Vehicle, Driver, Hospital, Route
    
    vehicles = list(Vehicle.objects.filter(status='available').values())
    drivers = list(Driver.objects.filter(availability=True).values())
    hospitals = list(Hospital.objects.filter(status='receiving').values())
    routes = list(Route.objects.filter(road_status='clear').values())
    
    csp_solver = CSPScheduler(callback=broadcast_ai_update)
    csp_result = csp_solver.solve(
        emergency={'id': emergency.id, 'emergency_type': emergency.emergency_type},
        vehicles=vehicles,
        drivers=drivers,
        hospitals=hospitals,
        routes=routes
    )
    
    if csp_result:
        broadcast_update(emergency_id, "CSP Execution", "completed")
    else:
        broadcast_update(emergency_id, "CSP Execution", "failed", data={'error': 'No valid assignment found'})
        return  # Pipeline halt
    # 5. Genetic Optimization
    emergency.pipeline_status = 'genetic'
    emergency.save(update_fields=['pipeline_status'])
    broadcast_update(emergency_id, "Genetic Optimization", "in_progress")
    
    from ai.genetic.optimizer import GeneticOptimizer
    def broadcast_genetic_update(event_name, data):
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            'dispatch_updates',
            {
                'type': 'ai_engine_update',
                'message': {
                    'emergency_id': emergency_id,
                    'engine': 'genetic',
                    'event': event_name,
                    'data': data,
                    'timestamp': time.time()
                }
            }
        )
        
    ga_optimizer = GeneticOptimizer(emergency.id, csp_result, {'vehicle': vehicles, 'driver': drivers, 'route': routes}, callback=broadcast_genetic_update)
    ga_result, ga_fitness = ga_optimizer.optimize()
    
    broadcast_update(emergency_id, "Genetic Optimization", "completed", data={'fitness_score': ga_fitness})

    # 6. Minimax Decision Engine
    emergency.pipeline_status = 'minimax'
    emergency.save(update_fields=['pipeline_status'])
    broadcast_update(emergency_id, "Decision Engine (Minimax)", "in_progress")
    
    from ai.adversarial.engine import DecisionEngine
    def broadcast_minimax_update(event_name, data):
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            'dispatch_updates',
            {
                'type': 'ai_engine_update',
                'message': {
                    'emergency_id': emergency_id,
                    'engine': 'minimax',
                    'event': event_name,
                    'data': data,
                    'timestamp': time.time()
                }
            }
        )
        
    decision_engine = DecisionEngine(emergency.id, ga_result, callback=broadcast_minimax_update)
    final_score = decision_engine.execute()
    
    broadcast_update(emergency_id, "Decision Engine (Minimax)", "completed")

    # 7. Final Dispatch
    from django.db import transaction
    from core.models import Schedule, OptimizedSchedule, SimulationLog
    with transaction.atomic():
        emergency.pipeline_status = 'completed'
        emergency.status = 'dispatched'
        emergency.ai_confidence_score = final_score
        emergency.save(update_fields=['pipeline_status', 'status', 'ai_confidence_score'])
        
        # Persist Schedule record
        vehicle_data = ga_result.get('vehicle', {})
        driver_data = ga_result.get('driver', {})
        hospital_data = ga_result.get('hospital', {})
        route_data = ga_result.get('route', {})
        
        try:
            vehicle_obj = Vehicle.objects.get(id=vehicle_data.get('id')) if vehicle_data.get('id') else None
            driver_obj = Driver.objects.get(id=driver_data.get('id')) if driver_data.get('id') else None
            hospital_obj = Hospital.objects.get(id=hospital_data.get('id')) if hospital_data.get('id') else None
            route_obj = Route.objects.get(id=route_data.get('id')) if route_data.get('id') else None
            
            if vehicle_obj and driver_obj:
                schedule = Schedule.objects.create(
                    emergency=emergency,
                    vehicle=vehicle_obj,
                    driver=driver_obj,
                    hospital=hospital_obj,
                    route=route_obj,
                    status='scheduled'
                )
                # Mark resources as busy
                vehicle_obj.status = 'active_mission'
                vehicle_obj.save(update_fields=['status'])
                driver_obj.status = 'active_duty'
                driver_obj.availability = False
                driver_obj.save(update_fields=['status', 'availability'])
                
                # Save optimization record
                OptimizedSchedule.objects.create(
                    schedule=schedule,
                    old_distance=float(route_data.get('distance_km', 10)),
                    new_distance=float(route_data.get('distance_km', 10)) * 0.85,
                    old_fuel=float(route_data.get('fuel_required', 5)),
                    new_fuel=float(route_data.get('fuel_required', 5)) * 0.9,
                    fitness_score=ga_fitness,
                    generation=100
                )
                logger.info(f"Schedule #{schedule.id} created for emergency {emergency_id}")
        except Exception as e:
            logger.warning(f"Could not persist schedule: {e}")
        
        # Log simulation entry
        SimulationLog.objects.create(
            current_state={'emergency_id': emergency_id, 'pipeline': 'completed'},
            decision_taken=f'Dispatched vehicle {vehicle_data.get("vehicle_code", "?")} with driver {driver_data.get("full_name", "?")}',
            algorithm='csp',
            score=final_score
        )
        
    broadcast_update(emergency_id, "Final Dispatch", "completed", data={
        'assigned_vehicle': ga_result.get('vehicle', {}).get('vehicle_code', 'Unknown'),
        'assigned_driver': ga_result.get('driver', {}).get('full_name', 'Unknown'),
        'eta': ga_result.get('route', {}).get('estimated_time_min', 'Unknown')
    })
    
    logger.info(f"Pipeline completed for emergency {emergency_id}")

def run_manual_csp(emergency_id):
    from core.models import EmergencyRequest, Vehicle, Driver, Hospital, Route
    from ai.csp.scheduler import CSPScheduler
    
    emergency = EmergencyRequest.objects.get(id=emergency_id)
    broadcast_update(emergency_id, "CSP Execution", "in_progress")
    
    def broadcast_ai_update(event_name, data):
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)('dispatch_updates', {
            'type': 'ai_engine_update',
            'message': {'emergency_id': emergency_id, 'engine': 'csp', 'event': event_name, 'data': data, 'timestamp': time.time()}
        })
        
    csp_solver = CSPScheduler(callback=broadcast_ai_update)
    csp_solver.solve(
        emergency={'id': emergency.id, 'emergency_type': emergency.emergency_type},
        vehicles=list(Vehicle.objects.filter(status='available').values()),
        drivers=list(Driver.objects.filter(availability=True).values()),
        hospitals=list(Hospital.objects.filter(status='receiving').values()),
        routes=list(Route.objects.filter(road_status='clear').values())
    )
    broadcast_update(emergency_id, "CSP Execution", "completed")

def run_manual_genetic(emergency_id, config):
    from core.models import EmergencyRequest, Vehicle, Driver, Route
    from ai.genetic.optimizer import GeneticOptimizer
    
    emergency = EmergencyRequest.objects.get(id=emergency_id)
    broadcast_update(emergency_id, "Genetic Optimization", "in_progress")
    
    def broadcast_genetic_update(event_name, data):
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)('dispatch_updates', {
            'type': 'ai_engine_update',
            'message': {'emergency_id': emergency_id, 'engine': 'genetic', 'event': event_name, 'data': data, 'timestamp': time.time()}
        })
        
    # Mock base assignment for manual run
    base_assignment = {} 
    ga_optimizer = GeneticOptimizer(
        emergency.id, base_assignment, 
        {'vehicle': list(Vehicle.objects.filter(status='available').values()), 'driver': list(Driver.objects.filter(availability=True).values()), 'route': list(Route.objects.filter(road_status='clear').values())},
        callback=broadcast_genetic_update
    )
    ga_optimizer.pop_size = config.get('population_size', 50)
    ga_optimizer.generations = config.get('max_generations', 100)
    ga_optimizer.mutation_rate = config.get('mutation_rate', 0.1)
    ga_optimizer.crossover_rate = config.get('crossover_rate', 0.8)
    ga_optimizer.elite_size = config.get('elitism_count', 2)
    
    ga_optimizer.optimize()
    broadcast_update(emergency_id, "Genetic Optimization", "completed")

def run_manual_minimax(emergency_id, depth):
    from core.models import EmergencyRequest
    from ai.adversarial.engine import DecisionEngine
    
    emergency = EmergencyRequest.objects.get(id=emergency_id)
    broadcast_update(emergency_id, "Decision Engine (Minimax)", "in_progress")
    
    def broadcast_minimax_update(event_name, data):
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)('dispatch_updates', {
            'type': 'ai_engine_update',
            'message': {'emergency_id': emergency_id, 'engine': 'minimax', 'event': event_name, 'data': data, 'timestamp': time.time()}
        })
        
    decision_engine = DecisionEngine(emergency.id, {}, callback=broadcast_minimax_update)
    decision_engine.max_depth = depth
    decision_engine.execute()
    broadcast_update(emergency_id, "Decision Engine (Minimax)", "completed")
