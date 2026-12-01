from django.shortcuts import render
from .forms import ContactoForm

def contacto_view(request):
    if request.method == 'POST':
        form = ContactoForm(request.POST)
        if form.is_valid():
            nombre = form.cleaned_data['nombre']
            email = form.cleaned_data['email']
            mensaje = form.cleaned_data['mensaje']
        return render(request,'Formulario_APP/Formulario.html',{'nombre':nombre})
    else:
        form = ContactoForm()
        return render(request,'Formulario_APP/Contacto.html',{'form':form})