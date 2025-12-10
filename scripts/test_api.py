import os
import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mantencion.settings")
import django

django.setup()
from django.test import Client
from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token

client = Client()
print("== Salud ==")
resp_health = client.get("/api/health/")
print(resp_health.status_code, resp_health.json())

User = get_user_model()
user = User.objects.get(username="admin")
Token.objects.get_or_create(user=user)

print("== POST empresa anónimo (esperado 403/401) ==")
resp_post_anon = client.post(
    "/api/companies/",
    data={"name":"ACME","address":"Calle 123","rut":"12.345.678-9"},
    content_type="application/json",
)
print(resp_post_anon.status_code)

print("== Login y POST empresa autenticado (esperado 201) ==")
client.login(username="admin", password="AdminPass123!")
resp_post_auth = client.post(
    "/api/companies/",
    data={"name":"ACME","address":"Calle 123","rut":"12.345.678-9"},
    content_type="application/json",
)
print(resp_post_auth.status_code, resp_post_auth.json())

print("== GET empresas (esperado 200 + lista) ==")
resp_get = client.get("/api/companies/")
companies_list = resp_get.json()
print(resp_get.status_code, companies_list)

print("== Actualizar empresa (PUT/PATCH) ==")
company_id = resp_post_auth.json().get("id") if resp_post_auth.status_code == 201 else companies_list[0]["id"]
resp_put = client.put(
    f"/api/companies/{company_id}/",
    data={"name":"ACME Updated","address":"Calle 456","rut":"12.345.678-9"},
    content_type="application/json",
)
print("PUT:", resp_put.status_code, resp_put.json())

resp_patch = client.patch(
    f"/api/companies/{company_id}/",
    data={"address":"Calle 789"},
    content_type="application/json",
)
print("PATCH:", resp_patch.status_code, resp_patch.json())

print("== Eliminar empresa (DELETE) ==")
resp_delete = client.delete(f"/api/companies/{company_id}/")
print("DELETE:", resp_delete.status_code)

print("== CRUD en Equipos (requiere empresa) ==")
# Crear empresa para asociar equipo
resp_company2 = client.post(
    "/api/companies/",
    data={"name":"Beta","address":"Av. Principal","rut":"98.765.432-1"},
    content_type="application/json",
)
cid2 = resp_company2.json().get("id") if resp_company2.status_code == 201 else client.get("/api/companies/").json()[0]["id"]
resp_equipo_post = client.post(
    "/api/equipments/",
    data={"company": cid2, "name":"Compresor","serial_number":"SN-001","critical":True},
    content_type="application/json",
)
print("POST equipo:", resp_equipo_post.status_code, resp_equipo_post.json())
eid = resp_equipo_post.json()["id"]
print("GET equipos:", client.get("/api/equipments/").status_code)
print("PUT equipo:", client.put(f"/api/equipments/{eid}/", data={"company": cid2, "name":"Compresor X","serial_number":"SN-001","critical":False}, content_type="application/json").status_code)
print("DELETE equipo:", client.delete(f"/api/equipments/{eid}/").status_code)

print("== CRUD Técnicos ==")
from django.contrib.auth import get_user_model
User = get_user_model()
user = User.objects.get(username="admin")
resp_tec_post = client.post(
    "/api/technicians/",
    data={"user": user.id, "full_name": "Juan Pérez", "specialty": "Mecánica", "phone": "+56911111111"},
    content_type="application/json",
)
print("POST técnico:", resp_tec_post.status_code, resp_tec_post.json())
tid = resp_tec_post.json()["id"]
print("GET técnicos:", client.get("/api/technicians/").status_code)
print("PATCH técnico:", client.patch(f"/api/technicians/{tid}/", data={"phone": "+56922222222"}, content_type="application/json").status_code)

print("== CRUD Planes de Mantención ==")
# Crear equipo auxiliar para plan
resp_company3 = client.post(
    "/api/companies/",
    data={"name":"Gamma","address":"Calle Central","rut":"11.111.111-1"},
    content_type="application/json",
)
cid3 = resp_company3.json().get("id") if resp_company3.status_code == 201 else client.get("/api/companies/").json()[-1]["id"]
resp_equipo2 = client.post(
    "/api/equipments/",
    data={"company": cid3, "name":"Bomba","serial_number":"SN-002","critical":False},
    content_type="application/json",
)
eid2 = resp_equipo2.json()["id"]
resp_plan_post = client.post(
    "/api/plans/",
    data={"equipment": eid2, "name":"Plan Semanal", "frequency_days": 7, "active": True},
    content_type="application/json",
)
print("POST plan:", resp_plan_post.status_code, resp_plan_post.json())
pid = resp_plan_post.json()["id"]
print("GET plans:", client.get("/api/plans/").status_code)
print("PUT plan:", client.put(f"/api/plans/{pid}/", data={"equipment": eid2, "name":"Plan Mensual", "frequency_days": 30, "active": True}, content_type="application/json").status_code)

print("== CRUD Órdenes de Trabajo ==")
resp_ot_post = client.post(
    "/api/workorders/",
    data={"plan": pid, "equipment": eid2, "technician": tid, "status": "scheduled", "scheduled_date": "2025-12-15", "notes": "Revisión general"},
    content_type="application/json",
)
print("POST OT:", resp_ot_post.status_code, resp_ot_post.json())
otid = resp_ot_post.json()["id"]
print("GET OT:", client.get("/api/workorders/").status_code)
print("PATCH OT:", client.patch(f"/api/workorders/{otid}/", data={"status": "completed"}, content_type="application/json").status_code)
print("DELETE OT:", client.delete(f"/api/workorders/{otid}/").status_code)
