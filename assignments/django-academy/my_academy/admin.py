from django.contrib import admin
from .models import Profesor, Alumno, Asignatura, Grupo, Matricula, SesionClase, Nota


@admin.register(Profesor)
class ProfesorAdmin(admin.ModelAdmin):
    list_display = ("nombre", "email", "dni")
    search_fields = ("nombre", "email", "dni")


@admin.register(Alumno)
class AlumnoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "email", "dni", "fecha_nacimiento")
    search_fields = ("nombre", "email", "dni")
    list_filter = ("fecha_nacimiento",)


@admin.register(Asignatura)
class AsignaturaAdmin(admin.ModelAdmin):
    list_display = ("codigo", "nombre", "credito")
    search_fields = ("codigo", "nombre")
    list_filter = ("credito",)


@admin.register(Grupo)
class GrupoAdmin(admin.ModelAdmin):
    list_display = ("curso", "nombre")
    search_fields = ("nombre",)
    filter_horizontal = ("tutores",)


class NotaInline(admin.TabularInline):
    model = Nota
    extra = 0


@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = ("alumno", "asignatura", "grupo", "profesor", "anyo_academico")
    search_fields = ("alumno__nombre", "asignatura__nombre", "profesor__nombre", "anyo_academico")
    list_filter = ("anyo_academico", "grupo", "asignatura")
    inlines = [NotaInline]


@admin.register(SesionClase)
class SesionClaseAdmin(admin.ModelAdmin):
    list_display = ("asignatura", "grupo", "profesor", "fecha", "tema")
    search_fields = ("tema", "asignatura__nombre", "grupo__nombre", "profesor__nombre")
    list_filter = ("fecha", "asignatura", "grupo")


@admin.register(Nota)
class NotaAdmin(admin.ModelAdmin):
    list_display = ("matricula", "evaluacion", "puntuacion", "fecha")
    list_filter = ("evaluacion", "fecha")
    search_fields = ("matricula__alumno__nombre", "matricula__asignatura__nombre")