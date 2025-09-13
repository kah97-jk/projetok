from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Colaborador, Equipamento, EmprestimoEPI
from .forms import ColaboradorForm, EquipamentoForm, EmprestimoEPIForm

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

def equipamento_create(request):
    form = EquipamentoForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Equipamento cadastrado com sucesso!')
            return redirect('equipamento_create')
        else:
            messages.error(request, 'Erro ao cadastrar equipamento. Verifique os dados.')
    return render(request, 'core/equipamento_form.html', {'form': form})

def equipamento_list(request):
    query = request.GET.get('q', '')
    equipamentos = Equipamento.objects.filter(nome__icontains=query) if query else Equipamento.objects.all()
    return render(request, 'core/equipamento_list.html', {'equipamentos': equipamentos, 'query': query})

def equipamento_update(request, pk):
    equipamento = get_object_or_404(Equipamento, pk=pk)
    form = EquipamentoForm(request.POST or None, instance=equipamento)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Equipamento atualizado com sucesso!')
            return redirect('equipamento_list')
        else:
            messages.error(request, 'Erro ao atualizar equipamento.')
    return render(request, 'core/equipamento_form.html', {'form': form, 'equipamento': equipamento})

def equipamento_delete(request, pk):
    equipamento = get_object_or_404(Equipamento, pk=pk)
    if request.method == 'POST':
        equipamento.delete()
        messages.success(request, 'Equipamento excluído com sucesso!')
        return redirect('equipamento_list')
    return render(request, 'core/equipamento_confirm_delete.html', {'equipamento': equipamento})

def epi_create(request):
    if request.method == 'POST':
        form = EmprestimoEPIForm(request.POST)
        if form.is_valid():
            epi = form.save(commit=False)
            if epi.data_prevista_devolucao <= epi.data_entrega:
                messages.error(request, 'A data prevista de devolução deve ser posterior à data de entrega!')
            else:
                epi.save()
                messages.success(request, 'Controle de EPI cadastrado com sucesso!')
                return redirect('epi_create')
        else:
            messages.error(request, 'Erro ao cadastrar controle de EPI. Verifique os dados.')
    else:
        form = EmprestimoEPIForm()
    return render(request, 'core/epi_form.html', {'form': form, 'is_edit': False})

def epi_list(request):
    epis = EmprestimoEPI.objects.select_related('colaborador', 'equipamento').all()
    return render(request, 'core/epi_list.html', {'epis': epis})

def epi_update(request, pk):
    epi = get_object_or_404(EmprestimoEPI, pk=pk)
    if request.method == 'POST':
        form = EmprestimoEPIForm(request.POST, instance=epi, is_edit=True)
        if form.is_valid():
            epi = form.save(commit=False)
            if epi.data_prevista_devolucao <= epi.data_entrega:
                messages.error(request, 'A data prevista de devolução deve ser posterior à data de entrega!')
            else:
                epi.save()
                messages.success(request, 'Controle de EPI atualizado com sucesso!')
                return redirect('epi_list')
        else:
            messages.error(request, 'Erro ao atualizar controle de EPI.')
    else:
        form = EmprestimoEPIForm(instance=epi, is_edit=True)
    return render(request, 'core/epi_form.html', {'form': form, 'is_edit': True, 'epi': epi})

def epi_delete(request, pk):
    epi = get_object_or_404(EmprestimoEPI, pk=pk)
    if request.method == 'POST':
        epi.delete()
        messages.success(request, 'Controle de EPI excluído com sucesso!')
        return redirect('epi_list')
    return render(request, 'core/epi_confirm_delete.html', {'epi': epi})
