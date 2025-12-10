import os
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mantencion.settings")

import django

django.setup()

from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token
from core.models import Empresa, Equipo, Tecnico, PlanMantencion, OrdenTrabajo
from datetime import date

# Ensure admin user exists (already created in setup)
User = get_user_model()
admin = User.objects.get(username="admin")
Token.objects.get_or_create(user=admin)

# Empresas
empresa1, _ = Empresa.objects.get_or_create(
    rut="12.345.678-9",
    defaults={"name": "ACME", "address": "Calle 123"},
)
empresa2, _ = Empresa.objects.get_or_create(
    rut="98.765.432-1",
    defaults={"name": "Beta Ltda", "address": "Av. Principal 456"},
)

# Equipos
compresor, _ = Equipo.objects.get_or_create(
    serial_number="SN-001",
    defaults={"company": empresa2, "name": "Compresor", "critical": True, "installed_at": date(2024, 5, 20)},
)
bomba, _ = Equipo.objects.get_or_create(
    serial_number="SN-002",
    defaults={"company": empresa1, "name": "Bomba Centrífuga", "critical": False, "installed_at": date(2023, 11, 2)},
)

# Técnicos
tecnico1, _ = Tecnico.objects.get_or_create(
    user=admin,
    full_name="Juan Pérez",
    defaults={"specialty": "Mecánica", "phone": "+56911111111"},
)
tecnico2, _ = Tecnico.objects.get_or_create(
    user=admin,
    full_name="María Gómez",
    defaults={"specialty": "Eléctrica", "phone": "+56922222222"},
)

# Planes de Mantención
plan_semanal, _ = PlanMantencion.objects.get_or_create(
    equipment=compresor,
    name="Plan Semanal",
    defaults={"frequency_days": 7, "active": True},
)
plan_mensual, _ = PlanMantencion.objects.get_or_create(
    equipment=bomba,
    name="Plan Mensual",
    defaults={"frequency_days": 30, "active": True},
)

# Órdenes de Trabajo
OrdenTrabajo.objects.get_or_create(
    plan=plan_semanal,
    equipment=compresor,
    technician=tecnico1,
    status="scheduled",
    scheduled_date=date(2025, 12, 15),
    defaults={"notes": "Revisión general del compresor"},
)
OrdenTrabajo.objects.get_or_create(
    plan=plan_mensual,
    equipment=bomba,
    technician=tecnico2,
    status="in_progress",
    scheduled_date=date(2025, 12, 20),
    defaults={"notes": "Mantención mensual de bomba"},
)

print("Datos de ejemplo insertados/asegurados correctamente.")
