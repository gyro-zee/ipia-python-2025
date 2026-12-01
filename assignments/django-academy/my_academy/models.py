from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Profesor(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    dni = models.CharField(max_length=16, unique=True)

    def __str__(self):
        return f"Profesor {self.nombre}" 
    
class Alumno(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    dni = models.CharField(max_length=16, unique=True)
    fecha_nacimiento = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Estudiante {self.nombre}"

class Asignatura(models.Model):
    codigo = models.CharField(max_length=16, unique=True)
    nombre = models.CharField(max_length=120)
    descripcion = models.TextField(blank=True)
    credito = models.PositiveSmallIntegerField(default=6)

    def __str__(self):
        return f"Asignatura {self.codigo} de {self.nombre}"

class Grupo(models.Model):
    nombre = models.CharField(max_length=50)
    curso = models.PositiveSmallIntegerField(default=1)
    tutores = models.ManyToManyField(Profesor, related_name='grupos_tutorizados', blank=True)

    class Meta:
        unique_together = ('nombre', 'curso')

    def __str__(self):
        return f"{self.curso}º - {self.nombre}"

class Matricula(models.Model):
    alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE, related_name="matriculas")
    asignatura = models.ForeignKey(Asignatura, on_delete=models.CASCADE, related_name="matriculas")
    grupo = models.ForeignKey(Grupo, on_delete=models.PROTECT, related_name="matriculas")
    profesor = models.ForeignKey(Profesor, on_delete=models.PROTECT, related_name="matriculas")
    anyo_academico = models.CharField(max_length=9) # p.ej. "2025-2026"

    class Meta:
        unique_together = ("alumno", "asignatura", "anyo_academico")

    def __str__(self):
        return f"{self.alumno} en {self.asignatura} ({self.anyo_academico})"

class SesionClase(models.Model):
    asignatura = models.ForeignKey(Asignatura, on_delete=models.CASCADE, related_name="sesiones")
    grupo = models.ForeignKey(Grupo, on_delete=models.CASCADE, related_name="sesiones")
    profesor = models.ForeignKey(Profesor, on_delete=models.PROTECT, related_name="sesiones")
    fecha = models.DateField()
    tema = models.CharField(max_length=200, blank=True)

    class Meta:
        unique_together = ("asignatura", "grupo", "fecha")
        ordering = ("-fecha",)

    def __str__(self):
        return f"{self.asignatura} - {self.grupo} ({self.fecha})"

class Nota(models.Model):
    matricula = models.ForeignKey(Matricula, on_delete=models.CASCADE, related_name="notas")
    evaluacion = models.CharField(max_length=50, default="ordinaria") # p.ej. Parcial1, Final
    puntuacion = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(0), MaxValueValidator(10)])
    fecha = models.DateField()
    observaciones = models.TextField(blank=True)

    class Meta:
        unique_together = ("matricula", "evaluacion")
        ordering = ("-fecha",)

    def __str__(self):
        return f"{self.matricula.alumno} - {self.matricula.asignatura}: {self.puntuacion} ({self.evaluacion})"