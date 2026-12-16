"""Pruebas de la plantilla ALIADO_PEN07 v1.1 y de scripts/indemnizacion_sustitutiva.py.

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.

Cada riesgo de casos/auditoria_P6_indemnizacion_sustitutiva.md (hallazgos 1, 2 y 3) tiene dos
pruebas: una que reproduce el comportamiento defectuoso de P6 y otra que demuestra la
corrección. Los valores esperados se calculan a mano en los comentarios.

Las pruebas sobre el libro .xlsx lo recalculan con LibreOffice (soffice) y se omiten si no
está instalado.
"""
import bisect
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
import indemnizacion_sustitutiva as isv  # noqa: E402

from openpyxl import Workbook, load_workbook  # noqa: E402

SOFFICE = shutil.which("soffice") or shutil.which("libreoffice")
D = dt.date


def recalcular(ruta, carpeta):
    """Abre el libro en LibreOffice sin interfaz, recalcula y lo relee con valores."""
    salida = os.path.join(carpeta, "recalculado")
    os.makedirs(salida, exist_ok=True)
    perfil = "file://" + os.path.join(carpeta, "perfil_lo")
    subprocess.run([SOFFICE, f"-env:UserInstallation={perfil}", "--headless", "--calc",
                    "--convert-to", "xlsx", "--outdir", salida, ruta],
                   check=True, capture_output=True, timeout=180)
    return load_workbook(os.path.join(salida, os.path.basename(ruta)), data_only=True)


# Tabla e IPC sintéticos para el cálculo a mano.
IPC_SINT = {(2008, 1): 100, (2010, 1): 125, (2010, 6): 150}
PCT_SINT = {(2008, 1): 16, (2010, 1): 16}


class CalculoDeReferencia(unittest.TestCase):

    def test_caso_calculado_a_mano(self):
        # P1: 2008-01-01 a 2008-01-28 = 28 días = 4 semanas; 1.000.000 × 150/100 = 1.500.000
        # P2: 2010-01-01 a 2010-01-14 = 14 días = 2 semanas; 2.000.000 × 150/125 = 2.400.000
        # Σ semanas = 6; Σ sem × sal = 6.000.000 + 4.800.000 = 10.800.000 → promedio 1.800.000
        # SBC semanal = 1.800.000 / 30 × 7 = 420.000; % ponderado = 16
        # Indemnización = 420.000 × 6 × 16 / 100 = 403.200
        r = isv.indemnizacion_sustitutiva_por_periodos(
            [(D(2008, 1, 1), D(2008, 1, 28), 1000000), (D(2010, 1, 1), D(2010, 1, 14), 2000000)],
            D(2010, 6, 30), IPC_SINT, PCT_SINT, True, True)
        self.assertEqual(r["dias_total"], 42)
        self.assertEqual(r["semanas_total"], Decimal("6.0000"))
        self.assertEqual(r["salario_base_semanal"], Decimal("420000.00"))
        self.assertEqual(r["porcentaje_ponderado_pct"], Decimal("16.0000"))
        self.assertEqual(r["valor_indemnizacion"], Decimal("403200.00"))
        self.assertTrue(r["condiciones_cumplidas"])

    def test_tabla_de_porcentajes_verificados(self):
        t = isv.porcentajes_verificados()
        self.assertNotIn((1994, 3), t)                  # antes de la vigencia (art. 151)
        self.assertEqual(t[(1994, 4)], Decimal("11.5"))  # 8 + 3,5
        self.assertEqual(t[(1995, 12)], Decimal("12.5"))  # 9 + 3,5
        self.assertEqual(t[(2003, 12)], Decimal("13.5"))  # Ley 797, art. 7
        self.assertEqual(t[(2004, 1)], Decimal("14.5"))
        self.assertEqual(t[(2005, 6)], Decimal("15"))
        self.assertEqual(t[(2007, 12)], Decimal("15.5"))
        self.assertEqual(t[(2008, 1)], Decimal("16"))   # Decreto 4982 de 2007

    def test_periodo_que_cruza_cambio_de_tasa_se_rechaza(self):
        with self.assertRaisesRegex(ValueError, "divídalo"):
            isv.indemnizacion_sustitutiva_por_periodos(
                [(D(2003, 12, 1), D(2004, 1, 31), 1000000)], D(2024, 6, 30),
                pen07.cargar_ipc(), isv.porcentajes_verificados(), True, True)

    def test_version_anterior_sin_cambios(self):
        # La función por semanas de calculos_pensionales.py se conserva igual.
        r = cp.indemnizacion_sustitutiva(100000, [(120, 16), (40, 10)], True, True)
        self.assertEqual(r["valor_indemnizacion"], Decimal("2320000.00"))


