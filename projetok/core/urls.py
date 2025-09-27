from django.urls import path
from . import views

urlpatterns = [
    path('', views.base_view, name='base'),
    # Colaboradores
    path('colaboradores/', views.colaborador_list, name='colaborador_list'),
    path('colaboradores/novo/', views.colaborador_create, name='colaborador_create'),
    path('colaboradores/<int:pk>/editar/', views.colaborador_update, name='colaborador_update'),
    path('colaboradores/<int:pk>/excluir/', views.colaborador_delete, name='colaborador_delete'),
    # Equipamentos
    path('equipamentos/', views.equipamento_list, name='equipamento_list'),
    path('equipamentos/novo/', views.equipamento_create, name='equipamento_create'),
    path('equipamentos/<int:pk>/editar/', views.equipamento_update, name='equipamento_update'),
    path('equipamentos/<int:pk>/excluir/', views.equipamento_delete, name='equipamento_delete'),
    # Controle de EPI
    path('epis/', views.epi_list, name='epi_list'),
    path('epis/novo/', views.epi_create, name='epi_create'),
    path('epis/<int:pk>/editar/', views.epi_update, name='epi_update'),
    path('epis/<int:pk>/excluir/', views.epi_delete, name='epi_delete'),
    # Relatórios de EPI
    path('relatorio-epis/', views.epi_report, name='epi_report'),
    path('relatorio-epis/<int:pk>/status/', views.epi_status_update, name='epi_status_update'),
    # Perfil do Jonas
    path('perfil/', views.perfil_view, name='perfil'),
]
