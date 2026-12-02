Attribute VB_Name = "ALIADO_Informe"
Option Explicit
'=====================================================================
' ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S.
' Módulo de generación de informe para plantillas ALIADO (v1.0).
'
' ESTADO: CÓDIGO NO COMPILADO NI PROBADO EN MICROSOFT EXCEL.
' Antes de usar en un expediente: importe el módulo, ejecute la macro con
' un caso de referencia y compare el resultado con la hoja 6 RESULTADOS.
'
' Qué hace GenerarInforme:
'  1. Verifica que la hoja 9 CONTROL DE CALIDAD no tenga errores.
'  2. Crea (o reemplaza) la hoja INFORME_FIJO con valores, no fórmulas.
'  3. Copia el texto de 7 INFORME y las filas de 6 RESULTADOS.
'  4. Opcional: exporta a PDF en la carpeta que usted elija.
'
' No se conecta a internet, no lee ni escribe otros archivos y no
' modifica las fórmulas de las demás hojas.
'=====================================================================

Public Sub GenerarInforme()
    Dim wsRes As Worksheet, wsCtl As Worksheet, wsInf As Worksheet, wsOut As Worksheet
    Dim f As Long, r As Long, out As Long
    Dim ruta As Variant

    On Error GoTo ErrHandler
    Set wsRes = ThisWorkbook.Worksheets("6 RESULTADOS")
    Set wsCtl = ThisWorkbook.Worksheets("9 CONTROL DE CALIDAD")
    Set wsInf = ThisWorkbook.Worksheets("7 INFORME")

    If Application.WorksheetFunction.CountIf(wsCtl.Range("C3:C12"), "ERROR") > 0 Then
        MsgBox "Hay controles en ERROR en 9 CONTROL DE CALIDAD. Corríjalos antes de generar el informe.", vbCritical, "ALIADO"
        Exit Sub
    End If

    Application.ScreenUpdating = False
    Application.DisplayAlerts = False
    On Error Resume Next
    ThisWorkbook.Worksheets("INFORME_FIJO").Delete
    On Error GoTo ErrHandler
    Application.DisplayAlerts = True

    Set wsOut = ThisWorkbook.Worksheets.Add(After:=ThisWorkbook.Worksheets(ThisWorkbook.Worksheets.Count))
    wsOut.Name = "INFORME_FIJO"

    wsOut.Range("A1").Value = "ALIADO – CONSULTORÍA Y GOBERNANZA S.A.S."
    wsOut.Range("A2").Value = "Informe generado el " & Format(Now, "yyyy-mm-dd hh:nn")
    wsOut.Range("A1").Font.Bold = True

    out = 4
    wsOut.Cells(out, 1).Value = "Resultados"
    wsOut.Cells(out, 1).Font.Bold = True
    out = out + 1
    For r = 3 To wsRes.UsedRange.Rows.Count + wsRes.UsedRange.Row
        If Len(CStr(wsRes.Cells(r, 1).Value)) > 0 Then
            wsOut.Cells(out, 1).Value = wsRes.Cells(r, 1).Value
            wsOut.Cells(out, 2).Value = wsRes.Cells(r, 2).Value2   ' valor, no fórmula
            out = out + 1
        End If
    Next r

    out = out + 1
    wsOut.Cells(out, 1).Value = "Texto del informe"
    wsOut.Cells(out, 1).Font.Bold = True
    out = out + 1
    For r = 1 To 20
        If Len(CStr(wsInf.Cells(r, 1).Value)) > 0 Then
            wsOut.Cells(out, 1).Value = CStr(wsInf.Cells(r, 1).Value)   ' texto calculado, fijado
            out = out + 1
        End If
    Next r

    out = out + 1
    wsOut.Cells(out, 1).Value = "Advertencia: los parámetros marcados PENDIENTE en 3 PARÁMETROS NORMATIVOS no están verificados en texto oficial."
    wsOut.Cells(out, 1).Font.Italic = True

    wsOut.Columns("A").ColumnWidth = 90
    wsOut.Columns("B").ColumnWidth = 22
    Application.ScreenUpdating = True

    ruta = Application.GetSaveAsFilename(InitialFileName:="Informe_ALIADO.pdf", _
                                         FileFilter:="PDF (*.pdf), *.pdf", Title:="Guardar informe en PDF")
    If ruta <> False Then
        wsOut.ExportAsFixedFormat Type:=xlTypePDF, Filename:=CStr(ruta), Quality:=xlQualityStandard, _
            IncludeDocProperties:=True, OpenAfterPublish:=False
        MsgBox "Informe guardado en: " & ruta, vbInformation, "ALIADO"
    Else
        MsgBox "Informe generado en la hoja INFORME_FIJO. No se guardó PDF.", vbInformation, "ALIADO"
    End If
    Exit Sub

ErrHandler:
    Application.ScreenUpdating = True
    Application.DisplayAlerts = True
    MsgBox "Error al generar el informe: " & Err.Description, vbCritical, "ALIADO"
End Sub
