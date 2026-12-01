# Pokemon_APP/forms.py

from django import forms
from .models import Pokemon, Type, Ability

from django.forms import Select 

class PokemonCreationForm(forms.ModelForm):
    types = forms.ModelMultipleChoiceField(
        queryset=Type.objects.all(),
        widget=Select,
        required=False
    )

    abilities = forms.ModelMultipleChoiceField(
        queryset=Ability.objects.all(),
        widget=Select,
        required=False
    )

    class Meta:
        model = Pokemon
        fields = [
            'pokedex_number', 'name', 'japanese_name', 'classification', 
            'is_legendary', 'height_m', 'weight_kg', 'generation',
            'percentage_male', 'experience_growth', 'capture_rate', 
            'base_egg_steps', 'base_happiness', 
            'base_total', 'hp', 'attack', 'defense', 
            'sp_attack', 'sp_defense', 'speed',
        ]

    # --- NUEVOS Formulario para crear Tipos ---
class TypeCreationForm(forms.ModelForm):
    class Meta:
        model = Type
        fields = ['name'] # Solo necesitamos el nombre

# --- NUEVOS Formulario para crear Habilidades ---
class AbilityCreationForm(forms.ModelForm):
    class Meta:
        model = Ability
        fields = ['name'] # Solo necesitamos el nombre