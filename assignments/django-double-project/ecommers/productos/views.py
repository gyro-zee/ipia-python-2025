from django.shortcuts import render
from django.http import HttpResponse

def productos_http_response(request):
    return HttpResponse('Welcome To The Products-Side')
