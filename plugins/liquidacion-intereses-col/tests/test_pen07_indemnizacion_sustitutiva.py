"""Pruebas de la versión PEN07 v1.0 (corrige los riesgos 1 a 3 de la auditoría de P6).

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.

Riesgo 1: días con fechas en texto que se volvían 0 sin aviso.
Riesgo 2: meses sin validación ("6" frente a "06") y búsqueda ordenada por etiqueta de texto.
Riesgo 3: periodos sin porcentaje de cotización (anteriores a 1967) que diluían el promedio.

Los valores esperados del caso base se calcularon a mano en el comentario. Las pruebas del libro
de Excel lo recalculan con LibreOffice y se omiten si LibreOffice no está instalado.
"""
import datetime as dt
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from decimal import Decimal

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import calculos_pensionales as cp  # noqa: E402
import construir_pen07_institucional as pen07  # noqa: E402

# Caso a mano: índices y porcentajes sintéticos.
INDICE = {(2020, 1): 100, (2021, 3): 120, (2022, 5): 150, (1966, 6): 50, (1967, 2): 55}
PORC = {(2020, 1): 16, (2021, 3): 10, (1967, 2): 6}
RECL = dt.date(2022, 5, 15)
BASE = [
    (2020, 1, 1, 2020, 1, 28, 3000000),   # 28 días = 4 semanas, 16 %, índice 100
    (2021, 3, 1, 2021, 3, 14, 1500000),   # 14 días = 2 semanas, 10 %, índice 120
]
PRE_1967 = (1966, 6, 1, 1967, 2, 28, 800000)


class FechaEstricta(unittest.TestCase):
    """Riesgos 1 y 2."""

    def test_fecha_valida(self):
        self.assertEqual(cp.fecha_estricta(2012, 6, 30), dt.date(2012, 6, 30))

    def test_rechaza_mes_en_texto(self):
        with self.assertRaises(ValueError):
            cp.fecha_estricta(2012, "06", 1)
        with self.assertRaises(ValueError):
            cp.fecha_estricta(2012, "6", 1)

    def test_rechaza_mes_fuera_de_rango_y_dia_inexistente(self):
        with self.assertRaises(ValueError):
            cp.fecha_estricta(2012, 13, 1)
        with self.assertRaises(ValueError):
            cp.fecha_estricta(2012, 4, 31)       # DATE() de Excel lo desbordaría al 1 de mayo
        with self.assertRaises(ValueError):
            cp.fecha_estricta(2023, 2, 29)

    def test_rechaza_booleanos_y_decimales(self):
        with self.assertRaises(ValueError):
            cp.fecha_estricta(2012, True, 1)
        with self.assertRaises(ValueError):
            cp.fecha_estricta(2012, 6.0, 1)


class IndemnizacionPorPeriodos(unittest.TestCase):

    def test_caso_a_mano(self):
        # Indexado: 3.000.000 × 150/100 = 4.500.000; 1.500.000 × 150/120 = 1.875.000.
        # SC = 6. Promedio = (4 × 4.500.000 + 2 × 1.875.000) / 6 = 3.625.000.
        # SBC = 3.625.000 / 30 × 7 = 845.833,33. PPC = (4 × 16 + 2 × 10) / 6 = 14.
        # I = 845.833,333… × 6 × 14 / 100 = 710.500,00.
        r = cp.indemnizacion_sustitutiva_periodos(BASE, RECL, INDICE, PORC)
        self.assertEqual(r["estado"], "OK")
        self.assertEqual(r["dias_total"], 42)
        self.assertEqual(r["semanas_total"], Decimal("6.0000"))
        self.assertEqual(r["sbc_semanal"], Decimal("845833.33"))
        self.assertEqual(r["ppc_pct"], Decimal("14.0000"))
        self.assertEqual(r["valor_indemnizacion"], Decimal("710500.00"))

    def test_fecha_invalida_bloquea_y_no_da_cero(self):
        r = cp.indemnizacion_sustitutiva_periodos(BASE + [(2021, 4, 1, 2021, 4, 31, 1000000)], RECL, INDICE, PORC)
        self.assertEqual(r["estado"], "BLOQUEADO")
        self.assertNotIn("valor_indemnizacion", r)
        self.assertTrue(any("Día inexistente" in e for e in r["errores"]))

    def test_mes_en_texto_bloquea(self):
        r = cp.indemnizacion_sustitutiva_periodos([(2020, "01", 1, 2020, 1, 28, 3000000)], RECL, INDICE, PORC)
        self.assertEqual(r["estado"], "BLOQUEADO")

    def test_periodo_anterior_a_1967_bloquea(self):
        # Sin el bloqueo, el periodo contaría en SC con 0 % y el PPC bajaría de 14 %.
        r = cp.indemnizacion_sustitutiva_periodos(BASE + [PRE_1967], RECL, INDICE, PORC)
        self.assertEqual(r["estado"], "BLOQUEADO")
        self.assertTrue(any("anterior a la serie de 1967" in e for e in r["errores"]))

    def test_exclusion_motivada_permite_liquidar(self):
        r = cp.indemnizacion_sustitutiva_periodos(
            BASE + [PRE_1967 + ("Sin certificación del porcentaje; se reclama aparte",)], RECL, INDICE, PORC)
        self.assertEqual(r["estado"], "OK")
        self.assertEqual(r["valor_indemnizacion"], Decimal("710500.00"))
        self.assertEqual(len(r["excluidos"]), 1)

    def test_exclusion_sin_motivo_bloquea(self):
        r = cp.indemnizacion_sustitutiva_periodos(BASE + [PRE_1967 + ("  ",)], RECL, INDICE, PORC)
        self.assertEqual(r["estado"], "BLOQUEADO")

    def test_porcentaje_certificado_cargado_permite_liquidar(self):
        porc = {**PORC, (1966, 6): 6}
        r = cp.indemnizacion_sustitutiva_periodos(BASE + [PRE_1967], RECL, INDICE, porc)
        self.assertEqual(r["estado"], "OK")

    def test_falta_indice_de_reclamacion_bloquea(self):
        r = cp.indemnizacion_sustitutiva_periodos(BASE, dt.date(2023, 1, 1), INDICE, PORC)
        self.assertEqual(r["estado"], "BLOQUEADO")


