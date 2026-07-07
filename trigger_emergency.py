import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'guardian_ai.settings')
django.setup()

from core.models import EmergencyRequest

emergency = EmergencyRequest.objects.create(
    location_name="Downtown Central",
    latitude=34.0522,
    longitude=-118.2437,
    emergency_type='medical',
    description="Simulated emergency for full pipeline test",
    priority='high',
    victim_count=2
)

print(f"Created emergency {emergency.id} - {emergency.emergency_code}. Pipeline should be running via Celery.")
