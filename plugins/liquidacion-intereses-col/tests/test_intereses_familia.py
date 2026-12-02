"""Pruebas del motor de intereses de la familia i1 a i13."""
import sys, os, unittest
from datetime import date
from decimal import Decimal
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import intereses_familia as f

# Tasas EA de la tabla de la plantilla i1 (enero a septiembre de 2026), en fracción.
EA_2026 = {1: 0.1624, 2: 0.1682, 3: 0.1701, 4: 0.1784, 5: 0.1878, 6: 0.1919, 7: 0.1919, 8: 0.1977, 9: 0.1949}


class MetodoAdoptado(unittest.TestCase):
    def test_un_ano_365_da_la_tea_exacta(self):
        self.assertEqual(f.interes_adoptado(1000000, 0.06, 365, 365), Decimal("60000.00"))

    def test_ano_360_base_360(self):
        self.assertEqual(f.interes_adoptado(1000000, 0.06, 360, 360), Decimal("60000.00"))

    def test_tope_de_usura_es_1_5_veces_ibc(self):
        self.assertAlmostEqual(f.tope_usura(0.1906), 0.2859, places=4)


class ReplicaPlantilla(unittest.TestCase):
    def test_replica_la_suma_mensual_de_la_hoja(self):
        # Suma mes a mes con la misma lógica de la hoja (TNA/12 sobre base 30).
        import calendar
        total = Decimal("0")
        for m in range(1, 10):
            d = calendar.monthrange(2026, m)[1]
            total += f.interes_plantilla(10000000, EA_2026[m], d)
        total_tramo, _ = f.liquidar_tramos(
            10000000,
            [(date(2026, m, 1), date(2026, m, calendar.monthrange(2026, m)[1]), EA_2026[m]) for m in range(1, 10)],
            f.METODO_PLANTILLA)
        self.assertEqual(total_tramo, total.quantize(Decimal("0.01")))

    def test_enero_septiembre_2026_valor_de_referencia(self):
        import calendar
        tramos = [(date(2026, m, 1), date(2026, m, calendar.monthrange(2026, m)[1]), EA_2026[m]) for m in range(1, 10)]
        plantilla, _ = f.liquidar_tramos(10000000, tramos, f.METODO_PLANTILLA)
        adoptado, _ = f.liquidar_tramos(10000000, tramos, f.METODO_ADOPTADO)
        self.assertAlmostEqual(float(plantilla), 1280875.76, delta=1.0)
        self.assertAlmostEqual(float(adoptado), 1366369.87, delta=1.0)
        self.assertLess(plantilla, adoptado)


class ControlDeTramos(unittest.TestCase):
    def test_rechaza_solapamiento(self):
        with self.assertRaises(ValueError):
            f.liquidar_tramos(1000, [(date(2026, 1, 1), date(2026, 3, 1), 0.1), (date(2026, 3, 1), date(2026, 4, 1), 0.1)])

    def test_rechaza_tramo_invertido(self):
        with self.assertRaises(ValueError):
            f.liquidar_tramos(1000, [(date(2026, 3, 1), date(2026, 1, 1), 0.1)])


if __name__ == "__main__":
    unittest.main(verbosity=2)
