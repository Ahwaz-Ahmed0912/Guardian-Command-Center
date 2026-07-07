"""
======================================================================
Guardian AI — Page URL Configuration
Maps URL paths to template views.
======================================================================
"""

from django.urls import path
from . import views

urlpatterns = [
    # Authentication
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Main Pages
    path('', views.dashboard_view, name='dashboard'),
    path('emergencies/', views.emergencies_view, name='emergencies'),
    path('vehicles/', views.vehicles_view, name='vehicles'),
    path('drivers/', views.drivers_view, name='drivers'),
    path('hospitals/', views.hospitals_view, name='hospitals'),
    path('stations/', views.stations_view, name='stations'),
    path('routes/', views.routes_view, name='routes'),
    path('scheduling/', views.scheduling_view, name='scheduling'),
    path('genetic/', views.genetic_view, name='genetic'),
    path('adversarial/', views.adversarial_view, name='adversarial'),
    path('analytics/', views.analytics_view, name='analytics'),
    path('settings/', views.settings_view, name='settings'),
]
