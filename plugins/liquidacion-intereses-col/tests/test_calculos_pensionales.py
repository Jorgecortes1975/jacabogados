"""Pruebas de scripts/calculos_pensionales.py: tasa de reemplazo Ley 797 e IBL con IPC.

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.

Los valores esperados se calcularon a mano en los comentarios de cada caso. No se usan
valores del propio módulo como referencia. Las pruebas no fijan el umbral de aplicación
de r = 65,5 − 0,5 s (pendiente de texto oficial): documentan el comportamiento implementado.
"""
import sys, os, unittest
from datetime import date
from decimal import Decimal
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import calculos_pensionales as cp


class TasaReemplazoLey797(unittest.TestCase):

    def test_caso_intermedio_con_cuatro_bloques(self):
        # s = 3.000.000 / 1.300.000 = 2,307692; base = 65,5 − 0,5 × 2,307692 = 64,346154
        # extra = 1.500 − 1.300 = 200 semanas → 4 bloques de 50 → incremento 4 × 1,5 = 6
        # tasa = 70,346154 %; mesada = 3.000.000 × 70,346154 % = 2.110.384,62
        r = cp.tasa_reemplazo_ley797(3000000, 1300000, 1500)
        self.assertEqual(r["bloques_50_semanas"], 4)
        self.assertEqual(r["tasa_pct"], Decimal("70.3462"))
        self.assertEqual(r["mesada"], Decimal("2110384.62"))
        self.assertFalse(r["pension_minima_aplicada"])
        self.assertTrue(r["cumple_semanas_minimas"])

    def test_tope_de_80_por_ciento(self):
        # s = 500.000 / 1.300.000 = 0,384615; base = 65,307692
        # extra = 2.000 − 1.300 = 700 → 14 bloques → incremento 21 → bruta 86,31 → tope 80
        r = cp.tasa_reemplazo_ley797(500000, 1300000, 2000)
        self.assertEqual(r["tasa_pct"], Decimal("80"))

    def test_pension_minima_cuando_la_mesada_es_inferior(self):
        # Con tasa 80 % sobre 500.000 la mesada es 400.000 < 1.300.000 → mesada = salario mínimo
        r = cp.tasa_reemplazo_ley797(500000, 1300000, 2000)
        self.assertEqual(r["mesada"], Decimal("1300000.00"))
        self.assertTrue(r["pension_minima_aplicada"])

    def test_semanas_inferiores_al_minimo_no_generan_bloques(self):
        # 1.200 semanas < 1.300: sin bloques; tasa = base; cumple = False
        r = cp.tasa_reemplazo_ley797(3000000, 1300000, 1200)
        self.assertEqual(r["bloques_50_semanas"], 0)
        self.assertFalse(r["cumple_semanas_minimas"])
        self.assertEqual(r["tasa_pct"], Decimal("64.3462"))

    def test_exactamente_en_el_minimo(self):
        r = cp.tasa_reemplazo_ley797(3000000, 1300000, 1300)
        self.assertEqual(r["bloques_50_semanas"], 0)
        self.assertTrue(r["cumple_semanas_minimas"])

    def test_bloque_incompleto_no_suma(self):
        # 1.349 semanas → extra 49 → 0 bloques completos
        r = cp.tasa_reemplazo_ley797(3000000, 1300000, 1349)
        self.assertEqual(r["bloques_50_semanas"], 0)

    def test_base_negativa_se_limita_a_cero(self):
        # s = 200.000.000 / 1.300.000 = 153,846; base = 65,5 − 76,923 = −11,42 → tasa 0
        # La mesada queda en el salario mínimo. El umbral real de la fórmula está pendiente.
        r = cp.tasa_reemplazo_ley797(200000000, 1300000, 1500)
        self.assertEqual(r["tasa_pct"], Decimal("0"))
        self.assertEqual(r["mesada"], Decimal("1300000.00"))

    def test_ibl_cero(self):
        r = cp.tasa_reemplazo_ley797(0, 1300000, 1500)
        self.assertEqual(r["s"], Decimal("0"))
        self.assertEqual(r["mesada"], Decimal("1300000.00"))

    def test_entradas_invalidas(self):
        with self.assertRaises(ValueError):
            cp.tasa_reemplazo_ley797(3000000, 0, 1500)
        with self.assertRaises(ValueError):
            cp.tasa_reemplazo_ley797(-1, 1300000, 1500)
        with self.assertRaises(ValueError):
            cp.tasa_reemplazo_ley797(3000000, 1300000, -5)

    def test_salario_minimo_negativo_se_rechaza(self):
        with self.assertRaises(ValueError):
            cp.tasa_reemplazo_ley797(3000000, -1300000, 1500)

    def test_semanas_minimas_configurables(self):
        # Con mínimo 1.000 y 1.500 semanas: extra 500 → 10 bloques → incremento 15
        # base 64,346154 + 15 = 79,346154 → 79,3462
        r = cp.tasa_reemplazo_ley797(3000000, 1300000, 1500, semanas_minimas=1000)
        self.assertEqual(r["tasa_pct"], Decimal("79.3462"))


