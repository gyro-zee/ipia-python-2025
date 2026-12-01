from django.contrib import admin
from .models import (
    Pokemon, Type, Ability, 
    PokemonType, PokemonAbility, TypeEffectiveness
)

# ------------------------------------------------
# 1. Inlines (Tablas N:M)
# ------------------------------------------------

# Muestra las Habilidades dentro del formulario de edición de Pokemon
class PokemonAbilityInline(admin.TabularInline):
    model = PokemonAbility
    extra = 1 # Número de formularios vacíos a mostrar

# Muestra los Tipos dentro del formulario de edición de Pokemon
class PokemonTypeInline(admin.TabularInline):
    model = PokemonType
    extra = 1

# ------------------------------------------------
# 2. Modelos Principales (Con Inlines)
# ------------------------------------------------

@admin.register(Pokemon)
class PokemonAdmin(admin.ModelAdmin):
    # Campos a mostrar en la lista principal del admin
    list_display = (
        'pokedex_number', 'name', 'generation', 'base_total', 'is_legendary', 
        'height_m', 'weight_kg'
    )
    # Campos por los que se puede buscar
    search_fields = ('name', 'japanese_name', 'pokedex_number')
    # Filtros laterales
    list_filter = ('generation', 'is_legendary')
    
    # Organiza los campos en el formulario de edición
    fieldsets = (
        ('Datos de Identificación', {
            'fields': ('pokedex_number', 'name', 'japanese_name', 'classification', 'is_legendary')
        }),
        ('Estadísticas Base y Físicas', {
            # Se organizan los campos de 'Estadisticas' que fusionamos
            'fields': ('base_total', ('hp', 'attack', 'defense'), ('sp_attack', 'sp_defense', 'speed'), ('height_m', 'weight_kg'))
        }),
        ('Crianza y Captura', {
            'fields': ('generation', 'percentage_male', 'experience_growth', 'capture_rate', 'base_egg_steps', 'base_happiness')
        }),
    )
    
    # Incluye las tablas N:M (Inlines) aquí
    inlines = [PokemonTypeInline, PokemonAbilityInline]

# ------------------------------------------------
# 3. Modelos Secundarios
# ------------------------------------------------

@admin.register(Type)
class TypeAdmin(admin.ModelAdmin):
    list_display = ('id_tipo', 'name')
    search_fields = ('name',)

@admin.register(Ability)
class AbilityAdmin(admin.ModelAdmin):
    list_display = ('id_habilidad', 'name')
    search_fields = ('name',)

# ------------------------------------------------
# 4. Matriz de Efectividad de Tipos (Clave Compuesta)
# ------------------------------------------------

@admin.register(TypeEffectiveness)
class TypeEffectivenessAdmin(admin.ModelAdmin):
    # Muestra los nombres de los tipos en lugar de solo los IDs (por la relación ForeignKey)
    list_display = ('attacker', 'defender', 'multiplier')
    # Permite buscar y filtrar por tipos
    search_fields = ('attacker__name', 'defender__name')
    list_filter = ('attacker', 'defender')
    # Permite editar el multiplicador directamente en la lista
    list_editable = ('multiplier',)