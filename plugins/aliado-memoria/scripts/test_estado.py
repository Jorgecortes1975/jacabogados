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

from docx import Document  # noqa: E402

from generar_docx import IDENTIDAD, estado_desde_controles, generar  # noqa: E402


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


class BaseGenerador(unittest.TestCase):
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


class IntegracionConGenerador(BaseGenerador):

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

    def test_sin_controles_se_acepta_conditional_declarado(self):
        spec = self._spec(estado="CONDITIONAL")
        generar(spec, self.salida)
        self.assertEqual(spec["estado"], "CONDITIONAL")

    def test_pass_sin_controles_es_error(self):
        spec = self._spec(estado="PASS")
        with self.assertRaises(ValueError):
            generar(spec, self.salida)
        self.assertFalse(os.path.exists(self.salida))

    def test_pass_con_controles_que_cumplen_se_acepta(self):
        spec = self._spec(estado="PASS", controles=[ctl("C1", "critica", "cumple")])
        generar(spec, self.salida)
        self.assertEqual(spec["estado"], "PASS")

    def test_especificacion_de_ejemplo_sigue_funcionando(self):
        ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ejemplos", "ejemplo-sintetico.json")
        with open(ruta, encoding="utf-8") as f:
            spec = json.load(f)
        generar(spec, self.salida)
        self.assertTrue(os.path.exists(self.salida))


class ValidacionDeEspecificacion(BaseGenerador):
    def _falla(self, **extra):
        with self.assertRaises(ValueError):
            generar(self._spec(**extra), self.salida)
        self.assertFalse(os.path.exists(self.salida))

    def test_fila_con_mas_celdas_que_encabezados_es_error(self):
        self._falla(bloques=[{"tipo": "tabla", "encabezados": ["A", "B"], "filas": [["1", "2", "3"]]}])

    def test_fila_con_menos_celdas_que_encabezados_es_error(self):
        self._falla(bloques=[{"tipo": "tabla", "encabezados": ["A", "B"], "filas": [["1"]]}])

    def test_tabla_sin_encabezados_es_error(self):
        self._falla(bloques=[{"tipo": "tabla", "encabezados": [], "filas": []}])

    def test_tipo_de_bloque_desconocido_es_error(self):
        self._falla(bloques=[{"tipo": "imagen", "texto": "x"}])

    def test_parrafo_sin_texto_es_error(self):
        self._falla(bloques=[{"tipo": "p"}])

    def test_fecha_con_formato_invalido_es_error(self):
        self._falla(fecha_corte="10/12/2026")

    def test_fecha_en_formato_compacto_es_error(self):
        self._falla(fecha_corte="20260101")

    def test_controles_que_no_son_lista_es_error(self):
        self._falla(controles={"C1": "cumple"})

    def test_control_que_no_es_objeto_es_error(self):
        self._falla(controles=["C1"])

    def test_bloque_que_no_es_objeto_es_error(self):
        self._falla(bloques=["texto suelto"])

    def test_item_que_no_es_texto_es_error(self):
        self._falla(bloques=[{"tipo": "lista", "items": [5]}])

    def test_encabezado_que_no_es_texto_es_error(self):
        self._falla(bloques=[{"tipo": "tabla", "encabezados": [1, 2], "filas": [["a", "b"]]}])

    def test_encabezado_usa_la_identidad_institucional(self):
        generar(self._spec(estado="CONDITIONAL"), self.salida)
        encabezado = Document(self.salida).sections[0].header.paragraphs[0].text
        self.assertTrue(encabezado.startswith(IDENTIDAD))
        self.assertEqual(IDENTIDAD, "ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.")


if __name__ == "__main__":
    unittest.main(verbosity=2)
