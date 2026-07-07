"""
======================================================================
Guardian AI — Page Views
Renders HTML templates for all 13 pages.
======================================================================
"""

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods


# ---------------------------------------------------------------
# LOGIN PAGE
# ---------------------------------------------------------------
def login_view(request):
    """Render login page and handle authentication."""
    error = None
    if request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            error = 'Invalid credentials. Access denied.'

    # If already authenticated, redirect to dashboard
    if request.user.is_authenticated:
        return redirect('dashboard')

    return render(request, 'pages/login.html', {'error': error})


def logout_view(request):
    """Log out and redirect to login."""
    logout(request)
    return redirect('login')


# ---------------------------------------------------------------
# DASHBOARD
# ---------------------------------------------------------------
@login_required
def dashboard_view(request):
    """Render the main Command Dashboard."""
    return render(request, 'pages/dashboard.html')


# ---------------------------------------------------------------
# EMERGENCY CENTER
# ---------------------------------------------------------------
@login_required
def emergencies_view(request):
    """Render the Emergency Center page."""
    return render(request, 'pages/emergencies.html')


# ---------------------------------------------------------------
# VEHICLE MANAGEMENT
# ---------------------------------------------------------------
@login_required
def vehicles_view(request):
    """Render the Vehicle Management page."""
    return render(request, 'pages/vehicles.html')


# ---------------------------------------------------------------
# DRIVER MANAGEMENT
# ---------------------------------------------------------------
@login_required
def drivers_view(request):
    """Render the Driver Management page."""
    return render(request, 'pages/drivers.html')


# ---------------------------------------------------------------
# HOSPITAL MANAGEMENT
# ---------------------------------------------------------------
@login_required
def hospitals_view(request):
    """Render the Hospital Management page."""
    return render(request, 'pages/hospitals.html')


# ---------------------------------------------------------------
# FIRE & POLICE STATIONS
# ---------------------------------------------------------------
@login_required
def stations_view(request):
    """Render the Fire & Police Stations page."""
    return render(request, 'pages/stations.html')


# ---------------------------------------------------------------
# TRAFFIC & ROUTE CONTROL
# ---------------------------------------------------------------
@login_required
def routes_view(request):
    """Render the Traffic & Route Control page."""
    return render(request, 'pages/routes.html')


# ---------------------------------------------------------------
# AI SCHEDULING (CSP)
# ---------------------------------------------------------------
@login_required
def scheduling_view(request):
    """Render the AI Scheduling / CSP page."""
    return render(request, 'pages/scheduling.html')


# ---------------------------------------------------------------
# GENETIC OPTIMIZATION
# ---------------------------------------------------------------
@login_required
def genetic_view(request):
    """Render the Genetic Optimization page."""
    return render(request, 'pages/genetic.html')


# ---------------------------------------------------------------
# AI DECISION ENGINE (ADVERSARIAL SEARCH)
# ---------------------------------------------------------------
@login_required
def adversarial_view(request):
    """Render the AI Decision Engine page."""
    return render(request, 'pages/adversarial.html')


# ---------------------------------------------------------------
# ANALYTICS & REPORTS
# ---------------------------------------------------------------
@login_required
def analytics_view(request):
    """Render the Analytics & Reports page."""
    return render(request, 'pages/analytics.html')


# ---------------------------------------------------------------
# SYSTEM SETTINGS
# ---------------------------------------------------------------
@login_required
def settings_view(request):
    """Render the System Settings page."""
    return render(request, 'pages/settings.html')
