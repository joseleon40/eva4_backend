from django.conf import settings
from django.db import models


class Empresa(models.Model):
    """Empresa cliente registrada para mantenciones."""
    name = models.CharField(max_length=200)
    address = models.CharField(max_length=255)
    rut = models.CharField(max_length=20, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Equipo(models.Model):
    """Equipo perteneciente a una empresa, con criticidad."""
    company = models.ForeignKey(Empresa, related_name="equipos", on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    serial_number = models.CharField(max_length=100, unique=True)
    critical = models.BooleanField(default=False)
    installed_at = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.name} ({self.serial_number})"


class Tecnico(models.Model):
    """Técnico asociado a un usuario del sistema."""
    user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="tecnicos", on_delete=models.CASCADE)
    full_name = models.CharField(max_length=200)
    specialty = models.CharField(max_length=200)
    phone = models.CharField(max_length=30)

    def __str__(self):
        return self.full_name


class PlanMantencion(models.Model):
    """Plan de mantención periódico para un equipo."""
    equipment = models.ForeignKey(Equipo, related_name="planes", on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    frequency_days = models.PositiveIntegerField()
    active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - {self.equipment}"


class OrdenTrabajo(models.Model):
    """Orden de trabajo que ejecuta un plan de mantención."""
    STATUS_CHOICES = [
        ("scheduled", "Programada"),
        ("in_progress", "En Progreso"),
        ("completed", "Completada"),
        ("cancelled", "Cancelada"),
    ]

    plan = models.ForeignKey(PlanMantencion, related_name="ordenes", on_delete=models.CASCADE)
    equipment = models.ForeignKey(Equipo, related_name="ordenes", on_delete=models.CASCADE)
    technician = models.ForeignKey(Tecnico, related_name="ordenes", on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="scheduled")
    scheduled_date = models.DateField()
    completed_at = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"OT {self.id} - {self.equipment} ({self.status})"
