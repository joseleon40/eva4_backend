"""Vistas de la API RESTful usando DRF.

Incluye ViewSets para CRUD de todas las entidades y un
endpoint de salud para validar disponibilidad general.
"""

from rest_framework import viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from .models import Empresa, Equipo, Tecnico, PlanMantencion, OrdenTrabajo
from .serializers import (
	EmpresaSerializer,
	EquipoSerializer,
	TecnicoSerializer,
	PlanMantencionSerializer,
	OrdenTrabajoSerializer,
)


class EmpresaViewSet(viewsets.ModelViewSet):
	queryset = Empresa.objects.all()
	serializer_class = EmpresaSerializer


class EquipoViewSet(viewsets.ModelViewSet):
	queryset = Equipo.objects.all()
	serializer_class = EquipoSerializer


class TecnicoViewSet(viewsets.ModelViewSet):
	queryset = Tecnico.objects.all()
	serializer_class = TecnicoSerializer


class PlanMantencionViewSet(viewsets.ModelViewSet):
	queryset = PlanMantencion.objects.all()
	serializer_class = PlanMantencionSerializer


class OrdenTrabajoViewSet(viewsets.ModelViewSet):
	queryset = OrdenTrabajo.objects.all()
	serializer_class = OrdenTrabajoSerializer


@api_view(["GET"])  # Endpoint de prueba
@permission_classes([AllowAny])
def health(request):
	"""Retorna el estado general de la API en JSON."""
	return Response({"status": "ok", "message": "API funcionando"})
