from django.shortcuts import render
from django.views.generic import ListView
from django.views.generic.edit import CreateView, DeleteView
from django.urls import reverse_lazy
from .forms import PokemonCreationForm, TypeCreationForm, AbilityCreationForm
from .models import Pokemon, Type, Ability


class Home(ListView):
    model = Pokemon 
    template_name = 'Pokemon_APP/home.html' 
    context_object_name = 'home' 

class PokemonListView(ListView):
    model = Pokemon 
    template_name = 'Pokemon_APP/pokemon_list.html' 
    context_object_name = 'pokemon_list' 

class TypeListView(ListView):
    model = Type
    template_name = 'Pokemon_APP/type_list.html'
    context_object_name = 'type_list'

class AbilityListView(ListView):
    model = Ability
    template_name = 'Pokemon_APP/ability_list.html'
    context_object_name = 'ability_list'

class CreatePokemon(CreateView):
    model = Pokemon
    form_class = PokemonCreationForm
    template_name = 'Pokemon_APP/pokemon_creator.html'
    success_url = reverse_lazy('pokemon_identifier') # O la URL que desees
    
class CreateType(CreateView):
    model = Type
    form_class = TypeCreationForm
    template_name = 'Pokemon_APP/type_creator.html'
    success_url = reverse_lazy('creator_identifier') 

class CreateAbility(CreateView):
    model = Ability
    form_class = AbilityCreationForm
    template_name = 'Pokemon_APP/ability_creator.html'
    success_url = reverse_lazy('creator_identifier')
    
