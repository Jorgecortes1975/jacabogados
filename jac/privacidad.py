"""Clasificación, minimización y registro de consultas externas (specs/002).

Reglas de la spec 002-seguridad-confidencialidad:
- FR-001: cada texto recibe una clasificación explícita antes de usarse con el agente.
- FR-002: las consultas externas llevan solo términos mínimos; nunca nombres de cliente
  ni datos personales detectados.
- FR-003: cada consulta externa queda registrada con fecha, fuente, herramienta y término,
  sin contenido del expediente.

Nunca se imprime ni se guarda el valor detectado; solo su tipo.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

PUBLICO = "público"
CONFIDENCIAL = "confidencial"
SENSIBLE = "datos personales sensibles"

# Ley 1581 de 2012, art. 5 (datos sensibles) + historia clínica completa.
_PATRONES_SENSIBLES = {
    "historia clínica": r"historia\s+cl[ií]nica",
    "dato de salud": r"\b(diagn[oó]stico|tratamiento\s+m[eé]dico|enfermedad|VIH|discapacidad)\b",
    "orientación sexual o vida sexual": r"\b(orientaci[oó]n\s+sexual|vida\s+sexual)\b",
    "convicción religiosa o política": r"\b(convicci[oó]n\s+religiosa|orientaci[oó]n\s+pol[ií]tica)\b",
    "afiliación sindical": r"\bafiliaci[oó]n\s+sindical\b",
    "origen racial o étnico": r"\b(origen\s+racial|origen\s+[eé]tnico)\b",
    "dato biométrico": r"\b(biom[eé]tric[oo]s?|huella\s+dactilar)\b",
}

# Datos personales de uso restringido (no sensibles por la Ley 1581).
_PATRONES_CONFIDENCIALES = {
    "número de cédula": r"\b(c\.?\s?c\.?|c[eé]dula)\s*(de\s+ciudadan[ií]a\s*)?(n[oº°]\.?\s*)?\d{6,10}\b",
    "correo electrónico": r"\b[\w.+-]+@[\w-]+(\.[\w-]+)+\b",
    "teléfono": r"\b(\+?57\s?)?3\d{2}[\s-]?\d{3}[\s-]?\d{4}\b",
}

_PATRONES_MINIMIZAR = {
    "número de cédula": _PATRONES_CONFIDENCIALES["número de cédula"],
    "correo electrónico": _PATRONES_CONFIDENCIALES["correo electrónico"],
    "teléfono": _PATRONES_CONFIDENCIALES["teléfono"],
}

_ORDEN = {PUBLICO: 0, CONFIDENCIAL: 1, SENSIBLE: 2}


@dataclass
class Clasificacion:
    nivel: str
    hallazgos: list[str] = field(default_factory=list)  # solo tipos, nunca valores

    def permite_envio_externo(self) -> bool:
        """Un texto sin datos personales puede salir; cualquier otro requiere autorización."""
        return self.nivel == PUBLICO


def clasificar(texto: str) -> Clasificacion:
    """FR-001: asigna el nivel más alto que corresponda al texto."""
    hallazgos: list[str] = []
    nivel = PUBLICO
    for tipo, patron in _PATRONES_SENSIBLES.items():
        if re.search(patron, texto, flags=re.IGNORECASE):
            hallazgos.append(tipo)
            nivel = SENSIBLE
    for tipo, patron in _PATRONES_CONFIDENCIALES.items():
        if re.search(patron, texto, flags=re.IGNORECASE):
            hallazgos.append(tipo)
            if _ORDEN[nivel] < _ORDEN[CONFIDENCIAL]:
                nivel = CONFIDENCIAL
    return Clasificacion(nivel=nivel, hallazgos=hallazgos)


def minimizar_termino(termino: str, nombres_cliente: list[str] | None = None) -> str:
    """FR-002: quita identificadores de un término antes de enviarlo fuera del despacho.

    Borra cédulas, correos y teléfonos y cada nombre de cliente que el abogado indique.
    Un término que sigue conteniendo un nombre indicado lanza ValueError.
    """
    limpio = termino
    for patron in _PATRONES_MINIMIZAR.values():
        limpio = re.sub(patron, " ", limpio, flags=re.IGNORECASE)
    for nombre in nombres_cliente or []:
        nombre = nombre.strip()
        if not nombre:
            continue
        limpio = re.sub(re.escape(nombre), " ", limpio, flags=re.IGNORECASE)
    limpio = re.sub(r"\s+", " ", limpio).strip()
    for nombre in nombres_cliente or []:
        if nombre.strip() and re.search(re.escape(nombre.strip()), limpio, flags=re.IGNORECASE):
            raise ValueError("el término aún contiene un nombre de cliente")
    return limpio


def registrar_consulta(
    registro: Path,
    fuente: str,
    herramienta: str,
    termino: str,
    fecha: datetime | None = None,
) -> dict:
    """FR-003: añade una entrada de cuatro campos al registro JSONL, sin contenido del expediente."""
    entrada = {
        "fecha": (fecha or datetime.now(timezone.utc)).isoformat(timespec="seconds"),
        "fuente": fuente,
        "herramienta": herramienta,
        "termino": termino,
    }
    registro.parent.mkdir(parents=True, exist_ok=True)
    with registro.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entrada, ensure_ascii=False) + "\n")
    return entrada
