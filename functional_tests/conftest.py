import json
import os
import socket
import subprocess
import sys
import time
from contextlib import contextmanager
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

import pytest
from playwright.sync_api import sync_playwright


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def pytest_addoption(parser):
    parser.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Executa os testes funcionais com o navegador visível (padrão).",
    )


@pytest.fixture
def app_server(tmp_path):
    """Inicia o app Django e fornece dados JSON temporários para o UC001."""
    with _iniciar_app_server(tmp_path) as url:
        yield url


@pytest.fixture(scope="session")
def navegador():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=False,
            slow_mo=50,
        )
        yield browser
        browser.close()


@pytest.fixture
def page(navegador):
    contexto = navegador.new_context(locale="pt-BR")
    pagina = contexto.new_page()
    pagina.set_default_timeout(5000)
    yield pagina
    contexto.close()


@pytest.fixture(params=("csv", "excel"))
def app_server_com_falha_exportacao(tmp_path, request):
    """Inicia o servidor com falha de exportação simulada para cada formato."""
    formato = request.param
    with _iniciar_app_server(tmp_path, formato_falha=formato) as url:
        yield url, formato


@pytest.fixture
def dados_dashboard_json(tmp_path):
    """Cria um arquivo JSON temporário usado nos testes de dashboard."""
    dados_dashboard = {
        "usina": "Solar Alfa",
        "geracao_atual": {"valor": "184.5", "unidade": "kWh"},
        "inversores": [
            {"codigo": "INV-01", "status": "Online"},
            {"codigo": "INV-02", "status": "Online"},
        ],
        "indicadores_desempenho": [
            {"nome": "Indicador A", "valor": "93.2", "unidade": "%"}
        ],
    }
    arquivo_dashboard = tmp_path / "dashboard.json"
    arquivo_dashboard.write_text(json.dumps(dados_dashboard), encoding="utf-8")
    return arquivo_dashboard


@pytest.fixture
def app_server_dashboard(dados_dashboard_json, tmp_path):
    """Inicia o app com uma massa JSON conhecida para o UC003."""
    with _iniciar_app_server(
        tmp_path,
        variaveis_ambiente={
            "BVAPP_DASHBOARD_DATA_FILE": str(dados_dashboard_json)
        },
        perfil=("Gestor", "gestor"),
    ) as url:
        yield url


@pytest.fixture
def app_server_dashboard_atualizacao(dados_dashboard_json, tmp_path):
    """Inicia o servidor e fornece o arquivo para simular nova geração."""
    with _iniciar_app_server(
        tmp_path,
        variaveis_ambiente={
            "BVAPP_DASHBOARD_DATA_FILE": str(dados_dashboard_json)
        },
        perfil=("Gestor", "gestor"),
    ) as url:
        yield url, dados_dashboard_json


@pytest.fixture
def app_server_dashboard_inversor_offline(dados_dashboard_json, tmp_path):
    """Inicia o dashboard com INV-01 online e INV-02 offline."""
    dados = json.loads(dados_dashboard_json.read_text(encoding="utf-8"))
    dados["inversores"][1]["status"] = "Offline"
    dados_dashboard_json.write_text(json.dumps(dados), encoding="utf-8")

    with _iniciar_app_server(
        tmp_path,
        variaveis_ambiente={
            "BVAPP_DASHBOARD_DATA_FILE": str(dados_dashboard_json)
        },
        perfil=("Gestor", "gestor"),
    ) as url:
        yield url


@pytest.fixture(
    params=(
        ("Gestor", "gestor"),
        ("Operador de Usina", "operador"),
        ("Técnico de Manutenção", "tecnico"),
    ),
    ids=("gestor", "operador", "tecnico"),
)
def app_server_dashboard_perfil(request, dados_dashboard_json, tmp_path):
    """Cria uma conta isolada para cada perfil autorizado pelo CA05."""
    perfil, username = request.param
    with _iniciar_app_server(
        tmp_path,
        variaveis_ambiente={
            "BVAPP_DASHBOARD_DATA_FILE": str(dados_dashboard_json)
        },
        perfil=(perfil, username),
    ) as url:
        yield url, username


@pytest.fixture
def dados_relatorio_divergencias_json(tmp_path):
    """Massa local de demonstração compartilhada pelos testes de relatório."""
    dados = [
        {
            "mes_ano": "03/2026",
            "usina": "Solar Alfa",
            "energia_medida": "1.000 kWh",
            "energia_faturada": "950 kWh",
            "diferenca_absoluta": "50 kWh",
            "diferenca_percentual": "5,26%",
            "status": "Fora da tolerância",
        },
        {
            "mes_ano": "04/2026",
            "usina": "Solar Beta",
            "energia_medida": "800 kWh",
            "energia_faturada": "760 kWh",
            "diferenca_absoluta": "40 kWh",
            "diferenca_percentual": "5,26%",
            "status": "Fora da tolerância",
        },
    ]
    arquivo = tmp_path / "relatorio_divergencias.json"
    arquivo.write_text(json.dumps(dados), encoding="utf-8")
    return arquivo


