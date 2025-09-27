from django import forms
from .models import Colaborador, Equipamento, EmprestimoEPI

class ColaboradorForm(forms.ModelForm):
    class Meta:
        model = Colaborador
        fields = ['nome', 'email', 'telefone']

class EquipamentoForm(forms.ModelForm):
    class Meta:
        model = Equipamento
        fields = ['nome', 'descricao']

class EmprestimoEPIForm(forms.ModelForm):
    class Meta:
        model = EmprestimoEPI
        fields = [
            'colaborador', 'equipamento', 'data_entrega', 'data_prevista_devolucao',
            'data_devolucao', 'status', 'observacao_devolucao'
        ]
        widgets = {
            'data_entrega': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'data_prevista_devolucao': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'data_devolucao': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'status': forms.Select(),
        }

    def __init__(self, *args, **kwargs):
        is_edit = kwargs.pop('is_edit', False)
        super().__init__(*args, **kwargs)
        if not is_edit:
            # Oculta status de devolvido, danificado e perdido no cadastro
            self.fields['status'].choices = [
                (k, v) for k, v in self.fields['status'].choices if k in ['emprestado', 'em_uso', 'fornecido']
            ]
            self.fields['data_devolucao'].widget = forms.HiddenInput()
            self.fields['observacao_devolucao'].widget = forms.HiddenInput()
        else:
            # No modo edição, todos os status aparecem
            self.fields['status'].choices = EmprestimoEPI.STATUS_CHOICES

class EmprestimoEPIStatusForm(forms.ModelForm):
    class Meta:
        model = EmprestimoEPI
        fields = ['status', 'data_devolucao', 'observacao_devolucao']
        widgets = {
            'data_devolucao': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Campos de devolução só aparecem para status específicos
        self.fields['data_devolucao'].required = False
        self.fields['observacao_devolucao'].required = False
