"""
======================================================================
Guardian AI — Django Admin Configuration
======================================================================
"""

from django.contrib import admin
from .models import (
    Driver, Vehicle, Hospital, FireStation, PoliceStation,
    EmergencyRequest, Route, TrafficEvent, Schedule,
    OptimizedSchedule, ConstraintViolation, SimulationLog,
    FitnessHistory, Report, SystemSetting
)


# ---------------------------------------------------------------
# ADMIN SITE CONFIGURATION
# ---------------------------------------------------------------
admin.site.site_header = 'Guardian AI — Command Center Admin'
admin.site.site_title = 'Guardian AI Admin'
admin.site.index_title = 'System Management'


# ---------------------------------------------------------------
# MODEL ADMINS
# ---------------------------------------------------------------
@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'license_number', 'license_class', 'status', 'availability', 'current_hours')
    list_filter = ('status', 'availability', 'license_class')
    search_fields = ('full_name', 'license_number', 'phone')


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('vehicle_code', 'vehicle_name', 'vehicle_type', 'fuel_level', 'status', 'driver')
    list_filter = ('vehicle_type', 'status', 'maintenance_status')
    search_fields = ('vehicle_code', 'vehicle_name')


@admin.register(Hospital)
class HospitalAdmin(admin.ModelAdmin):
    list_display = ('name', 'district', 'total_beds', 'current_patients', 'icu_beds', 'icu_patients', 'status')
    list_filter = ('status', 'has_trauma_center')
    search_fields = ('name', 'district')


@admin.register(FireStation)
class FireStationAdmin(admin.ModelAdmin):
    list_display = ('station_code', 'name', 'available_vehicles', 'personnel_count', 'readiness_pct', 'status')
    list_filter = ('status',)
    search_fields = ('name', 'station_code')


@admin.register(PoliceStation)
class PoliceStationAdmin(admin.ModelAdmin):
    list_display = ('station_code', 'name', 'available_vehicles', 'personnel_count', 'readiness_pct', 'status')
    list_filter = ('status',)
    search_fields = ('name', 'station_code')


@admin.register(EmergencyRequest)
class EmergencyRequestAdmin(admin.ModelAdmin):
    list_display = ('emergency_code', 'emergency_type', 'priority', 'location_name', 'status', 'requested_at')
    list_filter = ('emergency_type', 'priority', 'status')
    search_fields = ('emergency_code', 'location_name', 'description')


@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ('route_name', 'start_point', 'end_point', 'distance_km', 'traffic_level', 'road_status')
    list_filter = ('traffic_level', 'road_status')
    search_fields = ('route_name', 'start_point', 'end_point')


@admin.register(TrafficEvent)
class TrafficEventAdmin(admin.ModelAdmin):
    list_display = ('event_type', 'route', 'severity', 'is_blocked', 'created_at', 'resolved_at')
    list_filter = ('severity', 'is_blocked', 'event_type')


@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ('id', 'emergency', 'vehicle', 'driver', 'hospital', 'status', 'departure_time')
    list_filter = ('status',)


@admin.register(OptimizedSchedule)
class OptimizedScheduleAdmin(admin.ModelAdmin):
    list_display = ('id', 'schedule', 'fitness_score', 'generation', 'old_distance', 'new_distance')


@admin.register(ConstraintViolation)
class ConstraintViolationAdmin(admin.ModelAdmin):
    list_display = ('constraint_name', 'emergency', 'vehicle', 'driver', 'created_at')
    list_filter = ('constraint_name',)


@admin.register(SimulationLog)
class SimulationLogAdmin(admin.ModelAdmin):
    list_display = ('algorithm', 'decision_taken', 'score', 'created_at')
    list_filter = ('algorithm',)


@admin.register(FitnessHistory)
class FitnessHistoryAdmin(admin.ModelAdmin):
    list_display = ('generation', 'best_fitness', 'avg_fitness', 'worst_fitness')


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('title', 'report_type', 'generated_at')
    list_filter = ('report_type',)


@admin.register(SystemSetting)
class SystemSettingAdmin(admin.ModelAdmin):
    list_display = ('key', 'value', 'updated_at')
    search_fields = ('key',)
