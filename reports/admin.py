from django.contrib import admin
from import_export.admin import ExportMixin
from .models import Doctor, Patient

@admin.register(Doctor)
class DoctorAdmin(ExportMixin, admin.ModelAdmin):
    list_display = ['name']


@admin.register(Patient)
class PatientAdmin(ExportMixin, admin.ModelAdmin):
    list_display = ['name', 'referred_by', 'date_referred']
