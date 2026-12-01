# views.py
from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Profesor, Alumno, Asignatura, Grupo, Matricula, SesionClase, Nota
from .serializers import (ProfesorSerializer, AlumnoSerializer, AsignaturaSerializer, GrupoSerializer, MatriculaSerializer, SesionClaseSerializer, NotaSerializer)
from .permissions import IsReadOnlyOrStaff

class BaseViewSet(viewsets.ModelViewSet):
    permission_classes = [IsReadOnlyOrStaff]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
class ProfesorViewSet(BaseViewSet):
    queryset = Profesor.objects.all()
    serializer_class = ProfesorSerializer
    search_fields = ["nombre", "email", "dni"]
class AlumnoViewSet(BaseViewSet):
    queryset = Alumno.objects.all()
    serializer_class = AlumnoSerializer
    search_fields = ["nombre", "email", "dni"]
class AsignaturaViewSet(BaseViewSet):
    queryset = Asignatura.objects.all()
    serializer_class = AsignaturaSerializer
    search_fields = ["codigo", "nombre"]
class GrupoViewSet(BaseViewSet):
    queryset = Grupo.objects.all()
    serializer_class = GrupoSerializer
    search_fields = ["nombre"]
    filterset_fields = ["curso"]
class MatriculaViewSet(BaseViewSet):
    queryset = Matricula.objects.select_related("alumno", "asignatura", "profesor", "grupo")
    serializer_class = MatriculaSerializer
    search_fields = ["alumno__nombre", "asignatura__nombre", "profesor__nombre",
    "anyo_academico"]
    filterset_fields = ["anyo_academico", "grupo", "asignatura", "profesor", "alumno"]
    ordering_fields = ["created_at", "updated_at"]
class NotaViewSet(BaseViewSet):
    queryset = Nota.objects.select_related("matricula", "matricula__alumno",
    "matricula__asignatura")
    serializer_class = NotaSerializer
    search_fields = ["matricula__alumno__nombre", "matricula__asignatura__nombre",
    "evaluacion"]
    filterset_fields = ["evaluacion", "matricula", "fecha"]
class SesionClaseViewSet(BaseViewSet):
    queryset = SesionClase.objects.select_related("asignatura", "grupo", "profesor")
    serializer_class = SesionClaseSerializer
    search_fields = ["tema", "asignatura__nombre", "grupo__nombre", "profesor__nombre"]
    filterset_fields = ["fecha", "asignatura", "grupo", "profesor"]
    ordering_fields = ["fecha"]