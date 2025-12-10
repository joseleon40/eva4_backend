from django.contrib import admin
from .models import Empresa, Equipo, Tecnico, PlanMantencion, OrdenTrabajo

@admin.register(Empresa)
class EmpresaAdmin(admin.ModelAdmin):
    list_display = ("name", "rut", "address", "created_at")
    search_fields = ("name", "rut")

@admin.register(Equipo)
class EquipoAdmin(admin.ModelAdmin):
    list_display = ("name", "serial_number", "company", "critical", "installed_at")
    search_fields = ("name", "serial_number")
    list_filter = ("critical", "company")

@admin.register(Tecnico)
class TecnicoAdmin(admin.ModelAdmin):
    list_display = ("full_name", "user", "specialty", "phone")
    search_fields = ("full_name", "specialty")

@admin.register(PlanMantencion)
class PlanMantencionAdmin(admin.ModelAdmin):
    list_display = ("name", "equipment", "frequency_days", "active")
    list_filter = ("active",)

@admin.register(OrdenTrabajo)
class OrdenTrabajoAdmin(admin.ModelAdmin):
    list_display = ("id", "equipment", "plan", "technician", "status", "scheduled_date", "completed_at")
    list_filter = ("status", "scheduled_date")
