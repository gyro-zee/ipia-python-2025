from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.productos_http_response,name='productosurl'),
]
