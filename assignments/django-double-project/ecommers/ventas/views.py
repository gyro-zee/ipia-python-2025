from django.shortcuts import render
from django.http import HttpResponse

def ventas_http_response(request):
    return HttpResponse('Welcome To The Sales-Side')
