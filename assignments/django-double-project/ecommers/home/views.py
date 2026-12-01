from django.shortcuts import render
from django.http import HttpResponse

def home_http_response(request):
    return HttpResponse('Eccomerse Home ✨')