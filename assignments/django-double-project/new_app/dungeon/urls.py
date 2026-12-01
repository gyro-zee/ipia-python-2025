from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('crypt/', views.crypt_http_response,name='crypturl'),
    path('vault/', views.vault_http_response,name='vaulturl'),
    path('ossuary/', views.ossuary_http_response,name='ossuaryurl'),
]
