#!/usr/bin/env python3
"""
Genera los dos entregables a partir de data.json:

  index.html                -> el tablero de seguimiento
  galeria-iluminacion.html  -> galeria de fotos con buscador y filtros

Uso:  python3 build.py
"""
import json, os, re

BASE = os.path.dirname(os.path.abspath(__file__))
FECHA = "27 de agosto de 2026"

# prefijos de imagen comprimidos en data.json  (R: / C: / B:)
PREFIJOS = {
    "R": "https://static3.remotes.com.uy/img/thumb/400/",
    "C": "https://cdn.imagenescastells.com/",
    "B": "https://api-parseo.bavastronline.com/",
}

def leer(nombre):
    with open(os.path.join(BASE, nombre), encoding="utf-8") as f:
        return f.read()

def escribir(nombre, texto):
    with open(os.path.join(BASE, nombre), "w", encoding="utf-8") as f:
        f.write(texto)

def main():
    crudo = leer("data.json").strip()
    data = json.loads(crudo)   # solo para validar y contar

    # ---------- 1. tablero ----------
    # el tablero no muestra fotos: se le saca el 4o campo de cada lote
    # (se edita el texto en vez de re-serializar, para conservar el formato
    #  multilinea de data.json y que los diffs en git se lean)
    sin_fotos = re.sub(r',"[RCB]:[^"]*"\]', "]", crudo)
    assert json.loads(sin_fotos) == [
        {**r, "lots": [l[:3] for l in r["lots"]]} for r in data
    ], "la limpieza de fotos no coincide"

    escribir("index.html", leer("template.html").replace("__DATA__", sin_fotos))

    # ---------- 2. galeria ----------
    # la galeria si muestra fotos: se le pasa data.json tal cual y arma las
    # tarjetas en el navegador (asi el archivo queda chico y editable)
    galeria = leer("galeria.template.html")
    galeria = galeria.replace("__DATA__", crudo)
    galeria = galeria.replace("__PREFIJOS__", json.dumps(PREFIJOS, ensure_ascii=False))
    galeria = galeria.replace("__FECHA__", FECHA)
    escribir("galeria-iluminacion.html", galeria)

    lotes = sum(len(r["lots"]) for r in data)
    tt = sum(1 for r in data for l in r["lots"] if l[2])
    print(f"OK  ·  {len(data)} remates  ·  {lotes} lotes  ·  {tt} con tulipa/opalina")

if __name__ == "__main__":
    main()
