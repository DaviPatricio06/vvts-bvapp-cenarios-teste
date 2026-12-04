"""Rotas do projeto."""
from django.urls import path

from paineis import views

urlpatterns = [
    path("dashboard/", views.visualizar_dashboard, name="dashboard"),
    path("medicoes/", views.consulta_medicoes, name="consulta_medicoes"),
    # associação de /paineis/novo/ à view
    path("paineis/novo/", views.pagina_inclusao_painel, name="inclusao_painel"),
]
