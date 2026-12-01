from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Libro
from .serializers import LibroSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly

class LibroViewSet(viewsets.ModelViewSet):
    queryset = Libro.objects.all()
    serializer_class = LibroSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['autor', 'genero']
    search_fields = ['titulo', 'autor']
    ordering_fields = ['precio', 'publicado']