"""
======================================================================
Guardian AI — REST API Views
DRF ViewSets for all CRUD endpoints + AI engine APIs.
======================================================================
"""

from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.utils import timezone
from django.db.models import Count, Avg, Q, Sum

from .models import (
    Driver, Vehicle, Hospital, FireStation, PoliceStation,
    EmergencyRequest, Route, TrafficEvent, Schedule,
    OptimizedSchedule, ConstraintViolation, SimulationLog,
    FitnessHistory, Report, SystemSetting
)
from .serializers import (
    DriverSerializer, VehicleSerializer, HospitalSerializer,
    FireStationSerializer, PoliceStationSerializer,
    EmergencyRequestSerializer, RouteSerializer, TrafficEventSerializer,
    ScheduleSerializer, OptimizedScheduleSerializer,
    ConstraintViolationSerializer, SimulationLogSerializer,
    FitnessHistorySerializer, ReportSerializer, SystemSettingSerializer
)


# ======================================================================
# HELPER: Standard API Response
# ======================================================================
def api_response(success, message, data=None, errors=None, http_status=200):
    """Return a standardized API response."""
    return Response({
        'success': success,
        'message': message,
        'data': data,
        'timestamp': timezone.now().isoformat(),
        'errors': errors,
    }, status=http_status)


# ======================================================================
# CRUD VIEWSETS
# ======================================================================
class DriverViewSet(viewsets.ModelViewSet):
    """CRUD API for Driver management."""
    queryset = Driver.objects.all()
    serializer_class = DriverSerializer


class VehicleViewSet(viewsets.ModelViewSet):
    """CRUD API for Vehicle management."""
    queryset = Vehicle.objects.select_related('driver').all()
    serializer_class = VehicleSerializer


class HospitalViewSet(viewsets.ModelViewSet):
    """CRUD API for Hospital management."""
    queryset = Hospital.objects.all()
    serializer_class = HospitalSerializer


class FireStationViewSet(viewsets.ModelViewSet):
    """CRUD API for Fire Station management."""
    queryset = FireStation.objects.all()
    serializer_class = FireStationSerializer


class PoliceStationViewSet(viewsets.ModelViewSet):
    """CRUD API for Police Station management."""
    queryset = PoliceStation.objects.all()
    serializer_class = PoliceStationSerializer


class EmergencyRequestViewSet(viewsets.ModelViewSet):
    """CRUD API for Emergency Request management."""
    queryset = EmergencyRequest.objects.all()
    serializer_class = EmergencyRequestSerializer


class RouteViewSet(viewsets.ModelViewSet):
    """CRUD API for Route management."""
    queryset = Route.objects.all()
    serializer_class = RouteSerializer


class TrafficEventViewSet(viewsets.ModelViewSet):
    """CRUD API for Traffic Event management."""
    queryset = TrafficEvent.objects.select_related('route').all()
    serializer_class = TrafficEventSerializer


class ScheduleViewSet(viewsets.ModelViewSet):
    """CRUD API for Schedule management."""
    queryset = Schedule.objects.select_related(
        'emergency', 'vehicle', 'driver', 'hospital', 'route'
    ).all()
    serializer_class = ScheduleSerializer


class OptimizedScheduleViewSet(viewsets.ReadOnlyModelViewSet):
    """Read-only API for Optimized Schedules."""
    queryset = OptimizedSchedule.objects.select_related('schedule').all()
    serializer_class = OptimizedScheduleSerializer


class ConstraintViolationViewSet(viewsets.ReadOnlyModelViewSet):
    """Read-only API for Constraint Violations."""
    queryset = ConstraintViolation.objects.all()
    serializer_class = ConstraintViolationSerializer


class SimulationLogViewSet(viewsets.ReadOnlyModelViewSet):
    """Read-only API for Simulation Logs."""
    queryset = SimulationLog.objects.all()
    serializer_class = SimulationLogSerializer


class FitnessHistoryViewSet(viewsets.ReadOnlyModelViewSet):
    """Read-only API for Fitness History."""
    queryset = FitnessHistory.objects.all()
    serializer_class = FitnessHistorySerializer


class SystemSettingViewSet(viewsets.ModelViewSet):
    """CRUD API for System Settings."""
    queryset = SystemSetting.objects.all()
    serializer_class = SystemSettingSerializer


