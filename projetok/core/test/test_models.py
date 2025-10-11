import pytest
from core.models import Colaborador, Equipamento, EmprestimoEPI

@pytest.mark.django_db
def test_colaborador_create(client):
    url = reverse('colaborador_create')
    data = {'nome': 'Teste', 'email': 'teste@exemplo.com', 'telefone': '123456789'}
    response = client.post(url, data)
    assert response.status_code == 302
    assert Colaborador.objects.filter(nome='Teste').exists()

@pytest.mark.django_db
def test_equipamento_create(client):
    url = reverse('equipamento_create')
    data = {'nome': 'Capacete', 'descricao': 'Proteção para cabeça'}
    response = client.post(url, data)
    assert response.status_code == 302
    assert Equipamento.objects.filter(nome='Capacete').exists()

@pytest.mark.django_db
def test_emprestimoepi_create(client):
    colaborador = Colaborador.objects.create(nome='Jonas', email='jonas@exemplo.com', telefone='123')
    equipamento = Equipamento.objects.create(nome='Luva', descricao='Proteção para mãos')
    url = reverse('epi_create')
    data = {
        'colaborador': colaborador.id,
        'equipamento': equipamento.id,
        'data_entrega': '2025-10-11T10:00',
        'data_prevista_devolucao': '2025-10-12T10:00',
        'status': 'emprestado',
    }
    response = client.post(url, data)
    assert response.status_code == 302
    assert EmprestimoEPI.objects.filter(colaborador=colaborador, equipamento=equipamento).exists()
import pytest
from django.urls import reverse


@pytest.mark.django_db
def test_homepage_view(client):
    print("Running test_homepage_view")
    url = reverse('perfil')
    response = client.get(url)
    assert response.status_code == 200
    #assert b"Welcome to the Equipment Loan System" in response.content.decore()
    #assert b"Outro" in response.content.decode()

