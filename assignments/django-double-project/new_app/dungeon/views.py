from django.shortcuts import render
from django.http import HttpResponse

def crypt_http_response(request):
    return HttpResponse('Welcome To The Crypt 💀')

def vault_http_response(request):
    return HttpResponse('Welcome To The Vault ⚰️')

def ossuary_http_response(request):
    return HttpResponse('Welcome To The Ossuary 🔥')
