from django.urls import path
from . import views

urlpatterns = [
    path('', views.base_view, name='base'),
    path('colaboradores/', views.colaborador_list, name='colaborador_list'),
    path('colaboradores/novo/', views.colaborador_create, name='colaborador_create'),
    path('colaboradores/<int:pk>/editar/', views.colaborador_update, name='colaborador_update'),
    path('colaboradores/<int:pk>/excluir/', views.colaborador_delete, name='colaborador_delete'),
]