class VentanaIBL(unittest.TestCase):

    def test_ventana_diez_anios(self):
        # 30/06/2026 − 10 años = 30/06/2016; más un día → 01/07/2016
        self.assertEqual(cp._ventana_inicio(date(2026, 6, 30), 10), date(2016, 7, 1))

    def test_ventana_en_anio_bisiesto(self):
        # 29/02/2028 − 10 años = 29/02/2018 (no existe) → 28/02/2018; más un día → 01/03/2018
        self.assertEqual(cp._ventana_inicio(date(2028, 2, 29), 10), date(2018, 3, 1))


class IBLPromedio(unittest.TestCase):

    def _ipc_constante(self, valor=100):
        ipc = {}
        for anio in range(2000, 2027):
            for mes in range(1, 13):
                ipc[(anio, mes)] = valor
        return ipc

    def test_promedio_ponderado_por_dias_con_ipc_constante(self):
        # Dos periodos de 181 días cada uno dentro de la ventana, IPC constante:
        # IBL = (1.000.000 × 181 + 2.000.000 × 181) / 362 = 1.500.000
        ipc = self._ipc_constante()
        periodos = [
            (date(2025, 1, 1), date(2025, 6, 30), 1000000),
            (date(2026, 1, 1), date(2026, 6, 30), 2000000),
        ]
        r = cp.ibl_promedio(periodos, date(2026, 6, 30), ipc, anios=10)
        self.assertEqual(r["dias_en_ventana"], 362)
        self.assertEqual(r["ibl"], Decimal("1500000.00"))

    def test_actualizacion_con_ipc(self):
        # Un periodo de 181 días con IPC inicial 100 y final 110 → actualizado × 1,10
        # IBL = 1.000.000 × 1,10 = 1.100.000
        ipc = self._ipc_constante(100)
        for m in range(1, 13):
            ipc[(2026, m)] = 110
        periodos = [(date(2025, 1, 1), date(2025, 6, 30), 1000000)]
        # El IPC de inicio es (2025, 1) = 100 y el final (2026, 6) = 110
        ipc[(2026, 6)] = 110
        r = cp.ibl_promedio(periodos, date(2026, 6, 30), ipc, anios=10)
        self.assertEqual(r["ibl"], Decimal("1100000.00"))

    def test_periodo_parcialmente_fuera_de_la_ventana(self):
        # Ventana desde 01/07/2016. Periodo 01/01/2016–31/12/2016 aporta solo 184 días
        # (01/07/2016 a 31/12/2016). Con IPC constante el IBL es el IBC del periodo.
        ipc = self._ipc_constante()
        periodos = [(date(2016, 1, 1), date(2016, 12, 31), 900000)]
        r = cp.ibl_promedio(periodos, date(2026, 6, 30), ipc, anios=10)
        self.assertEqual(r["dias_en_ventana"], 184)
        self.assertEqual(r["ibl"], Decimal("900000.00"))

    def test_periodo_que_supera_la_fecha_de_corte_se_recorta(self):
        # El periodo llega a 31/12/2026 pero el corte es 30/06/2026: cuentan 181 días
        ipc = self._ipc_constante()
        periodos = [(date(2026, 1, 1), date(2026, 12, 31), 1000000)]
        r = cp.ibl_promedio(periodos, date(2026, 6, 30), ipc, anios=10)
        self.assertEqual(r["dias_en_ventana"], 181)

    def test_periodo_fuera_de_ventana_se_ignora(self):
        ipc = self._ipc_constante()
        periodos = [
            (date(2005, 1, 1), date(2005, 12, 31), 500000),
            (date(2026, 1, 1), date(2026, 6, 30), 1000000),
        ]
        r = cp.ibl_promedio(periodos, date(2026, 6, 30), ipc, anios=10)
        self.assertEqual(r["ibl"], Decimal("1000000.00"))

    def test_modo_todo_el_tiempo(self):
        # anios=None: la ventana empieza en el primer periodo; cuentan todos los periodos
        ipc = self._ipc_constante()
        periodos = [
            (date(2005, 1, 1), date(2005, 6, 30), 500000),
            (date(2026, 1, 1), date(2026, 6, 30), 1500000),
        ]
        r = cp.ibl_promedio(periodos, date(2026, 6, 30), ipc, anios=None)
        # días: 181 + 181; promedio (500.000 + 1.500.000)/2 = 1.000.000
        self.assertEqual(r["ibl"], Decimal("1000000.00"))

    def test_periodo_invertido_se_rechaza(self):
        ipc = self._ipc_constante()
        with self.assertRaises(ValueError):
            cp.ibl_promedio([(date(2026, 6, 30), date(2026, 1, 1), 1000000)],
                            date(2026, 6, 30), ipc)

    def test_sin_periodos_en_la_ventana_se_rechaza(self):
        ipc = self._ipc_constante()
        with self.assertRaises(ValueError):
            cp.ibl_promedio([(date(2005, 1, 1), date(2005, 6, 30), 500000)],
                            date(2026, 6, 30), ipc, anios=10)

    def test_falta_ipc_de_la_fecha_de_corte(self):
        # Sin IPC del mes de corte el cálculo no debe completarse en silencio
        ipc = self._ipc_constante()
        del ipc[(2026, 6)]
        with self.assertRaises(KeyError):
            cp.ibl_promedio([(date(2026, 1, 1), date(2026, 6, 30), 1000000)],
                            date(2026, 6, 30), ipc)

    def test_falta_ipc_del_mes_inicial_del_periodo(self):
        ipc = self._ipc_constante()
        del ipc[(2026, 1)]
        with self.assertRaises(KeyError):
            cp.ibl_promedio([(date(2026, 1, 1), date(2026, 6, 30), 1000000)],
                            date(2026, 6, 30), ipc)


