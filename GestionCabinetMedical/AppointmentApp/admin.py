from django.contrib import admin
from django.contrib.admin import actions
from AppointmentApp.models import Appointment
from .models import *

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    actions = ["update_appointments"] 
    list_display = (
       "reason","status","appointment_date",
        "duration_minutes","doctor","patient"
)
    list_filter = ("status", "doctor", "patient")
    list_per_page =2
    list_editable = ("status", "appointment_date")
    search_fields = ("status","reason")
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        ("docteur/patient", {
            "fields": ("doctor", "patient")
        }),
        ("rdv description", {
            "fields": ("status", "reason")
        }),
        ("rdv dates", {
            "fields": ("appointment_date", "duration_minutes")
        }),
    
        
    )
    @admin.action(description="update les rendez-vous sélectionnés")
    def update_appointments(self, request, queryset):
        queryset.update(status="CONFIRMED")
        self.message_user(request, "Les rendez-vous ont été mis à jour.")