import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from academia.models import Alumno, Asignatura, Matricula

@pytest.mark.django_db
def test_crea_alumno():
    a = Alumno.objects.create(nombre="Test", email="t@t.test", dni="ALUX")
    assert a.pk is not None

@pytest.mark.django_db
def test_api_list_asignaturas(admin_client):
    client = APIClient()
    client.login(username="admin", password="admin") # usa tu superusuario real
    url = "/api/asignaturas/"
    resp = client.get(url)
    assert resp.status_code == 200

@pytest.mark.django_db
def test_unicidad_matricula(alumno_factory, asignatura_factory, profesor_factory,
grupo_factory):
    alu = alumno_factory()
    asig = asignatura_factory()
    prof = profesor_factory()
    grp = grupo_factory()
    Matricula.objects.create(alumno=alu, asignatura=asig, profesor=prof, grupo=grp,
anyo_academico="2025-2026")
    with pytest.raises(Exception):
        Matricula.objects.create(alumno=alu, asignatura=asig, profesor=prof, grupo=grp,
anyo_academico="2025-2026")