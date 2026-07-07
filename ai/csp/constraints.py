"""
CSP Constraints Module
Contains functions to check constraint satisfaction for scheduling variables.
"""

def check_vehicle_available(vehicle, emergency):
    """Ensure vehicle is available and type matches."""
    if vehicle.get('status') != 'available':
        return False
    # Check type matching (simplified heuristic)
    etype = emergency.get('emergency_type', '').lower()
    vtype = vehicle.get('vehicle_type', '').lower()
    
    if etype == 'medical' and vtype != 'ambulance':
        return False
    if etype == 'fire' and vtype != 'fire_truck':
        return False
    if etype == 'police' and vtype != 'police_car':
        return False
    if etype == 'rescue' and vtype not in ('rescue_van', 'ambulance', 'fire_truck'):
        return False
        
    return True

def check_fuel_level(vehicle):
    """Vehicle must have at least 30% fuel."""
    try:
        return float(vehicle.get('fuel_level', 0)) >= 30.0
    except (ValueError, TypeError):
        return False

def check_driver_hours(driver):
    """Driver's current hours plus estimate must be <= max."""
    try:
        curr = float(driver.get('current_hours', 0))
        mx = float(driver.get('max_working_hours', 8))
        return (curr + 2.0) <= mx  # Assuming a 2-hour buffer for this assignment
    except (ValueError, TypeError):
        return False

def check_hospital_capacity(hospital):
    """Hospital must be receiving and not full."""
    status = hospital.get('status')
    if status not in ('receiving', 'available'):
        return False
    try:
        beds = int(hospital.get('total_beds', 100))
        pts = int(hospital.get('current_patients', 0))
        return pts < beds
    except (ValueError, TypeError):
        return False

def check_route_clear(route):
    """Route must not be blocked."""
    return route.get('road_status') != 'blocked'

def is_valid_assignment(variable, value, assignment, emergency):
    """
    Main constraint check function.
    Returns True if assigning `value` to `variable` is consistent with `assignment` and rules.
    """
    if variable == 'vehicle':
        if not check_vehicle_available(value, emergency):
            return False
        if not check_fuel_level(value):
            return False
        # No double assignment
        if value in assignment.values():
            return False

    elif variable == 'driver':
        if not value.get('availability', False) and value.get('status') != 'standby':
            # Note: models have availability=True and status='standby' when free
            return False
        if not check_driver_hours(value):
            return False
        # No double assignment
        if value in assignment.values():
            return False

    elif variable == 'hospital':
        # If it's not a medical emergency, maybe hospital doesn't strictly matter, 
        # but for consistency we check it anyway.
        if emergency.get('emergency_type', '').lower() == 'medical':
            if not check_hospital_capacity(value):
                return False

    elif variable == 'route':
        if not check_route_clear(value):
            return False

    # (Departure time requires no strict constraints other than domain validity)
    
    return True
