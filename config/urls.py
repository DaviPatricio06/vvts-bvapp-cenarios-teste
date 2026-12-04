"""Rotas do projeto."""
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from paineis import views

urlpatterns = [
    path(
        "accounts/login/",
        LoginView.as_view(template_name="registration/login.html"),
        name="login",
    ),
    path("accounts/logout/", LogoutView.as_view(), name="logout"),
    path("dashboard/dados/", views.obter_dados_dashboard, name="dashboard_dados"),
    path("dashboard/", views.visualizar_dashboard, name="dashboard"),
    path("medicoes/", views.consulta_medicoes, name="consulta_medicoes"),
    path(
        "relatorio-divergencias/",
        views.visualizar_relatorio_divergencias,
        name="relatorio_divergencias",
    ),
    # associação de /paineis/novo/ à view
    path("paineis/novo/", views.pagina_inclusao_painel, name="inclusao_painel"),
]
