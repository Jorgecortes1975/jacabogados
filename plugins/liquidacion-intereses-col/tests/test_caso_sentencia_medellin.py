"""Prueba: el método reproduce las cifras de la Sentencia del Tribunal Superior de Medellín (30/10/2026)."""
import sys, os, unittest
from datetime import date
from decimal import Decimal
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import caso_sentencia_medellin_2026 as caso


class ReproduceSentencia(unittest.TestCase):
    def setUp(self):
        self.r = caso.liquidar_periodo_sentencia(caso.IBC, caso.INICIO, caso.FIN)

    def test_total_devengado_y_dias(self):
        self.assertEqual(self.r["total_devengado"], Decimal("7705403"))
        self.assertEqual(self.r["dias"], 128)

    def test_cifras_de_la_sentencia(self):
        for k, esperado in caso.SENTENCIA.items():
            with self.subTest(concepto=k):
                self.assertEqual(self.r[k], Decimal(esperado))


class PeriodoYCorte(unittest.TestCase):
    def test_dias_posteriores_hasta_corte(self):
        res = caso.liquidacion_al_corte(date(2026, 11, 30))
        self.assertEqual(res["dias_post_2022"], 1612)
        self.assertEqual(res["base_intereses_moratorios_post_2022"], Decimal("1284234"))

    def test_principal_condenado(self):
        res = caso.liquidacion_al_corte(date(2026, 11, 30))
        self.assertEqual(res["principal_condenado"], Decimal("45002976"))

    def test_sensibilidad_lineal(self):
        s = caso.sensibilidad_intereses(Decimal("1284234"), 1612, tasas=(0.01, 0.02))
        self.assertLessEqual(abs(s["2%"] - 2 * s["1%"]), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
