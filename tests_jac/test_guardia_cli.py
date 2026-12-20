"""Integración de la guardia de privacidad en el CLI (spec 002, FR-002 y FR-003).

No hacen llamadas de red: la guardia bloquea antes de salir, y la consulta de norma
usa el catálogo local.
"""
import json

import pytest

from jac import cli


@pytest.fixture
def registro(tmp_path, monkeypatch):
    ruta = tmp_path / "registro.jsonl"
    monkeypatch.setenv("JAC_REGISTRO", str(ruta))
    return ruta


def test_bloquea_envio_con_historia_clinica(registro, capsys):
    codigo = cli.main(["norma", "historia clínica del cliente Ley 1437 de 2011"])
    assert codigo == 5
    assert "BLOQUEADO" in capsys.readouterr().err
    assert not registro.exists()


def test_bloquea_envio_con_cedula_en_consulta(registro, capsys):
    codigo = cli.main(["norma", "cédula 1020304050 Ley 1437 de 2011"])
    assert codigo == 5
    assert not registro.exists()


def test_texto_publico_pasa_y_queda_registrado(registro, capsys):
    codigo = cli.main(["norma", "Ley 1437 de 2011"])
    assert codigo == 0
    lineas = registro.read_text(encoding="utf-8").strip().splitlines()
    assert len(lineas) == 1
    entrada = json.loads(lineas[0])
    assert set(entrada) == {"fecha", "fuente", "herramienta", "termino"}
    assert entrada["herramienta"] == "norma"
    assert entrada["termino"] == "Ley 1437 de 2011"


def test_autorizo_envio_permite_y_minimiza_antes_de_enviar(registro, capsys):
    codigo = cli.main(["norma", "Ley 1437 de 2011 cédula 1020304050", "--autorizo-envio"])
    assert codigo == 0
    entrada = json.loads(registro.read_text(encoding="utf-8").strip().splitlines()[0])
    assert "1020304050" not in entrada["termino"]
    assert "Ley 1437 de 2011" in entrada["termino"]


def test_consulta_bloqueada_antes_de_red(registro, capsys):
    codigo = cli.main(["consulta", "Cliente con historia clínica cita T-008/20"])
    assert codigo == 5
    assert not registro.exists()


def test_agente_bloqueado_sin_claude_cli_ni_red(registro, capsys, monkeypatch):
    monkeypatch.setattr(cli.shutil, "which", lambda _: "/usr/bin/claude")
    codigo = cli.main(["agente", "diagnóstico de salud del cliente con cédula 1020304050"])
    assert codigo == 5
    assert not registro.exists()
