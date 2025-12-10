from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    EmpresaViewSet,
    EquipoViewSet,
    TecnicoViewSet,
    PlanMantencionViewSet,
    OrdenTrabajoViewSet,
    health,
)

router = DefaultRouter()
router.register(r"companies", EmpresaViewSet)
router.register(r"equipments", EquipoViewSet)
router.register(r"technicians", TecnicoViewSet)
router.register(r"plans", PlanMantencionViewSet)
router.register(r"workorders", OrdenTrabajoViewSet)

urlpatterns = [
    path("", include(router.urls)),
    path("health/", health, name="health"),
]
