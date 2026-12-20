"""Pruebas del CLI del agente: lectura sin reescribir configuración y mensajes sin sobreafirmar."""
import os
import shutil
import subprocess
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
AGENTE = RAIZ / "agente-juridico-especializado.js"


def correr(cfg: Path, *args: str) -> str:
    env = dict(os.environ, JAC_MCP_CONFIG=str(cfg))
    r = subprocess.run(["node", str(AGENTE), *args], env=env, capture_output=True,
                       text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    return r.stdout


@pytest.fixture
def cfg(tmp_path):
    destino = tmp_path / "mcp-config.json"
    shutil.copy(RAIZ / "mcp-config.json", destino)
    return destino


def test_fuentes_no_reescribe_configuracion(cfg):
    antes = cfg.read_bytes()
    correr(cfg, "fuentes")
    assert cfg.read_bytes() == antes


def test_activar_es_estable_entre_ejecuciones(cfg):
    correr(cfg, "activar")
    primera = cfg.read_bytes()
    correr(cfg, "activar")
    assert cfg.read_bytes() == primera


def test_activar_conserva_fecha_de_creacion(cfg):
    correr(cfg, "activar")
    creado = cfg.read_text(encoding="utf-8")
    correr(cfg, "activar")
    assert cfg.read_text(encoding="utf-8") == creado


def test_mensajes_no_sobreafirman(cfg):
    salida = correr(cfg, "activar")
    assert "✓ ACTIVA" not in salida
    assert "listo para consultas jurídicas autónomas" not in salida
    assert "CONFIGURADA" in salida and "PENDIENTE DE VERIFICACIÓN" in salida
    ayuda = correr(cfg, "help")
    assert "Sin alucinaciones" not in ayuda
    assert "FUENTES REGISTRADAS" in ayuda


def test_fuentes_indica_conector_real(cfg):
    salida = correr(cfg, "fuentes")
    assert "Conector local: SÍ" in salida or "Conector local: VÍA CROMA" in salida
