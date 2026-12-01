from django.urls import path
from .views import (
    PokemonListView,  
    TypeListView, 
    AbilityListView,
    CreatePokemon,
    CreateType,
    CreateAbility,
    Home,
)

urlpatterns = [
    path('', Home.as_view(), name='home_identifier'),
    path('Pokemons', PokemonListView.as_view(), name='pokemon_identifier'),
    path('Types', TypeListView.as_view(), name='type_identifier'),
    path('Abilities', AbilityListView.as_view(), name='abilities_identifier'),
    path('Pokemons/New', CreatePokemon.as_view(), name='create_pokemon'),
    path('Types/New', CreateType.as_view(), name='create_type'),
    path('Abilities/New', CreateAbility.as_view(), name='create_ability'),
]