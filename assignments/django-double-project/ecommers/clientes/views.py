from django.shortcuts import render
from django.http import HttpResponse

def clientes_http_response(request):
    return HttpResponse('Welcome To The Clients-Side')
