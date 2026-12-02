#!/usr/bin/env python3
"""Inventario maestro y matriz de equivalencias de las plantillas recibidas.

ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.

Nomenclatura: ALIADO_[CATEGORÍA][CONSECUTIVO]_[NOMBRE]_[VERSIÓN]
Categorías: INT (intereses y créditos), LAB (laboral), PEN (pensional), RCV (responsabilidad
civil, lucro cesante y daños), FAM (alimentos), DOC (documentos de referencia).

Estados operativos:
  ORIGINAL_NO_OPERATIVA   archivo de origen de tercero; no se usa para liquidar.
  RECONSTRUIDA_PARCIAL    versión propia con fórmulas; validación funcional parcial.
  PENDIENTE_VERIFICACION  sin reconstrucción; requiere verificación normativa.
  EXCLUIDA_REPOSITORIO    no se carga al repositorio compartido (confidencial o de titularidad).

Uso: python3 inventario_maestro.py <carpeta_salida>
"""
import csv
import os
import sys

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

FECHA_CORTE = "2026-12-02"

# (código, nombre institucional, categoría, archivo original, estado, documento de verificación)
# Archivos de origen identificados por el prefijo de carga (ver carpeta de cargas).
FILAS = [
    ("ALIADO_INT01_TasaLegalLibreAsignacion365", "INT", "INT01", "i1 Tasa mensual legal libre asignación, año 365 días", "54c2d7d1-i1", "RECONSTRUIDA_PARCIAL", "casos/analisis_plantillas_intereses.md"),
    ("ALIADO_INT02_TasaLegal360", "INT", "INT02", "i2 Intereses corrientes y de mora, año 360 días", "72cec87b-i2", "PENDIENTE_VERIFICACION", "casos/analisis_plantillas_intereses.md"),
    ("ALIADO_INT03_TasaDiariaLegal", "INT", "INT03", "i3 Intereses corrientes y de mora, tasa diaria legal", "d6d38ed5-i3", "PENDIENTE_VERIFICACION", "No documentada"),
    ("ALIADO_INT04_MoraDIANUltimaTasa", "INT", "INT04", "i4 Intereses de mora DIAN, última tasa mensual", "f6a0f4db-i4", "PENDIENTE_VERIFICACION", "casos/analisis_plantillas_intereses.md"),
    ("ALIADO_INT05_MoraDIANTasasDiferentes", "INT", "INT05", "i4A Intereses de mora DIAN, diferentes tasas mensuales", "8a19c705-i4A", "PENDIENTE_VERIFICACION", "casos/analisis_plantillas_intereses.md"),
    ("ALIADO_INT06_MoraTractoSucesivoLegal", "INT", "INT06", "i5 Intereses de mora, tasa legal vigente, créditos de tracto sucesivo", "9eda322d-i5", "PENDIENTE_VERIFICACION", "casos/analisis_plantillas_intereses.md"),
    ("ALIADO_INT07_MoraTractoSucesivoPactada", "INT", "INT07", "i5A Intereses de mora, tasa pactada, tracto sucesivo", "48accd71-i5A", "PENDIENTE_VERIFICACION", "casos/analisis_plantillas_intereses.md"),
    ("ALIADO_INT08_MoraCuotasAdministracion", "INT", "INT08", "i6 Intereses de mora en cuotas de administración", "899ca077-i6", "PENDIENTE_VERIFICACION", "No documentada"),
    ("ALIADO_INT09_InteresesCiviles6Anual", "INT", "INT09", "i7 Intereses civiles al 6 % anual", "8f8826da-i7", "PENDIENTE_VERIFICACION", "casos/analisis_plantillas_intereses.md"),
    ("ALIADO_INT10_MoraTasaPactada", "INT", "INT10", "i9 Intereses, tasa pactada", "2262cca8-i9", "PENDIENTE_VERIFICACION", "casos/validacion_plantillas_i9_i13.md"),
    ("ALIADO_INT11_InteresesDTFCondenas", "INT", "INT11", "i10 Intereses tasados a la DTF, condenas administrativas", "7532ad5e-i10", "PENDIENTE_VERIFICACION", "casos/validacion_plantillas_i9_i13.md"),
    ("ALIADO_INT12_CorreccionMonetariaVivienda", "INT", "INT12", "i11 Intereses y corrección monetaria, crédito de vivienda", "750acebe-i11", "PENDIENTE_VERIFICACION", "casos/validacion_plantillas_i9_i13.md"),
    ("ALIADO_INT13_ProyectorCreditos", "INT", "INT13", "i12 Proyector de créditos", "5aa25b64-i12", "PENDIENTE_VERIFICACION", "casos/validacion_plantillas_i9_i13.md"),
    ("ALIADO_INT14_MicrocreditosIntereses", "INT", "INT14", "i13 Intereses corrientes y de mora para microcréditos", "7d4db23b-i13", "PENDIENTE_VERIFICACION", "casos/validacion_plantillas_i9_i13.md"),
    ("ALIADO_LAB01_ComprobanteNomina", "LAB", "LAB01", "L1 Comprobante de nómina", "87ada177-L1", "PENDIENTE_VERIFICACION", "casos/validacion_plantillas_laborales_L1_L5.md"),
    ("ALIADO_LAB02_ComprobanteLiquidacionPrestaciones", "LAB", "LAB02", "L2 Comprobante de liquidación de prestaciones sociales", "b037086f-L2", "PENDIENTE_VERIFICACION", "casos/validacion_plantillas_laborales_L1_L5.md"),
    ("ALIADO_LAB03_HorasExtrasRecargos", "LAB", "LAB03", "L3 Horas extras y recargos", "351d85f5-L3", "PENDIENTE_VERIFICACION", "casos/validacion_plantillas_laborales_L1_L5.md"),
    ("ALIADO_LAB04_IndemnizacionDespidoMoratoria", "LAB", "LAB04", "L4 Indemnización por despido y sanción moratoria", "d30118ba-L4", "PENDIENTE_VERIFICACION", "casos/validacion_plantillas_laborales_L1_L5.md"),
    ("ALIADO_LAB05_PrestacionesDejadasIPC", "LAB", "LAB05", "L5 Salarios y prestaciones dejados de percibir, incremento por inflación", "221eeb91-L5", "PENDIENTE_VERIFICACION", "casos/validacion_plantillas_laborales_L1_L5.md"),
    ("ALIADO_LAB06_PrestacionesDejadasSMMLV", "LAB", "LAB06", "L6 Salarios y prestaciones dejados de percibir, incremento de salario mínimo", "bd22dc32-L6", "PENDIENTE_VERIFICACION", "casos/validacion_plantillas_laborales_L6_L8.md"),
    ("ALIADO_LAB07_ContratoRealidadPrivado", "LAB", "LAB07", "L7 Liquidación de prestaciones, contrato realidad", "007375b3-L7", "PENDIENTE_VERIFICACION", "casos/validacion_plantillas_laborales_L6_L8.md"),
    ("ALIADO_LAB08_ContratoRealidadPublico", "LAB", "LAB08", "L8 Liquidación de prestaciones, sector público, contrato realidad", "2cd148f4-L8", "PENDIENTE_VERIFICACION", "casos/validacion_plantillas_laborales_L6_L8.md"),
    ("ALIADO_PEN01_RetroactivoSMMLV", "PEN", "PEN01", "P1 Retroactivo pensional con salario mínimo", "d4e0242e-P1", "PENDIENTE_VERIFICACION", "casos/auditoria_plantillas_pensionales.md"),
    ("ALIADO_PEN02_RetroactivoIndexadoIncremento", "PEN", "PEN02", "P1A Retroactivo a salario mínimo indexado o incremento 14 % / 7 %", "551ef807-P1A", "PENDIENTE_VERIFICACION", "casos/auditoria_plantillas_pensionales.md"),
    ("ALIADO_PEN03_RetroactivoSobreMinimo", "PEN", "PEN03", "P2 Retroactivo con salario superior al mínimo", "48fca5d7-P2", "PENDIENTE_VERIFICACION", "casos/auditoria_plantillas_pensionales.md"),
    ("ALIADO_PEN04_IBL10Anios", "PEN", "PEN04", "P3 IBL promedio de los últimos 10 años o del tiempo faltante", "50680582-P3", "PENDIENTE_VERIFICACION", "casos/auditoria_plantillas_pensionales.md"),
    ("ALIADO_PEN05_IBLTodaVida", "PEN", "PEN05", "P4 IBL promedio de toda la vida laboral", "7bc55709-P4", "PENDIENTE_VERIFICACION", "casos/auditoria_plantillas_pensionales.md"),
    ("ALIADO_PEN06_MoraPensiones", "PEN", "PEN06", "P5 Intereses de mora en pensiones", "64074523-P5", "PENDIENTE_VERIFICACION", "casos/auditoria_plantillas_pensionales.md"),
    ("ALIADO_PEN07_IndemnizacionSustitutiva", "PEN", "PEN07", "P6 Indemnización sustitutiva de pensión", "e684f52b-P6", "PENDIENTE_VERIFICACION", "casos/auditoria_plantillas_pensionales.md"),
    ("ALIADO_PEN08_ReliquidacionDiferencias", "PEN", "PEN08", "P7 Retroactivo de diferencias en reliquidación pensional", "cdb489c2-P7", "PENDIENTE_VERIFICACION", "casos/auditoria_plantillas_pensionales.md"),
    ("ALIADO_PEN09_TasaReemplazoLey797", "PEN", "PEN09", "P9 Tasa de reemplazo Ley 797 de 2003", "3e8f1995-P9", "PENDIENTE_VERIFICACION", "casos/auditoria_plantillas_pensionales.md"),
    ("ALIADO_PEN10MC_MoraCotizaciones", "PEN", "PEN10", "P10 (nombre previo) Intereses de mora en cotizaciones; se denomina P10-MC", "b01c5e4a-P10", "PENDIENTE_VERIFICACION", "casos/auditoria_plantillas_pensionales.md"),
    ("ALIADO_PEN11OM_ActuarialOmisas", "PEN", "PEN11", "P10 (omisas) Cálculo actuarial de cotizaciones omisas; se denomina P10-OM", "d7b42d54-P10", "PENDIENTE_VERIFICACION", "casos/auditoria_plantillas_bonos_rai_y_ibl.md"),
    ("ALIADO_PEN12_SalarioDeflactadoArt20", "PEN", "PEN12", "P10B Salario básico deflactado, art. 20 Decreto 1225 de 2024", "b589307e-P10B", "PENDIENTE_VERIFICACION", "casos/auditoria_plantillas_bonos_rai_y_ibl.md"),
    ("ALIADO_PEN13_MontoRAI", "PEN", "PEN13", "P11 Monto mensual de pensión, régimen de ahorro individual", "433ecd68-P11", "PENDIENTE_VERIFICACION", "casos/auditoria_plantillas_bonos_rai_y_ibl.md"),
    ("ALIADO_PEN14_BonoTipoA1", "PEN", "PEN14", "P12 Bono pensional tipo A, modalidad 1", "ae65c2f3-P12", "PENDIENTE_VERIFICACION", "casos/auditoria_plantillas_bonos_rai_y_ibl.md"),
    ("ALIADO_PEN15_BonoTipoA2", "PEN", "PEN15", "P13 Bono pensional tipo A, modalidad 2", "de4519af-P13", "PENDIENTE_VERIFICACION", "casos/auditoria_plantillas_bonos_rai_y_ibl.md"),
    ("ALIADO_PEN16_BonoConIntereses", "PEN", "PEN16", "P14 Valor del bono pensional con intereses a la fecha de pago", "0972728e-P14", "PENDIENTE_VERIFICACION", "casos/auditoria_plantillas_bonos_rai_y_ibl.md"),
    ("ALIADO_PEN17_IBL100Semanas", "PEN", "PEN17", "P15 IBL de las últimas 100 semanas", "9c3d84b8-P15", "PENDIENTE_VERIFICACION", "casos/auditoria_plantillas_bonos_rai_y_ibl.md"),
    ("ALIADO_PEN18_IBL150Semanas", "PEN", "PEN18", "P16 IBL de las últimas 150 semanas", "a244e9cd-P16", "PENDIENTE_VERIFICACION", "casos/auditoria_plantillas_bonos_rai_y_ibl.md"),
    ("ALIADO_RCV01_DanoEmergente", "RCV", "RCV01", "X1 Daño emergente", "02c7e2bf-X1", "PENDIENTE_VERIFICACION", "No documentada"),
    ("ALIADO_RCV02_LucroCesanteVictimaIncapacitada", "RCV", "RCV02", "X2 Lucro cesante, víctima incapacitada", "ba69f720-X2", "PENDIENTE_VERIFICACION", "No documentada"),
    ("ALIADO_RCV03_LucroCesanteConyugeHijo", "RCV", "RCV03", "X3 Lucro cesante, cónyuge e hijo", "edef0cc6-X3", "PENDIENTE_VERIFICACION", "No documentada"),
    ("ALIADO_RCV04_LucroCesantePadres", "RCV", "RCV04", "X4 Lucro cesante, padres", "1f9478dc-X4", "PENDIENTE_VERIFICACION", "No documentada"),
    ("ALIADO_RCV05_LucroCesantePadresHijoFallecido", "RCV", "RCV05", "X5 Lucro cesante, padres de hijo menor fallecido", "abca25a9-X5", "PENDIENTE_VERIFICACION", "No documentada"),
    ("ALIADO_RCV06_BeneficioFrutoCivil", "RCV", "RCV06", "X6 Beneficio dejado de percibir como fruto civil", "d7069e73-X6", "PENDIENTE_VERIFICACION", "No documentada"),
    ("ALIADO_RCV07_IndexacionCantidadUnica", "RCV", "RCV07", "X7 Indexación de cantidad única", "74decda0-X7", "PENDIENTE_VERIFICACION", "No documentada"),
    ("ALIADO_RCV08_IndemnizacionFondoPrivado", "RCV", "RCV08", "X8 Indemnización a pensionado de fondo privado", "698b4a32-X8", "PENDIENTE_VERIFICACION", "casos/analisis_plantillas_intereses.md"),
    ("ALIADO_RCV09_IndexacionConAbonos", "RCV", "RCV09", "X9 Indexación con abonos", "82f1335e-X9", "PENDIENTE_VERIFICACION", "No documentada"),
    ("ALIADO_RCV10_LucroCesanteBeneficioDejado", "RCV", "RCV10", "X10 Lucro cesante, beneficio dejado de percibir", "19a5d813-X10", "PENDIENTE_VERIFICACION", "No documentada"),
    ("ALIADO_FAM01_CuotasAlimentosIndexadasMora", "FAM", "FAM01", "i8 Liquidación de cuotas de alimentos, actualizadas e intereses de mora", "739aafb5-i8", "PENDIENTE_VERIFICACION", "casos/analisis_plantillas_intereses.md"),
    ("ALIADO_DOC01_ConceptoSFC2006022407", "DOC", "DOC01", "Concepto 2006022407-06 (Superfinanciera)", "713e0352-CONCEPTO2006022407-06", "EXCLUIDA_REPOSITORIO", "Referencia normativa; verificar antes de citar"),
    ("ALIADO_DOC02_ContenidoLiquidaciones", "DOC", "DOC02", "Contenido de liquidaciones (documento de referencia)", "c10656a3-0.ACONTENIDOLIQUIDACIONES", "EXCLUIDA_REPOSITORIO", "Titularidad de tercero; no se redistribuye"),
    ("ALIADO_DOC03_SentenciaSegundaInstancia", "DOC", "DOC03", "Sentencia de segunda instancia (expediente real)", "d3a92c80-11SentenciaSegundaInstancia", "EXCLUIDA_REPOSITORIO", "Confidencial: expediente de un asunto; no cargar al repositorio compartido"),
    ("ALIADO_DOC04_PreguntasFrecuentes", "DOC", "DOC04", "Preguntas frecuentes (documento de tercero)", "db6cc4d8-PREGUNTAS_FRECUENTES", "EXCLUIDA_REPOSITORIO", "Titularidad de tercero; no se redistribuye"),
    ("ALIADO_DOC05_ManualLiquidacionesJudiciales", "DOC", "DOC05", "Manual de liquidaciones judiciales (documento de tercero)", "f665900e-1MANUALDELIQUIDACIONESJUDICIALES", "EXCLUIDA_REPOSITORIO", "Titularidad de tercero; no se redistribuye"),
    ("ALIADO_DOC06_HistoricoIPC", "DOC", "DOC06", "Histórico IPC (serie DANE de referencia)", "64f2cbc4-Historico_IPC", "PENDIENTE_VERIFICACION", "datos/ipc_dane_2003_2026.csv (2003-2026)"),
]

