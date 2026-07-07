"""
======================================================================
Guardian AI — Database Seed Command
Populates the database with realistic sample data for demonstration.
Usage: python manage.py seed_db
======================================================================
"""

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import (
    Driver, Vehicle, Hospital, FireStation, PoliceStation,
    EmergencyRequest, Route, TrafficEvent, SystemSetting
)


class Command(BaseCommand):
    help = 'Seed the database with sample data for Guardian AI'

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING('[*] Seeding Guardian AI database...'))

        self._create_superuser()
        self._create_drivers()
        self._create_vehicles()
        self._create_hospitals()
        self._create_fire_stations()
        self._create_police_stations()
        self._create_routes()
        self._create_emergencies()
        self._create_traffic_events()
        self._create_system_settings()

        self.stdout.write(self.style.SUCCESS('[OK] Database seeded successfully!'))

    # ---------------------------------------------------------------
    # SUPERUSER
    # ---------------------------------------------------------------
    def _create_superuser(self):
        if not User.objects.filter(username='commander').exists():
            User.objects.create_superuser(
                username='commander',
                email='commander@guardian.ai',
                password='guardian2026',
                first_name='System',
                last_name='Commander'
            )
            self.stdout.write(self.style.SUCCESS('  [+] Superuser created (commander / guardian2026)'))
        else:
            self.stdout.write('  [-] Superuser already exists')

    # ---------------------------------------------------------------
    # DRIVERS
    # ---------------------------------------------------------------
    def _create_drivers(self):
        drivers_data = [
            {'full_name': 'Marcus Vance', 'age': 34, 'phone': '+1-555-0101',
             'license_number': 'DL-8829-MV', 'license_class': 'CLASS A-I',
             'experience_years': 12, 'max_working_hours': 8.0, 'current_hours': 6.2,
             'status': 'active_duty', 'availability': False,
             'latitude': 33.6844, 'longitude': 73.0479},
            {'full_name': 'Sienna Blake', 'age': 29, 'phone': '+1-555-0102',
             'license_number': 'DL-4102-SB', 'license_class': 'CLASS B-X',
             'experience_years': 7, 'max_working_hours': 8.0, 'current_hours': 7.4,
             'status': 'relief_required', 'availability': False,
             'latitude': 33.7000, 'longitude': 73.0500},
            {'full_name': 'Elias Thorne', 'age': 41, 'phone': '+1-555-0103',
             'license_number': 'DL-1290-ET', 'license_class': 'CLASS A-I',
             'experience_years': 15, 'max_working_hours': 8.0, 'current_hours': 1.2,
             'status': 'standby', 'availability': True,
             'latitude': 33.6900, 'longitude': 73.0300},
            {'full_name': 'Leo Sterling', 'age': 38, 'phone': '+1-555-0104',
             'license_number': 'DL-0091-LS', 'license_class': 'CLASS A-I',
             'experience_years': 10, 'max_working_hours': 8.0, 'current_hours': 0.0,
             'status': 'off_duty', 'availability': False,
             'latitude': 33.6700, 'longitude': 73.0600},
            {'full_name': 'Ava Montgomery', 'age': 32, 'phone': '+1-555-0105',
             'license_number': 'DL-0021-AM', 'license_class': 'CLASS A-I',
             'experience_years': 8, 'max_working_hours': 8.0, 'current_hours': 4.5,
             'status': 'active_duty', 'availability': False,
             'latitude': 34.0522, 'longitude': -118.2437},
            {'full_name': 'Derek Chen', 'age': 27, 'phone': '+1-555-0106',
             'license_number': 'DL-0045-DC', 'license_class': 'CLASS B-X',
             'experience_years': 3, 'max_working_hours': 8.0, 'current_hours': 7.8,
             'status': 'active_duty', 'availability': False,
             'latitude': 40.7128, 'longitude': -74.0060},
            {'full_name': 'Jordan Smith', 'age': 45, 'phone': '+1-555-0107',
             'license_number': 'DL-0108-JS', 'license_class': 'CLASS A-I',
             'experience_years': 20, 'max_working_hours': 8.0, 'current_hours': 0.0,
             'status': 'standby', 'availability': True,
             'latitude': 33.6850, 'longitude': 73.0450},
            {'full_name': 'Natasha Romero', 'age': 31, 'phone': '+1-555-0108',
             'license_number': 'DL-0077-NR', 'license_class': 'CLASS A-I',
             'experience_years': 9, 'max_working_hours': 8.0, 'current_hours': 3.0,
             'status': 'active_duty', 'availability': False,
             'latitude': 33.6920, 'longitude': 73.0380},
            {'full_name': 'Kai Watanabe', 'age': 36, 'phone': '+1-555-0109',
             'license_number': 'DL-0033-KW', 'license_class': 'CLASS B-X',
             'experience_years': 6, 'max_working_hours': 8.0, 'current_hours': 5.5,
             'status': 'active_duty', 'availability': False,
             'latitude': 33.7050, 'longitude': 73.0550},
            {'full_name': 'Priya Sharma', 'age': 28, 'phone': '+1-555-0110',
             'license_number': 'DL-0055-PS', 'license_class': 'CLASS A-I',
             'experience_years': 4, 'max_working_hours': 8.0, 'current_hours': 0.0,
             'status': 'standby', 'availability': True,
             'latitude': 33.6800, 'longitude': 73.0420},
        ]

        created = 0
        for data in drivers_data:
            _, was_created = Driver.objects.get_or_create(
                license_number=data['license_number'], defaults=data
            )
            if was_created:
                created += 1
        self.stdout.write(f'  [+] Drivers: {created} created')

    # ---------------------------------------------------------------
    # VEHICLES
    # ---------------------------------------------------------------
    def _create_vehicles(self):
        vehicles_data = [
            {'vehicle_code': 'AEGIS-DELTA-091', 'vehicle_name': 'Armored Response SUV',
             'vehicle_type': 'police_car', 'fuel_level': 82, 'capacity': 5,
             'maximum_range': 600, 'status': 'available',
             'latitude': 34.0522, 'longitude': -118.2437},
            {'vehicle_code': 'AEGIS-MED-224', 'vehicle_name': 'Rapid Response Ambulance',
             'vehicle_type': 'ambulance', 'fuel_level': 45, 'capacity': 4,
             'maximum_range': 400, 'status': 'active_mission',
             'latitude': 40.7128, 'longitude': -74.0060},
            {'vehicle_code': 'AEGIS-INT-003', 'vehicle_name': 'Interceptor Unit',
             'vehicle_type': 'police_car', 'fuel_level': 12, 'capacity': 4,
             'maximum_range': 500, 'status': 'critical_fuel',
             'latitude': 51.5074, 'longitude': -0.1278},
            {'vehicle_code': 'AEGIS-HVY-102', 'vehicle_name': 'Heavy Transport',
             'vehicle_type': 'rescue_van', 'fuel_level': 98, 'capacity': 12,
             'maximum_range': 350, 'status': 'maintenance',
             'latitude': 33.6844, 'longitude': 73.0479},
            {'vehicle_code': 'AEGIS-FIR-501', 'vehicle_name': 'Fire Engine Alpha',
             'vehicle_type': 'fire_truck', 'fuel_level': 91, 'capacity': 6,
             'maximum_range': 300, 'status': 'available',
             'latitude': 33.6900, 'longitude': 73.0350},
            {'vehicle_code': 'AEGIS-FIR-502', 'vehicle_name': 'Fire Engine Bravo',
             'vehicle_type': 'fire_truck', 'fuel_level': 75, 'capacity': 6,
             'maximum_range': 300, 'status': 'available',
             'latitude': 33.7100, 'longitude': 73.0600},
            {'vehicle_code': 'AEGIS-MED-330', 'vehicle_name': 'Critical Care Ambulance',
             'vehicle_type': 'ambulance', 'fuel_level': 88, 'capacity': 3,
             'maximum_range': 450, 'status': 'available',
             'latitude': 33.6950, 'longitude': 73.0400},
            {'vehicle_code': 'AEGIS-MED-331', 'vehicle_name': 'Paramedic Unit',
             'vehicle_type': 'ambulance', 'fuel_level': 64, 'capacity': 4,
             'maximum_range': 400, 'status': 'active_mission',
             'latitude': 33.7020, 'longitude': 73.0520},
            {'vehicle_code': 'AEGIS-POL-700', 'vehicle_name': 'Patrol Cruiser',
             'vehicle_type': 'police_car', 'fuel_level': 55, 'capacity': 4,
             'maximum_range': 550, 'status': 'available',
             'latitude': 33.6870, 'longitude': 73.0460},
            {'vehicle_code': 'AEGIS-POL-701', 'vehicle_name': 'Tactical Response',
             'vehicle_type': 'police_car', 'fuel_level': 93, 'capacity': 6,
             'maximum_range': 500, 'status': 'available',
             'latitude': 33.6830, 'longitude': 73.0380},
            {'vehicle_code': 'AEGIS-RES-400', 'vehicle_name': 'Search & Rescue Van',
             'vehicle_type': 'rescue_van', 'fuel_level': 71, 'capacity': 8,
             'maximum_range': 350, 'status': 'available',
             'latitude': 33.6980, 'longitude': 73.0500},
            {'vehicle_code': 'AEGIS-FIR-503', 'vehicle_name': 'Hazmat Response',
             'vehicle_type': 'fire_truck', 'fuel_level': 85, 'capacity': 4,
             'maximum_range': 250, 'status': 'available',
             'latitude': 33.7050, 'longitude': 73.0550},
            {'vehicle_code': 'AEGIS-MED-332', 'vehicle_name': 'Mobile ICU',
             'vehicle_type': 'ambulance', 'fuel_level': 79, 'capacity': 2,
             'maximum_range': 380, 'status': 'available',
             'latitude': 33.6890, 'longitude': 73.0430},
            {'vehicle_code': 'AEGIS-RES-401', 'vehicle_name': 'Water Rescue Unit',
             'vehicle_type': 'rescue_van', 'fuel_level': 66, 'capacity': 6,
             'maximum_range': 300, 'status': 'available',
             'latitude': 33.6760, 'longitude': 73.0510},
            {'vehicle_code': 'AEGIS-POL-702', 'vehicle_name': 'K-9 Unit',
             'vehicle_type': 'police_car', 'fuel_level': 90, 'capacity': 3,
             'maximum_range': 500, 'status': 'available',
             'latitude': 33.6940, 'longitude': 73.0470},
        ]

        # Assign drivers to some vehicles
        drivers = list(Driver.objects.all())
        created = 0
        for i, data in enumerate(vehicles_data):
            vehicle, was_created = Vehicle.objects.get_or_create(
                vehicle_code=data['vehicle_code'], defaults=data
            )
            if was_created:
                created += 1
                # Assign a driver if available
                if i < len(drivers) and drivers[i].availability is False:
                    vehicle.driver = drivers[i]
                    vehicle.save()
        self.stdout.write(f'  [+] Vehicles: {created} created')

    # ---------------------------------------------------------------
    # HOSPITALS
    # ---------------------------------------------------------------
    def _create_hospitals(self):
        hospitals_data = [
            {'name': 'St. Jude Regional', 'district': 'District 01 - Level 1 Trauma',
             'latitude': 33.6900, 'longitude': 73.0400, 'total_beds': 520,
             'emergency_beds': 60, 'icu_beds': 50, 'current_patients': 520,
             'icu_patients': 48, 'has_trauma_center': True, 'status': 'at_capacity'},
            {'name': 'Northside Medical', 'district': 'District 04 - Specialist Center',
             'latitude': 33.7100, 'longitude': 73.0600, 'total_beds': 400,
             'emergency_beds': 50, 'icu_beds': 40, 'current_patients': 248,
             'icu_patients': 18, 'has_trauma_center': False, 'status': 'receiving'},
            {'name': 'Unity Health Annex', 'district': 'District 09 - Community Care',
             'latitude': 33.6700, 'longitude': 73.0200, 'total_beds': 300,
             'emergency_beds': 30, 'icu_beds': 20, 'current_patients': 84,
             'icu_patients': 3, 'has_trauma_center': False, 'status': 'receiving'},
            {'name': 'Central Emergency Hospital', 'district': 'District 02 - Downtown',
             'latitude': 33.6950, 'longitude': 73.0500, 'total_beds': 600,
             'emergency_beds': 80, 'icu_beds': 60, 'current_patients': 420,
             'icu_patients': 35, 'has_trauma_center': True, 'status': 'receiving'},
            {'name': 'Metro General', 'district': 'District 06 - North Sector',
             'latitude': 33.7200, 'longitude': 73.0450, 'total_beds': 350,
             'emergency_beds': 40, 'icu_beds': 25, 'current_patients': 180,
             'icu_patients': 12, 'has_trauma_center': False, 'status': 'receiving'},
        ]

        created = 0
        for data in hospitals_data:
            _, was_created = Hospital.objects.get_or_create(
                name=data['name'], defaults=data
            )
            if was_created:
                created += 1
        self.stdout.write(f'  [+] Hospitals: {created} created')

    # ---------------------------------------------------------------
    # FIRE STATIONS
    # ---------------------------------------------------------------
    def _create_fire_stations(self):
        stations_data = [
            {'name': 'Downtown Rescue', 'station_code': 'FIRE STATION 08',
             'latitude': 33.6880, 'longitude': 73.0420, 'available_vehicles': 12,
             'personnel_count': 4, 'readiness_pct': 98, 'status': 'active'},
            {'name': 'Port Authority', 'station_code': 'FIRE STATION 21',
             'latitude': 33.6750, 'longitude': 73.0350, 'available_vehicles': 3,
             'personnel_count': 8, 'readiness_pct': 89, 'status': 'active'},
            {'name': 'North Hills Station', 'station_code': 'FIRE STATION 15',
             'latitude': 33.7150, 'longitude': 73.0550, 'available_vehicles': 6,
             'personnel_count': 12, 'readiness_pct': 95, 'status': 'active'},
        ]

        created = 0
        for data in stations_data:
            _, was_created = FireStation.objects.get_or_create(
                station_code=data['station_code'], defaults=data
            )
            if was_created:
                created += 1
        self.stdout.write(f'  [+] Fire Stations: {created} created')

    # ---------------------------------------------------------------
    # POLICE STATIONS
    # ---------------------------------------------------------------
    def _create_police_stations(self):
        stations_data = [
            {'name': 'East Side Command', 'station_code': 'POLICE PRECINCT 12',
             'latitude': 33.7000, 'longitude': 73.0600, 'available_vehicles': 28,
             'personnel_count': 1, 'readiness_pct': 64, 'status': 'active'},
            {'name': 'North Gate Hub', 'station_code': 'POLICE PRECINCT 04',
             'latitude': 33.7200, 'longitude': 73.0400, 'available_vehicles': 15,
             'personnel_count': 6, 'readiness_pct': 100, 'status': 'standby'},
            {'name': 'Metro HQ', 'station_code': 'POLICE PRECINCT 01',
             'latitude': 33.6860, 'longitude': 73.0480, 'available_vehicles': 20,
             'personnel_count': 30, 'readiness_pct': 92, 'status': 'active'},
        ]

        created = 0
        for data in stations_data:
            _, was_created = PoliceStation.objects.get_or_create(
                station_code=data['station_code'], defaults=data
            )
            if was_created:
                created += 1
        self.stdout.write(f'  [+] Police Stations: {created} created')

    # ---------------------------------------------------------------
    # ROUTES
    # ---------------------------------------------------------------
    def _create_routes(self):
        routes_data = [
            {'route_name': 'R-01 Highway North', 'start_point': 'Central Command',
             'end_point': 'North Sector Hospital', 'start_lat': 33.6844, 'start_lng': 73.0479,
             'end_lat': 33.7200, 'end_lng': 73.0450, 'distance_km': 8.5,
             'estimated_time_min': 12, 'fuel_required': 1.28, 'traffic_level': 'low'},
            {'route_name': 'R-02 Downtown Express', 'start_point': 'Fire Station 08',
             'end_point': 'St. Jude Regional', 'start_lat': 33.6880, 'start_lng': 73.0420,
             'end_lat': 33.6900, 'end_lng': 73.0400, 'distance_km': 1.2,
             'estimated_time_min': 4, 'fuel_required': 0.18, 'traffic_level': 'moderate'},
            {'route_name': 'R-03 East Corridor', 'start_point': 'Police Precinct 12',
             'end_point': 'Northside Medical', 'start_lat': 33.7000, 'start_lng': 73.0600,
             'end_lat': 33.7100, 'end_lng': 73.0600, 'distance_km': 4.8,
             'estimated_time_min': 8, 'fuel_required': 0.72, 'traffic_level': 'low'},
            {'route_name': 'R-04 Riverside Drive', 'start_point': 'Port Authority',
             'end_point': 'Unity Health Annex', 'start_lat': 33.6750, 'start_lng': 73.0350,
             'end_lat': 33.6700, 'end_lng': 73.0200, 'distance_km': 8.3,
             'estimated_time_min': 15, 'fuel_required': 1.25, 'traffic_level': 'heavy'},
            {'route_name': 'R-05 Central Loop', 'start_point': 'Metro HQ',
             'end_point': 'Central Emergency Hospital', 'start_lat': 33.6860, 'start_lng': 73.0480,
             'end_lat': 33.6950, 'end_lng': 73.0500, 'distance_km': 3.2,
             'estimated_time_min': 6, 'fuel_required': 0.48, 'traffic_level': 'moderate'},
            {'route_name': 'R-06 North Express', 'start_point': 'North Gate Hub',
             'end_point': 'Metro General', 'start_lat': 33.7200, 'start_lng': 73.0400,
             'end_lat': 33.7200, 'end_lng': 73.0450, 'distance_km': 2.1,
             'estimated_time_min': 5, 'fuel_required': 0.32, 'traffic_level': 'low'},
            {'route_name': 'R-07 Industrial Bypass', 'start_point': 'Fire Station 15',
             'end_point': 'Port Authority', 'start_lat': 33.7150, 'start_lng': 73.0550,
             'end_lat': 33.6750, 'end_lng': 73.0350, 'distance_km': 12.5,
             'estimated_time_min': 20, 'fuel_required': 1.88, 'traffic_level': 'low'},
            {'route_name': 'R-08 Sunset Boulevard', 'start_point': 'Downtown Rescue',
             'end_point': 'Metro General', 'start_lat': 33.6880, 'start_lng': 73.0420,
             'end_lat': 33.7200, 'end_lng': 73.0450, 'distance_km': 6.7,
             'estimated_time_min': 11, 'fuel_required': 1.01, 'traffic_level': 'moderate'},
            {'route_name': 'R-09 Harbor Road', 'start_point': 'Port Authority',
             'end_point': 'Central Emergency Hospital', 'start_lat': 33.6750, 'start_lng': 73.0350,
             'end_lat': 33.6950, 'end_lng': 73.0500, 'distance_km': 5.5,
             'estimated_time_min': 9, 'fuel_required': 0.83, 'traffic_level': 'heavy'},
            {'route_name': 'R-10 Airport Link', 'start_point': 'North Hills Station',
             'end_point': 'Northside Medical', 'start_lat': 33.7150, 'start_lng': 73.0550,
             'end_lat': 33.7100, 'end_lng': 73.0600, 'distance_km': 3.8,
             'estimated_time_min': 7, 'fuel_required': 0.57, 'traffic_level': 'low'},
        ]

        created = 0
        for data in routes_data:
            _, was_created = Route.objects.get_or_create(
                route_name=data['route_name'], defaults=data
            )
            if was_created:
                created += 1
        self.stdout.write(f'  [+] Routes: {created} created')

    # ---------------------------------------------------------------
    # EMERGENCIES
    # ---------------------------------------------------------------
    def _create_emergencies(self):
        emergencies_data = [
            {'emergency_code': '#8829-X', 'emergency_type': 'accident',
             'priority': 'critical', 'location_name': 'Sector 7G - Hwy 101',
             'latitude': 33.6950, 'longitude': 73.0520, 'victim_count': 4,
             'description': 'Multi-Vehicle Collision on highway. Multiple injuries reported.',
             'status': 'pending'},
            {'emergency_code': '#8831-C', 'emergency_type': 'medical',
             'priority': 'high', 'location_name': 'Blue Ridge Heights',
             'latitude': 33.7050, 'longitude': 73.0400, 'victim_count': 1,
             'description': 'Cardiac Emergency. Patient in critical condition.',
             'status': 'pending'},
            {'emergency_code': '#8834-A', 'emergency_type': 'fire',
             'priority': 'high', 'location_name': 'Industrial Plaza',
             'latitude': 33.6800, 'longitude': 73.0300, 'victim_count': 0,
             'description': 'Structure Fire in warehouse district. Spreading risk.',
             'status': 'pending'},
            {'emergency_code': '#8840-F', 'emergency_type': 'flood',
             'priority': 'medium', 'location_name': 'Market Street Underpass',
             'latitude': 33.6870, 'longitude': 73.0550, 'victim_count': 2,
             'description': 'Severe Flood Warning. Water depth 8 inches.',
             'status': 'dispatched'},
            {'emergency_code': '#8845-M', 'emergency_type': 'medical',
             'priority': 'medium', 'location_name': 'Greenfield Apartments',
             'latitude': 33.7100, 'longitude': 73.0480, 'victim_count': 1,
             'description': 'Elderly patient fall. Possible fracture.',
             'status': 'in_progress'},
            {'emergency_code': '#8850-C', 'emergency_type': 'crime',
             'priority': 'high', 'location_name': 'Downtown Mall',
             'latitude': 33.6920, 'longitude': 73.0460, 'victim_count': 0,
             'description': 'Armed robbery in progress. Suspects on scene.',
             'status': 'dispatched'},
            {'emergency_code': '#8855-A', 'emergency_type': 'accident',
             'priority': 'low', 'location_name': 'Oak Avenue',
             'latitude': 33.6780, 'longitude': 73.0390, 'victim_count': 1,
             'description': 'Minor vehicle collision. No serious injuries.',
             'status': 'resolved'},
            {'emergency_code': '#8860-E', 'emergency_type': 'earthquake',
             'priority': 'critical', 'location_name': 'Sector 42 Industrial',
             'latitude': 33.7000, 'longitude': 73.0350, 'victim_count': 12,
             'description': 'Building collapse after tremor. Multiple trapped.',
             'status': 'pending'},
        ]

        created = 0
        for data in emergencies_data:
            _, was_created = EmergencyRequest.objects.get_or_create(
                emergency_code=data['emergency_code'], defaults=data
            )
            if was_created:
                created += 1
        self.stdout.write(f'  [+] Emergencies: {created} created')

    # ---------------------------------------------------------------
    # TRAFFIC EVENTS
    # ---------------------------------------------------------------
    def _create_traffic_events(self):
        routes = Route.objects.all()
        if not routes.exists():
            return

        events_data = [
            {'route': routes[3], 'event_type': 'accident', 'severity': 'critical',
             'is_blocked': False, 'description': 'Multi-Vehicle Accident on I-280 Northbound, Exit 12. 3 lanes blocked.'},
            {'route': routes[3], 'event_type': 'flood', 'severity': 'high',
             'is_blocked': True, 'description': 'Severe Flood Warning. Market Street Underpass submerged.'},
            {'route': routes[7], 'event_type': 'construction', 'severity': 'low',
             'is_blocked': False, 'description': 'Road construction on Sunset Blvd. One lane closed.'},
        ]

        created = 0
        for data in events_data:
            TrafficEvent.objects.create(**data)
            created += 1
        self.stdout.write(f'  [+] Traffic Events: {created} created')

    # ---------------------------------------------------------------
    # SYSTEM SETTINGS
    # ---------------------------------------------------------------
    def _create_system_settings(self):
        settings_data = [
            {'key': 'mutation_rate', 'value': 0.024,
             'description': 'Controls the probability of heuristic deviations during route generation.'},
            {'key': 'search_depth', 'value': 48,
             'description': 'Maximum computational branches for predictive risk assessment.'},
            {'key': 'population_size', 'value': 100,
             'description': 'Number of chromosomes in each generation.'},
            {'key': 'crossover_rate', 'value': 0.85,
             'description': 'Probability of crossover between parent chromosomes.'},
            {'key': 'elitism_count', 'value': 2,
             'description': 'Number of best chromosomes carried to next generation.'},
            {'key': 'simulation_speed', 'value': 1.0,
             'description': 'Simulation time multiplier.'},
            {'key': 'map_theme', 'value': 'midnight_cyber',
             'description': 'Active map theme identifier.'},
            {'key': 'neural_pruning', 'value': True,
             'description': 'Auto-discard low-confidence paths.'},
            {'key': 'feedback_learning', 'value': False,
             'description': 'Integrate manual overrides into model.'},
        ]

        created = 0
        for data in settings_data:
            _, was_created = SystemSetting.objects.get_or_create(
                key=data['key'], defaults=data
            )
            if was_created:
                created += 1
        self.stdout.write(f'  [+] System Settings: {created} created')
