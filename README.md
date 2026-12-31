# Space Invader

Clásico juego arcade Space Invaders hecho en Python con Pygame.

## Controles

| Tecla | Acción |
| --- | --- |
| ENTER | Iniciar juego (en el menú) |
| ← → / A D | Mover la nave (izquierda / derecha) |
| ↑ ↓ / W S | Mover la nave adelante y atrás |
| ESPACIO | Disparar (mantener para disparo continuo) |
| R | Reintentar (en Game Over / Victoria) |
| ESC | Volver al menú / Salir |

## Características

- **Sistema de olas** — 6 olas con dificultad progresiva (enemigos y disparos enemigos más rápidos en cada nivel)
- **Enemigos por fases** — cada ola tiene 2 fases: primero enemigos tipo 1 (no disparan), luego tipo 2 (disparan)
- **Power-ups** que caen del cielo:
  - 🟢 **Points** — +50 puntos
  - 🔵 **Speed** — velocidad de nave aumentada temporalmente
  - 🟡 **Shield** — escudo que absorbe un golpe
- **Sistema de combo** — matar enemigos seguidos multiplica el puntaje
- **Fondo animado** — estrellas titilantes y planetas rotando (con soporte para imagen de fondo)
- **Efectos visuales y de sonido** — disparo, explosión animada y música/sonidos
- **Pantalla de juego ampliada y redimensionable** — ventana base `1100x800` y se puede agrandar/achicar (escala automática)
- **Movimiento adelante/atrás** — la nave puede moverse arriba/abajo y los enemigos oscilan verticalmente
- **Inicio animado** — demo en vivo en el menú para ver una partida de ejemplo antes de jugar
- **Menú principal** y pantalla de Game Over/Victoria con opción de reintentar
- **Soporte de assets personalizados** — el juego carga sprites/sonidos si están disponibles y usa fallback si faltan

## Assets incluidos / personalizados

El proyecto soporta dos ubicaciones para assets:

- **Carpetas estándar del proyecto**
  - `assets/images/`
  - `assets/audios/`
  - `assets/fonts/`
- **Carpetas personalizadas (compatibilidad con este repo)**
  - `picture game/` (sprites/fondo)
  - `song/` (efectos de sonido)
  - `explosion game/` (frames de explosión `1.png` a `12.png`)

Mapeo actual (si existen los archivos):

- Nave del jugador: `picture game/A1.png`
- Enemigo tipo 1: `picture game/E1.png`
- Enemigo tipo 2: `picture game/SS.png`
- Disparo jugador: `picture game/B1.png`
- Disparo enemigo: `picture game/B2.png`
- Fondo: `picture game/fondo.png`
- Sonidos: `song/laser.wav`, `song/Space Invaders_explosion.wav` / `song/explosion.wav`
- Explosión animada: `explosion game/1.png` ... `explosion game/12.png`

> Si falta algún asset, el juego usa gráficos/efectos de respaldo para poder ejecutarse igual.

## Instalación (modo escritorio)

```bash
pip install -r requirements.txt
python main.py
```

## Requisitos

- Python 3.8+
- pygame-ce

## Versión web / despliegue en Vercel (en preparación)

Se está preparando una versión web para desplegar en Vercel usando **Pygbag** (Python/Pygame en navegador), con trabajo dividido en Pull Requests.

### Qué ya se preparó (en PRs de web)

- Arquitectura y plan de implementación (`docs/VERCEL_WEB_ARCHITECTURE.md`)
- Scaffold web (`web/`, `vercel.json`)
- Entrada web async inicial (`web/main.py`) para compatibilidad con Pygbag
- Script/configuración base de build (`scripts/build-web.sh`, `vercel.json`)

### Comandos previstos (web)

```bash
# Instalar pygbag
python3 -m pip install pygbag

# Generar build web
bash scripts/build-web.sh
```

> Nota: la compatibilidad web final (assets/rutas/audio en navegador) puede requerir ajustes adicionales en PRs siguientes.

## Estructura del proyecto

```text
SpaceInvader/
├── main.py                     # Punto de entrada (desktop)
├── game.py                     # Clase Game (lógica principal)
├── entities/
│   ├── __init__.py
│   ├── background.py           # Fondo animado (estrellas, planetas)
│   ├── bullet.py               # Bala del jugador/enemigos
│   ├── enemy.py                # Enemigo
│   ├── explosion.py            # Animación de explosión
│   ├── player.py               # Nave del jugador
│   └── powerup.py              # Power-ups
├── assets/
│   ├── images/                 # Sprites e imágenes (opcional)
│   ├── audios/                 # Efectos de sonido y música (opcional)
│   └── fonts/                  # Fuentes (opcional)
├── picture game/               # Sprites/fondo personalizados (opcional)
├── song/                       # Sonidos personalizados (opcional)
├── explosion game/             # Frames de explosión (opcional)
├── web/                        # Entrada/scaffold para versión web (Vercel/Pygbag)
├── scripts/                    # Scripts de build web
├── docs/                       # Documentación técnica/arquitectura
├── .github/                    # Templates de PR/Issues
├── CONTRIBUTING.md             # Guía para contribuir
├── requirements.txt
└── README.md
```

## Contribuir

Las contribuciones son bienvenidas.

- Lee la guía en [CONTRIBUTING.md](CONTRIBUTING.md)
- Abre issues usando los templates de `.github/ISSUE_TEMPLATE/`
- Envía cambios mediante Pull Request usando el template de PR

### Flujo rápido para PR

1. Crear rama (`feat/...` o `fix/...` o `docs/...`)
2. Hacer cambios y probar localmente
3. Hacer commit con mensaje claro
4. Push de la rama
5. Abrir Pull Request hacia `main`