class Hallazgo1DiasConFechasEnTexto(unittest.TestCase):

    @staticmethod
    def _dias_legacy(anio, mes, dia_ini, dia_fin):
        """Réplica de P6: fecha armada como texto; cualquier error se convierte en 0 días."""
        try:
            ini = dt.datetime.strptime(f"{anio}-{mes}-{dia_ini}", "%Y-%m-%d").date()
            fin = dt.datetime.strptime(f"{anio}-{mes}-{dia_fin}", "%Y-%m-%d").date()
            return (fin - ini).days + 1
        except ValueError:
            return 0  # IFERROR(…, 0)

    def test_reproduce_cero_silencioso(self):
        # 31 de junio no existe: P6 devuelve 0 días y el periodo desaparece sin aviso.
        self.assertEqual(self._dias_legacy(2012, "06", "01", "31"), 0)
        r = cp.indemnizacion_sustitutiva(100000, [(0, 16), (100, 16)], True, True)
        self.assertEqual(r["semanas_total"], 100)  # el periodo de cero días no se nota

    def test_corrige_fechas_invalidas_e_invertidas(self):
        ipc, pct = pen07.cargar_ipc(), isv.porcentajes_verificados()
        with self.assertRaisesRegex(ValueError, "deben ser fechas"):
            isv.indemnizacion_sustitutiva_por_periodos(
                [("2012-06-01", "2012-06-31", 1000000)], D(2024, 6, 30), ipc, pct, True, True)
        with self.assertRaisesRegex(ValueError, "anterior a la inicial"):
            isv.indemnizacion_sustitutiva_por_periodos(
                [(D(2012, 6, 30), D(2012, 6, 1), 1000000)], D(2024, 6, 30), ipc, pct, True, True)


class Hallazgo2MesSinCeroALaIzquierda(unittest.TestCase):

    def test_reproduce_busqueda_de_otro_mes(self):
        # P6 busca la etiqueta "AAAA-M" en una columna ordenada con coincidencia aproximada.
        etiquetas = [f"2012-{m:02d}" for m in range(1, 13)] + ["2013-01"]
        pos = bisect.bisect_right(etiquetas, "2012-6") - 1   # MATCH(…, 1)
        self.assertEqual(etiquetas[pos], "2012-12")           # devuelve diciembre, no junio

    def test_corrige_con_mes_estricto_y_fechas(self):
        self.assertEqual(isv.parsear_mes("2012-06"), (2012, 6))
        for malo in ("2012-6", "2012-13", "12-06", "2012/06"):
            with self.assertRaises(ValueError):
                isv.parsear_mes(malo)
        # Con fechas reales, el IPC usado es el de junio de 2012.
        ipc = pen07.cargar_ipc()
        r = isv.indemnizacion_sustitutiva_por_periodos(
            [(D(2012, 6, 1), D(2012, 6, 30), 1000000)], D(2024, 6, 30), ipc,
            isv.porcentajes_verificados(), True, True)
        esperado = Decimal("1000000") * Decimal(str(ipc[(2024, 6)])) / Decimal(str(ipc[(2012, 6)]))
        self.assertEqual(r["filas"][0]["salario_indexado"], esperado)