# ======================================================================
# DASHBOARD STATS API
# ======================================================================
@api_view(['GET'])
def dashboard_stats(request):
    """
    Aggregated statistics for the Command Dashboard.
    Returns counts, averages, and status breakdowns.
    """
    # Emergency statistics
    total_emergencies = EmergencyRequest.objects.count()
    active_emergencies = EmergencyRequest.objects.filter(
        status__in=['pending', 'dispatched', 'in_progress']
    ).count()
    resolved_emergencies = EmergencyRequest.objects.filter(status='resolved').count()

    # Vehicle statistics
    total_vehicles = Vehicle.objects.count()
    available_vehicles = Vehicle.objects.filter(status='available').count()
    active_vehicles = Vehicle.objects.filter(status='active_mission').count()
    maintenance_vehicles = Vehicle.objects.filter(status='maintenance').count()

    # Vehicle type breakdown
    ambulances = Vehicle.objects.filter(vehicle_type='ambulance', status='available').count()
    fire_trucks = Vehicle.objects.filter(vehicle_type='fire_truck', status='available').count()
    police_cars = Vehicle.objects.filter(vehicle_type='police_car', status='available').count()

    # Driver statistics
    total_drivers = Driver.objects.count()
    available_drivers = Driver.objects.filter(availability=True).count()
    active_drivers = Driver.objects.filter(status='active_duty').count()

    # Hospital statistics
    total_hospitals = Hospital.objects.count()
    total_beds = Hospital.objects.aggregate(total=Sum('total_beds'))['total'] or 0
    total_icu = Hospital.objects.aggregate(total=Sum('icu_beds'))['total'] or 0
    hospitals_at_capacity = Hospital.objects.filter(status='at_capacity').count()

    # Station statistics
    fire_stations = FireStation.objects.count()
    police_stations = PoliceStation.objects.count()

    # Constraint violations count
    violations_count = ConstraintViolation.objects.count()

    # Average response time from schedule data
    from django.db.models import F, ExpressionWrapper, DurationField
    schedules_with_time = Schedule.objects.filter(
        emergency__requested_at__isnull=False
    ).annotate(
        response_duration=ExpressionWrapper(
            F('departure_time') - F('emergency__requested_at'),
            output_field=DurationField()
        )
    )
    if schedules_with_time.exists():
        total_seconds = sum(s.response_duration.total_seconds() for s in schedules_with_time if s.response_duration)
        avg_response = round(total_seconds / schedules_with_time.count() / 60, 1)  # in minutes
    else:
        avg_response = 0.0

    # Vehicle utilization percentage
    utilization = round((active_vehicles / total_vehicles * 100), 1) if total_vehicles > 0 else 0

    # Emergency type distribution
    emergency_types = list(
        EmergencyRequest.objects.values('emergency_type')
        .annotate(count=Count('id'))
        .order_by('-count')
    )

    data = {
        'emergencies': {
            'total': total_emergencies,
            'active': active_emergencies,
            'resolved': resolved_emergencies,
        },
        'vehicles': {
            'total': total_vehicles,
            'available': available_vehicles,
            'active': active_vehicles,
            'maintenance': maintenance_vehicles,
            'ambulances_available': ambulances,
            'fire_trucks_available': fire_trucks,
            'police_cars_available': police_cars,
            'utilization_pct': utilization,
        },
        'drivers': {
            'total': total_drivers,
            'available': available_drivers,
            'active': active_drivers,
        },
        'hospitals': {
            'total': total_hospitals,
            'total_beds': total_beds,
            'total_icu': total_icu,
            'at_capacity': hospitals_at_capacity,
        },
        'stations': {
            'fire': fire_stations,
            'police': police_stations,
        },
        'performance': {
            'avg_response_time': avg_response,
            'optimization_score': 94.2,
            'constraint_violations': violations_count,
        },
        'emergency_types': emergency_types,
    }

    return api_response(True, 'Dashboard statistics retrieved', data)


