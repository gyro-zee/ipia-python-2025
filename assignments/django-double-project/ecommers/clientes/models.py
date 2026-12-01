from django.db import models
from django.contrib.auth.models import User

class ProfileUser(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    document_id = models.CharField(max_length=25, blank=True, null=True, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Perfil de {self.user}" 
    
class Direccion(models.Model):
    profile = models.ForeignKey(ProfileUser, on_delete=models.CASCADE, related_name="direcciones")
    DIRECCIONES = [
        ('casa','Casa'),
        ('oficina','Oficina'),
        ('particular','Particular'),
    ]
    alias = models.CharField(max_length=10, choices=DIRECCIONES, default='casa')
    linea1 = models.CharField(max_length=100)
    linea2 = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"Perfil de {self.user}" 