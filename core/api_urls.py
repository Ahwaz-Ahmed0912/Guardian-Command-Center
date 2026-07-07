"""
======================================================================
Guardian AI — REST API URL Configuration
Maps API endpoints to DRF ViewSets and function-based views.
======================================================================
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import api_views

# ---------------------------------------------------------------
# DRF Router for CRUD ViewSets
# ---------------------------------------------------------------
router = DefaultRouter()
router.register(r'drivers', api_views.DriverViewSet)
router.register(r'vehicles', api_views.VehicleViewSet)
router.register(r'hospitals', api_views.HospitalViewSet)
router.register(r'fire-stations', api_views.FireStationViewSet)
router.register(r'police-stations', api_views.PoliceStationViewSet)
router.register(r'emergencies', api_views.EmergencyRequestViewSet)
router.register(r'routes', api_views.RouteViewSet)
router.register(r'traffic-events', api_views.TrafficEventViewSet)
router.register(r'schedules', api_views.ScheduleViewSet)
router.register(r'optimized-schedules', api_views.OptimizedScheduleViewSet)
router.register(r'violations', api_views.ConstraintViolationViewSet)
router.register(r'simulation-logs', api_views.SimulationLogViewSet)
router.register(r'fitness-history', api_views.FitnessHistoryViewSet)
router.register(r'settings', api_views.SystemSettingViewSet)

urlpatterns = [
    # CRUD endpoints via router
    path('', include(router.urls)),

    # Dashboard
    path('dashboard/stats/', api_views.dashboard_stats, name='api-dashboard-stats'),

    # AI Engine endpoints
    path('ai/run-csp/', api_views.run_csp, name='api-run-csp'),
    path('ai/run-genetic/', api_views.run_genetic, name='api-run-genetic'),
    path('ai/run-minimax/', api_views.run_minimax, name='api-run-minimax'),
    path('ai/start-simulation/', api_views.start_simulation, name='api-start-simulation'),
    path('ai/stop-simulation/', api_views.stop_simulation, name='api-stop-simulation'),
    path('ai/run-demo/', api_views.run_demo, name='api-run-demo'),

    # Reports
    path('reports/generate/', api_views.reports_generate, name='api-reports-generate'),
]
