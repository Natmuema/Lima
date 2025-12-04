"""
URL configuration for alerts app
"""
from django.urls import path
from . import views

urlpatterns = [
    # Generic SMS endpoints
    path('send-sms/', views.send_sms, name='send_sms'),
    path('send-bulk-sms/', views.send_bulk_sms, name='send_bulk_sms'),
    
    # Climate-specific alert endpoints
    path('drought/', views.send_drought_alert, name='drought_alert'),
    path('ndvi/', views.send_ndvi_alert, name='ndvi_alert'),
    path('insurance/', views.send_insurance_alert, name='insurance_alert'),
    path('planting/', views.send_planting_advisory, name='planting_advisory'),
    path('climate/', views.send_climate_alert, name='climate_alert'),
]
