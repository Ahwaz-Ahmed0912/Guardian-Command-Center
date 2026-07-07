"""
======================================================================
Guardian AI — Custom Template Tags
======================================================================
"""

from django import template

register = template.Library()


@register.filter
def percentage(value, total):
    """Calculate percentage: {{ current|percentage:total }}"""
    try:
        return round((float(value) / float(total)) * 100, 1)
    except (ValueError, ZeroDivisionError):
        return 0


@register.filter
def status_color(status):
    """Return CSS class for a status value."""
    color_map = {
        'available': 'success',
        'active_duty': 'primary',
        'active_mission': 'warning',
        'standby': 'info',
        'off_duty': 'secondary',
        'maintenance': 'danger',
        'critical_fuel': 'danger',
        'relief_required': 'danger',
        'receiving': 'success',
        'at_capacity': 'danger',
        'closed': 'secondary',
        'pending': 'warning',
        'dispatched': 'info',
        'in_progress': 'primary',
        'resolved': 'success',
        'cancelled': 'secondary',
        'critical': 'danger',
        'high': 'warning',
        'medium': 'info',
        'low': 'success',
    }
    return color_map.get(status, 'secondary')


@register.simple_tag
def active_link(request, url_name):
    """Return 'active' if the current URL matches the given name."""
    from django.urls import resolve
    try:
        current = resolve(request.path_info).url_name
        return 'active' if current == url_name else ''
    except Exception:
        return ''
