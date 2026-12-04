import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

import pytest


PROJECT_ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def app_server(tmp_path):
    """Inicia o app Django e fornece dados JSON temporários para o UC001."""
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
    ambiente["PYTHONPATH"] = str(PROJECT_ROOT)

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
                raise RuntimeError("O servidor Django encerrou antes de iniciar.")
            try:
                with urlopen(url, timeout=0.2):
                    break
            except HTTPError:
                break
            except URLError:
                time.sleep(0.1)
        else:
            raise RuntimeError("O servidor Django não iniciou no tempo esperado.")

        yield url
    finally:
        processo.terminate()
        try:
            processo.wait(timeout=5)
        except subprocess.TimeoutExpired:
            processo.kill()
            processo.wait(timeout=5)
