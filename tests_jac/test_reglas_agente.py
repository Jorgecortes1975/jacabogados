"""Reglas de trabajo del agente y plantilla de instrucciones (guía de trucos de Claude, adaptada)."""
from pathlib import Path

from jac import cli

RAIZ = Path(__file__).resolve().parent.parent


def test_prompt_incluye_consulta_y_reglas():
    p = cli._prompt_agente("cita T-008/20")
    assert "cita T-008/20" in p
    assert "pregunta antes de empezar" in p
    assert "no sigas corrigiendo en bucle" in p
    assert "PENDIENTE DE VERIFICACIÓN" in p
    assert "datos personales" in p


def test_plantilla_instrucciones_es_corta_y_sin_inventar():
    texto = (RAIZ / "jac" / "datos" / "instrucciones-personales.md").read_text(encoding="utf-8")
    lineas = [l for l in texto.splitlines() if l.strip() and not l.startswith("#")]
    instrucciones = [l for l in lineas if l.startswith(("Soy", "Respóndeme", "Dame", "Si falta", "No "))]
    assert 1 <= len(instrucciones) <= 6
    assert "PENDIENTE DE VERIFICACIÓN" in texto
    assert "inventes" in texto