@pytest.fixture
def app_server_relatorio_divergencias(
    dados_relatorio_divergencias_json, tmp_path
):
    """Servidor com exemplos precomputados de divergência para o UC007."""
    with _iniciar_app_server(
        tmp_path,
        variaveis_ambiente={
            "BVAPP_DIVERGENCIAS_DATA_FILE": str(
                dados_relatorio_divergencias_json
            )
        },
        perfil=("Gestor", "gestor"),
    ) as url:
        yield url


@pytest.fixture(
    params=(
        ("Gestor", "gestor"),
        ("Tesoureiro", "tesoureiro"),
        ("Operador de Usina", "operador"),
    ),
    ids=("gestor", "tesoureiro", "operador"),
)
def app_server_relatorio_perfil(
    request, tmp_path, dados_relatorio_divergencias_json
):
    """Servidor com conta em cada perfil coberto pelo UC010."""
    perfil, username = request.param
    with _iniciar_app_server(
        tmp_path,
        variaveis_ambiente={
            "BVAPP_DIVERGENCIAS_DATA_FILE": str(
                dados_relatorio_divergencias_json
            )
        },
        perfil=(perfil, username),
    ) as url:
        yield url, username, perfil


@contextmanager
def _iniciar_app_server(
    tmp_path, formato_falha=None, variaveis_ambiente=None, perfil=None
):
    medicoes = [
        {
            "timestamp": "2026-03-05T10:00:00-03:00",
            "inversor": "INV-01",
            "usina": "Solar Alfa",
            "valor": "125.50",
        },
        {
            "timestamp": "2026-03-20T11:30:00-03:00",
            "inversor": "INV-01",
            "usina": "Solar Alfa",
            "valor": "130.25",
        },
        {
            "timestamp": "2026-03-12T09:15:00-03:00",
            "inversor": "INV-03",
            "usina": "Solar Beta",
            "valor": "98.00",
        },
    ]
    arquivo_dados = tmp_path / "medicoes.json"
    arquivo_dados.write_text(json.dumps(medicoes), encoding="utf-8")

    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        porta = listener.getsockname()[1]

    url = f"http://127.0.0.1:{porta}"
    ambiente = os.environ.copy()
    ambiente["DJANGO_SETTINGS_MODULE"] = "config.settings"
    ambiente["BVAPP_DATA_FILE"] = str(arquivo_dados)
    ambiente["BVAPP_AUTH_DB_FILE"] = str(tmp_path / "auth.sqlite3")
    ambiente["PYTHONPATH"] = str(PROJECT_ROOT)
    ambiente.pop("BVAPP_TEST_EXPORT_FAILURE_FORMAT", None)

    if formato_falha:
        ambiente["BVAPP_TEST_EXPORT_FAILURE_FORMAT"] = formato_falha

    if variaveis_ambiente:
        ambiente.update(variaveis_ambiente)

    if perfil:
        subprocess.run(
            [sys.executable, "manage.py", "migrate", "--noinput"],
            cwd=PROJECT_ROOT,
            env=ambiente,
            check=True,
            stdout=subprocess.DEVNULL,
        )
        nome_perfil, username = perfil
        script = (
            "from django.contrib.auth.models import User, Group; "
            f"u=User.objects.create_user({username!r}, password='teste123'); "
            f"g=Group.objects.create(name={nome_perfil!r}); u.groups.add(g)"
        )
        subprocess.run(
            [sys.executable, "manage.py", "shell", "-c", script],
            cwd=PROJECT_ROOT,
            env=ambiente,
            check=True,
            stdout=subprocess.DEVNULL,
        )

    processo = subprocess.Popen(
        [
            sys.executable,
            "manage.py",
            "runserver",
            f"127.0.0.1:{porta}",
            "--noreload",
        ],
        cwd=PROJECT_ROOT,
        env=ambiente,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    try:
        for _ in range(50):
            if processo.poll() is not None:
                raise RuntimeError(
                    "O servidor Django encerrou antes de iniciar."
                )

            try:
                with urlopen(url, timeout=0.2):
                    break
            except HTTPError:
                break
            except URLError:
                time.sleep(0.1)
        else:
            raise RuntimeError(
                "O servidor Django não iniciou no tempo esperado."
            )

        yield url
    finally:
        processo.terminate()
        try:
            processo.wait(timeout=5)
        except subprocess.TimeoutExpired:
            processo.kill()
            processo.wait(timeout=5)