ESTADO_DEF = [
    ("VIGENTE", "Versión propia, con fórmulas, validada funcionalmente y con verificación normativa vigente."),
    ("PENDIENTE_ACTUALIZACION", "Versión propia validada, con parámetros pendientes de verificación en fuente oficial."),
    ("EN_REVISION", "Versión en construcción o con cambios propuestos no aprobados."),
    ("BLOQUEADA", "Error de cálculo o dependencia rota; no usar hasta corregir."),
    ("OBSOLETA", "Sustituida o derogada; se conserva solo como histórico."),
]


def construir(salida_dir):
    os.makedirs(salida_dir, exist_ok=True)
    wb = Workbook()
    ws = wb.active
    ws.title = "INVENTARIO"
    cab = ["Código institucional", "Categoría", "Número", "Nombre original (descripción)", "Archivo de origen",
           "Versión", "Fecha última actualización", "Fecha última verificación normativa",
           "Estado operativo", "Documento de verificación", "Manual de uso", "Repositorio"]
    ws.append(["ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.  |  Inventario maestro, fecha de corte " + FECHA_CORTE])
    ws.append([])
    ws.append(cab)
    for c in ws[3]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="1F3864")
        c.alignment = Alignment(wrap_text=True, vertical="center")
    ws["A1"].font = Font(bold=True, size=12)
    for cod, nombre, cat, num, origen, estado, verif in FILAS:
        version = "v1.0" if estado == "RECONSTRUIDA_PARCIAL" else "v0 (original de origen)"
        if estado == "EXCLUIDA_REPOSITORIO":
            version = "no aplica"
        fu_verif = "Ver documento de verificación" if verif.startswith("casos/") else ("No verificada" if verif == "No documentada" else "—")
        manual = "Pendiente" if estado != "EXCLUIDA_REPOSITORIO" else "No aplica"
        repo = "No cargar" if estado == "EXCLUIDA_REPOSITORIO" else "Pendiente de carga"
        ws.append([cod, cat, num, nombre, origen,
                   version, FECHA_CORTE, fu_verif, estado, verif, manual, repo])
    for col, ancho in zip("ABCDEFGHIJKL", [44, 10, 9, 60, 36, 22, 16, 20, 24, 46, 14, 20]):
        ws.column_dimensions[col].width = ancho
    ws.freeze_panes = "A4"

    eq = wb.create_sheet("EQUIVALENCIAS")
    eq.append(["Archivo original (prefijo de carga)", "Código institucional", "Nombre institucional", "Observación"])
    for c in eq[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="1F3864")
    for cod, nombre, cat, num, origen, estado, verif in FILAS:
        obs = ""
        if "P10-MC" in num or "P10 (nombre previo)" in num:
            obs = "Nombre previo P10; ahora P10-MC para evitar confusión con P10-OM."
        if "omisas" in num:
            obs = "Nombre previo P10; ahora P10-OM."
        if cod.startswith("ALIADO_PEN12"):
            obs = "Consolidación pendiente de ejecución con P4 (decisión confirmada)."
        if estado == "EXCLUIDA_REPOSITORIO":
            obs = "No se carga al repositorio compartido."
        eq.append([origen, cod, nombre, obs])
    for col, ancho in zip("ABCD", [42, 48, 60, 60]):
        eq.column_dimensions[col].width = ancho

    est = wb.create_sheet("ESTADOS")
    est.append(["Estado", "Definición"])
    for e, d in ESTADO_DEF:
        est.append([e, d])
    est.append([])
    est.append(["Estados operativos aplicados en este inventario:"])
    est.append(["ORIGINAL_NO_OPERATIVA", "Archivo de origen de un tercero; no se usa para liquidar."])
    est.append(["RECONSTRUIDA_PARCIAL", "Versión propia con fórmulas; pruebas funcionales parciales."])
    est.append(["PENDIENTE_VERIFICACION", "Sin reconstrucción; requiere verificación normativa antes de usarla."])
    est.append(["EXCLUIDA_REPOSITORIO", "No se carga al repositorio compartido por confidencialidad o titularidad."])
    est.column_dimensions["A"].width = 28
    est.column_dimensions["B"].width = 100

    ex = wb.create_sheet("EXCLUSIONES")
    ex.append(["Archivo", "Motivo", "Tratamiento"])
    ex.append(["Sentencia de segunda instancia (PDF)", "Contiene un expediente real de un asunto.", "Excluida del repositorio compartido; no se usa como referencia de otro asunto."])
    ex.append(["Plantillas de origen (.xlsm)", "Llevan aviso de titularidad de un tercero y prohibición de reproducción.", "No se cargan al repositorio; solo se conservan como referencia de análisis."])
    ex.append(["Manuales y FAQ de tercero (PDF y DOC)", "Titularidad de tercero.", "No se redistribuyen."])
    ex.column_dimensions["A"].width = 40
    ex.column_dimensions["B"].width = 60
    ex.column_dimensions["C"].width = 70

    fu = wb.create_sheet("FUENTES_CONSULTADAS")
    fu.append(["Fuente", "Acceso comprobado en esta sesión", "Uso en el inventario"])
    fu.append(["Gestor Normativo, Función Pública", "Sí (Ley 100, Ley 797, Decretos 1748/1995, 1296/2022, 1833/2016)", "Texto de normas"])
    fu.append(["Corte Constitucional, relatoría", "Sí (SU-140/2019, C-083/2019)", "Jurisprudencia"])
    fu.append(["DAPRE (listado de decretos 2026)", "Sí (Decreto 0159 de 2026, existencia)", "Salario mínimo 2026"])
    fu.append(["Senado (secretariasenado.gov.co)", "Sí (Ley 797 de 2003)", "Texto de normas"])
    fu.append(["Superfinanciera", "Sí (histórico TIBC, en sesiones anteriores)", "Tasas de interés"])
    fu.append(["SUIN-Juriscol", "No consultado en esta sesión", "Pendiente"])
    fu.append(["Diario Oficial", "No consultado en esta sesión", "Pendiente"])
    fu.append(["Corte Suprema de Justicia", "No consultada en esta sesión", "Pendiente (providencias de IBL 100/150 semanas)"])
    fu.append(["Consejo de Estado", "No consultado en esta sesión", "Pendiente"])
    fu.append(["Rama Judicial", "No consultada en esta sesión", "Pendiente"])
    fu.append(["Ministerio del Trabajo", "No consultado en esta sesión", "Pendiente (salario mínimo, auxilio de transporte)"])
    fu.append(["Ministerio de Salud y Protección Social", "No consultado en esta sesión", "Pendiente"])
    fu.append(["Banco de la República", "No consultado en esta sesión", "Pendiente (IPC y UVT según materia)"])
    fu.append(["DANE", "Archivo histórico local (2003-2026)", "IPC"])
    fu.append(["DIAN", "No consultada en esta sesión", "Pendiente (UVT, normas tributarias)"])
    fu.append(["UGPP", "No consultada en esta sesión", "Pendiente"])
    fu.column_dimensions["A"].width = 42
    fu.column_dimensions["B"].width = 60
    fu.column_dimensions["C"].width = 50

    ruta_xlsx = os.path.join(salida_dir, "ALIADO_INVENTARIO_MAESTRO_v1.0.xlsx")
    wb.save(ruta_xlsx)

    ruta_csv = os.path.join(salida_dir, "ALIADO_EQUIVALENCIAS_v1.0.csv")
    with open(ruta_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["archivo_original", "codigo_institucional", "nombre_institucional", "estado"])
        for cod, nombre, cat, num, origen, estado, verif in FILAS:
            w.writerow([origen, cod, nombre, estado])
    return ruta_xlsx, ruta_csv, len(FILAS)


if __name__ == "__main__":
    dest = sys.argv[1] if len(sys.argv) > 1 else "."
    x, c, n = construir(dest)
    print(f"Inventario: {n} archivos. {x}  {c}")
