from rest_framework import serializers
from . models import Profesor, Alumno, Asignatura, Grupo, Matricula, SesionClase, Nota

class ProfesorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profesor
        fields = "__all__"

class AlumnoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Alumno
        fields = "__all__"

class AsignaturaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Asignatura
        fields = "__all__"

class GrupoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Grupo
        fields = "__all__"

class MatriculaSerializer(serializers.ModelSerializer):
    alumno_nombre = serializers.ReadOnlyField(source="alumno.nombre")
    asignatura_nombre = serializers.ReadOnlyField(source="asignatura.nombre")
    profesor_nombre = serializers.ReadOnlyField(source="profesor.nombre")
    class Meta:
        model = Matricula
        fields = "__all__"

class NotaSerializer(serializers.ModelSerializer):
    alumno = serializers.ReadOnlyField(source="matricula.alumno.nombre")
    asignatura = serializers.ReadOnlyField(source="matricula.asignatura.nombre")
    class Meta:
        model = Nota
        fields = "__all__"

class SesionClaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = SesionClase
        fields = "__all__"