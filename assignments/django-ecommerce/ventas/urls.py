from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.ventas_http_response,name='ventasurl'),
]
