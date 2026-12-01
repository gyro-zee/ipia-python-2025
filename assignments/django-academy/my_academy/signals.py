# signals.py
from django.db.models.signals import pre_save
from django.dispatch import receiver
from .models import Asignatura

@receiver(pre_save, sender=Asignatura)
def normalize_codigo(sender, instance: Asignatura, **kwargs):
    if instance.codigo:
        instance.codigo = instance.codigo.strip().upper()