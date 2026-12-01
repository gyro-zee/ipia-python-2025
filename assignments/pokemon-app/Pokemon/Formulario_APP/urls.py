from django.urls import path
from .views import (
    contacto_view,  
)

urlpatterns = [
    path('contacto',view=contacto_view, name='contacto_view'),
]