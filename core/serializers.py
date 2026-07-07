"""
======================================================================
Guardian AI — DRF Serializers
All model serializers for REST API endpoints.
======================================================================
"""

from rest_framework import serializers
from .models import (
    Driver, Vehicle, Hospital, FireStation, PoliceStation,
    EmergencyRequest, Route, TrafficEvent, Schedule,
    OptimizedSchedule, ConstraintViolation, SimulationLog,
    FitnessHistory, Report, SystemSetting
)


# ---------------------------------------------------------------
# DRIVER SERIALIZER
# ---------------------------------------------------------------
class DriverSerializer(serializers.ModelSerializer):
    shift_percentage = serializers.ReadOnlyField()
    experience_tier = serializers.ReadOnlyField()

    class Meta:
        model = Driver
        fields = '__all__'


# ---------------------------------------------------------------
# VEHICLE SERIALIZER
# ---------------------------------------------------------------
class VehicleSerializer(serializers.ModelSerializer):
    fuel_status_label = serializers.ReadOnlyField()
    driver_name = serializers.CharField(source='driver.full_name', read_only=True, default=None)

    class Meta:
        model = Vehicle
        fields = '__all__'


# ---------------------------------------------------------------
# HOSPITAL SERIALIZER
# ---------------------------------------------------------------
class HospitalSerializer(serializers.ModelSerializer):
    bed_occupancy_pct = serializers.ReadOnlyField()
    icu_occupancy_pct = serializers.ReadOnlyField()
    icu_load_label = serializers.ReadOnlyField()

    class Meta:
        model = Hospital
        fields = '__all__'


# ---------------------------------------------------------------
# FIRE STATION SERIALIZER
# ---------------------------------------------------------------
class FireStationSerializer(serializers.ModelSerializer):
    class Meta:
        model = FireStation
        fields = '__all__'


# ---------------------------------------------------------------
# POLICE STATION SERIALIZER
# ---------------------------------------------------------------
class PoliceStationSerializer(serializers.ModelSerializer):
    class Meta:
        model = PoliceStation
        fields = '__all__'


# ---------------------------------------------------------------
# EMERGENCY REQUEST SERIALIZER
# ---------------------------------------------------------------
class EmergencyRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmergencyRequest
        fields = '__all__'
        read_only_fields = ['emergency_code']


# ---------------------------------------------------------------
# ROUTE SERIALIZER
# ---------------------------------------------------------------
class RouteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Route
        fields = '__all__'


# ---------------------------------------------------------------
# TRAFFIC EVENT SERIALIZER
# ---------------------------------------------------------------
class TrafficEventSerializer(serializers.ModelSerializer):
    route_name = serializers.CharField(source='route.route_name', read_only=True)
    is_active = serializers.ReadOnlyField()

    class Meta:
        model = TrafficEvent
        fields = '__all__'


# ---------------------------------------------------------------
# SCHEDULE SERIALIZER
# ---------------------------------------------------------------
class ScheduleSerializer(serializers.ModelSerializer):
    emergency_code = serializers.CharField(source='emergency.emergency_code', read_only=True)
    vehicle_code = serializers.CharField(source='vehicle.vehicle_code', read_only=True)
    driver_name = serializers.CharField(source='driver.full_name', read_only=True)
    hospital_name = serializers.CharField(source='hospital.name', read_only=True, default=None)
    route_name = serializers.CharField(source='route.route_name', read_only=True, default=None)

    class Meta:
        model = Schedule
        fields = '__all__'


# ---------------------------------------------------------------
# OPTIMIZED SCHEDULE SERIALIZER
# ---------------------------------------------------------------
class OptimizedScheduleSerializer(serializers.ModelSerializer):
    distance_improvement = serializers.ReadOnlyField()
    fuel_improvement = serializers.ReadOnlyField()

    class Meta:
        model = OptimizedSchedule
        fields = '__all__'


# ---------------------------------------------------------------
# CONSTRAINT VIOLATION SERIALIZER
# ---------------------------------------------------------------
class ConstraintViolationSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConstraintViolation
        fields = '__all__'


# ---------------------------------------------------------------
# SIMULATION LOG SERIALIZER
# ---------------------------------------------------------------
class SimulationLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = SimulationLog
        fields = '__all__'


# ---------------------------------------------------------------
# FITNESS HISTORY SERIALIZER
# ---------------------------------------------------------------
class FitnessHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = FitnessHistory
        fields = '__all__'


# ---------------------------------------------------------------
# REPORT SERIALIZER
# ---------------------------------------------------------------
class ReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Report
        fields = '__all__'


# ---------------------------------------------------------------
# SYSTEM SETTING SERIALIZER
# ---------------------------------------------------------------
class SystemSettingSerializer(serializers.ModelSerializer):
    class Meta:
        model = SystemSetting
        fields = '__all__'
