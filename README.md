# API de Mantención Industrial (DRF)

API RESTful para registrar empresas clientes, equipos, técnicos, planes de mantención y órdenes de trabajo. Construida con Django y Django REST Framework.

## Requisitos

- Python 3.10+
- Pip

## Instalación y ejecución

```powershell
# En Windows PowerShell
cd "c:\Users\Jose Leon\Desktop\eva4"
python -m venv .venv
. .venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Migraciones y creación de superusuario
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser

# Ejecutar servidor
python manage.py runserver
```

## Autenticación y permisos

- API navegable habilitada.
- Respuestas en JSON por defecto.
- Autenticación por `SessionAuthentication` y `BasicAuthentication`.
- Permisos: usuarios no autenticados tienen solo lectura; autenticados tienen permisos de modelo (crear/editar/eliminar) según `DjangoModelPermissionsOrAnonReadOnly`.

## Endpoints principales

Base: `http://127.0.0.1:8000/api/`

- `GET /api/health/`: Estado de la API.
- `GET|POST /api/companies/`: Empresas.
- `GET|POST /api/equipments/`: Equipos.
- `GET|POST /api/technicians/`: Técnicos.
- `GET|POST /api/plans/`: Planes de mantención.
- `GET|POST /api/workorders/`: Órdenes de trabajo.

Detalle, actualización y eliminación por ID: `/api/<recurso>/<id>/` con `GET|PUT|PATCH|DELETE`.

## API navegable (DRF)

- Raíz: `http://127.0.0.1:8000/api/`.
- Recursos:
	- `http://127.0.0.1:8000/api/companies/`
	- `http://127.0.0.1:8000/api/equipments/`
	- `http://127.0.0.1:8000/api/technicians/`
	- `http://127.0.0.1:8000/api/plans/`
	- `http://127.0.0.1:8000/api/workorders/`
- Permisos en la UI navegable:
	- Usuarios no autenticados: solo lectura.
	- Usuarios autenticados con permisos de modelo: pueden crear/editar/eliminar.

## Modelos (resumen)

- Empresa: `name`, `address`, `rut`, `created_at`.
- Equipo: `company`, `name`, `serial_number`, `critical`, `installed_at`.
- Técnico: `user`, `full_name`, `specialty`, `phone`.
- Plan de Mantención: `equipment`, `name`, `frequency_days`, `active`.
- Orden de Trabajo: `plan`, `equipment`, `technician`, `status`, `scheduled_date`, `completed_at`, `notes`.

## Notas

- Usa SQLite por defecto.
- Admin disponible en `/admin/`.
