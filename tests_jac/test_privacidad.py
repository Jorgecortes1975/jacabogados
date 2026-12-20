"""Pruebas de specs/002-seguridad-confidencialidad (FR-001 a FR-003, SC-001, SC-002)."""
import json
from datetime import datetime, timezone

import pytest

from jac.privacidad import (
    CONFIDENCIAL,
    PUBLICO,
    SENSIBLE,
    clasificar,
    minimizar_termino,
    registrar_consulta,
)


def test_historia_clinica_y_cedula_son_sensibles():
    texto = "Cliente C.C. 79.123.456. Adjunta historia clínica con diagnóstico de hipertensión."
    c = clasificar(texto)
    assert c.nivel == SENSIBLE
    assert "historia clínica" in c.hallazgos
    assert not c.permite_envio_externo()


def test_cedula_sola_es_confidencial_no_sensible():
    c = clasificar("Persona identificada con cédula 1020304050 solicita asesoría.")
    assert c.nivel == CONFIDENCIAL
    assert "número de cédula" in c.hallazgos


def test_correo_es_confidencial():
    assert clasificar("Escribir a cliente@example.com").nivel == CONFIDENCIAL


def test_texto_sin_datos_es_publico_y_puede_salir():
    c = clasificar("Ley 1437 de 2011, artículo 138, término de caducidad.")
    assert c.nivel == PUBLICO
    assert c.hallazgos == []
    assert c.permite_envio_externo()


def test_clasificacion_no_guarda_el_valor_detectado():
    c = clasificar("cédula 1020304050 y correo persona@correo.com")
    assert "1020304050" not in " ".join(c.hallazgos)
    assert "persona@correo.com" not in " ".join(c.hallazgos)


def test_minimizar_quita_cedula_correo_y_telefono():
    limpio = minimizar_termino("caducidad cédula 1020304050 contacto persona@correo.com 300 123 4567")
    assert "1020304050" not in limpio
    assert "persona@correo.com" not in limpio
    assert "300 123 4567" not in limpio
    assert "caducidad" in limpio


def test_minimizar_quita_nombre_de_cliente_indicado():
    limpio = minimizar_termino("despido de Juan Pérez sin justa causa", nombres_cliente=["Juan Pérez"])
    assert "Juan Pérez" not in limpio
    assert "despido" in limpio


def test_minimizar_nombre_sin_indicar_no_se_detecta_pero_se_puede_verificar():
    # Un nombre no indicado no puede borrarse: la prueba documenta el límite.
    limpio = minimizar_termino("despido de Juan Pérez")
    assert "Juan Pérez" in limpio


def test_minimizar_repite_limpieza_por_seguridad():
    # El nombre indicado aparece también con otra capitalización.
    limpio = minimizar_termino("caso JUAN PÉREZ laboral", nombres_cliente=["Juan Pérez"])
    assert "juan pérez" not in limpio.lower()


def test_registro_tiene_solo_cuatro_campos_y_sin_contenido(tmp_path):
    registro = tmp_path / "registro.jsonl"
    fecha = datetime(2026, 12, 20, 15, 0, tzinfo=timezone.utc)
    entrada = registrar_consulta(
        registro, fuente="croma", herramienta="corte_constitucional_rulings_search",
        termino="caducidad reparación directa", fecha=fecha,
    )
    assert set(entrada) == {"fecha", "fuente", "herramienta", "termino"}
    linea = json.loads(registro.read_text(encoding="utf-8").strip())
    assert linea == entrada
    assert linea["fecha"] == "2026-12-20T15:00:00+00:00"


def test_registro_es_acumulativo(tmp_path):
    registro = tmp_path / "registro.jsonl"
    registrar_consulta(registro, "croma", "h1", "t1")
    registrar_consulta(registro, "croma", "h2", "t2")
    assert len(registro.read_text(encoding="utf-8").strip().splitlines()) == 2


@pytest.mark.parametrize("texto", ["expediente de cliente con historia clínica", "cédula 1020304050"])
def test_nunca_clasifica_como_publico_un_dato_personal(texto):
    assert clasificar(texto).nivel != PUBLICO
