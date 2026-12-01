# academia/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ProfesorViewSet, AlumnoViewSet, AsignaturaViewSet, GrupoViewSet,
    MatriculaViewSet, SesionClaseViewSet, NotaViewSet
)

router = DefaultRouter()
router.register(r"profesores", ProfesorViewSet)
router.register(r"alumnos", AlumnoViewSet)
router.register(r"asignaturas", AsignaturaViewSet)
router.register(r"grupos", GrupoViewSet)
router.register(r"matriculas", MatriculaViewSet)
router.register(r"sesiones", SesionClaseViewSet)
router.register(r"notas", NotaViewSet)

urlpatterns = [
    path("api/", include(router.urls)),
]

# academia_project/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("academia.urls")),
    path("api-auth/", include("rest_framework.urls")), # login/logout DRF
]