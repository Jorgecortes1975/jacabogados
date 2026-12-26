#!/usr/bin/env python3
"""PreToolUse: impide que Claude haga commit o push de archivos que suelen traer datos de clientes.

Excepciones: un patrón por línea en .claude/datos-permitidos.txt (por ejemplo, docs/*.pdf).
Solo frena a Claude; no frena lo que se suba a mano.
"""
import fnmatch
import json
import os
import re
import subprocess
import sys

EXTENSIONES = (".csv", ".tsv", ".xlsx", ".xls", ".docx", ".doc", ".pdf")
GIT = r"\bgit(?:\s+-[Cc]\s+\S+|\s+--?[\w-]+(?:=\S+)?)*\s+"


def git(carpeta, *args):
    salida = subprocess.run(["git", "-C", carpeta, "-c", "core.quotepath=off", *args],
                            capture_output=True, text=True, check=True).stdout
    return [linea for linea in salida.split("\n") if linea]


def candidatos(orden, carpeta):
    archivos = set()
    if re.search(GIT + r"commit\b", orden):
        archivos.update(git(carpeta, "diff", "--cached", "--name-only", "--diff-filter=ACMR"))
        # Si la misma orden añade archivos, aún no están preparados cuando corre el hook.
        if re.search(GIT + r"add\b", orden) or re.search(GIT + r"commit\b[^;&|]*\s(-[a-zA-Z]*a|--all\b)", orden):
            archivos.update(git(carpeta, "diff", "--name-only", "--diff-filter=ACMR"))
            archivos.update(git(carpeta, "ls-files", "--others", "--exclude-standard"))
    if re.search(GIT + r"push\b", orden):
        archivos.update(git(carpeta, "log", "HEAD", "--not", "--remotes", "--name-only",
                            "--diff-filter=ACMR", "--format="))
    return archivos


def main():
    entrada = json.load(sys.stdin)
    orden = entrada.get("tool_input", {}).get("command", "")
    if not re.search(GIT + r"(commit|push)\b", orden):
        return 0
    carpeta = entrada.get("cwd") or os.getcwd()
    destino = re.search(r"\bgit\s+-C\s+(\S+)", orden) or re.match(r"\s*cd\s+([^\s;&|]+)", orden)
    if destino:
        carpeta = os.path.join(carpeta, os.path.expanduser(destino.group(1).strip("\"'")))
    raiz = git(carpeta, "rev-parse", "--show-toplevel")[0]
    lista = os.path.join(raiz, ".claude", "datos-permitidos.txt")
    permitidos = []
    if os.path.exists(lista):
        with open(lista, encoding="utf-8") as f:
            permitidos = [p.strip() for p in f if p.strip() and not p.startswith("#")]
    malos = sorted(a for a in candidatos(orden, raiz)
                   if a.lower().endswith(EXTENSIONES)
                   and not any(fnmatch.fnmatch(a, p) for p in permitidos))
    if not malos:
        return 0
    print("Bloqueado: estos archivos pueden contener datos de clientes y no deben subirse:\n  "
          + "\n  ".join(malos)
          + "\nNo lo evada. Pregunte al usuario; si los autoriza, se agregan a .claude/datos-permitidos.txt.",
          file=sys.stderr)
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:  # ante la duda, no se sube
        print(f"El control de datos de clientes falló y bloquea por precaución: {error!r}", file=sys.stderr)
        sys.exit(2)
