# Anexo K · Traer archivos al entorno de trabajo

El entorno de trabajo no suele alcanzar el SIDN, pero el navegador sí. Los archivos pasan por la salida de la herramienta de JavaScript:

1. `lote`, `traer` y `exportar` devuelven bloques `SIDNB64|<nombre>|<parte>|<partes>|<bytes>|<largo>|<base64>|FIN`. La salida es larga a propósito: la herramienta la guarda como archivo en el entorno de trabajo y el mensaje dice la ruta (p. ej., `/tmp/claude-tool-results/…/…javascript_tool-….txt`).
2. Ejecuta `python3 scripts/recibir_archivo.py <archivos o carpeta guardados> --salida fuentes/` (o `datos/` para los JSON). Agrupa las partes, comprueba que estén todas, escribe cada archivo completo e informa lo que falta del lote («quedan N parte(s)» o «completo»).
3. Repite `await SIDN.lote()` **de una en una** hasta «LOTE: completo».

No copies a mano bloques base64 ni JSON de las salidas: siempre pasa por el script.

```python
#!/usr/bin/env python3
"""Reconstruye archivos del SIDN enviados por partes con SIDN.traer() (Anexo J).

Uso:
    python3 recibir_archivo.py <archivo_o_carpeta> [<archivo_o_carpeta> ...] --salida fuentes/

Cada llamada a SIDN.traer(url, parte), SIDN.lote() o SIDN.exportar() devuelve uno o varios bloques
    SIDNB64|<nombre>|<parte>|<partes>|<bytes_totales>|<largo_b64>|<base64>|FIN
que la herramienta guarda como archivo cuando la salida es larga. Pasa las rutas de esos
archivos guardados (o la carpeta que los contiene). El script agrupa los bloques por nombre,
comprueba que estén todas las partes y escribe cada archivo completo en la carpeta de salida.
También informa lo que falta de un lote (SIDN.lote) y los errores de descarga.
Código de salida 0 si todo quedó completo; 1 si falta alguna parte.
"""
import base64
import json
import re
import sys
from pathlib import Path

PATRON = re.compile(r"SIDNB64\|([^|]+)\|(\d+)\|(\d+)\|(\d+)\|(\d+)\|([A-Za-z0-9+/=]+)\|FIN")


def textos(ruta: Path):
    archivos = sorted(ruta.rglob("*")) if ruta.is_dir() else [ruta]
    for a in archivos:
        if not a.is_file():
            continue
        crudo = a.read_text(encoding="utf-8", errors="replace")
        if "SIDNB64|" not in crudo and "SIDNLOTE|" not in crudo and "SIDNERROR|" not in crudo:
            continue
        try:  # la herramienta guarda un JSON: [{"type": "text", "text": "..."}]
            datos = json.loads(crudo)
            if isinstance(datos, list):
                crudo = "\n".join(desescapar(d.get("text", "")) for d in datos if isinstance(d, dict))
            elif isinstance(datos, str):
                crudo = desescapar(datos)
        except json.JSONDecodeError:
            pass
        yield a, crudo


def desescapar(t: str) -> str:
    """La salida de JavaScript llega como cadena JSON entre comillas; la devuelve en limpio."""
    s = t.strip()
    if s.startswith('"'):
        try:
            return json.loads(s)
        except json.JSONDecodeError:
            pass
    return t


def main() -> int:
    args = sys.argv[1:]
    if "--salida" not in args or len(args) < 3:
        print(__doc__)
        return 2
    i = args.index("--salida")
    salida = Path(args[i + 1])
    entradas = [Path(a) for a in args[:i] + args[i + 2:]]
    salida.mkdir(parents=True, exist_ok=True)

    grupos = {}  # (nombre, total) -> {"partes": n, "trozos": {parte: bytes}}
    ultimo_lote, errores = None, set()
    for e in entradas:
        for origen, texto in textos(e):
            for m in re.finditer(r"SIDNLOTE\|(\d+)\|(\d+)\|FIN", texto):  # número de llamada | partes que faltan
                if not ultimo_lote or int(m.group(1)) >= ultimo_lote[0]:
                    ultimo_lote = (int(m.group(1)), int(m.group(2)), [])
            errores.update(re.findall(r"SIDNERROR\|([^\n]+)", texto))
            for m in PATRON.finditer(texto):
                nombre, parte, partes, total, largo, b64 = m.groups()
                if len(b64) != int(largo):
                    print(f"AVISO: {origen.name}: parte {parte} de {nombre} llegó cortada ({len(b64)} de {largo}). Vuelve a pedirla.")
                    continue
                g = grupos.setdefault((nombre, int(total)), {"partes": int(partes), "trozos": {}})
                g["trozos"][int(parte)] = base64.b64decode(b64)

    for e in sorted(errores):
        print(f"ERROR DE DESCARGA: {e}")
    if ultimo_lote:
        _, quedan, grandes = ultimo_lote
        if quedan:
            print(f"LOTE: quedan {quedan} parte(s). Ejecuta otra vez `await SIDN.lote()` en el navegador y vuelve a correr este script.")
        else:
            print("LOTE: completo.")
        for u in grandes:  # compatibilidad con lotes antiguos
            print(f"LOTE: archivo pendiente: {u}")
    if not grupos:
        print("No encontré bloques SIDNB64 en las rutas indicadas.")
        return 1
    completo = True
    for (nombre, total), g in sorted(grupos.items()):
        faltan = [p for p in range(1, g["partes"] + 1) if p not in g["trozos"]]
        if faltan:
            completo = False
            print(f"INCOMPLETO {nombre}: faltan las partes {faltan} de {g['partes']}.")
            continue
        datos = b"".join(g["trozos"][p] for p in range(1, g["partes"] + 1))
        if len(datos) != total:
            completo = False
            print(f"ERROR {nombre}: {len(datos)} bytes reunidos, se esperaban {total}.")
            continue
        destino = salida / nombre
        destino.write_bytes(datos)
        print(f"OK {destino} ({total} bytes, {g['partes']} parte(s), inicia con {datos[:5]!r})")
    return 0 if completo else 1


if __name__ == "__main__":
    sys.exit(main())
```

---

