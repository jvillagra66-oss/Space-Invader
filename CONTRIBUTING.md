# Contribuir a Space Invader

¡Gracias por querer contribuir!

## Cómo contribuir

1. **Fork** del repositorio.
2. Crea una rama para tu cambio:
   ```bash
   git checkout -b feat/mi-mejora
   ```
3. Haz tus cambios y pruébalos localmente.
4. Haz commit con un mensaje claro:
   ```bash
   git commit -m "Describe brevemente el cambio"
   ```
5. Sube tu rama a tu fork:
   ```bash
   git push origin feat/mi-mejora
   ```
6. Abre un **Pull Request** hacia `main`.

## Requisitos para desarrollo

- Python 3.8+
- `pygame-ce`

Instalación:

```bash
pip install -r requirements.txt
```

Ejecutar el juego:

```bash
python main.py
```

## Guía de Pull Requests

- Explica **qué** cambia y **por qué**.
- Incluye pasos para probar el cambio.
- Si agregas assets (imágenes/sonidos), indica la fuente/licencia.
- Mantén los cambios enfocados (un tema por PR cuando sea posible).
- Asegúrate de que el juego arranque sin errores.

## Reporte de bugs y sugerencias

- Usa los templates de Issues para bugs o mejoras.
- Incluye detalles del entorno (SO, versión de Python, versión de pygame-ce).

## Ideas de contribución

- Nuevos tipos de enemigos o jefes
- Más power-ups
- Mejoras visuales/sonoras
- Menús y opciones de configuración
- Soporte para puntaje máximo (high score)
