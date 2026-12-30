#!/usr/bin/env bash
set -euo pipefail

# Build web para Vercel usando pygbag.
# Requisitos:
#   pip install pygbag
# Nota: la compatibilidad final del juego en navegador puede requerir ajustes en PRs siguientes.

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

if ! command -v pygbag >/dev/null 2>&1; then
  echo "Error: pygbag no está instalado."
  echo "Instalalo con: pip install pygbag"
  exit 1
fi

# Limpia builds previos
rm -rf build/web web/build

# Empaqueta la versión web (entrypoint en web/main.py)
pygbag --build web

# Copia salida a una carpeta estable para Vercel
mkdir -p build/web
if [ -d "web/build/web" ]; then
  cp -r web/build/web/* build/web/
elif [ -d "build/web" ]; then
  # Algunos entornos pueden dejar la salida directamente aquí
  :
else
  echo "No se encontró la salida de pygbag. Revisa la estructura de build."
  exit 1
fi

echo "Build web generado en: build/web"
