from django import forms

class ContactoForm(forms.Form):
    nombre = forms.CharField(label="Nombre",max_length=100)
    email = forms.EmailField(label="Correo Electrónico")
    mensaje = forms.CharField(label="Mensaje",widget=forms.Textarea)
    usuario = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    contraseña = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control'}))

    def clean_nombre(self):
        nombre = self.cleaned_data['nombre']
        if len(nombre)<=1:
            raise forms.ValidationError('Nombre debe tener al menos 1 caracter')
        return nombre