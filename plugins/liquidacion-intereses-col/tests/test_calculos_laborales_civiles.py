"""Pruebas con valores calculados a mano y con suma directa de flujos."""
import sys, os, unittest
from datetime import date
from decimal import Decimal
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import calculos_laborales_civiles as c


class IndemnizacionArt65(unittest.TestCase):
    def test_99_dias_salario_900000(self):
        # 31/01/2024 -> 09/05/2024: 29 + 31 + 30 + 9 = 99 días. Diario 30.000.
        r = c.indemnizacion_moratoria_art65(900000, date(2024, 1, 31), date(2024, 5, 9))
        self.assertEqual(r["dias_de_retardo"], 99)
        self.assertEqual(r["valor"], Decimal("2970000.00"))

    def test_tope_aplicado(self):
        r = c.indemnizacion_moratoria_art65(900000, date(2024, 1, 31), date(2024, 5, 9), tope_dias=30)
        self.assertEqual(r["dias_liquidados"], 30)
        self.assertEqual(r["valor"], Decimal("900000.00"))

    def test_fecha_pago_anterior_falla(self):
        with self.assertRaises(ValueError):
            c.indemnizacion_moratoria_art65(900000, date(2024, 5, 9), date(2024, 1, 31))


class SancionCesantias(unittest.TestCase):
    def test_14_dias_desde_15_feb(self):
        # 15/02/2025 -> 01/03/2025 = 14 días. Salario diario 33.333,33 (mostrado); valor sobre diario sin redondear.
        r = c.sancion_cesantias_ley50_num3(1000000, date(2025, 3, 1), 2024)
        self.assertEqual(r["fecha_limite"], date(2025, 2, 15))
        self.assertEqual(r["dias_de_retardo"], 14)
        self.assertEqual(r["salario_diario"], Decimal("33333.33"))
        self.assertEqual(r["valor"], Decimal("466666.67"))


class ValorPresente(unittest.TestCase):
    def test_contra_suma_directa(self):
        R, n, i = 1000000.0, 12, 0.005
        suma = sum(R / (1 + i) ** k for k in range(1, n + 1))
        self.assertAlmostEqual(float(c.valor_presente_renta_mensual(R, n, i)), suma, delta=0.05)

    def test_con_crecimiento_contra_suma_directa(self):
        R, n, i, g = 1000000.0, 24, 0.006, 0.002
        suma = sum(R * (1 + g) ** (k - 1) / (1 + i) ** k for k in range(1, n + 1))
        self.assertAlmostEqual(float(c.valor_presente_renta_mensual(R, n, i, g)), suma, delta=0.05)

    def test_i_igual_g(self):
        r = c.valor_presente_renta_mensual(1000, 10, 0.01, 0.01)
        self.assertEqual(r, Decimal(str(round(1000 * 10 / 1.01, 2))))

    def test_lucro_futuro_marca_pendiente(self):
        r = c.lucro_cesante_futuro(1000000, 12, 0.005)
        self.assertTrue(r["estado_verificacion"].startswith("PENDIENTE"))


class DecisionConversion(unittest.TestCase):
    def test_un_ano_de_365_dias_da_la_tea_exacta(self):
        self.assertEqual(c.interes_credito_simple(1000000, 0.06, 365, 365), Decimal("60000.00"))

    def test_metodo_manual_subestima_la_tea(self):
        anual_manual = c.tasa_mensual_nominal_rechazada(0.06) * 12
        self.assertLess(anual_manual, 0.06)
        self.assertAlmostEqual(anual_manual * 100, 5.84, places=2)

    def test_la_tasa_mensual_de_actualizacion_es_la_efectiva(self):
        i = c.tasa_mensual_desde_efectiva_anual(0.06)
        self.assertAlmostEqual((1 + i) ** 12 - 1, 0.06, places=12)


class LucroVencidoManual(unittest.TestCase):
    def test_tasa_mensual_del_6_por_ciento(self):
        # Manual: 6 % EA convertido a 0,4867 % mensual.
        self.assertAlmostEqual(c.tasa_mensual_desde_efectiva_anual(0.06) * 100, 0.4868, places=3)

    def test_formula_vencida_contra_suma_directa(self):
        R, n = 1000000.0, 24
        i = c.tasa_mensual_desde_efectiva_anual(0.06)
        suma = sum(R * (1 + i) ** (n - k) for k in range(1, n + 1))
        self.assertAlmostEqual(float(c.lucro_cesante_vencido(R, n)["valor"]), suma, delta=0.05)

    def test_vencido_mas_futuro_con_misma_tasa(self):
        # Con g = 0 el valor futuro del manual es el valor presente de la renta futura con la misma i.
        i = c.tasa_mensual_desde_efectiva_anual(0.06)
        fut = c.valor_presente_renta_mensual(1000000, 12, i)
        self.assertAlmostEqual(float(fut), 1000000 * (1 - (1 + i) ** -12) / i, delta=0.05)


class LucroPasadoYAlimentos(unittest.TestCase):
    def test_pasado_sin_factor(self):
        self.assertEqual(c.lucro_cesante_pasado(1500000, 8)["valor"], Decimal("12000000.00"))

    def test_pasado_con_factor(self):
        self.assertEqual(c.lucro_cesante_pasado(1000000, 10, 1.2)["valor"], Decimal("12000000.00"))

    def test_alimentos_porcentaje(self):
        self.assertEqual(c.cuota_alimentaria(2000000, 0.25)["valor"], Decimal("500000.00"))

    def test_alimentos_piso(self):
        self.assertEqual(c.cuota_alimentaria(2000000, 0.25, 600000)["valor"], Decimal("600000.00"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
