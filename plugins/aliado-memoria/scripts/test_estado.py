#!/usr/bin/env python3
"""Pruebas de la regla de estado y de la integración con el generador.

Uso: python3 test_estado.py
"""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from generar_docx import estado_desde_controles, generar  # noqa: E402


def ctl(id_, sev, res):
    return {"id": id_, "descripcion": id_, "severidad": sev, "resultado": res}


class ReglaDeEstado(unittest.TestCase):
    def test_todo_cumple_da_pass(self):
        c = [ctl("C1", "critica", "cumple"), ctl("M1", "mayor", "cumple"), ctl("m1", "menor", "cumple")]
        self.assertEqual(estado_desde_controles(c), "PASS")

    def test_mayor_que_no_cumple_da_conditional(self):
        c = [ctl("C1", "critica", "cumple"), ctl("M1", "mayor", "no_cumple")]
        self.assertEqual(estado_desde_controles(c), "CONDITIONAL")

    def test_mayor_no_verificado_da_conditional(self):
        c = [ctl("C1", "critica", "cumple"), ctl("M1", "mayor", "no_verificado")]
        self.assertEqual(estado_desde_controles(c), "CONDITIONAL")

    def test_critico_que_no_cumple_da_blocked(self):
        c = [ctl("C1", "critica", "no_cumple"), ctl("M1", "mayor", "cumple")]
        self.assertEqual(estado_desde_controles(c), "BLOCKED")

    def test_critico_no_verificado_da_blocked(self):
        # Un control crítico sin verificar no se declara cumplido.
        c = [ctl("C2", "critica", "no_verificado"), ctl("M1", "mayor", "cumple")]
        self.assertEqual(estado_desde_controles(c), "BLOCKED")

    def test_menor_que_no_cumple_no_cambia_el_estado(self):
        c = [ctl("C1", "critica", "cumple"), ctl("m1", "menor", "no_cumple")]
        self.assertEqual(estado_desde_controles(c), "PASS")

    def test_lista_vacia_es_error(self):
        with self.assertRaises(ValueError):
            estado_desde_controles([])

    def test_severidad_invalida_es_error(self):
        with self.assertRaises(ValueError):
            estado_desde_controles([ctl("X", "alta", "cumple")])

    def test_resultado_invalido_es_error(self):
        with self.assertRaises(ValueError):
            estado_desde_controles([ctl("X", "critica", "ok")])


class IntegracionConGenerador(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.salida = os.path.join(self.tmp, "salida.docx")

    def _spec(self, **extra):
        spec = {
            "titulo": "Prueba",
            "codigo_asunto": "ASU-000",
            "fecha_corte": "2026-01-01",
            "reservado": True,
            "responsable": "Abogado (prueba)",
            "bloques": [{"tipo": "p", "texto": "Texto de prueba."}],
        }
        spec.update(extra)
        return spec

    def test_estado_se_calcula_desde_controles(self):
        spec = self._spec(controles=[ctl("C1", "critica", "no_verificado")])
        generar(spec, self.salida)
        self.assertEqual(spec["estado"], "BLOCKED")
        self.assertTrue(os.path.exists(self.salida))

    def test_estado_declarado_distinto_es_error(self):
        spec = self._spec(estado="PASS", controles=[ctl("C1", "critica", "no_cumple")])
        with self.assertRaises(ValueError):
            generar(spec, self.salida)
        self.assertFalse(os.path.exists(self.salida))

    def test_estado_declarado_igual_se_acepta(self):
        spec = self._spec(estado="CONDITIONAL", controles=[ctl("M1", "mayor", "no_cumple")])
        generar(spec, self.salida)
        self.assertEqual(spec["estado"], "CONDITIONAL")

    def test_sin_controles_se_conserva_el_comportamiento_anterior(self):
        spec = self._spec(estado="PASS")
        generar(spec, self.salida)
        self.assertEqual(spec["estado"], "PASS")

    def test_especificacion_de_ejemplo_sigue_funcionando(self):
        ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ejemplos", "ejemplo-sintetico.json")
        with open(ruta, encoding="utf-8") as f:
            spec = json.load(f)
        generar(spec, self.salida)
        self.assertTrue(os.path.exists(self.salida))


if __name__ == "__main__":
    unittest.main(verbosity=2)
