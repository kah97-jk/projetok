from django import forms

class PerfilForm(forms.Form):
    nome = forms.CharField(label='Nome', max_length=100)
    idade = forms.IntegerField(label='Idade')
    setor = forms.CharField(label='Setor', max_length=100)
    matricula = forms.CharField(label='Matrícula do Crachá', max_length=20)
    foto = forms.URLField(label='Foto de Perfil', required=False)
    email = forms.EmailField(label='Email', required=False)
    telefone = forms.CharField(label='Telefone', required=False)
