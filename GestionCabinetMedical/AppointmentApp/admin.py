from django.contrib import admin
from AppointmentApp.models import Appointment
from .models import *

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        "id","status","reason","prescription",
        "duration_minutes","created_at","updated_at","doctor","patient",
)
    list_filter = ("status", "doctor", "patient")
   