@unittest.skipUnless(shutil.which("soffice"), "LibreOffice no disponible")
class LibroExcel(unittest.TestCase):
    """El libro reproduce la referencia en Python y bloquea en los mismos casos."""

    ESCENARIOS = {
        "base": (BASE, PORC),
        "dia_inexistente": (BASE + [(2021, 4, 1, 2021, 4, 31, 1000000)], PORC),
        "mes_texto": (BASE + [(2020, "06", 1, 2020, 6, 30, 1000000)], PORC),
        "pre1967": (BASE + [PRE_1967], PORC),
        "pre1967_excluido": (BASE + [PRE_1967 + ("Sin certificación",)], PORC),
        "real_ipc": None,
    }

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        rutas = []
        for nombre, esc in cls.ESCENARIOS.items():
            ruta = os.path.join(cls.tmp, f"{nombre}.xlsx")
            if esc is None:
                ipc = pen07.cargar_ipc()
                porc = {k: (13.5 if k[0] < 2010 else 16) for k in ipc}
                cls.real = ([(2008, 3, 1, 2009, 12, 31, 1000000), (2012, 6, 1, 2015, 6, 30, 2000000),
                             (2020, 2, 1, 2022, 3, 31, 2500000)], ipc, porc, dt.date(2024, 6, 30))
                pen07.construir(ruta, ipc, porc, cls.real[0], cls.real[3])
            else:
                pen07.construir(ruta, INDICE, esc[1], esc[0], RECL)
            rutas.append(ruta)
        out = os.path.join(cls.tmp, "rc")
        subprocess.run(["soffice", "--headless", "--calc", "--convert-to", "xlsx", "--outdir", out] + rutas,
                       capture_output=True, timeout=300, check=True)
        from openpyxl import load_workbook
        cls.libros = {n: load_workbook(os.path.join(out, f"{n}.xlsx"), data_only=True) for n in cls.ESCENARIOS}

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def _res(self, n):
        return self.libros[n]["6 RESULTADOS"]

    def _ctrl(self, n):
        return [self.libros[n]["9 CONTROL DE CALIDAD"].cell(i, 3).value for i in range(3, 9)]

    def test_caso_base_coincide_con_python(self):
        res = self._res("base")
        self.assertEqual(res["B10"].value, "OK")
        self.assertAlmostEqual(res["B11"].value, 710500.00, places=2)
        self.assertEqual(self._ctrl("base"), ["OK"] * 6)

    def test_caso_con_ipc_real_coincide_con_python(self):
        per, ipc, porc, fr = self.real
        esperado = cp.indemnizacion_sustitutiva_periodos(per, fr, ipc, porc)["valor_indemnizacion"]
        self.assertAlmostEqual(self._res("real_ipc")["B11"].value, float(esperado), places=2)

    def test_dia_inexistente_bloquea(self):
        self.assertEqual(self._res("dia_inexistente")["B11"].value, "BLOQUEADO")
        self.assertEqual(self._ctrl("dia_inexistente")[1], "ERROR")

    def test_mes_en_texto_bloquea(self):
        self.assertEqual(self._res("mes_texto")["B11"].value, "BLOQUEADO")
        estado = self.libros["mes_texto"]["5 MOTOR DE CÁLCULO"]["J10"].value
        self.assertTrue(estado.startswith("ERROR"))

    def test_periodo_anterior_a_1967_bloquea_con_mensaje(self):
        self.assertEqual(self._res("pre1967")["B11"].value, "BLOQUEADO")
        self.assertEqual(self._ctrl("pre1967")[3], "ERROR")
        estado = self.libros["pre1967"]["5 MOTOR DE CÁLCULO"]["J10"].value
        self.assertIn("anterior a 1967", estado)

    def test_exclusion_motivada_liquida_e_informa(self):
        self.assertAlmostEqual(self._res("pre1967_excluido")["B11"].value, 710500.00, places=2)
        self.assertIn("Sin certificación", self.libros["pre1967_excluido"]["7 INFORME"]["A6"].value)


if __name__ == "__main__":
    unittest.main()
