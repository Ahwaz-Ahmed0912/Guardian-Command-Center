"""
======================================================================
Guardian AI — Database Models
AI Smart Emergency Response & Rescue Management System
======================================================================
All 15 database tables defined as Django models with complete field
specifications, relationships, constraints, and indexing.
======================================================================
"""

from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone
import uuid


# ======================================================================
# 1. DRIVER MODEL
# ======================================================================
class Driver(models.Model):
    """
    Represents an emergency vehicle driver/operator.
    Tracks availability, working hours, license, and assignment status.
    """
    STATUS_CHOICES = [
        ('active_duty', 'Active Duty'),
        ('standby', 'Standby'),
        ('off_duty', 'Off Duty'),
        ('relief_required', 'Relief Required'),
    ]

    full_name = models.CharField(max_length=150, help_text="Driver's full name")
    age = models.PositiveIntegerField(validators=[MinValueValidator(18)])
    phone = models.CharField(max_length=20, unique=True)
    license_number = models.CharField(max_length=50, unique=True)
    license_class = models.CharField(max_length=20, default='CLASS A-I',
                                     help_text="License classification e.g. CLASS A-I, CLASS B-X")
    experience_years = models.PositiveIntegerField(default=0)
    max_working_hours = models.DecimalField(max_digits=4, decimal_places=1, default=8.0)
    current_hours = models.DecimalField(max_digits=4, decimal_places=1, default=0.0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='standby')
    availability = models.BooleanField(default=True)
    latitude = models.DecimalField(max_digits=10, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=10, decimal_places=6, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['status']),
            models.Index(fields=['availability']),
        ]

    def __str__(self):
        return f"{self.full_name} ({self.license_number})"

    @property
    def shift_percentage(self):
        """Calculate shift completion percentage."""
        if self.max_working_hours == 0:
            return 0
        return round(float(self.current_hours / self.max_working_hours) * 100, 1)

    @property
    def experience_tier(self):
        """Return experience tier label based on years."""
        if self.experience_years >= 10:
            return f"Tier V ({self.experience_years:,} hrs)"
        elif self.experience_years >= 7:
            return f"Tier IV ({self.experience_years:,} hrs)"
        elif self.experience_years >= 4:
            return f"Tier III ({self.experience_years:,} hrs)"
        elif self.experience_years >= 2:
            return f"Tier II ({self.experience_years:,} hrs)"
        else:
            return f"Tier I ({self.experience_years:,} hrs)"


# ======================================================================
# 2. VEHICLE MODEL
# ======================================================================
class Vehicle(models.Model):
    """
    Represents an emergency response vehicle.
    Tracks type, fuel, capacity, location, maintenance, and driver assignment.
    """
    TYPE_CHOICES = [
        ('ambulance', 'Ambulance'),
        ('fire_truck', 'Fire Truck'),
        ('police_car', 'Police Car'),
        ('rescue_van', 'Rescue Van'),
    ]

    STATUS_CHOICES = [
        ('available', 'Available'),
        ('active_mission', 'Active Mission'),
        ('maintenance', 'Maintenance'),
        ('critical_fuel', 'Critical Fuel'),
    ]

    MAINTENANCE_CHOICES = [
        ('good', 'Good'),
        ('scheduled', 'Scheduled'),
        ('critical', 'Critical'),
    ]

    vehicle_code = models.CharField(max_length=30, unique=True,
                                    help_text="Unique vehicle identifier e.g. AEGIS-DELTA-091")
    vehicle_name = models.CharField(max_length=100)
    vehicle_type = models.CharField(max_length=30, choices=TYPE_CHOICES)
    fuel_level = models.DecimalField(max_digits=5, decimal_places=2, default=100.00,
                                     validators=[MinValueValidator(0), MaxValueValidator(100)])
    fuel_consumption_rate = models.DecimalField(max_digits=5, decimal_places=2, default=0.15,
                                                help_text="Liters per km")
    capacity = models.PositiveIntegerField(default=4, help_text="Passenger capacity")
    maximum_range = models.DecimalField(max_digits=8, decimal_places=2, default=500.00,
                                        help_text="Maximum range in km")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    maintenance_status = models.CharField(max_length=20, choices=MAINTENANCE_CHOICES, default='good')
    latitude = models.DecimalField(max_digits=10, decimal_places=6, default=33.6844)
    longitude = models.DecimalField(max_digits=10, decimal_places=6, default=73.0479)
    driver = models.ForeignKey(Driver, on_delete=models.SET_NULL, null=True, blank=True,
                               related_name='assigned_vehicle')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['vehicle_type']),
            models.Index(fields=['status']),
        ]

    def __str__(self):
        return f"{self.vehicle_code} ({self.get_vehicle_type_display()})"

    @property
    def fuel_status_label(self):
        """Return fuel status label based on level."""
        if self.fuel_level >= 70:
            return 'good'
        elif self.fuel_level >= 30:
            return 'moderate'
        else:
            return 'critical'


