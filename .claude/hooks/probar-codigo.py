#!/usr/bin/env python3
"""SessionStart guarda la huella del código Python; Stop corre las pruebas si cambió."""
import hashlib
import json
import os
import subprocess
import sys

raiz = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()


def salida(*orden):
    return subprocess.run(orden, cwd=raiz, capture_output=True, text=True, check=True).stdout


def huella():
    total = hashlib.sha256()
    archivos = salida("git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "*.py", "bin/jac")
    for nombre in sorted(set(filter(None, archivos.split("\0")))):
        ruta = os.path.join(raiz, nombre)
        if os.path.isfile(ruta):
            with open(ruta, "rb") as f:
                total.update(nombre.encode() + b"\0" + hashlib.sha256(f.read()).digest())
    return total.hexdigest()


def main():
    entrada = json.load(sys.stdin)
    marca = os.path.join(raiz, salida("git", "rev-parse", "--git-dir").strip(), "jac-pruebas")
    actual = huella()
    if entrada.get("hook_event_name") == "SessionStart":
        with open(marca, "w") as f:
            f.write(actual)
        return 0
    if os.path.exists(marca):
        with open(marca) as f:
            if f.read() == actual:
                return 0
    pruebas = [["bin/jac", "prueba"]]
    if subprocess.run([sys.executable, "-c", "import pytest"], capture_output=True).returncode == 0:
        pruebas.insert(0, [sys.executable, "-m", "pytest", "-q"])
    for orden in pruebas:
        r = subprocess.run(orden, cwd=raiz, capture_output=True, text=True, timeout=120)
        if r.returncode != 0:
            print(f"Fallan las pruebas ({' '.join(orden[-3:])}):\n{(r.stdout + r.stderr)[-3000:]}", file=sys.stderr)
            # Exigir arreglo una sola vez por turno, para no entrar en bucle.
            return 1 if entrada.get("stop_hook_active") else 2
    with open(marca, "w") as f:
        f.write(actual)
    return 0


sys.exit(main())
