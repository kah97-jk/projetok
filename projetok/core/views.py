from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Colaborador
from .forms import ColaboradorForm

def base_view(request):
    # Dados fictícios do usuário
    user = {
        'name': 'João Silva',
        'photo_url': 'https://randomuser.me/api/portraits/men/32.jpg',
    }
    return render(request, 'core/base.html', {'user': user})

def colaborador_create(request):
    form = ColaboradorForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Colaborador cadastrado com sucesso!')
            return redirect('colaborador_create')
        else:
            messages.error(request, 'Erro ao cadastrar colaborador. Verifique os dados.')
    return render(request, 'core/colaborador_form.html', {'form': form})

def colaborador_list(request):
    query = request.GET.get('q', '')
    colaboradores = Colaborador.objects.filter(nome__icontains=query) if query else Colaborador.objects.all()
    return render(request, 'core/colaborador_list.html', {'colaboradores': colaboradores, 'query': query})

def colaborador_update(request, pk):
    colaborador = get_object_or_404(Colaborador, pk=pk)
    form = ColaboradorForm(request.POST or None, instance=colaborador)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Colaborador atualizado com sucesso!')
            return redirect('colaborador_list')
        else:
            messages.error(request, 'Erro ao atualizar colaborador.')
    return render(request, 'core/colaborador_form.html', {'form': form, 'colaborador': colaborador})

def colaborador_delete(request, pk):
    colaborador = get_object_or_404(Colaborador, pk=pk)
    if request.method == 'POST':
        colaborador.delete()
        messages.success(request, 'Colaborador excluído com sucesso!')
        return redirect('colaborador_list')
    return render(request, 'core/colaborador_confirm_delete.html', {'colaborador': colaborador})
