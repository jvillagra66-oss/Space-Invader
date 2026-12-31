# Arquitectura web + despliegue en Vercel (Space Invader)

## Objetivo

Publicar una versión web del juego **Space Invader** (actualmente en Python + Pygame) en una URL de Vercel, manteniendo el proyecto fácil de contribuir mediante Pull Requests pequeños.

## Estado actual (base)

- Juego de escritorio en Python con `pygame-ce`.
- Entrada: `main.py`
- Lógica principal: `game.py`
- Entidades: `entities/`
- Assets personalizados: `picture game/`, `song/`, `explosion game/`

## Estrategia recomendada

### Opción recomendada: Pygbag (Python/Pygame en navegador)

Usar **Pygbag** para empaquetar el juego Python/Pygame a WebAssembly y servir la salida estática en Vercel.

**Por qué esta opción:**
- Reutiliza la mayor parte del código existente.
- Evita reescribir todo el juego en JavaScript.
- Vercel puede alojar el resultado como sitio estático.

### Alternativa (futuro)

Reescritura en HTML5 Canvas + JavaScript/TypeScript. Más trabajo inicial, pero mejor integración web nativa.

## Arquitectura propuesta

```text
SpaceInvader/
├── main.py                     # Entrada desktop (actual)
├── game.py                     # Lógica del juego (compartida)
├── entities/                   # Entidades del juego (compartida)
├── assets/                     # Assets estándar
├── picture game/               # Assets personalizados actuales
├── song/                       # Audio personalizado actual
├── explosion game/             # Frames de explosión actuales
├── web/                        # Adaptación web / bootstrap de despliegue
│   ├── main.py                 # Entrada web (async compatible con pygbag)
│   ├── index.html              # (opcional) página contenedora/custom landing
│   └── README.md               # Notas de ejecución/build web
├── scripts/
│   └── build-web.sh            # Script de build para generar salida estática
├── vercel.json                 # Configuración de Vercel (build/output)
├── docs/
│   └── VERCEL_WEB_ARCHITECTURE.md
└── ...
```

> Nota: la estructura final puede ajustarse durante la implementación. La prioridad es mantener cambios pequeños y revisables por PR.

## Requisitos técnicos para la versión web

1. **Compatibilidad async** en el loop principal (Pygbag requiere `asyncio` / `await asyncio.sleep(0)`).
2. **Rutas de assets robustas** (funcionar en desktop y en build web).
3. **Build reproducible** (comando documentado para generar la carpeta estática).
4. **Configuración de Vercel** para servir la carpeta generada.

## Flujo de trabajo (contribuciones por PR)

Cada cambio se hace en una rama y se integra por Pull Request.

### PR 1 - Arquitectura (documento base)
- Define estrategia de despliegue en Vercel.
- Define estructura de carpetas y plan de implementación.
- Define convención de PRs.

### PR 2 - Scaffold de despliegue en Vercel
- Agrega `vercel.json` inicial.
- Agrega estructura base `web/` y/o scripts de build.
- Documenta comandos locales.

### PR 3 - Entrada web async (Pygbag)
- Crea `web/main.py` con loop async.
- Reutiliza `Game` del código desktop.
- Mantiene compatibilidad con ejecución desktop.

### PR 4 - Configuración de build para Vercel
- Ajusta `scripts/build-web.sh` para ejecutar `pygbag --build web`.
- Configura `vercel.json` con `buildCommand` y `outputDirectory`.
- Agrega ignores de artefactos de build.

### PR 5+ - Compatibilidad y mejoras
- Ajustes de assets/rutas para navegador.
- Controles táctiles, pantalla completa, optimización, UX móvil, etc.

## Convención sugerida para ramas y PRs

- Rama: `docs/vercel-architecture`
- Rama: `chore/vercel-scaffold`
- Rama: `feat/web-pygbag-entry`
- Rama: `chore/vercel-build-config`

Formato sugerido de PR:
- **Título:** corto y específico
- **Descripción:** qué cambia, por qué, cómo probar
- **Alcance:** un tema por PR
- **Checklist:** build probado / sin romper desktop / docs actualizadas

## Comandos objetivo (estado actual)

```bash
# Desktop (actual)
python main.py

# Web (preparación / requiere pygbag instalado)
pip install pygbag
bash scripts/build-web.sh
```

## Criterios de aceptación (Definition of Done)

- El juego carga en navegador desde despliegue de Vercel.
- Controles básicos funcionan (mover/disparar/reiniciar).
- Assets (sprites/sonidos/explosión) se ven correctamente.
- La versión desktop sigue funcionando.
- Cada cambio fue entregado y revisado vía Pull Request.