if __name__ == "__main__":
    unittest.main()


class IndemnizacionSustitutivaArt37(unittest.TestCase):
    """Ley 100 de 1993, art. 37 (texto del Senado). Valores calculados a mano.

    Supuesto: promedio de porcentajes ponderado por semanas (pendiente de cotejo con P6 original).
    """

    def test_promedio_ponderado_por_semanas(self):
        # semanas: 120 al 16 % y 40 al 10 %. Total 160. Ponderado = (1920 + 400) / 160 = 14,5 %.
        # IBL semanal 100.000 → 100.000 × 160 × 14,5 % = 2.320.000
        r = cp.indemnizacion_sustitutiva(100000, [(120, 16), (40, 10)], True, True)
        self.assertEqual(r["semanas_total"], 160)
        self.assertEqual(r["porcentaje_ponderado_pct"], Decimal("14.5000"))
        self.assertEqual(r["valor_indemnizacion"], Decimal("2320000.00"))
        self.assertTrue(r["condiciones_cumplidas"])

    def test_sin_declaracion_de_imposibilidad_no_cumple(self):
        r = cp.indemnizacion_sustitutiva(100000, [(100, 16)], True, False)
        self.assertFalse(r["condiciones_cumplidas"])
        self.assertEqual(r["valor_indemnizacion"], Decimal("1600000.00"))

    def test_rechaza_datos_invalidos(self):
        with self.assertRaises(ValueError):
            cp.indemnizacion_sustitutiva(-1, [(10, 16)], True, True)
        with self.assertRaises(ValueError):
            cp.indemnizacion_sustitutiva(100000, [], True, True)
        with self.assertRaises(ValueError):
            cp.indemnizacion_sustitutiva(100000, [(10, 120)], True, True)