class Hallazgo3PeriodosSinPorcentaje(unittest.TestCase):

    def test_reproduce_dilucion_del_promedio(self):
        # P6 toma 0 % para un periodo de 1965 y cuenta sus semanas: (100 × 0 + 100 × 16) / 200 = 8 %.
        r = cp.indemnizacion_sustitutiva(100000, [(100, 0), (100, 16)], True, True)
        self.assertEqual(r["porcentaje_ponderado_pct"], Decimal("8.0000"))

    def test_corrige_bloqueando_el_calculo(self):
        ipc, pct = pen07.cargar_ipc(), isv.porcentajes_verificados()
        with self.assertRaisesRegex(ValueError, "antes de enero de 1967"):
            isv.indemnizacion_sustitutiva_por_periodos(
                [(D(1965, 1, 1), D(1965, 12, 31), 500), (D(2010, 1, 1), D(2010, 12, 31), 1000000)],
                D(2024, 6, 30), ipc, pct, True, True)
        # Entre 1967 y marzo de 1994 tampoco hay porcentaje verificado: bloqueo, no 0 %.
        with self.assertRaisesRegex(ValueError, "sin porcentaje de cotización verificado"):
            isv.indemnizacion_sustitutiva_por_periodos(
                [(D(1980, 1, 1), D(1980, 12, 31), 5000)], D(2024, 6, 30), ipc, pct, True, True)


