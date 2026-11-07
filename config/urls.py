"""Rotas do projeto."""
from django.urls import path

from paineis import views

urlpatterns = [
    # associação de /paineis/novo/ à view
    path("paineis/novo/", views.pagina_inclusao_painel, name="inclusao_painel"),
]
