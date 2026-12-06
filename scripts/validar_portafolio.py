#!/usr/bin/env python
"""Valida que el portafolio tenga las cinco piezas completas. Corre en GitHub Actions."""
import glob
import os
import sys

CARPETAS = [
    "01-evaluacion-2", "02-evaluacion-3", "03-pipeline-github-actions",
    "04-metricas-dora", "05-seguridad",
]
errores = []

readme = open("README.md", encoding="utf-8").read()
for c in CARPETAS:
    if f"({c}/)" not in readme:
        errores.append(f"el README principal no enlaza {c}/")

for c in CARPETAS:
    if not os.path.isdir(c):
        errores.append(f"falta la carpeta {c}")
        continue
    if not os.path.isfile(os.path.join(c, "README.md")):
        errores.append(f"{c}: falta README.md")
    comics = glob.glob(os.path.join(c, "comic", "comic-*.png"))
    if not comics:
        errores.append(f"{c}: falta el comic en PNG")
    evidencias = [f for f in glob.glob(os.path.join(c, "evidencias", "**", "*"), recursive=True)
                  if os.path.isfile(f)]
    if len(evidencias) < 3:
        errores.append(f"{c}: solo {len(evidencias)} archivos de evidencia (minimo 3)")
    print(f"{c}: {len(evidencias)} evidencias, comic {'OK' if comics else 'FALTA'}")

prohibidos = [f for f in glob.glob("**/.env*", recursive=True) if os.path.isfile(f)]
if prohibidos:
    errores.append(f"archivos .env en el repositorio: {prohibidos}")

print()
if errores:
    print("ERRORES:")
    for e in errores:
        print(" -", e)
    sys.exit(1)
print("Portafolio completo: 5 carpetas, 5 comics, evidencias y README principal.")