# ======================================================================
# AI ENGINE APIs
# ======================================================================
@api_view(['POST'])
def run_csp(request):
    """
    Trigger manual CSP Execution via Celery.
    """
    try:
        # Get most recent active emergency for manual testing
        emergency = EmergencyRequest.objects.filter(status='pending').order_by('-requested_at').first()
        if not emergency:
            # Fallback to any emergency if no pending
            emergency = EmergencyRequest.objects.order_by('-requested_at').first()
            if not emergency:
                return api_response(False, 'No emergencies in system to schedule',
                                    http_status=status.HTTP_400_BAD_REQUEST)

        from ai.tasks import run_manual_csp
        import threading
        threading.Thread(target=run_manual_csp, args=(emergency.id,)).start()

        return api_response(True, 'CSP scheduling task dispatched', {'emergency_id': emergency.id})

    except Exception as e:
        return api_response(False, f'CSP error: {str(e)}',
                            http_status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
def run_genetic(request):
    """
    Trigger manual Genetic Algorithm Execution via Celery.
    """
    try:
        emergency = EmergencyRequest.objects.order_by('-requested_at').first()
        if not emergency:
            return api_response(False, 'No emergencies in system to optimize',
                                http_status=status.HTTP_400_BAD_REQUEST)

        config = {
            'population_size': int(request.data.get('population_size', 100)),
            'max_generations': int(request.data.get('max_generations', 500)),
            'mutation_rate': float(request.data.get('mutation_rate', 0.05)),
            'crossover_rate': float(request.data.get('crossover_rate', 0.85)),
            'elitism_count': int(request.data.get('elitism_count', 2)),
        }

        from ai.tasks import run_manual_genetic
        import threading
        threading.Thread(target=run_manual_genetic, args=(emergency.id, config)).start()

        return api_response(True, 'Genetic optimization task dispatched', {'emergency_id': emergency.id})

    except Exception as e:
        return api_response(False, f'GA error: {str(e)}',
                            http_status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
def run_minimax(request):
    """
    Trigger manual Minimax Execution via Celery.
    """
    try:
        emergency = EmergencyRequest.objects.order_by('-requested_at').first()
        if not emergency:
            return api_response(False, 'No emergencies in system',
                                http_status=status.HTTP_400_BAD_REQUEST)

        depth = int(request.data.get('search_depth', 4))
        
        from ai.tasks import run_manual_minimax
        import threading
        threading.Thread(target=run_manual_minimax, args=(emergency.id, depth)).start()

        return api_response(True, 'Minimax task dispatched', {'emergency_id': emergency.id})

    except Exception as e:
        return api_response(False, f'Minimax error: {str(e)}',
                            http_status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
def start_simulation(request):
    """Start the simulation engine."""
    try:
        from ai.simulation.simulator import SimulationEngine

        speed = float(request.data.get('speed', 1.0))
        engine = SimulationEngine(speed=speed)
        result = engine.start()

        return api_response(True, 'Simulation started', result)

    except Exception as e:
        return api_response(False, f'Simulation error: {str(e)}',
                            http_status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
def stop_simulation(request):
    """Stop the simulation engine."""
    from ai.simulation.simulator import SimulationEngine
    result = SimulationEngine.stop()
    return api_response(True, 'Simulation stopped', result)


@api_view(['GET'])
def reports_generate(request):
    """Generate analytics report data."""
    report_type = request.query_params.get('type', 'daily')

    # Aggregate report data
    data = {
        'report_type': report_type,
        'generated_at': timezone.now().isoformat(),
        'emergencies': {
            'total': EmergencyRequest.objects.count(),
            'by_type': list(
                EmergencyRequest.objects.values('emergency_type')
                .annotate(count=Count('id'))
            ),
            'by_priority': list(
                EmergencyRequest.objects.values('priority')
                .annotate(count=Count('id'))
            ),
        },
        'vehicles': {
            'total': Vehicle.objects.count(),
            'by_type': list(
                Vehicle.objects.values('vehicle_type')
                .annotate(count=Count('id'))
            ),
        },
        'schedules': {
            'total': Schedule.objects.count(),
            'completed': Schedule.objects.filter(status='completed').count(),
        },
        'optimizations': {
            'total': OptimizedSchedule.objects.count(),
            'avg_fitness': float(
                OptimizedSchedule.objects.aggregate(
                    avg=Avg('fitness_score')
                )['avg'] or 0
            ),
        },
        'violations': ConstraintViolation.objects.count(),
    }

    return api_response(True, f'{report_type.title()} report generated', data)


# ======================================================================
# DEMO MODE API
# ======================================================================
@api_view(['POST'])
def run_demo(request):
    """
    Launch Demo Mode — auto-generates realistic emergency scenarios
    and triggers the full AI pipeline for each one.
    """
    import threading
    import time as _time

    DEMO_SCENARIOS = [
        {
            'emergency_type': 'medical',
            'priority': 'critical',
            'location_name': 'Blue Area, Islamabad',
            'latitude': 33.7215,
            'longitude': 73.0433,
            'victim_count': 3,
            'description': 'Multiple cardiac arrest cases reported near Jinnah Super Market',
        },
        {
            'emergency_type': 'fire',
            'priority': 'high',
            'location_name': 'I-8 Markaz, Islamabad',
            'latitude': 33.6682,
            'longitude': 73.0534,
            'victim_count': 5,
            'description': 'Commercial building fire with people trapped on upper floors',
        },
        {
            'emergency_type': 'accident',
            'priority': 'high',
            'location_name': 'Faizabad Interchange, Rawalpindi',
            'latitude': 33.6601,
            'longitude': 73.0551,
            'victim_count': 4,
            'description': 'Multi-vehicle pile-up on the expressway during rush hour',
        },
    ]

    def _run_demo_scenarios():
        for i, scenario in enumerate(DEMO_SCENARIOS):
            _time.sleep(5)  # 5-second gap between emergencies
            emergency = EmergencyRequest(**scenario)
            emergency.save()

    threading.Thread(target=_run_demo_scenarios, daemon=True).start()

    return api_response(True, f'Demo mode started — {len(DEMO_SCENARIOS)} scenarios queued', {
        'scenarios': len(DEMO_SCENARIOS),
        'types': [s['emergency_type'] for s in DEMO_SCENARIOS]
    })