# ======================================================================
# 3. HOSPITAL MODEL
# ======================================================================
class Hospital(models.Model):
    """
    Represents a medical facility that can receive emergency patients.
    Tracks bed capacity, ICU capacity, and current load.
    """
    STATUS_CHOICES = [
        ('receiving', 'Receiving'),
        ('at_capacity', 'At Capacity'),
        ('closed', 'Closed'),
    ]

    name = models.CharField(max_length=150)
    district = models.CharField(max_length=100, blank=True, default='')
    latitude = models.DecimalField(max_digits=10, decimal_places=6)
    longitude = models.DecimalField(max_digits=10, decimal_places=6)
    total_beds = models.PositiveIntegerField(default=100)
    emergency_beds = models.PositiveIntegerField(default=20)
    icu_beds = models.PositiveIntegerField(default=10)
    current_patients = models.PositiveIntegerField(default=0)
    icu_patients = models.PositiveIntegerField(default=0)
    has_trauma_center = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='receiving')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

    @property
    def bed_occupancy_pct(self):
        """Calculate bed occupancy percentage."""
        if self.total_beds == 0:
            return 100
        return round((self.current_patients / self.total_beds) * 100, 1)

    @property
    def icu_occupancy_pct(self):
        """Calculate ICU occupancy percentage."""
        if self.icu_beds == 0:
            return 100
        return round((self.icu_patients / self.icu_beds) * 100, 1)

    @property
    def icu_load_label(self):
        """Return ICU load severity label."""
        pct = self.icu_occupancy_pct
        if pct >= 90:
            return 'CRITICAL'
        elif pct >= 60:
            return 'STABLE'
        else:
            return 'LOW'


# ======================================================================
# 4. FIRE STATION MODEL
# ======================================================================
class FireStation(models.Model):
    """Represents a fire department station."""
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('standby', 'Standby'),
        ('offline', 'Offline'),
    ]

    name = models.CharField(max_length=150)
    station_code = models.CharField(max_length=30, unique=True)
    latitude = models.DecimalField(max_digits=10, decimal_places=6)
    longitude = models.DecimalField(max_digits=10, decimal_places=6)
    available_vehicles = models.PositiveIntegerField(default=0)
    personnel_count = models.PositiveIntegerField(default=0)
    readiness_pct = models.DecimalField(max_digits=5, decimal_places=2, default=100.00,
                                         validators=[MinValueValidator(0), MaxValueValidator(100)])
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.station_code} — {self.name}"


# ======================================================================
# 5. POLICE STATION MODEL
# ======================================================================
class PoliceStation(models.Model):
    """Represents a police department station/precinct."""
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('standby', 'Standby'),
        ('offline', 'Offline'),
    ]

    name = models.CharField(max_length=150)
    station_code = models.CharField(max_length=30, unique=True)
    latitude = models.DecimalField(max_digits=10, decimal_places=6)
    longitude = models.DecimalField(max_digits=10, decimal_places=6)
    available_vehicles = models.PositiveIntegerField(default=0)
    personnel_count = models.PositiveIntegerField(default=0)
    readiness_pct = models.DecimalField(max_digits=5, decimal_places=2, default=100.00,
                                         validators=[MinValueValidator(0), MaxValueValidator(100)])
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.station_code} — {self.name}"


