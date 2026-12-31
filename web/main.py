import asyncio
import os
import sys

# Permite reutilizar el código del juego de escritorio desde /web
ROOT = os.path.dirname(os.path.dirname(__file__))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from game import Game  # noqa: E402


async def main():
    # Reutilizamos la instancia actual del juego y envolvemos su loop para Pygbag.
    game = Game()
    while game.running:
        game.clock.tick(60)
        game.handle_events()
        game.update()
        game.draw()
        await asyncio.sleep(0)  # necesario para ceder control al navegador

    try:
        import pygame
        pygame.quit()
    except Exception:
        pass


if __name__ == "__main__":
    asyncio.run(main())
