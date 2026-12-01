from rest_framework import serializers
from .models import Autor, Libro

class LibroMiniSerializer(serializers.ModelSerializer):
    class Meta:
        model = Libro
        fields = ['id', 'titulo', 'fecha_publicacion']

class AutorSerializer(serializers.ModelSerializer):
    libros = LibroMiniSerializer(many=True, read_only=True) 

    class Meta:
        model = Autor
        fields = ['id', 'nombre', 'biografia', 'fecha_nacimiento', 'libros']


class LibroSerializer(serializers.ModelSerializer):
    autor = AutorSerializer(read_only=True) 

    class Meta:
        model = Libro
        fields = ['id', 'titulo', 'descripcion', 'autor', 'fecha_publicacion', 'creada']