@unittest.skipUnless(SOFFICE, "LibreOffice no está instalado")
class LibroPEN07(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.ipc = pen07.cargar_ipc()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _libro(self, periodos, nombre="pen07.xlsx", **extra):
        caso = dict(pen07.EJEMPLO, periodos=periodos, **extra)
        ruta = pen07.construir_pen07(os.path.join(self.tmp, nombre), self.ipc, caso)
        return recalcular(ruta, self.tmp)

    @staticmethod
    def _controles(wb):
        c = wb["9 CONTROL DE CALIDAD"]
        return {c.cell(i, 1).value.split(" ")[0]: c.cell(i, 3).value for i in range(3, 15)}

    def test_libro_coincide_con_referencia(self):
        wb = self._libro(pen07.EJEMPLO["periodos"])
        res = wb["6 RESULTADOS"]
        ref = isv.indemnizacion_sustitutiva_por_periodos(
            pen07.EJEMPLO["periodos"], pen07.EJEMPLO["fecha_reclamacion"], self.ipc,
            isv.porcentajes_verificados(), True, True)
        self.assertEqual(res["B9"].value, "OK")
        self.assertEqual(res["B3"].value, ref["dias_total"])
        self.assertAlmostEqual(res["B5"].value, float(ref["salario_base_semanal"]), places=2)
        self.assertAlmostEqual(res["B6"].value, float(ref["porcentaje_ponderado_pct"]), places=4)
        self.assertAlmostEqual(res["B7"].value, float(ref["valor_indemnizacion"]), places=2)

    def test_hallazgo1_reproduccion_en_hoja_de_calculo(self):
        # Fórmula al estilo P6: DAYS sobre texto dentro de IFERROR(…, 0). En LibreOffice el
        # resultado es 0 incluso con fechas válidas (hallazgo 1 de la auditoría); aquí, además,
        # la fecha final es imposible (31 de junio).
        wb = Workbook()
        ws = wb.active
        ws["A1"], ws["B1"], ws["C1"], ws["D1"] = "2012", "06", "01", "31"
        ws["E1"] = '=IFERROR(DAYS(A1&"-"&B1&"-"&D1,A1&"-"&B1&"-"&C1)+1,0)'
        ruta = os.path.join(self.tmp, "legacy.xlsx")
        wb.save(ruta)
        self.assertEqual(recalcular(ruta, self.tmp).active["E1"].value, 0)

    def test_hallazgo1_y_2_fecha_en_texto_bloquea(self):
        wb = self._libro([(D(2012, 6, 1), "2012-6-31", 1000000)])
        ctrl = self._controles(wb)
        self.assertEqual(ctrl["C5"], "ERROR")
        self.assertEqual(wb["6 RESULTADOS"]["B7"].value, "BLOQUEADO")

    def test_hallazgo1_periodo_invertido_bloquea(self):
        wb = self._libro([(D(2012, 6, 30), D(2012, 6, 1), 1000000)])
        self.assertEqual(self._controles(wb)["C6"], "ERROR")
        self.assertEqual(wb["6 RESULTADOS"]["B7"].value, "BLOQUEADO")

    def test_hallazgo2_busqueda_exacta_del_mes(self):
        wb = self._libro([(D(2012, 6, 1), D(2012, 6, 30), 1000000)])
        m = wb["5 MOTOR DE CÁLCULO"]
        self.assertAlmostEqual(m["H10"].value, self.ipc[(2012, 6)])  # junio, no diciembre
        self.assertEqual(wb["6 RESULTADOS"]["B9"].value, "OK")

    def test_hallazgo3_periodo_anterior_a_1967_bloquea(self):
        wb = self._libro([(D(1965, 1, 1), D(1965, 12, 31), 500), (D(2010, 1, 1), D(2010, 12, 31), 1000000)])
        ctrl = self._controles(wb)
        self.assertEqual(ctrl["C7"], "ERROR")
        self.assertEqual(ctrl["C8"], "ERROR")
        self.assertEqual(wb["6 RESULTADOS"]["B6"].value, "BLOQUEADO")

    def test_hallazgo3_periodo_sin_porcentaje_verificado_bloquea(self):
        wb = self._libro([(D(1980, 1, 1), D(1980, 12, 31), 5000), (D(2010, 1, 1), D(2010, 12, 31), 1000000)])
        ctrl = self._controles(wb)
        self.assertEqual(ctrl["C7"], "OK")
        self.assertEqual(ctrl["C8"], "ERROR")
        self.assertEqual(wb["6 RESULTADOS"]["B7"].value, "BLOQUEADO")

    def test_condiciones_art37_no_acreditadas(self):
        wb = self._libro(pen07.EJEMPLO["periodos"], declara_imposibilidad="NO")
        res = wb["6 RESULTADOS"]
        self.assertEqual(res["B8"].value, "NO ACREDITADAS")
        self.assertEqual(res["B9"].value, "REVISAR")


class TextoLegalV11(unittest.TestCase):
    """Versión 1.1: texto legal verificado y pendiente del incremento para mujeres (sin LibreOffice)."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        ruta = pen07.construir_pen07(os.path.join(self.tmp, "v11.xlsx"), pen07.cargar_ipc())
        self.wb = load_workbook(ruta)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_nombre_y_historial(self):
        self.assertTrue(pen07.NOMBRE.endswith("_v1.1.xlsx"))
        versiones = [r[0] for r in self.wb["10 HISTORIAL"].iter_rows(min_row=2, values_only=True)]
        self.assertEqual(versiones, ["1.0", "1.1"])

    def test_manual_trae_texto_literal_del_art37(self):
        textos = [c.value for c in self.wb["1 MANUAL DE USO"]["A"] if c.value]
        self.assertIn(pen07.TEXTO_ART37, textos)
        self.assertIn("promedio ponderado de los porcentajes sobre los cuales haya cotizado el afiliado", pen07.TEXTO_ART37)

    def test_incremento_mujeres_pendiente(self):
        p = self.wb["3 PARÁMETROS NORMATIVOS"]
        self.assertIn("mujeres", p["A8"].value)
        self.assertEqual(p["D8"].value, "PENDIENTE DE VERIFICACIÓN")
        fuentes = [r for r in self.wb["8 FUENTES OFICIALES"].iter_rows(min_row=2, values_only=True)]
        self.assertTrue(any("mujeres" in r[0] and r[2].startswith("PENDIENTE DE VERIFICACIÓN") for r in fuentes))

    def test_parametros_de_calculo_conservan_posicion(self):
        p = self.wb["3 PARÁMETROS NORMATIVOS"]
        self.assertEqual((p["B2"].value, p["B3"].value), (7, 30))
        self.assertEqual(p["B4"].value.date(), D(1967, 1, 1))
        self.assertEqual(p["B5"].value.date(), D(1994, 4, 1))


if __name__ == "__main__":
    unittest.main()
