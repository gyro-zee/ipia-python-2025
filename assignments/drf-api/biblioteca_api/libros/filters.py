# libros/filters.py

import django_filters
from .models import Libro

class LibroFilter(django_filters.FilterSet):
    
    fecha_year = django_filters.NumberFilter(
        field_name='fecha_publicacion', 
        lookup_expr='year',
        label='Año de Publicación'
    )

    autor = django_filters.NumberFilter(
        field_name='autor',
        label='ID del Autor'
    )

    class Meta:
        model = Libro
        fields = ['autor', 'fecha_publicacion'] 