# ======================================================================
# 6. EMERGENCY REQUEST MODEL
# ======================================================================
class EmergencyRequest(models.Model):
    """
    Represents an emergency incident requiring response.
    Core entity that triggers the entire AI pipeline.
    """
    TYPE_CHOICES = [
        ('medical', 'Medical'),
        ('fire', 'Fire'),
        ('accident', 'Accident'),
        ('crime', 'Crime'),
        ('flood', 'Flood'),
        ('earthquake', 'Earthquake'),
    ]

    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('dispatched', 'Dispatched'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('cancelled', 'Cancelled'),
    ]

    PIPELINE_STATUS_CHOICES = [
        ('not_started', 'Not Started'),
        ('validating', 'Validating'),
        ('csp', 'CSP Scheduling'),
        ('genetic', 'Genetic Optimization'),
        ('minimax', 'Decision Engine'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]

    emergency_code = models.CharField(max_length=30, unique=True, blank=True)
    emergency_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    location_name = models.CharField(max_length=200)
    latitude = models.DecimalField(max_digits=10, decimal_places=6)
    longitude = models.DecimalField(max_digits=10, decimal_places=6)
    victim_count = models.PositiveIntegerField(default=1)
    description = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    pipeline_status = models.CharField(max_length=20, choices=PIPELINE_STATUS_CHOICES, default='not_started')
    ai_confidence_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    requested_at = models.DateTimeField(auto_now_add=True)
    dispatched_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-requested_at']
        indexes = [
            models.Index(fields=['status']),
            models.Index(fields=['priority']),
            models.Index(fields=['emergency_type']),
        ]

    def __str__(self):
        return f"{self.emergency_code} — {self.get_emergency_type_display()} ({self.get_priority_display()})"

    def save(self, *args, **kwargs):
        """Auto-generate emergency_code if not set."""
        is_new = self.pk is None
        if not self.emergency_code:
            # Generate code like #8829-X based on type initial
            type_initial = self.emergency_type[0].upper() if self.emergency_type else 'E'
            unique_num = uuid.uuid4().hex[:4].upper()
            self.emergency_code = f"#{unique_num}-{type_initial}"
        super().save(*args, **kwargs)

        if is_new and getattr(self, '_run_pipeline', True):
            from django.db import transaction
            from ai.tasks import run_dispatch_pipeline
            import threading
            transaction.on_commit(lambda: threading.Thread(target=run_dispatch_pipeline, args=(self.id,)).start())


# ======================================================================
# 7. ROUTE MODEL
# ======================================================================
class Route(models.Model):
    """
    Represents a route between two points in the road network.
    Used by CSP and GA for path optimization.
    """
    TRAFFIC_CHOICES = [
        ('low', 'Low'),
        ('moderate', 'Moderate'),
        ('heavy', 'Heavy'),
        ('gridlock', 'Gridlock'),
    ]

    ROAD_STATUS_CHOICES = [
        ('clear', 'Clear'),
        ('construction', 'Construction'),
        ('blocked', 'Blocked'),
        ('flooded', 'Flooded'),
    ]

    route_name = models.CharField(max_length=100)
    start_point = models.CharField(max_length=200)
    end_point = models.CharField(max_length=200)
    start_lat = models.DecimalField(max_digits=10, decimal_places=6)
    start_lng = models.DecimalField(max_digits=10, decimal_places=6)
    end_lat = models.DecimalField(max_digits=10, decimal_places=6)
    end_lng = models.DecimalField(max_digits=10, decimal_places=6)
    distance_km = models.DecimalField(max_digits=8, decimal_places=2)
    estimated_time_min = models.DecimalField(max_digits=6, decimal_places=2)
    fuel_required = models.DecimalField(max_digits=6, decimal_places=2)
    traffic_level = models.CharField(max_length=10, choices=TRAFFIC_CHOICES, default='low')
    road_status = models.CharField(max_length=15, choices=ROAD_STATUS_CHOICES, default='clear')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['route_name']

    def __str__(self):
        return f"{self.route_name}: {self.start_point} → {self.end_point}"


# ======================================================================
# 8. TRAFFIC EVENT MODEL
# ======================================================================
class TrafficEvent(models.Model):
    """
    Represents a dynamic traffic event on a route.
    Used by the Adversarial Search engine as environment changes.
    """
    SEVERITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]

    route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name='traffic_events')
    event_type = models.CharField(max_length=30, help_text="e.g. accident, construction, flood, closure")
    severity = models.CharField(max_length=10, choices=SEVERITY_CHOICES, default='medium')
    is_blocked = models.BooleanField(default=False)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.event_type} on {self.route.route_name} ({self.get_severity_display()})"

    @property
    def is_active(self):
        """Check if the event is still active (not resolved)."""
        return self.resolved_at is None


# ======================================================================
# 9. SCHEDULE MODEL
# ======================================================================
class Schedule(models.Model):
    """
    Represents an emergency response schedule generated by the CSP engine.
    Links emergency → vehicle → driver → hospital → route.
    """
    STATUS_CHOICES = [
        ('scheduled', 'Scheduled'),
        ('en_route', 'En Route'),
        ('arrived', 'Arrived'),
        ('completed', 'Completed'),
    ]

    emergency = models.ForeignKey(EmergencyRequest, on_delete=models.CASCADE,
                                  related_name='schedules')
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE,
                                related_name='schedules')
    driver = models.ForeignKey(Driver, on_delete=models.CASCADE,
                               related_name='schedules')
    hospital = models.ForeignKey(Hospital, on_delete=models.SET_NULL,
                                 null=True, blank=True, related_name='schedules')
    route = models.ForeignKey(Route, on_delete=models.SET_NULL,
                              null=True, blank=True, related_name='schedules')
    departure_time = models.DateTimeField(default=timezone.now)
    estimated_arrival = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='scheduled')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return (f"Schedule #{self.id}: {self.emergency.emergency_code} → "
                f"{self.vehicle.vehicle_code} ({self.driver.full_name})")


