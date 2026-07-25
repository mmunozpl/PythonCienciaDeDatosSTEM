#!/usr/bin/env python3
"""genera un cuaderno Jupyter por mision a partir del .tex del libro juvenil.

fuente unica de verdad: el .tex ya verificado. el cuaderno NO renarra el
libro; lleva senalizacion (titulos), el codigo, la salida esperada plegada
---para que «predice antes de ejecutar» se sostenga sola--- y los retos con
su remision a las pistas.

uso:
    python3 tex_a_ipynb.py                    # las nueve misiones
    python3 tex_a_ipynb.py 1 5                # solo esas
    python3 tex_a_ipynb.py --prosa toda       # incluye la narracion entera
    python3 tex_a_ipynb.py --url https://.../musica.csv

sirve igual para Colab (badge al .ipynb en github) que para Binder
(requirements.txt en la raiz y ?labpath=cuadernos/mision01.ipynb).
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

URL_POR_DEFECTO = ("https://raw.githubusercontent.com/mmunozpl/"
                   "PythonCienciaDeDatosSTEM/main/data/musica.csv")

# ---------------------------------------------------------------- utilidades

def grupo(s: str, i: int) -> tuple[str, int]:
    """devuelve el contenido del grupo {...} que empieza en i, y la pos final."""
    d = 0
    for j in range(i, len(s)):
        if s[j] == "{":
            d += 1
        elif s[j] == "}":
            d -= 1
            if d == 0:
                return s[i + 1:j], j + 1
    return s[i + 1:], len(s)


_INLINE = [
    (r"\\texttt\{", "`", "`"),
    (r"\\emph\{", "*", "*"),
    (r"\\textit\{", "*", "*"),
    (r"\\textbf\{", "**", "**"),
]


def _inline(s: str) -> str:
    """convierte el marcado en linea, respetando llaves anidadas."""
    for patron, abre, cierra in _INLINE:
        while True:
            m = re.search(patron, s)
            if not m:
                break
            dentro, fin = grupo(s, m.end() - 1)
            s = s[:m.start()] + abre + _inline(dentro) + cierra + s[fin:]
    return s


def latex_a_md(s: str) -> str:
    """pasa un fragmento de prosa LaTeX a markdown legible."""
    s = re.sub(r"(?<!\\)%.*", "", s)
    # las llaves escapadas son contenido (f-strings del libro), no marcado
    s = s.replace(r"\{", "\x01").replace(r"\}", "\x02")
    s = re.sub(r"\\label\{[^}]*\}", "", s)
    s = re.sub(r"\\(?:index|nopagebreak|noindent|centering|clearpage)\b", "", s)
    s = re.sub(r"\\(?:parencite|textcite|cite|autocite)\{[^}]*\}", "", s)
    s = re.sub(r"\\(?:ref|autoref|nameref)\{([^}]*)\}", r"(ver el libro: \1)", s)
    s = _inline(s)
    s = s.replace(r"\star", "★").replace(r"\%", "%").replace(r"\&", "&")
    s = s.replace(r"\_", "_").replace(r"\#", "#").replace(r"\$", "$")
    s = s.replace("---", "—").replace("``", "“").replace("''", "”")
    s = re.sub(r"\$([^$]*)\$", r"\1", s)
    s = re.sub(r"\\[a-zA-Z@]+\*?(\[[^\]]*\])?", "", s)
    s = s.replace("{", "").replace("}", "")
    s = s.replace("\x01", "{").replace("\x02", "}")
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()


def md(fuente: str) -> dict:
    return {"cell_type": "markdown", "metadata": {}, "source": fuente.splitlines(True)}


def code(fuente: str, tags: list[str] | None = None) -> dict:
    meta: dict = {}
    if tags:
        meta["tags"] = tags
    return {"cell_type": "code", "execution_count": None, "metadata": meta,
            "outputs": [], "source": fuente.rstrip("\n").splitlines(True)}


def plegado(titulo: str, cuerpo: str) -> str:
    """bloque <details>: la salida no se ve hasta que el lector la abre."""
    cuerpo = cuerpo.strip("\n")
    return (f"<details><summary><b>{titulo}</b> (ábrelo solo después de "
            f"predecir)</summary>\n\n```\n{cuerpo}\n```\n\n</details>")


# ------------------------------------------------------------------ escaneo

EVENTO = re.compile(
    r"\\chapter\b|\\section\*?\{|\\subsection\*?\{"
    r"|\\begin\{lstlisting\}|\\begin\{Verbatim\}|\\begin\{avanzado\}"
    r"|\\end\{avanzado\}")


def celdas_de_mision(texto: str, nn: str, prosa: str, url: str) -> list[dict]:
    celdas: list[dict] = []
    titulo = "Misión " + str(int(nn))
    m = re.search(r"\\chapter(?:\[[^\]]*\])?\{", texto)
    if m:
        bruto, _ = grupo(texto, m.end() - 1)
        titulo = f"Misión {int(nn)} — {latex_a_md(bruto)}"

    celdas.append(md(
        f"# {titulo}\n\n"
        f"Cuaderno de la misión {int(nn)} de *Ciencia de Datos para futuros "
        f"científicos*.\n\n"
        f"**La regla de oro: predice antes de ejecutar.** Antes de lanzar cada "
        f"celda, apuesta qué va a salir. Las salidas esperadas están plegadas "
        f"bajo *Salida esperada*: ábrelas **después**, para comprobar si "
        f"acertaste.\n\n"
        f"¿Te atascas? Las pistas de esta misión están en el apéndice "
        f"*Pistas y soluciones* del libro."))

    # la celda de datos solo se pone si la mision LEE algun fichero; misiones
    # como la 1 trabajan solo con listas en el codigo y no necesitan datos.
    lee_ficheros = any(k in texto for k in
                       ("read_csv", "read_parquet", "urlretrieve", "open("))
    if lee_ficheros:
        celdas.append(code(
            "# preparacion del cuaderno: datos y ficheros de practica\n"
            "import urllib.request, pandas as pd\n\n"
            f'URL = "{url}"\n'
            'urllib.request.urlretrieve(URL, "musica.csv")\n\n'
            "# dos ficheros que algunas misiones leen para ensenar a leer mal:\n"
            "# uno con punto y coma, otro guardado en latin-1 (el del mojibake)\n"
            'base = pd.read_csv("musica.csv", nrows=5)\n'
            'base.to_csv("europeo.csv", sep=";", index=False)\n'
            'base.to_csv("generos.csv", index=False, encoding="latin-1")\n\n'
            'print("listo:", len(pd.read_csv("musica.csv")), "canciones")'))

    pos, ultimo_codigo, en_retos = 0, False, False
    while True:
        m = EVENTO.search(texto, pos)
        if not m:
            break
        entre = texto[pos:m.start()]
        if prosa != "no" and not en_retos and entre.strip():
            trozo = latex_a_md(entre)
            if prosa == "intro":
                trozo = trozo.split("\n\n")[0]
            if len(trozo) > 40:
                celdas.append(md(trozo))
                ultimo_codigo = False
        pos = m.end()
        tok = m.group(0)

        if tok.startswith(r"\chapter"):
            continue

        if tok.startswith(r"\section") or tok.startswith(r"\subsection"):
            bruto, pos = grupo(texto, pos - 1)
            nombre = latex_a_md(bruto)
            en_retos = nombre.lower().startswith("retos")
            if en_retos:
                celdas.append(md(_retos(texto, pos, nn)))
                ini_it = texto.find(r"\begin{itemize}", pos)
                fin_it = texto.find(r"\end{itemize}", ini_it) if ini_it >= 0 else -1
                if fin_it >= 0:
                    pos = fin_it + len(r"\end{itemize}")
                en_retos, ultimo_codigo = False, False
                continue
            nivel = "##" if tok.startswith(r"\section") else "###"
            celdas.append(md(f"{nivel} {nombre}"))
            ultimo_codigo = False
            continue

        if tok == r"\begin{lstlisting}":
            pos = texto.index("\n", pos) + 1
            fin = texto.index(r"\end{lstlisting}", pos)
            celdas.append(code(texto[pos:fin]))
            pos = fin + len(r"\end{lstlisting}")
            ultimo_codigo = True
            continue

        if tok == r"\begin{Verbatim}":
            pos = texto.index("\n", pos) + 1
            fin = texto.index(r"\end{Verbatim}", pos)
            salida = texto[pos:fin]
            pos = fin + len(r"\end{Verbatim}")
            # una excepcion de verdad: traceback, o una linea que ABRE con
            # NombreError:. «Error medio de...» impreso por el codigo no cuenta
            fallo = bool(re.search(r"Traceback \(most recent call last\)", salida)
                         or re.search(r"^\s*\w*(?:Error|Exception|Warning):",
                                      salida, re.M))
            if ultimo_codigo:
                if fallo:
                    celdas[-1]["metadata"].setdefault("tags", []).append(
                        "raises-exception")
                celdas.append(md(plegado(
                    "Salida esperada" + (" (falla a propósito)" if fallo else ""),
                    salida)))
            else:
                celdas.append(md(plegado("Salida", salida)))
            ultimo_codigo = False
            continue

    return celdas


def _retos(texto: str, pos: int, nn: str) -> str:
    """convierte el bloque de retos en una celda de texto."""
    ini = texto.find(r"\begin{itemize}", pos)
    fin = texto.find(r"\end{itemize}", ini)
    cuerpo = texto[ini + len(r"\begin{itemize}"):fin] if ini >= 0 else ""
    partes = re.split(r"\\item\s*(\[[^\]]*\])?", cuerpo)
    lineas = ["## Retos: elige tu nivel", "",
              "★ imprescindible · ★★ te reta · ★★★ es de jefe. "
              "Y en todos: **predice antes de ejecutar**.", ""]
    i = 1
    while i < len(partes):
        estrellas = latex_a_md(partes[i] or "").strip("[]") or "★"
        cuerpo_reto = latex_a_md(partes[i + 1]) if i + 1 < len(partes) else ""
        cuerpo_reto = re.sub(r"\s*\n\s*", " ", cuerpo_reto).strip()
        if cuerpo_reto:
            lineas.append(f"- **{estrellas}** {cuerpo_reto}")
        i += 2
    lineas += ["", f"*Pistas y soluciones de la misión {int(nn)}: en el "
                   f"apéndice del libro. Entra ahí **después** de intentarlo.*"]
    return "\n".join(lineas)


# --------------------------------------------------------------------- main

def main() -> None:
    p = argparse.ArgumentParser(description="genera los cuadernos del libro juvenil")
    p.add_argument("misiones", nargs="*", type=int, help="numeros (por defecto 1..9)")
    p.add_argument("--fuente", default="latex/chapters", type=Path)
    p.add_argument("--salida", default="cuadernos", type=Path)
    p.add_argument("--url", default=URL_POR_DEFECTO)
    p.add_argument("--prosa", choices=["no", "intro", "toda"], default="intro")
    a = p.parse_args()

    nums = a.misiones or list(range(1, 10))
    a.salida.mkdir(parents=True, exist_ok=True)
    for n in nums:
        nn = f"{n:02d}"
        origen = a.fuente / f"mision{nn}.tex"
        if not origen.exists():
            print(f"  aviso: no existe {origen}")
            continue
        celdas = celdas_de_mision(origen.read_text(encoding="utf-8"), nn,
                                  a.prosa, a.url)
        cuaderno = {
            "cells": celdas,
            "metadata": {
                "kernelspec": {"display_name": "Python 3", "language": "python",
                               "name": "python3"},
                "language_info": {"name": "python", "version": "3.12"},
            },
            "nbformat": 4, "nbformat_minor": 5,
        }
        destino = a.salida / f"mision{nn}.ipynb"
        destino.write_text(json.dumps(cuaderno, ensure_ascii=False, indent=1),
                           encoding="utf-8")
        ncod = sum(1 for c in celdas if c["cell_type"] == "code")
        print(f"  {destino}: {len(celdas)} celdas ({ncod} de codigo)")


if __name__ == "__main__":
    main()
