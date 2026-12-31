# Web (preparación para Vercel)

Esta carpeta se usará para la versión web del juego (objetivo: despliegue en Vercel).

## Contenido

- `index.html`: página placeholder para validar despliegue en Vercel.
- `main.py`: entrada web inicial (wrapper async) que reutiliza la lógica del juego desktop.

## Estado

- Scaffold inicial creado.
- Entrada web async inicial creada (base para Pygbag).
- Falta ajustar compatibilidad total navegador/assets y pipeline de build en PRs siguientes.

## Objetivo técnico

- Generar una salida estática publicable en Vercel.
- Mantener la versión desktop (`python main.py`) funcionando.
