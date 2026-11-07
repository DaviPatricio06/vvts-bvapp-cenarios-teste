from django.shortcuts import render


def pagina_inclusao_painel(request):
    return render(request, "paineis/inclusao.html")
