from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAdminUser

from .models import Autor, Libro
from .serializers import AutorSerializer, LibroSerializer
from .filters import LibroFilter

class AutorViewSet(viewsets.ModelViewSet):
    queryset = Autor.objects.all()
    serializer_class = AutorSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    @action(detail=True, methods=['get'])
    def libros_escritos(self, request, pk=None):
        try:
            autor = self.get_object() 
        except Autor.DoesNotExist:
            return Response({'detail': 'Autor no encontrado.'}, status=status.HTTP_404_NOT_FOUND)

        libros = autor.libros.all() 

        serializer = LibroSerializer(libros, many=True)
        
        return Response(serializer.data, status=status.HTTP_200_OK)


class LibroViewSet(viewsets.ModelViewSet):
    queryset = Libro.objects.all()
    serializer_class = LibroSerializer
    filterset_class = LibroFilter
    permission_classes = [IsAuthenticatedOrReadOnly]
