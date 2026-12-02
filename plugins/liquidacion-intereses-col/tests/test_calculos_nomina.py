"""Pruebas de las plantillas laborales L1 a L5, con valores calculados a mano."""
import sys, os, unittest
from datetime import date
from decimal import Decimal
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import calculos_nomina as n


class ConvencionDias(unittest.TestCase):
    def test_anio_completo_360(self):
        self.assertEqual(n.dias_360(date(2026, 1, 1), date(2026, 12, 31)), 360)

    def test_febrero_a_junio_150(self):
        self.assertEqual(n.dias_360(date(2026, 2, 1), date(2026, 6, 30)), 150)


class ComprobanteL1(unittest.TestCase):
    def test_salud_pension_y_neto(self):
        r = n.comprobante_nomina(2000000, 30, 200000)
        self.assertEqual(r["devengado"], Decimal("2200000.00"))
        self.assertEqual(r["salud"], Decimal("80000.00"))
        self.assertEqual(r["pension"], Decimal("80000.00"))
        self.assertEqual(r["neto"], Decimal("2040000.00"))


class PrestacionesL2(unittest.TestCase):
    def test_anio_completo_sin_auxilio(self):
        r = n.prestaciones(1000000, 0, date(2026, 1, 1), date(2026, 12, 31))
        self.assertEqual(r["cesantias"], Decimal("1000000.00"))
        self.assertEqual(r["intereses_cesantias"], Decimal("120000.00"))
        self.assertEqual(r["prima"], Decimal("1000000.00"))
        self.assertEqual(r["vacaciones"], Decimal("500000.00"))

    def test_vacaciones_no_incluyen_auxilio(self):
        r = n.prestaciones(1000000, 100000, date(2026, 1, 1), date(2026, 12, 31))
        self.assertEqual(r["cesantias"], Decimal("1100000.00"))
        self.assertEqual(r["vacaciones"], Decimal("500000.00"))


class HorasExtrasL3(unittest.TestCase):
    def test_extra_diurna_dos_horas(self):
        r = n.horas_extras(2000000, 240, {"extra_diurna": 2})
        self.assertEqual(r["detalle"]["extra_diurna"], Decimal("20833.33"))

    def test_rechaza_concepto_desconocido(self):
        with self.assertRaises(ValueError):
            n.horas_extras(2000000, 240, {"inventado": 1})


class L3Verificado(unittest.TestCase):
    """Valores validados contra texto oficial: CST art. 168, Ley 2101 de 2021 arts. 2-3, Ley 2466 de 2025 art. 14."""
    def test_jornada_por_fecha(self):
        self.assertEqual(n.jornada_maxima_semanal(date(2026, 12, 2)), 42)
        self.assertEqual(n.jornada_maxima_semanal(date(2026, 7, 14)), 44)
        self.assertEqual(n.jornada_maxima_semanal(date(2025, 8, 1)), 44)
        self.assertEqual(n.jornada_maxima_semanal(date(2024, 8, 1)), 46)
        self.assertEqual(n.jornada_maxima_semanal(date(2023, 8, 1)), 47)

    def test_recargo_dominical_por_fecha(self):
        self.assertEqual(n.recargo_dominical_festivo(date(2026, 12, 2)), Decimal("0.90"))
        self.assertEqual(n.recargo_dominical_festivo(date(2026, 6, 30)), Decimal("0.80"))
        self.assertEqual(n.recargo_dominical_festivo(date(2025, 8, 1)), Decimal("0.80"))
        self.assertEqual(n.recargo_dominical_festivo(date(2027, 7, 1)), Decimal("1.00"))
        self.assertEqual(n.recargo_dominical_festivo(date(2026, 12, 2), empleador_aplica_100=True), Decimal("1.00"))

    def test_factores_con_recargo_90(self):
        f = n.factores_horas(Decimal("0.90"))
        self.assertEqual(f["extra_festiva_diurna"], Decimal("2.15"))
        self.assertEqual(f["extra_festiva_nocturna"], Decimal("2.65"))
        self.assertEqual(f["recargo_festivo_diurno"], Decimal("0.90"))
        self.assertEqual(f["recargo_festivo_nocturno"], Decimal("1.25"))

    def test_factores_con_75_coinciden_con_la_plantilla_original(self):
        f = n.factores_horas(Decimal("0.75"))
        self.assertEqual(f["extra_festiva_diurna"], Decimal("2.0"))
        self.assertEqual(f["extra_festiva_nocturna"], Decimal("2.5"))
        self.assertEqual(f["recargo_festivo_nocturno"], Decimal("1.1"))

    def test_extra_festiva_diurna_con_recargo_vigente(self):
        r = n.horas_extras(2000000, 180, {"extra_festiva_diurna": 1})
        self.assertEqual(r["detalle"]["extra_festiva_diurna"], Decimal("23888.89"))


class IndemnizacionL4(unittest.TestCase):
    def test_ley789_tres_anios(self):
        r = n.indemnizacion_despido(2000000, date(2020, 1, 1), date(2022, 12, 31), "ley789")
        self.assertEqual(r["valor"], Decimal("4666666.67"))

    def test_pre1993_tres_anios(self):
        r = n.indemnizacion_despido(2000000, date(2020, 1, 1), date(2022, 12, 31), "pre1993")
        self.assertEqual(r["valor"], Decimal("5000000.00"))

    def test_menos_de_un_anio_se_rechaza(self):
        with self.assertRaises(ValueError):
            n.indemnizacion_despido(2000000, date(2020, 1, 1), date(2020, 6, 30))


class IndexacionL5(unittest.TestCase):
    def test_incrementos_en_cadena(self):
        r = n.salario_indexado_anual(1000000, {2022: 0.1312, 2023: 0.0928})
        self.assertEqual(r[2022], Decimal("1131200.00"))
        self.assertEqual(r[2023], Decimal("1236175.36"))

    def test_prestaciones_con_salario_indexado(self):
        r = n.prestaciones_indexadas(1200000)
        self.assertEqual(r["cesantias"], Decimal("100000.00"))
        self.assertEqual(r["intereses_cesantias"], Decimal("12000.00"))
        self.assertEqual(r["vacaciones"], Decimal("50000.00"))


class ContratoRealidadL7(unittest.TestCase):
    def test_un_anio_con_indexacion_10_por_ciento(self):
        r = n.contrato_realidad_privado([{"salario_mensual": 1000000, "meses": 12, "ipc_inicial": 100, "ipc_final": 110}])
        t = r["totales"]
        self.assertEqual(t["cesantias"], Decimal("1100000.00"))
        self.assertEqual(t["intereses"], Decimal("132000.00"))
        self.assertEqual(t["prima"], Decimal("1100000.00"))
        self.assertEqual(t["vacaciones"], Decimal("550000.00"))
        self.assertEqual(t["aporte_salud"], Decimal("1122000.00"))
        self.assertEqual(t["aporte_pension"], Decimal("1584000.00"))

    def test_cada_anio_usa_su_propio_salario(self):
        # Caso que la plantilla L7 calculaba mal en la fila del año 2 (usaba el salario del año anterior).
        r = n.contrato_realidad_privado([
            {"salario_mensual": 1000000, "meses": 12, "ipc_inicial": 100, "ipc_final": 100},
            {"salario_mensual": 2000000, "meses": 12, "ipc_inicial": 100, "ipc_final": 100}])
        self.assertEqual(r["filas"][1]["cesantias_indexadas"], Decimal("2000000.00"))
        self.assertEqual(r["totales"]["cesantias"], Decimal("3000000.00"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