# ======================================================================
# 10. OPTIMIZED SCHEDULE MODEL
# ======================================================================
class OptimizedSchedule(models.Model):
    """
    Stores the result of Genetic Algorithm optimization on a schedule.
    Tracks before/after metrics and fitness score.
    """
    schedule = models.ForeignKey(Schedule, on_delete=models.CASCADE,
                                 related_name='optimizations')
    old_distance = models.DecimalField(max_digits=8, decimal_places=2)
    new_distance = models.DecimalField(max_digits=8, decimal_places=2)
    old_fuel = models.DecimalField(max_digits=6, decimal_places=2)
    new_fuel = models.DecimalField(max_digits=6, decimal_places=2)
    fitness_score = models.DecimalField(max_digits=8, decimal_places=4)
    generation = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Optimization #{self.id} (Fitness: {self.fitness_score})"

    @property
    def distance_improvement(self):
        """Calculate distance improvement percentage."""
        if self.old_distance == 0:
            return 0
        return round(((self.old_distance - self.new_distance) / self.old_distance) * 100, 2)

    @property
    def fuel_improvement(self):
        """Calculate fuel improvement percentage."""
        if self.old_fuel == 0:
            return 0
        return round(((self.old_fuel - self.new_fuel) / self.old_fuel) * 100, 2)


# ======================================================================
# 11. CONSTRAINT VIOLATION MODEL
# ======================================================================
class ConstraintViolation(models.Model):
    """
    Logs constraint violations detected by the CSP engine.
    Used for debugging and reporting.
    """
    constraint_name = models.CharField(max_length=100)
    reason = models.TextField()
    emergency = models.ForeignKey(EmergencyRequest, on_delete=models.SET_NULL,
                                  null=True, blank=True, related_name='violations')
    vehicle = models.ForeignKey(Vehicle, on_delete=models.SET_NULL,
                                null=True, blank=True, related_name='violations')
    driver = models.ForeignKey(Driver, on_delete=models.SET_NULL,
                               null=True, blank=True, related_name='violations')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Violation: {self.constraint_name}"


# ======================================================================
# 12. SIMULATION LOG MODEL
# ======================================================================
class SimulationLog(models.Model):
    """
    Logs decisions and state changes made during simulation.
    Records which algorithm made each decision.
    """
    ALGORITHM_CHOICES = [
        ('csp', 'CSP'),
        ('genetic', 'Genetic Algorithm'),
        ('minimax', 'Minimax'),
        ('alphabeta', 'Alpha-Beta Pruning'),
    ]

    current_state = models.JSONField(default=dict, help_text="Snapshot of system state at decision time")
    decision_taken = models.TextField()
    algorithm = models.CharField(max_length=30, choices=ALGORITHM_CHOICES)
    score = models.DecimalField(max_digits=8, decimal_places=4, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"[{self.get_algorithm_display()}] {self.decision_taken[:50]}"


# ======================================================================
# 13. FITNESS HISTORY MODEL
# ======================================================================
class FitnessHistory(models.Model):
    """
    Records fitness values per generation for the Genetic Algorithm.
    Used to plot Fitness vs Generation charts.
    """
    generation = models.PositiveIntegerField()
    best_fitness = models.DecimalField(max_digits=10, decimal_places=6)
    avg_fitness = models.DecimalField(max_digits=10, decimal_places=6)
    worst_fitness = models.DecimalField(max_digits=10, decimal_places=6)
    total_distance = models.DecimalField(max_digits=10, decimal_places=2)
    total_fuel = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['generation']
        verbose_name_plural = 'Fitness histories'

    def __str__(self):
        return f"Gen {self.generation}: Best={self.best_fitness}"


# ======================================================================
# 14. REPORT MODEL
# ======================================================================
class Report(models.Model):
    """Stores generated reports for download."""
    REPORT_TYPE_CHOICES = [
        ('daily', 'Daily Report'),
        ('emergency', 'Emergency Report'),
        ('driver', 'Driver Report'),
        ('vehicle', 'Vehicle Report'),
        ('optimization', 'Optimization Report'),
        ('simulation', 'Simulation Report'),
        ('constraint', 'Constraint Report'),
        ('fitness', 'Fitness Report'),
    ]

    title = models.CharField(max_length=200)
    report_type = models.CharField(max_length=20, choices=REPORT_TYPE_CHOICES)
    data = models.JSONField(default=dict)
    generated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-generated_at']

    def __str__(self):
        return f"{self.title} ({self.get_report_type_display()})"


# ======================================================================
# 15. SYSTEM SETTING MODEL
# ======================================================================
class SystemSetting(models.Model):
    """
    Key-value store for configurable system parameters.
    Allows runtime configuration of AI parameters, UI themes, etc.
    """
    key = models.CharField(max_length=100, unique=True)
    value = models.JSONField()
    description = models.TextField(blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['key']

    def __str__(self):
        return f"{self.key}: {self.value}"
